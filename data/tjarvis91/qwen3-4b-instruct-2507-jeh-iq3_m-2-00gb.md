# tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB

## Resumen
Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB es una cuantizacion GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, realizada por JE Horizon LLC (usuario de Hugging Face tjarvis91) mediante la tecnica de importance matrix (imatrix) de llama.cpp en formato IQ3_M. El resultado es un fichero de 2,00 GB que reduce a la cuarta parte (4,02\times) el peso original de 8,05 GB en FP16, pensado para ejecutar un modelo de 4.022.468.096 parametros en GPU de 8 GB o en portatiles con VRAM ajustada.

El autor reporta una perplejidad de 11,9437 frente a 11,2169 del original en un extracto fijo de WikiText-2 (+6,48%), y un rendimiento de 82,4 tokens/s de mediana en una RTX 5050 con contexto de 16.384 tokens. La cuantizacion conserva la licencia Apache 2.0 del modelo base y se distribuye como un unico fichero GGUF.

Su relevancia actual es practica: permite usar localmente y sin GPU de datacenter un modelo conversacional de Qwen3 con ventana de 16K tokens y soporte de llama.cpp, reduciendo el coste de memoria a un nivel compatible con tarjetas de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507; no se detalla arquitectura interna en la informacion disponible) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de ejecucion reportada) |
| Tipos de cuantizacion | IQ3_M (imatrix); mezcla Q6_K para pesos value de atencion y Q5_K para pesos key en capas 0-13 y 26-35 |
| Idiomas soportados | en (ingles) segun metadatos del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero unico, 2.003.445.248 bytes) |

## Arquitectura y entrenamiento
La ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El autor convirtio los pesos originales de Qwen/Qwen3-4B-Instruct-2507 a GGUF en FP16 y aplico llama-quantize con una matriz de importancia (llama-imatrix) calibrada con 24 ventanas de 512 tokens. El esquema IQ3_M combina cuantizacion IQ3_M general con capas selectivas en Q6_K para los pesos value de atencion y Q5_K para los key en las capas 0-13 y 26-35.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.022.468.096 parametros con instrucciones afinadas; en la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, que corresponden al modelo original de Qwen, no a esta cuantizacion. La innovacion tecnica de este artefacto es precisamente el uso de importance matrix con calibracion propia para preservar la calidad con un peso de 2,00 GB.

## Capacidades
- Generacion de texto conversacional en ingles, con instrucciones y modo chat (tag conversational).
- Razonamiento y matematicas basicas: el autor reporta 10/10 aciertos en diez preguntas de prueba de matematicas, codigo y hechos.
- Generacion de codigo: las pruebas de humo incluyen prompts de codigo con respuestas utilizables.
- Soporte para etiquetas think del modelo base; la ejecucion recomendada usa la opcion de desactivar razonamiento (`--reasoning off`).
- Compatible con endpoints (etiqueta endpoints_compatible del Hub) y con llama.cpp.
- Capacidad multilingue limitada: los metadatos declaran solo ingles.
- No se documentan capacidades de vision, audio ni tool calling especifico en la informacion disponible.

## Casos de uso
- Asistente local en portatil con 8 GB de VRAM: el modelo cabe holgadamente (pico de 4.350 MiB en una RTX 5050 con 16K de contexto) y responde a 82,4 tokens/s, lo que permite uso interactivo sin conexion.
- Atencion al cliente automatizada en ingles: la ventana de 16.384 tokens permite mantener conversaciones multi-turno con historrial largo y documtento adjunto dentro del contexto.
- Generacion de codigo asistida en editor local: con un modelo de 4B en formato GGUF y cuantizacion IQ3_M se puede integrar en plugins de edicion que llaman a llama.cpp en `127.0.0.1`.
- Pruebas rapidas de prompts en investigacion: la ligereza (2 GB) facilita iterar sobre prompts y comparar con otros modelos sin ocupar la GPU.
- Despliegue en equipos sin GPU dedicada mediante llama.cpp en CPU: el formato GGUF es el estandar de ese runtime.
- Prototipado de chatbots en entornos con restricciones de memoria: una unica tarjeta de 8 GB puede servir inferencia y, con `-ngl 999`, descargar todas las capas.
- Inferencia con prefill largo: el autor reporta una peticion con 15.872 tokens de prompt y 16 tokens generados a 50,8 tokens/s, util para resumen de documentos de hasta 16K.

## Benchmarks y rendimiento
Datos reportados por el autor para esta cuantizacion:

| Metrica | Original FP16 | JEH-IQ3_M | Cambio |
|---|---|---|---|
| Tamano del fichero (GB decimales) | 8,05 | 2,00 | 4,02 veces menor |
| Perplejidad (WikiText-2 raw, 8 ventanas de 512 tokens) | 11,2169 | 11,9437 | +6,48 % |
| Velocidad mediana de generacion (RTX 5050) | no disponible | 82,4 tokens/s | no disponible |
| Prefill de 15.872 tokens (RTX 5050) | no disponible | 50,8 tokens/s para 16 tokens | no disponible |
| Pruebas de humo (10 preguntas) | no disponible | 10/10 respuestas correctas | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero GGUF ocupa 2,00 GB; con contexto de 16.384 tokens y claves/valores en F16, el autor midio un pico de placa de 4.350 MiB (de los cuales 2.304 MiB corresponden al bufer KV) en una RTX 5050.
- GPU recomendadas: RTX 5050 8 GB como referencia medida; cualquier GPU con 8 GB o mas (RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, A100, H100) es suficiente; con menos de 8 GB habria que reducir contexto o usar offload parcial en CPU.
- Cabe en GPU de consumo: si, en RTX 5050, RTX 3060 8 GB, RTX 4060 8 GB y similares.
- Opciones de despliegue: llama.cpp (build 12974, 72a780e6a probada), llama-cli, compatible con endpoints; no se documenta soporte en vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: 82,4 tokens/s de mediana de generacion y 50,8 tokens/s en prefill de 15.872 tokens, medidos en RTX 5050 con flash attention y F16 en keys y values.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Notas |
|---|---|---:|---:|---|---|
| Qwen3-4B-Instruct-2507-JEH-IQ3_M (este) | 4,02 B | 16.384 tokens (configuracion reportada) | 2,00 GB | Apache 2.0 | Perplejidad 11,9437; 82,4 tokens/s en RTX 5050 |
| Qwen3-4B-Instruct-2507-JEH-IQ4_XS | 4,02 B | 16K en GPU de 8 GB | 2,27 GB | Apache 2.0 | Misma base, cuantizacion IQ4_XS; 3,55 veces menor |
| Qwen3-4B-Instruct-2507 LAMQ | 4,02 B | no disponible | 1,118 GiB (2,39 bpw) | Apache 2.0 | LookAtMyQuant (Hadamard + row-trellis) |
| Qwen3-4B-Instruct-2507 original FP16 | 4,02 B | no disponible | 8,05 GB | Apache 2.0 | Perplejidad 11,2169 |

## Limitaciones y advertencias
- Perdida de calidad: la perplejidad aumenta un 6,48 % frente al original FP16, y las pruebas de humo son solo diez preguntas, muestras pequenas que no garantizan precision en otras tareas.
- Idiomas: los metadatos declaran solo ingles; el rendimiento en castellano no esta documentado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, aunque el modelo base Qwen3 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: al ser una cuantizacion agresiva a 3 bits (IQ3_M) sobre un modelo de 4B, la probabilidad de errores factuales puede aumentar respecto al original.
- Licencia: Apache 2.0 del modelo base, con fichero LICENSE incluido; permite uso comercial, pero exige mantener la atribucion y el aviso de derechos de autor.
- Dependencia de revision fija: el autor recomienda fijar la revision 9372c7844c4d y verificar el SHA-256 `783541c1a43dc87f898594de985257b68ba1563222d46a86bcf0cd6c221adbc3`; otras revisiones pueden diferir.
- Ejecucion: para alcanzar los 16.384 tokens de contexto en 8 GB se requiere flash attention y keys/values en F16, con los ajustes de llama.cpp que el autor documenta.

## Enlaces
- Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB
- Revision fijada: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB/tree/9372c7844c4dce819266a52653db0c3c9b17d81a
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizacion IQ4_XS alternativa: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB
- Version LAMQ: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-quanted
- Investigacion JE Horizon: https://jehorizon.com/research/
- Repositorio de investigacion: https://github.com/jarvist0254/research
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Pool Forge (software relacionado del autor): https://jehorizon.com/poolforge/?utm_source=huggingface&utm_medium=referral&utm_campaign=quant_cards
- Espacio de Pool Forge en Hugging Face: https://huggingface.co/spaces/Qovaryx/poolforge
- Ficha en Microsoft Store: https://apps.microsoft.com/detail/9PD4M5KH2TQC
