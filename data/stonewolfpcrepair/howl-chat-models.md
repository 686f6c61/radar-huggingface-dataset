# stonewolfpcrepair/Howl-Chat-Models

## Resumen

Howl Chat Models no es un modelo de inteligencia artificial, sino un catálogo de modelos gestionado por Stone Wolf Systems para su aplicación Howl Chat. El repositorio, alojado en Hugging Face bajo el identificador `stonewolfpcrepair/Howl-Chat-Models`, contiene únicamente archivos de metadatos en formato JSON y documentación en Markdown: no almacena pesos de ningún modelo. Su función es servir como índice que apunta a los repositorios originales de cada modelo, indicando la revisión exacta, los nombres de archivo, el tamaño en bytes, el hash SHA-256 y la licencia de cada entrada.

El catálogo incluye 188 entradas de modelos de texto, con especial atención a la familia Backyard AI (Faraday) y a variantes sin censura, ordenadas de menor a mayor tamaño de archivo. La lista visible abarca desde Llama 3.2 1B Instruct (0,81 GB en Q4_K_M) hasta Qwen2.5 72B Instruct (47,42 GB en Q4_K_M), pasando por modelos como Gemma 3, Mistral Nemo, Mistral Small y Llama 3.3. Para cada entrada se especifican tres niveles de memoria estimados (carga mínima, ejecución cómoda y configuración recomendada), calculados a partir del tamaño del archivo y una ventana de chat de 4.096 tokens.

La relevancia de este repositorio radica en su enfoque de verificación y transparencia: documenta qué se ha comprobado (nombre de repositorio, revisión, archivos, tamaños, SHA-256 y licencia) y qué no (los niveles de memoria son estimaciones no medidas en hardware real). Es un ejemplo de catálogo curado para una aplicación de escritorio que descarga modelos directamente desde el fabricante, sin alojar archivos propios ni aplicar filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de catálogo, no de modelo) |
| Parametros totales | No disponible (el catálogo lista modelos de 1B a 72B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las estimaciones de memoria usan 4.096 tokens de chat) |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) en las entradas mostradas |
| Idiomas soportados | No disponible |
| Licencia | other (licencia del catálogo; cada modelo listado tiene su propia licencia) |
| Formato de pesos | No aplica (el repositorio no contiene pesos; las entradas apuntan a GGUF y mmproj) |

## Arquitectura y entrenamiento

Este repositorio no contiene ningún modelo entrenado ni arquitectura de red neuronal. Es un catálogo estructurado con tres archivos JSON principales: `catalog/index.json` (punto de entrada que nombra las listas y su versión), `catalog/schema.json` (esquema que valida cada entrada) y `catalog/text.json` (188 entradas de modelos de texto). También incluye `catalog/image.json`, actualmente vacío, y documentación en `docs/warnings.md` y `docs/verification.md`.

El proceso de verificación del catálogo, realizado el 14 de diciembre de 2026, comprueba para cada entrada el nombre del repositorio, la revisión exacta, cada nombre de archivo, el tamaño en bytes, el SHA-256 del registro de archivo y el nombre de la licencia según la model card. Los tres niveles de memoria (carga mínima, ejecución cómoda y configuración recomendada) son estimaciones derivadas del tamaño del archivo y de una ventana de chat de 4.096 tokens; el propio catálogo advierte de que ninguna entrada ha sido cargada en una máquina real durante este proceso y que el plan es medir los niveles por bandas y sustituir cada estimación por un número real.

## Capacidades

- Catálogo de 188 modelos de texto con metadatos verificados: repositorio, revisión, archivos, tamaños, SHA-256 y licencia.
- Lista separada de variantes sin censura (Backyard AI / Faraday), ordenadas de menor a mayor tamaño de archivo.
- Soporte para modelos con capacidad de visión: las entradas de Gemma 3 (4B, 12B y 27B) listan dos archivos, el modelo y el archivo `mmproj` necesario para procesar imágenes.
- Tres niveles de memoria estimados por entrada (carga mínima, ejecución cómoda y configuración recomendada) para orientar la selección según el hardware disponible.
- Advertencia obligatoria para variantes: el catálogo incluye el texto exacto que debe mostrarse junto a la descarga de modelos marcados como variantes.
- Sin filtros, guardas ni funciones de "niñera": el catálogo no juzga, bloquea ni elimina archivos aportados por el usuario.
- Descarga directa desde el repositorio del fabricante: el catálogo no aloja archivos de modelo.

## Casos de uso

- Selección de modelos para una aplicación de escritorio: Howl Chat lee `catalog/index.json` al arrancar y presenta al usuario las 188 entradas con su tamaño, cuantización y requisitos de memoria estimados, permitiendo elegir un modelo adecuado al hardware sin buscar manualmente en Hugging Face.
- Verificación de integridad de descargas: cada entrada incluye el SHA-256 del archivo y el tamaño exacto en bytes, lo que permite comprobar que la descarga desde el repositorio del fabricante coincide con la revisión auditada.
- Gestión de modelos con visión: para entradas de Gemma 3, el catálogo indica que deben descargarse tanto el archivo del modelo como el `mmproj`; si falta este último, el modelo carga sin capacidad de visión.
- Separación de variantes sin censura: las variantes (como Midnight Rose 70B v2.0.3) se muestran en una pestaña propia, nunca mezcladas con la lista estándar, y siempre acompañadas de la advertencia de responsabilidad.
- Auditoría de licencias: cada entrada registra el nombre de licencia extraído de la model card del fabricante, facilitando la revisión de restricciones de uso comercial antes de la descarga.
- Planificación de hardware: los tres niveles de memoria permiten estimar qué modelo puede cargar un equipo (por ejemplo, Llama 3.2 1B en 0,81 GB frente a Qwen2.5 72B en 47,42 GB), aunque son estimaciones pendientes de medición real.
- Integración en pipelines de catalogación: el esquema JSON (`catalog/schema.json`) permite validar automáticamente nuevas entradas antes de incorporarlas al catálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no evalúa el rendimiento de los modelos listados; únicamente registra metadatos de archivos y estimaciones de memoria.

## Requisitos de hardware

- El repositorio no requiere hardware para su uso: son archivos JSON y Markdown de tamaño reducido.
- Los requisitos de hardware corresponden a los modelos listados, no al catálogo. El catálogo proporciona tres niveles de memoria estimados por entrada (carga mínima, ejecución cómoda y configuración recomendada), calculados a partir del tamaño del archivo y una ventana de chat de 4.096 tokens.
- Tamaños de archivo Q4_K_M de referencia: Llama 3.2 1B (0,81 GB), Qwen2.5 1.5B (0,99 GB), Llama 3.2 3B (2,02 GB), Gemma 3 4B (3,34 GB), Qwen2.5 7B (4,68 GB), Llama 3.1 8B (4,92 GB), Mistral Nemo 12B (7,48 GB), Gemma 3 12B (8,15 GB), Qwen2.5 14B (8,99 GB), Mistral Small 24B (14,33 GB), Gemma 3 27B (17,41 GB), Qwen2.5 32B (19,85 GB), Midnight Rose 70B (41,42 GB), Llama 3.3 70B (42,52 GB), Qwen2.5 72B (47,42 GB).
- Los modelos de hasta aproximadamente 8 GB en Q4_K_M pueden ejecutarse en GPU de consumo con VRAM suficiente; los modelos de 24B en adelante requieren GPUs de mayor capacidad o ejecución en CPU con memoria del sistema.
- Opciones de despliegue: el catálogo apunta a archivos GGUF y `mmproj`, compatibles con llama.cpp y Ollama; Howl Chat descarga directamente desde el repositorio del fabricante.
- Latencia y throughput: no disponible. El catálogo advierte explícitamente de que los niveles de memoria son estimaciones no medidas en hardware real.

## Comparativa con modelos similares

El repositorio es un catálogo, no un modelo, por lo que no existe una comparativa directa de rendimiento. Como referencia de su función, se compara con otros enfoques de distribución de modelos:

| Aspecto | Howl Chat Models | Repositorio de modelo individual (p. ej. GGUF en HF) | Catálogo de aplicación (p. ej. LM Studio) |
|---|---|---|---|
| Contenido | Metadatos JSON de 188 entradas | Pesos del modelo y model card | Base de datos interna de la app |
| Aloja pesos | No | Sí | No |
| Verificación de integridad | SHA-256, revisión y tamaño por entrada | Variable | No disponible |
| Niveles de memoria | Tres niveles estimados por entrada | No disponible | Estimaciones internas |
| Licencia | other (catálogo); licencias individuales por modelo | La del modelo | No disponible |
| Disponibilidad | Público en Hugging Face | Público | Solo dentro de la aplicación |

## Limitaciones y advertencias

- El repositorio no contiene modelos: no puede usarse para inferencia directa. Cualquier uso requiere descargar los modelos desde los repositorios de los fabricantes.
- Los tres niveles de memoria son estimaciones calculadas a partir del tamaño del archivo y una ventana de 4.096 tokens; ninguna entrada ha sido cargada en una máquina real durante el proceso de verificación. Las cifras reales pueden diferir.
- Los enlaces a repositorios externos pueden cambiar o desaparecer; el catálogo no garantiza su disponibilidad futura.
- El catálogo no aplica filtros de seguridad ni evalúa el contenido generado por los modelos listados. Stone Wolf Systems declara que no crea, entrena ni comprueba los modelos.
- Las variantes sin censura (Backyard AI / Faraday y Midnight Rose) se marcan con una advertencia explícita de responsabilidad del usuario; se recomienda precaución en entornos de producción o con menores.
- La licencia del catálogo es "other"; cada modelo listado tiene su propia licencia, que debe revisarse individualmente antes de uso comercial.
- La lista de modelos de imagen (`catalog/image.json`) está vacía en el momento de la consulta.
- No se dispone de información sobre idiomas soportados por los modelos listados ni sobre benchmarks de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stonewolfpcrepair/Howl-Chat-Models
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
