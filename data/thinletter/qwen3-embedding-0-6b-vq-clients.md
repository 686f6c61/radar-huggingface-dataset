# thinletter/qwen3-embedding-0.6b-vq-clients

## Resumen

ThinEmbed-Qwen3-Embedding-0.6B-vq es un cliente de codificacion de consultas derivado de Qwen/Qwen3-Embedding-0.6B, publicado por thinletter (Moravian AI) bajo el identificador `thinletter/qwen3-embedding-0.6b-vq-clients`. No es un modelo de proposito general: es un artefacto de un solo fichero (237 MiB) que codifica consultas en checo para un indice construido con el modelo base sin modificar, y que se ejecuta en el navegador sobre el runtime WebGPU del autor. El modelo base sigue siendo el mismo; lo que cambia es el formato de pesos, cuantizado a 3,57 bits por peso mediante codebooks bidimensionales.

El problema que resuelve es el coste de desplegar un encoder de 0,6B parametros en el cliente: en lugar de enviar consultas a un servidor, el fichero `.vqw` se descarga, se cachea en el sistema de ficheros privado del navegador y se ejecuta en la GPU local. Sobre el benchmark publico checo WebFAQ-cs (71 529 pasajes, 7 231 preguntas juzgadas por humanos) conserva el 96,8 % del nDCG@10 de fp32 (0,7072 frente a 0,7308), con coseno 0,946 respecto al vector de consulta fp32 y solapamiento top-10 de 0,755.

Es relevante porque demuestra que un encoder de recuperacion de 0,6B puede comprimirse a 3,6 bits por peso sin colapsar, algo que el autor documenta que no ocurre a 2,1 bits (el modelo cae al 65-81 % de fp32 en checo). La ficha describe un artefacto de cuantizacion, no un modelo nuevo: no hay pesos entrenados desde cero ni cambios en la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de Qwen3-Embedding-0.6B, con pesos cuantizados por codebooks bidimensionales (formato `.vqw`); pooling de ultimo token, salida L2-normalizada de 1024 dimensiones |
| Parametros totales | 0,6B (modelo base); el fichero liberado ocupa 237,0 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3,57 bits por peso: codebooks 2-d, K = 128, indices de 7 bits, mas tabla de tokens Q2_K (vocabulario completo, 49 MiB) |
| Idiomas soportados | checo (cs) y multilingue (heredado del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vqw` (contenedor propio del runtime vqweb); tokenizer y tokenizer_config en JSON; no se publican safetensors ni GGUF |
| Tamano del repositorio | 0,3 GB |
| Libreria | vqweb |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |
| Fecha de creacion | 2026-09-16 |
| Ultima actualizacion | 2026-11-03 |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: cuantiza los pesos de Qwen/Qwen3-Embedding-0.6B, un transformer encoder con pooling de ultimo token que produce vectores de 1024 dimensiones L2-normalizados. La innovacion esta en el esquema de cuantizacion. Los contenedores harrier del mismo autor usan codebooks de 4 dimensiones (256 entradas, 2,1 bits por peso), pero Qwen3-Embedding-0.6B es mucho mas fragil bajo compresion: a 2,1 bits colapsa en checo (65-81 % de fp32 en dos maquinas distintas) y cualquier fichero de `llama.cpp` de 3 bits o menos tambien falla. La sonda del 15-16 de septiembre de 2026 concluyo que los codebooks 2-d superan a los 4-d por bit: 2-d K = 64 a 3,07 bpw iguala o supera a 4-d K = 2048 a 3,15 bpw, con +0,024 nDCG@10 y +0,06 de coseno sobre 4-d K = 1024.

La calibracion se realizo con 3 000 preguntas reales del split de entrenamiento de WebFAQ-cs (disjunto del de test), en el prompt oficial de consulta del modelo y con una sola semilla de rotacion. Los codebooks 2-d con K = 128 a 3,57 bpw conservan el 98,0 % de fp32 con calibracion checa generica y el 98,8 % con calibracion con forma de pregunta, solo en los bloques; la tabla de tokens Q2_K del formato actual del runtime cuesta 2,0 puntos y 0,025 de coseno. Una tabla recortada de 35k tokens cuesta 0,8 puntos mas y no supera el criterio de coseno, por lo que se publica la tabla completa. El siguiente paso de formato previsto es una tabla de tokens de 4 bits. No se documenta entrenamiento con RLHF ni DPO, ni el numero de tokens de preentrenamiento del modelo base.

## Capacidades

- Codificacion de consultas en checo para un indice construido con Qwen/Qwen3-Embedding-0.6B, con documentos sin instruccion y consultas con el prompt oficial de Sentence-Transformers.
- Generacion de embeddings de 1024 dimensiones L2-normalizados, directamente comparables por producto escalar con un indice fp32 del modelo base.
- Ejecucion en navegador sobre WebGPU con `shader-f16` (Chrome y Edge), sin fallback a CPU; el paquete `@moravianai/thinembed-vq` descarga el fichero con progreso, lo persiste en el sistema de ficheros privado del navegador, lo sube a la GPU y compila los pipelines WebGPU.
- Extraccion del tokenizer y del prompt desde la cabecera del contenedor: `client.embed(text)` acepta la consulta en crudo.
- Capacidad multilingue heredada del modelo base, aunque la calibracion y la evaluacion publicadas son exclusivamente en checo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un encoder de recuperacion, no un modelo generativo.

## Casos de uso

- Busqueda web en checo del lado del cliente: el fichero de 237 MiB se descarga una vez, queda cacheado en el navegador y cada consulta se codifica en la GPU local en unos 112 ms de mediana, eliminando el coste de servidor por consulta y la exposicion de las consultas del usuario.
- Recuperacion aumentada sobre indices existentes: al conservar el 96,8 % del nDCG@10 de fp32 y un coseno de 0,946 con el vector original, se puede sustituir el encoder de consultas sin reconstruir el indice de documentos, que sigue en Qwen3-Embedding-0.6B sin cambios.
- Aplicaciones de privacidad estricta: al ejecutarse integramente en el dispositivo, las consultas no salen del navegador, lo que encaja en escenarios con requisitos de RGPD o datos sensibles.
- Demos y prototipos de busqueda semantica sin infraestructura: el runtime se carga desde un CDN y el contenedor desde Hugging Face, sin necesidad de GPU en servidor ni de proceso de build.
- Despliegue en equipos con GPU integrada: el autor verifica el runtime en una GPU Intel integrada con 412 MiB de memoria de tabla y 2,5 s de carga, lo que cubre portatiles sin GPU dedicada.
- Evaluacion comparativa de esquemas de cuantizacion: el repositorio incluye el cuantizador, el compilador de contenedores y el benchmark `bench.html`, utiles para medir la perdida de nDCG@10 al variar bits por peso y calibracion.
- Filtrado previo en pipelines de recuperacion en dos etapas: usar el cliente en el navegador para generar el vector de consulta y delegar el ranking final al indice completo en servidor.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| WebFAQ-cs nDCG@10 (simulacion torch del fichero, split test) | 0,7072 (96,8 % de fp32) | fp32: 0,7308 |
| Coseno al vector de consulta fp32 | 0,946 | 1,000 |
| Solapamiento top-10 | 0,755 | 1,000 |
| Indice legal checo, nDCG@10 (1 137 consultas sinteticas) | 0,2965 (93,1 % de fp32) | fp32: 0,3186 |
| Coseno en indice legal checo | 0,930 | 1,000 |
| Solapamiento top-10 en indice legal checo | 0,653 | 1,000 |
| Verificacion en navegador (WebGPU, GPU Intel integrada, primeras 50 consultas de test) | 0,6393 frente a 0,6393 en simulacion (delta 0,0000) | — |
| Latencia por consulta en navegador | p50 112 ms / p95 130 ms | — |
| Carga en navegador | 2,5 s tras la descarga; 412 MiB de memoria de tabla | — |

El cliente escalar del mismo modelo (`llama-quantize` Q4_K_M mas tabla de tokens de 4 bits, 340 MiB) conserva el 98,7 % en el indice legal checo, pero este fichero ocupa el 70 % de su tamano. El autor advierte que el numero del indice legal es un test sintetico saturado con calibracion de otro dominio y queda por debajo del criterio de publicacion; el dato publico de WebFAQ-cs es el que decide. Todo el trabajo usa una sola semilla: diferencias inferiores a 0,01 nDCG@10 quedan dentro de la varianza de la calibracion. No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM; el runtime informa de 412 MiB de memoria de tabla en la GPU integrada durante la ejecucion en navegador.
- GPU recomendadas: el autor solo verifica una GPU Intel integrada; las latencias en GPU discreta y en movil no estan medidas.
- Compatibilidad en consumer GPU: no se documenta para GPU dedicadas de escritorio; el requisito es WebGPU con `shader-f16`, disponible en Chrome y Edge, sin fallback a CPU.
- Opciones de despliegue: navegador mediante `@moravianai/thinembed-vq` o `vqweb.js`; servidor local con `client/browser/serve.py --mount vqw=<dir>`; benchmark con `client/vqweb/bench.html`; ejecucion automatizada con `scripts/browser_run.py --runtime vqweb --vqw <file>`; referencia en torch con `scripts/vq_reference.py <file> --embed "text"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 112 ms y p95 130 ms por consulta en GPU Intel integrada; 2,5 s de carga tras la descarga. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Rendimiento | Licencia |
|---|---|---|---|---|---|
| ThinEmbed-Qwen3-Embedding-0.6B-vq (este) | 0,6B | no disponible | `.vqw`, 237 MiB, 3,57 bpw | 96,8 % de fp32 en WebFAQ-cs nDCG@10 | Apache-2.0 |
| Cliente escalar del mismo autor (`llama-quantize` Q4_K_M + tabla de 4 bits) | 0,6B | no disponible | escalar, 340 MiB | 98,7 % de fp32 en indice legal checo | Apache-2.0 |
| Qwen/Qwen3-Embedding-0.6B (modelo base, fp32) | 0,6B | no disponible | safetensors, precision completa | 0,7308 nDCG@10 en WebFAQ-cs | Apache-2.0 |
| Contenedores harrier del mismo autor | no disponible | no disponible | `.vqw`, 4-d codebooks, 2,1 bpw | no disponible para checo; el modelo base colapsa a 2,1 bpw | Apache-2.0 |

No se dispone de datos de otros encoders de recuperacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo modelo y una sola semilla: las diferencias inferiores a 0,01 nDCG@10 quedan dentro de la varianza de la calibracion y no deben interpretarse como mejoras reales.
- La cifra completa de 7 231 consultas es una simulacion en torch del fichero; el navegador solo reproduce la simulacion en 50 consultas.
- El resultado en el indice legal checo (93,1 %) queda por debajo del criterio de publicacion del autor y procede de un test sintetico saturado con calibracion de otro dominio.
- No sobrevive a 2 bits: a 2,1 bpw colapsa en checo (65-81 % de fp32) y los ficheros de `llama.cpp` de 3 bits o menos tambien fallan. El fichero es de 3,6 bits, no de 2.
- Solo se evalua en checo; el comportamiento multilingue heredado del modelo base no esta medido.
- Requiere WebGPU con `shader-f16` y no tiene fallback a CPU, lo que excluye navegadores sin soporte y entornos sin GPU compatible.
- Las latencias en GPU discreta y en movil no estan medidas; el unico dato es de GPU Intel integrada.
- Es un encoder de consultas, no un modelo generativo: no admite tool calling, agentes, razonamiento ni vision. Solo es compatible con indices construidos con Qwen/Qwen3-Embedding-0.6B y con el prompt oficial de consulta exacto.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de recuperacion degradada: un coseno de 0,946 y un solapamiento top-10 de 0,755 implican que aproximadamente una de cada cuatro posiciones del top-10 cambia respecto a fp32.
- La licencia Apache-2.0 cubre los pesos derivados de Qwen3-Embedding-0.6B; la calibracion usa WebFAQ (CC BY 4.0) y las preguntas no se redistribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thinletter/qwen3-embedding-0.6b-vq-clients
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Pagina del proyecto ThinEmbed: https://moravian.ai/query-encoders/
- Demo en navegador: https://moravian.ai/demo
- Demo espejo en Hugging Face Spaces: https://huggingface.co/spaces/moravianai/demo
- Paquete npm: https://www.npmjs.com/package/@moravianai/thinembed-vq
- Codigo fuente (runtime, cuantizador y compilador de contenedores): https://github.com/rosecky/embedding-quantization-public
- Runtime vqweb: https://github.com/rosecky/embedding-quantization-public/tree/main/packages/vqweb
- Dataset de calibracion WebFAQ: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Script de carga en navegador: https://moravian.ai/vqweb/vqweb.js
