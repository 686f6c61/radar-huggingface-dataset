# rankmerabbit/nextjs-sdk

## Resumen

`rankmerabbit/nextjs-sdk` no es un modelo de inteligencia artificial, sino un paquete de software (SDK) publicado en Hugging Face bajo el identificador `rankmerabbit/nextjs-sdk`, con licencia MIT y etiqueta de región `us`. Se trata de la integración oficial de la plataforma SaaS RankMeRabbit para aplicaciones Next.js: permite aplicar correcciones SEO aprobadas en el servidor, mantener las páginas actualizadas mediante el sistema de caché de Next.js y webhooks firmados, y reportar únicamente las correcciones que la aplicación renderiza realmente.

El paquete se distribuye como módulo npm (`@rankmerabbit/next`) y requiere Next.js 13 o superior, React 18 o posterior, Node.js 18 o posterior, además de un site ID y una clave API de RankMeRabbit. Cubre títulos SEO, meta descripciones, URLs canónicas, directivas robots, metadatos Open Graph, sustitución de H1, datos estructurados JSON-LD, enlaces internos contextuales, texto alternativo de imágenes, sustitución o eliminación de enlaces roto, gestión de `nofollow`/`dofollow` en enlaces externos y redirecciones en caché.

Es relevante para desarrolladores que mantienen sitios Next.js con requisitos de SEO técnico y quieren automatizar la aplicación de cambios aprobados sin exponer credenciales al cliente. La ficha se completará siguiendo la estructura estándar de modelos, indicando explícitamente los campos que no aplican o no están disponibles al tratarse de un SDK y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (SDK de integración para Next.js, no es un modelo de IA) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (la documentación no declara idiomas; el SDK es independiente del idioma del contenido) |
| Licencia | MIT |
| Formato de pesos | No aplica (paquete npm distribuido como `@rankmerabbit/next`) |

Requisitos declarados del paquete:

| Requisito | Valor |
|---|---|
| Versión mínima de Next.js | 13 |
| Versión mínima de React | 18 |
| Versión mínima de Node.js | 18 |
| Variables de entorno | `RMR_SITE_ID`, `RMR_API_KEY`, `RMR_WEBHOOK_SECRET` |
| API por defecto | `https://api.rankmerabbit.com` |
| Cabecera de autenticación | `X-RankMeRabbit-API-Key` |

## Arquitectura y entrenamiento

No aplica: el artefacto no es un modelo entrenado, sino una librería TypeScript/JavaScript para el ecosistema Next.js. Arquitectónicamente, el SDK se organiza en torno a un factoría `createRankMeRabbit()` que devuelve una instancia server-only, con métodos para lectura y escritura de datos SEO (`withSeo`, `getPageSeo`, `markApplied`, `applyContentFixes`) y componentes React auxiliares (`RmrJsonLd`, `RmrLayoutJsonLd`, `RmrImage`, `PagesSeoHead`).

El diseño exige que las credenciales y la instancia del SDK no se expongan a Client Components (recomienda el uso de `import 'server-only'`). Las llamadas a la API fallan en modo abierto (*fail open*): si falla la comunicación con el backend, se mantienen los metadatos y el contenido originales de la aplicación. El SDK no actúa como saneador de HTML: `applyContentFixes` modifica el HTML recibido, por lo que el contenido debe ser de confianza. Los webhooks están firmados para permitir revalidación casi instantánea a través de la caché de Next.js. La documentación menciona variables de entorno heredadas (`DOFOLLO_*`) como fallback de compatibilidad, lo que sugiere un proceso de renombrado desde una marca anterior.

## Capacidades

- Gestión de metadatos SEO: títulos, meta descripciones, URLs canónicas, directivas robots y Open Graph.
- Sustitución de H1 tanto en plantillas React como en HTML de confianza.
- Emisión de datos estructurados JSON-LD acotados a la página actual.
- Inserción de enlaces internos contextuales y enlaces a páginas huérfanas.
- Gestión de texto alternativo de imágenes, incluido el soporte para URLs de `next/image`.
- Sustitución o eliminación de enlaces roto.
- Operaciones sobre enlaces externos: `nofollow`, `dofollow` y eliminación.
- Redirecciones en caché a partir de un mapa de redirecciones gestionado por la aplicación.
- Recogida automática y reporte de entrega de correcciones aprobadas en RankMeRabbit.
- Revalidación mediante webhooks firmados para actualizaciones casi instantáneas.
- Integración con App Router (`generateMetadata`, `RmrJsonLd`, `RmrLayoutJsonLd`) y Pages Router (`PagesSeoHead`).
- Modo de depuración (`debug: true`) sin registro de credenciales.
- Compatibilidad con alternativas de idioma en canonical mediante fusión con `alternates.languages`.

## Casos de uso

- Corrección SEO automatizada en producción: el SDK aplica cambios aprobados en RankMeRabbit (título, descripción, canónica, robots) directamente desde el servidor de Next.js, evitando despliegues manuales y manteniendo la caché coherente vía webhook firmado.
- Migración y gestión de canónicas multilingües: `withSeo` fusiona la URL canónica en `alternates` sin eliminar `alternates.languages`, útil para sitios con versiones por idioma que necesitan corregir canónicas sin romper el hreflang.
- Sustitución de H1 en plantillas React: cuando un H1 debe cambiar según datos aprobados, el SDK expone `getPageSeo`/`markApplied` para condicionar el render y reportar solo las correcciones efectivamente aplicadas.
- Inyección de JSON-LD por página: `RmrJsonLd` y `RmrLayoutJsonLd` emiten datos estructurados en el lugar adecuado (páginas hoja o layouts con `resolvePath`), evitando duplicidades por el problema de pathname en layouts.
- Gestión de enlaces internos y corrección de enlaces roto: el SDK sustituye o elimina enlaces rotos detectados tras recibir las propuestas aprobadas, y añade enlaces contextuales y de páginas huérfanas sin tocar el template.
- Optimización de texto alternativo en imágenes: el componente `RmrImage` aplica alt text aprobado también en imágenes servidas por `next/image`, cumpliendo requisitos de accesibilidad y SEO de imagen.
- Control de enlaces externos para políticas de enlazado: automatiza la aplicación de `nofollow`/`dofollow` o la retirada de enlaces externos según las decisiones aprobadas en RankMeRabbit.
- Redirecciones aplicadas desde el servidor: carga un mapa de redirecciones gestionado por la aplicación sin exponer la lógica a componentes cliente, integrándose con la revalidación de Next.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un SDK y no de un modelo de IA, no aplican métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No aplica: el paquete no ejecuta inferencia de modelos. No requiere GPU ni VRAM.
- Requiere un entorno Node.js 18 o superior con Next.js 13 o superior y React 18 o superior.
- El despliegue típico es en el servidor de la aplicación Next.js (Node, edge compatible según la documentación no disponible al respecto) con acceso HTTPS al endpoint `https://api.rankmerabbit.com`.
- Recomendaciones de despliegue: variables de entorno del servidor (`RMR_SITE_ID`, `RMR_API_KEY`, `RMR_WEBHOOK_SECRET`), nunca prefijadas con `NEXT_PUBLIC_`, y uso de `import 'server-only'` en el módulo del SDK.
- Latencia y throughput: no disponibles. La documentación menciona que las fallas de API degradan de forma segura, lo que reduce el impacto de latencias del backend en el rendering.

## Comparativa con modelos similares

No disponible. No se dispone de comparativas con otros SDK de SEO para Next.js en la información proporcionada. Como referencia cualitativa, el paquete cubre una combinación de gestión de metadatos, datos estructurados, control de enlaces y redirecciones que tradicionalmente se cubre con combinaciones de librerías independientes, pero no existen datos en la ficha para una comparación objetiva.

## Limitaciones y advertencias

- `applyContentFixes` no es un saneador de HTML: edita el HTML recibido. Solo debe usarse con contenido de confianza, como artículos generados por el propio sitio.
- Las credenciales y la instancia del SDK no deben exponerse a Client Components: la documentación recomienda `import 'server-only'` y prohíbe el prefijo `NEXT_PUBLIC_` para las variables.
- La aplicación debe llamar a `markApplied` después de elegir renderizar un H1 aprobado; leer los datos SEO sin renderizar no cuenta como corrección aplicada, y así se reporta al backend.
- En layouts, el pathname no está disponible de forma fiable; el SDK exige `resolvePath` en `RmrLayoutJsonLd` o la emisión de JSON-LD en la página hoja.
- Diferencias entre versiones de Next.js: en Next.js 13 y 14 los `params` de rutas pueden ser síncronos; en versiones posteriores son promesas. El código debe adaptarse a la versión instalada.
- Las llamadas a la API fallan en modo abierto: si el backend no responde, no hay correcciones SEO aplicadas hasta que se recupere, y el comportamiento de revalidación tras un fallo no está detallado en la documentación disponible.
- No hay información sobre idiomas soportados, tasas de errores, límites de peticiones ni política de compatibilidad a largo plazo.
- El paquete depende de un servicio externo (RankMeRabbit) con un site ID y una clave API: sin ese backend, el SDK no aplica cambios SEO.

## Enlaces

- Página en Hugging Face: https://huggingface.co/rankmerabbit/nextjs-sdk
- Sitio de RankMeRabbit: https://rankmerabbit.com/
- Paquete npm: https://www.npmjs.com/package/@rankmerabbit/next
- Descargas npm: https://www.npmjs.com/package/@rankmerabbit/next
- Estado de licencia npm: https://www.npmjs.com/package/@rankmerabbit/next?activeTab=versions
- API por defecto: https://api.rankmerabbit.com
