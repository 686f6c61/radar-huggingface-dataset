# zeiwei0822/FCAssistant

## Resumen

FCAssistant es una aplicación de escritorio portable y completamente offline para la consulta de manuales corporativos mediante técnicas de RAG (retrieval-augmented generation). No es un modelo de lenguaje entrenado desde cero, sino un paquete de distribución publicado en Hugging Face que integra varios modelos preexistentes junto con un motor de inferencia llama.cpp y una interfaz en C#/Avalonia. El autor es el usuario zeiwei0822 y el proyecto está orientado a un público de habla china (tradicional de Taiwán), con preguntas y respuestas en chino y citación de fuentes.

El sistema combina tres modelos: Gemma 4 E4B en cuantización Q4_K_M como modelo de conversación, IBM Granite Embedding 311M Multilingual R2 Q8_0 para vectorización y Horizon-Labs multilingual-reranker-small Q8_0 para reordenamiento. La recuperación se hace sobre SQLite con vectores y FTS5, fusionando resultados mediante RRF. Todo el pipeline corre sobre llama-server con HTTP ligado a 127.0.0.1.

Su relevancia práctica está en el despliegue sin red, sin GPU obligatoria y sin instalación: el paquete de unos 5,1 GB se descomprime y se ejecuta en Windows 10/11 o Linux x86-64, con 16 GB de RAM como requisito. El repositorio ocupa 43,6 GB, principalmente por los binarios y modelos empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación RAG sobre llama.cpp; modelo de conversación Gemma 4 E4B (transformer denso, según la model card) |
| Parametros totales | No disponible para el conjunto; el modelo de conversación es Gemma 4 E4B (tamaño E4B, sin desglose publicado en la ficha) |
| Parametros activos | No disponible (no se indica que el modelo de conversación sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (conversación), Q8_0 (embedding y reranker) |
| Idiomas soportados | Chino (tradicional de Taiwán); la model card declara `zh` |
| Licencia | MIT (código del proyecto); modelos integrados con licencias propias (Gemma 4 Apache 2.0, Granite Embedding Apache 2.0, reranker Apache 2.0, PaddleOCR Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp); modelos empaquetados en ZIP portables de Windows y Linux |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor, sino de un sistema de recuperación aumentada que orquesta modelos de terceros. El flujo de ingesta acepta PDF, PDF escaneado con OCR, Word, Excel y PowerPoint; segmenta el texto, lo vectoriza con Granite Embedding 311M Multilingual R2 Q8_0 y lo almacena en SQLite junto con un índice FTS5 de texto completo con tokenización bigram propia para consultas exactas de modelos y números de referencia. En la consulta se combinan búsqueda vectorial y búsqueda por palabras clave mediante Reciprocal Rank Fusion, se reordena con multilingual-reranker-small y se construye el prompt que se envía a llama-server.

El modelo de conversación es Gemma 4 E4B en Q4_K_M (5,0 GB), elegido por su estabilidad en chino tradicional, en la citación de fuentes y en el seguimiento de preguntas encadenadas; se ofrece Gemma 4 E2B (3,1 GB) como alternativa más rápida y MediaTek Breeze 2 3B como opción adicional. La generación usa temperatura 0,3, sin presence penalty (para no penalizar la copia literal de cifras del manual) y con el modo de razonamiento desactivado. El pipeline incorpora conversión de simplificado a tradicional taiwanés mediante una tabla generada desde OpenCC, normalización de radicales Kangxi (U+2Fxx) que rompen la recuperación en muchos PDF, detección automática de páginas escaneadas (menos de 25 caracteres extraídos o más del 10 % de caracteres corruptos) y reescritura de consultas de seguimiento solo cuando la pregunta es corta y contiene marcadores como «那», «呢» o «它».

## Capacidades

- Respuesta a preguntas sobre documentación corporativa con citación de la fuente recuperada.
- Ingesta multiformato: PDF con texto, PDF escaneado con OCR (PaddleOCR PP-OCRv5 en ONNX), Word, Excel y PowerPoint.
- Recuperación híbrida: búsqueda vectorial más búsqueda léxica FTS5 con fusión RRF y reordenamiento posterior.
- Conversación multi-turno con reescritura de consultas de seguimiento.
- Conversión automática de simplificado a tradicional taiwanés tanto en el texto extraído como en las respuestas.
- Ejecución 100 % offline; sin llamadas de red salvo el paso inicial de descarga de dependencias.
- Interfaz de escritorio (Avalonia) y modo servidor web local (`fca serve`).
- Herramientas de línea de comandos para ingesta por lotes, consulta directa y extracción de texto.
- Aceleración opcional por GPU vía Vulkan (NVIDIA, AMD, Intel) con retroceso automático a CPU.

## Casos de uso

- Consulta de manuales de mantenimiento industrial: el operario pregunta «¿cada cuánto se cambia el filtro?» y el sistema recupera el párrafo relevante del manual y responde citando la página o sección, sin conexión a internet en planta.
- Atención interna de recursos humanos: se importan las políticas de la empresa y los empleados consultan vacaciones, dietas o procedimientos desde una aplicación de escritorio local, evitando enviar documentación sensible a servicios en la nube.
- Soporte técnico de primer nivel: el equipo de soporte ingesta guías de producto y manuales de reparación; el modo servidor web local permite que varios técnicos consulten desde un equipo de la red interna.
- Digitalización de archivos escaneados: los manuales en papel se digitalizan y el OCR integrado extrae el texto, quedando indexados para búsqueda posterior con citación de la fuente.
- Cumplimiento y auditoría documental: la arquitectura offline y el almacenamiento en un único archivo SQLite facilitan el despliegue en entornos con requisitos de residencia de datos y sin salida a internet.
- Formación de personal nuevo: los manuales de onboarding se convierten en un asistente consultable que responde en chino tradicional con referencias verificables, reduciendo la dependencia de compañeros expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de rendimiento del sistema, no de calidad de los modelos:

| Operacion | Tiempo medido (4 hilos de CPU, simulación de portátil) |
|---|---|
| Arranque (carga de 3 modelos) | ~4 s |
| Recuperación + reordenamiento por consulta | ~0,5 s |
| Primer token (E4B) | 5–13 s |
| Primer token (E2B) | 1–3 s |
| Respuesta completa (E4B) | 6–25 s |
| Respuesta completa (E2B) | 2–11 s |
| Vectorización por segmento (~450 caracteres) | ~0,16 s |
| OCR por página escaneada | ~3 s |

## Requisitos de hardware

- RAM: 16 GB mínimo según la model card; disco: unos 7 GB libres; GPU no obligatoria.
- VRAM estimada: no disponible de forma explícita; los pesos suman aproximadamente 5,5 GB (5,0 GB del modelo de conversación Q4_K_M, 350 MB del embedding Q8_0 y 160 MB del reranker Q8_0), por lo que una GPU con 6–8 GB de VRAM debería poder alojar el pipeline completo en Vulkan.
- GPU: cualquier GPU compatible con Vulkan (NVIDIA, AMD o Intel) se detecta automáticamente; no se especifican modelos concretos como A100, H100 o RTX 4090.
- CPU: funciona íntegramente en CPU; el rendimiento de referencia se midió limitando a 4 hilos.
- Despliegue: llama-server gestionado por la propia aplicación; no se documenta compatibilidad con vLLM, TGI u Ollama. Existe un modo servidor web local (`fca serve`) y una CLI (`fca`).
- Ajustes de rendimiento: reducir el número de pasajes de referencia, desactivar el reordenamiento o aumentar los hilos. En GPUs antiguas el sistema desactiva Flash Attention, reduce el tamaño de lote o mueve el modelo de conversación a CPU de forma automática.

## Comparativa con modelos similares

| Sistema | Enfoque | Modelo de conversación | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| FCAssistant | RAG de escritorio offline empaquetado | Gemma 4 E4B Q4_K_M | No disponible | MIT (código); modelos con licencias propias | ZIP portable Windows/Linux, llama.cpp |
| AnythingLLM | RAG de escritorio/servidor | Configurable por el usuario | Depende del modelo | MIT | Instalador, Docker |
| PrivateGPT | RAG local por API/CLI | Configurable | Depende del modelo | Apache 2.0 | Python, Docker |
| Open WebUI + Ollama | Interfaz de chat con RAG | Configurable | Depende del modelo | Licencias varias | Docker, binarios |

La comparativa se basa en características generales de estas herramientas; no se dispone de datos de rendimiento comparables publicados en la información proporcionada.

## Limitaciones y advertencias

- El sistema está diseñado y optimizado exclusivamente para chino; no se declara soporte de otros idiomas y la conversión forzada a tradicional taiwanés puede ser indeseada en otros contextos.
- La calidad de las respuestas depende por completo de los documentos importados; manuales mal digitalizados, tablas complejas o diagramas sin texto pueden degradar la recuperación.
- Riesgo de alucinación inherente al modelo generativo: aunque se citan fuentes, la respuesta puede combinar o interpretar incorrectamente el contenido recuperado; conviene verificar las citas en entornos críticos.
- La política del proyecto excluye modelos de empresas de China continental, pero el reranker se entrenó con anotaciones generadas por Qwen3-Reranker; la model card indica que puede desactivarse si la política es más estricta.
- El OCR y los modelos integrados tienen licencias propias (Apache 2.0 en los casos indicados); deben conservarse los avisos de terceros al redistribuir.
- El rendimiento en CPU es limitado: la primera respuesta puede tardar entre 5 y 25 segundos, lo que puede ser inadecuado para interacciones de baja latencia.
- El repositorio ocupa 43,6 GB y los paquetes portables unos 5,1 GB, lo que exige espacio en disco y ancho de banda considerables para la descarga inicial.
- La fecha de creación del repositorio (2026) y la referencia a «Gemma 4» no han podido contrastarse con fuentes externas en la información disponible; verificar la procedencia y vigencia de los modelos antes de un uso en producción.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de adopción o mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zeiwei0822/FCAssistant
- Paquete Windows: https://huggingface.co/zeiwei0822/FCAssistant/resolve/main/FCAssistant-win-x64.zip
- Paquete Linux: https://huggingface.co/zeiwei0822/FCAssistant/resolve/main/FCAssistant-linux-x64.zip
- Paquete Linux para CentOS 7: https://huggingface.co/zeiwei0822/FCAssistant/resolve/main/FCAssistant-linux-x64-centos7.zip
- llama.cpp: https://github.com/ggml-org/llama.cpp
