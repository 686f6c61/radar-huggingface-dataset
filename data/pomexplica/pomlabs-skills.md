# pomexplica/pomlabs-skills

## Resumen

`pomexplica/pomlabs-skills` no es un modelo de lenguaje, sino un repositorio de "agent skills" (habilidades para agentes de IA) publicado por Trawlyard. Contiene un conjunto de instrucciones en Markdown que enseñan a agentes como Claude, Codex o Cursor a invocar los Trawlyard Actors alojados en Apify para extraer datos de plataformas sociales y páginas de negocio públicas: transcripciones de vídeo, comentarios, perfiles de creadores, páginas de empresa, hilos de comunidad, productos de marketplace, tendencias de búsqueda, visibilidad en respuestas de IA, versiones históricas de páginas web, tráfico web, moderación de imágenes y comprobación de cupones.

El repositorio no incluye pesos, arquitectura ni datos de entrenamiento: es un paquete de definiciones de herramientas (skills) que el agente carga en su contexto y ejecuta llamando a APIs externas con una cuenta de Apify del usuario. El modelo de negocio es pago por uso: cada skill indica un precio por unidad devuelta (por ejemplo, 0,003 USD por transcripción de YouTube o 0,001 USD por comentario).

Su relevancia radica en que estandariza el acceso de agentes a datos de plataformas cerradas sin necesidad de login en las propias plataformas, delegando la autenticación en Apify y exponiendo cada capacidad como una skill invocable. El repositorio se creó el 15 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de agent skills en Markdown; no es un modelo de IA) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No aplica (archivos SKILL.md y metadatos del repositorio) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El repositorio organiza cada capacidad en un directorio `skills/<nombre>/SKILL.md` que describe al agente cuándo y cómo invocar un Actor de Apify concreto. Cada skill documenta la fuente de datos (YouTube, Instagram, TikTok, LinkedIn, Reddit, Threads, AliExpress, Amazon, eBay, Google Trends, Semrush, Similarweb, Google Ads Keyword Planner, Wayback Machine, Common Crawl, entre otras), los parámetros de entrada y el precio por unidad.

La integración con el agente se realiza de dos formas: mediante un token de API de Apify configurado por el usuario, o mediante el conector de Apify disponible en claude.ai, que gestiona el inicio de sesión en el navegador sin necesidad de token. El repositorio incluye un badge de skills.sh que apunta a `pomexplica/pomlabs`, lo que sugiere compatibilidad con el formato de skills de ese ecosistema.

## Capacidades

- Extracción de transcripciones de vídeo de YouTube, Instagram, TikTok y Facebook, con opción de generar archivos SRT y traducir el contenido.
- Descarga de vídeo y audio (MP4, MP3) desde TikTok, Instagram, YouTube, X, Facebook y otras plataformas.
- Obtención de comentarios de YouTube, incluyendo ordenación por número de likes.
- Estadísticas de perfiles de creadores en Instagram, incluyendo rendimiento de Reels.
- Enriquecimiento de páginas de empresa en LinkedIn (tamaño, sector, sitio web, publicaciones).
- Investigación de comunidades en Reddit (posts y comentarios por subreddit o producto).
- Enriquecimiento de perfiles profesionales en LinkedIn.
- Búsqueda de publicaciones y respuestas en Threads.
- Búsqueda de productos en AliExpress con precios y comparación de vendedores.
- Consulta de tráfico web y perfiles de backlinks (Semrush), audiencia y sitios similares (Similarweb), volúmenes de búsqueda y CPC (Google Ads Keyword Planner) y tendencias (Google Trends).
- Medición de visibilidad de marca en respuestas de ChatGPT, Claude y Perplexity.
- Consulta de versiones históricas de páginas web (Wayback Machine, Arquivo.pt, archive.today, Common Crawl).
- Moderación de imágenes (detección de desnudez y violencia) y de texto (incluida detección de texto generado por IA).
- Comprobación de cupones en Mercado Livre y Amazon Brasil.
- Análisis de reseñas de productos en Amazon y de listados vendidos en eBay.
- Verificación de entregabilidad de direcciones de correo electrónico.
- Obtención de publicaciones de páginas de Facebook.
- Soporte de tool calling y ejecución multi-paso: el agente decide qué skill invocar y encadena llamadas según el resultado.

## Casos de uso

- Resumen y traducción de vídeos: un agente recibe un enlace de YouTube o TikTok, invoca `video-transcripts` para obtener la transcripción y genera un resumen o una traducción al inglés. Es adecuado porque la skill devuelve el texto listo para consumir por 0,003 USD por vídeo de YouTube.
- Análisis de sentimiento en comentarios: con `video-comments` el agente recupera los comentarios más votados de un vídeo y los clasifica por tema o queja, a 0,001 USD por comentario.
- Investigación de mercado en marketplaces: `marketplace-products` permite listar los productos más vendidos de una categoría en AliExpress con precios y comparar vendedores por país, a 0,0005 USD por producto.
- Monitorización de competencia en buscadores y redes: combinando `website-traffic`, `keyword-search-volume` y `search-trends`, el agente construye un informe de tráfico, palabras clave y tendencias de un dominio o sector.
- Auditoría de visibilidad de marca en asistentes de IA: `ai-answer-visibility` consulta a ChatGPT, Claude y Perplexity qué marcas recomiendan para una categoría, a 0,03 USD por respuesta (0,01 USD con clave propia).
- Enriquecimiento de leads B2B: `company-pages` y `professional-profiles` completan listas de empresas y contactos con sector, tamaño, cargo y empresa actual a partir de LinkedIn.
- Moderación de contenido generado por usuarios: `nsfw-image-detector` y `text-moderation` permiten filtrar imágenes y comentarios antes de publicarlos, a 0,002 USD por imagen y 0,001 USD por texto.
- Verificación de cupones y precios históricos: `coupon-code-checker` valida códigos promocionales en Mercado Livre y Amazon Brasil, y `page-history` recupera versiones antiguas de páginas de precios o términos legales.
- Limpieza de listas de correo: `email-verification` comprueba la entregabilidad de direcciones antes de un envío masivo, a 0,00085 USD por dirección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un repositorio de skills y no de un modelo, no aplican métricas como MMLU o HumanEval.

## Requisitos de hardware

- No requiere GPU ni VRAM: el repositorio no contiene pesos ni ejecuta inferencia local.
- El agente que consume las skills (Claude, Codex, Cursor u otro) se ejecuta en el entorno del proveedor correspondiente o en local según la herramienta elegida.
- Requiere conectividad a internet para llamar a los Actors de Apify.
- Opciones de despliegue: carga de los archivos `SKILL.md` en el agente compatible con el formato de skills; en claude.ai, mediante el conector de Apify.
- Latencia y throughput: no disponibles; dependen del Actor de Apify invocado y del plan de cuenta.
- Coste operativo: pago por uso según la tabla de precios de cada skill (entre 0,0005 USD y 0,30 USD por unidad, según el caso).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de skills para agentes con acceso a datos de plataformas sociales y de negocio mediante Apify.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto por sí mismo, sino que instruye a un agente para llamar a APIs externas.
- Requiere una cuenta de Apify y un token de API (o el conector de Apify en claude.ai); sin credenciales las skills no funcionan.
- El coste es variable y por uso: conviene revisar la tabla de precios antes de lanzar consultas masivas (por ejemplo, `keyword-search-volume` cuesta 0,30 USD por 1.000 palabras clave y `ai-answer-visibility` 0,03 USD por respuesta).
- La disponibilidad y el formato de los datos dependen de los Actors de Apify y de las plataformas de origen, que pueden cambiar sus interfaces o restricciones.
- La licencia no está indicada en la información disponible; debe verificarse antes de un uso comercial o de redistribución.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia pública de adopción.
- El scraping de plataformas sociales puede estar sujeto a los términos de servicio de cada plataforma; el usuario asume la responsabilidad de su uso.
- Algunas skills (moderación de imágenes y texto, verificación de correo) procesan datos personales o sensibles; deben aplicarse las garantías correspondientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pomexplica/pomlabs-skills
- Actors de Trawlyard en Apify: https://apify.com/pomlabs
- Badge de skills.sh: https://skills.sh/b/pomexplica/pomlabs
- Documentación de cada skill: rutas `skills/<nombre>/SKILL.md` dentro del repositorio (por ejemplo, `skills/video-transcripts/SKILL.md`)
