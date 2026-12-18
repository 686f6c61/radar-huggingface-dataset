# Xylolabs/gemma-4-E2B-GGUF

## Resumen

`Xylolabs/gemma-4-E2B-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `google/gemma-4-E2B`, el miembro mas pequeno de la familia Gemma 4 de Google DeepMind. La publica Xylolabs (repositorio `XylolabsInc/tensix-bfp-gptq`) para su uso con `llama.cpp` a partir de la build `b8730`, e incluye cuantizaciones desde Q8_0 (4,958 GB) hasta Q2_K (2,987 GB), ademas de un fichero `imatrix` de calibracion (5,66 MB) y sidecars `mmproj` para entrada multimodal.

El modelo base es un transformer multimodal de 4.647.450.147 parametros que procesa texto, imagen, video y audio (audio nativo en la gama E2B/E4B/12B) y genera texto, con ventana de contexto de 128K tokens en los modelos pequenos de la familia y soporte de mas de 140 idiomas, aunque esta ficha solo declara `en` y `ko` en sus metadatos. Incorpora modos de razonamiento configurables, soporte nativo del rol `system` y function calling.

Su relevancia practica es que permite ejecutar un modelo de la familia Gemma 4 en GPUs de 24 GB o en Apple Silicon con contextos de hasta 32K usando la cuantizacion Q8_0, y en equipos mucho mas modestos con Q4_K_M (3,427 GB). El repo pesa 57,4 GB en total por acumular todas las variantes, pero cada fichero individual es manejable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding window local intercalada con atencion global completa; la ultima capa siempre es global). Multimodal (texto, imagen, video y audio) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | No aplica (variante densa; la familia Gemma 4 tambien tiene variantes MoE, pero E2B no lo es) |
| Longitud de contexto | 128K tokens en el modelo base; la model card de la cuantizacion indica ejecucion con hasta 32K en Q8_0 sobre GPU de 24 GB o Apple Silicon |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; sidecars `mmproj` en BF16 y Q8_0; fichero `imatrix` |
| Idiomas soportados | Metadatos del repo: `en`, `ko`. El modelo base declara soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`), con torres de vision y audio omitidas en los pesos de texto y suministradas aparte como `mmproj` |
| Tamano de ficheros | De 2,987 GB (Q2_K) a 4,958 GB (Q8_0) |
| Libreria | gguf / llama.cpp |
| Modelo base | google/gemma-4-E2B |

## Arquitectura y entrenamiento

El modelo base emplea un mecanismo de atencion hibrido que intercala atencion de ventana deslizante local con atencion global completa, garantizando que la capa final sea siempre global. Este diseno busca reducir el coste de memoria y aumentar la velocidad de procesamiento manteniendo el acceso a contexto largo. La variante E2B es densa y esta orientada a ejecucion en dispositivo (portatiles y moviles), con torres multimodales para imagen, video y audio.

La familia Gemma 4 se distribuye en variantes preentrenadas y ajustadas por instrucciones, con tamanos E2B, E4B, 12B, 26B A4B y 31B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. Si se documentan innovaciones como los modos de razonamiento configurables, el soporte nativo del rol `system`, el function calling nativo y la mejora en capacidades de codigo y agentes.

La cuantizacion de Xylolabs usa calibracion con matriz de importancia (`imatrix`) y publica metricas de fidelidad frente a los pesos BF16 del propio modelo, medidas sobre WikiText-2 y un conjunto held-out.

## Capacidades

- Generacion de texto con razonamiento configurable (modos de pensamiento).
- Procesamiento multimodal de imagen con relacion de aspecto y resolucion variables, video y audio (audio nativo en E2B, E4B y 12B); en esta cuantizacion la vision y el audio requieren cargar el sidecar `mmproj` con `llama-mtmd-cli`.
- Generacion de codigo y soporte de tareas de programacion, con mejoras declaradas en benchmarks de codigo.
- Function calling nativo y soporte para flujos agenticos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues: el modelo base declara mas de 140 idiomas; los metadatos de esta cuantizacion solo listan ingles y coreano.
- Contexto largo de hasta 128K en el modelo base (32K practicos en Q8_0 segun la model card de la cuantizacion).

## Casos de uso

- Asistente local en portatil o movil: con Q4_K_M (3,427 GB) el modelo cabe en GPUs de consumo y en Apple Silicon, permitiendo un asistente conversacional con rol `system` y contexto de varios miles de tokens sin conexion.
- Atencion al cliente automatizada: el soporte nativo del rol `system` y la ventana de contexto permiten mantener conversaciones multi-turno con instrucciones persistentes y politicas de empresa.
- Agentes autonomos con herramientas: el function calling nativo y el razonamiento multi-paso habilitan pipelines donde el modelo decide que herramienta invocar (busqueda, calculo, API interna) y encadena varias llamadas.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD o editores como asistente de autocompletado y revision, ejecutando en local para evitar enviar codigo propietario a servicios externos.
- Procesamiento de documentos con imagen: cargando `mmproj-gemma-4-E2B-Q8_0.gguf` con `llama-mtmd-cli` se pueden extraer y resumir contenidos de capturas, formularios o graficos en un flujo local.
- Transcripcion y analisis de audio en dispositivo: la torre de audio nativa de E2B permite resumir reuniones o notas de voz sin salir del equipo.
- Razonamiento con contexto largo: la atencion hibrida y los 128K tokens del modelo base permiten resumir contratos, informes o repositorios completos en una sola pasada (limitado a 32K en la configuracion Q8_0 documentada).
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 facilita el uso comercial y la redistribucion sin las clausulas adicionales de otras familias de modelos abiertos.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a los pesos BF16 del modelo, no benchmarks de tarea (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 0,001667 | 98,167% | 0,002171 | 97,706% | 6/7 |
| Q6_K | 3,840 GB | 0,004696 | 96,990% | 0,005515 | 95,745% | 6/7 |
| Q5_K_M | 3,627 GB | 0,011240 | 95,147% | 0,012424 | 93,961% | 6/7 |
| Q4_K_M | 3,427 GB | 0,040073 | 91,225% | 0,043000 | 88,922% | 6/7 |
| Q4_K_S | 3,365 GB | 0,043101 | 90,696% | 0,048305 | 88,216% | 7/7 |
| IQ4_XS | 3,303 GB | 0,048299 | 90,480% | 0,057354 | 88,000% | 6/7 |
| Q3_K_M | 3,200 GB | 0,177145 | 82,275% | 0,191855 | 78,745% | 6/7 |
| Q2_K | 2,987 GB | 0,526959 | 69,039% | 0,675012 | 62,902% | 5/7 |

La degradacion es apreciable a partir de Q3_K_M: la concordancia top-1 con BF16 cae por debajo del 83%, y Q2_K baja al 69%. Q4_K_M se situa en torno al 91% de top-1 con un coste de 3,427 GB. No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,987 GB (Q2_K) y 4,958 GB (Q8_0) solo para los pesos de texto; hay que sumar la cache KV, que crece con el contexto (la model card indica que Q8_0 cabe en GPU de 24 GB o Apple Silicon con hasta 32K de contexto).
- GPU recomendadas: GPUs de 24 GB o superiores (RTX 3090, RTX 4090, A100, H100) para Q8_0 con contexto largo; tarjetas de 8-12 GB son suficientes para Q4_K_M o Q5_K_M con contextos moderados.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M (3,427 GB) o inferiores en tarjetas de 8 GB o mas, y tambien en Apple Silicon.
- Opciones de despliegue: `llama.cpp` build `b8730` o superior (comando de ejemplo con `llama-completion`, `-ngl 99 -c 8192`), `llama-mtmd-cli` con `--mmproj` para multimodal; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-GGUF (esta ficha) | 4,65B | 128K base / 32K en Q8_0 documentado | Apache 2.0 | GGUF | Cuantizaciones con metricas de fidelidad publicadas, sidecars `mmproj` |
| google/gemma-4-E2B | 4,65B | 128K | Apache 2.0 | Pesos originales (BF16) | Modelo base multimodal completo, sin cuantizar |
| google/gemma-4-E4B | No disponible | 128K | Apache 2.0 | Pesos originales | Variante mayor de la misma familia, orientada a portatil |
| google/gemma-4-12B | No disponible | 256K | Apache 2.0 | Pesos originales | Variante media con audio nativo y contexto de 256K |

No se dispone en la informacion proporcionada de datos de modelos de otros fabricantes (Llama, Qwen, Mistral) para una comparativa cruzada con cifras verificables.

## Limitaciones y advertencias

- Los pesos GGUF omiten las torres de vision y audio; para multimodal es obligatorio cargar el sidecar `mmproj` correspondiente, y el flujo de texto puro no las usa.
- Los metadatos declaran solo ingles y coreano, aunque el modelo base afirma soporte de mas de 140 idiomas; conviene validar la calidad en el idioma objetivo antes de produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como en cualquier modelo de 4,65B, la fiabilidad en tareas factuales y de razonamiento complejo sera inferior a la de variantes mayores de la familia.
- Las cuantizaciones por debajo de Q4_K_M degradan de forma notable la fidelidad (Q3_K_M: 82,3% de top-1; Q2_K: 69,0%), por lo que no se recomiendan para tareas sensibles a la precision.
- La model card no detalla sesgos conocidos, composicion del dataset ni procesos de alineacion (RLHF/DPO), por lo que no es posible evaluar sesgos sistematicos a partir de la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google DeepMind y la model card enlaza a la licencia de Gemma 4; conviene revisar `LICENSE` y `NOTICE` del repo antes de redistribuir.
- Requiere `llama.cpp` build `b8730` o superior; versiones anteriores pueden no soportar la arquitectura o los sidecars.
- El contexto practico documentado en esta cuantizacion es de 32K en Q8_0 sobre 24 GB; usar los 128K del modelo base exige mas memoria para la cache KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Modelo base (revision concreta): https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de autores (Google DeepMind): https://deepmind.google/models/gemma/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
