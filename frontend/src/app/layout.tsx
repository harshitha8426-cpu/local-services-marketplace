import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Local Services Marketplace",
  description: "Find and book trusted local professionals",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
