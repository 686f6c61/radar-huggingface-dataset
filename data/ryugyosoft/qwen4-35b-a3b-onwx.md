# ryugyosoft/Qwen4-35B-A3B-onwx

## Resumen

Qwen4-35B-A3B-onwx es una conversión del modelo Qwen4-35B-A3B de Alibaba Cloud (Qwen) preparada por ryugyosoft para ejecutarse en la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. Se trata de un modelo MoE (mixture of experts) de 35.000 millones de parámetros totales con 256 expertos, de los que solo unos 3.000 millones se activan por token, lo que reduce el coste de inferencia.

El modelo mantiene la arquitectura de Qwen4, que combina 30 capas DeltaNet y 10 capas de atención, atención dispersa QSA con ventana de 2.048 tokens, hiperconexiones de 4 vías en el flujo residual y una tabla de embeddings n-gram en la segunda capa. Es multimodal (image-text-to-text) con un ViT de 27 capas y anchura 1152, y soporta hasta 262.144 tokens de contexto.

La relevancia de esta ficha es que demuestra una implementación de inferencia de un MoE grande sobre hardware de consumo sin GPU dedicada: los pesos se cuantizan a int4 con GPTQ y las capas se ejecutan en los 32 motores de IA de la NPU, con decodificación especulativa (DFlash 2 y MTP) y un modo que lee expertos desde SSD para máquinas con menos memoria. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 30 capas DeltaNet + 10 capas de atención, QSA, hiperconexiones y n-gram embedding (estructura heredada de Qwen3.6) |
| Parametros totales | 35B |
| Parametros activos | 3B (256 expertos, ~3B por token) |
| Longitud de contexto | 262.144 tokens (QSA reduce la atención a 2.048 tokens) |
| Tipos de cuantizacion | int4 (grupo de 128 entradas, escalas y mínimos bf16, rotación Hadamard + signos aleatorios), GPTQ en DeltaNet/atención/expertos compartidos, KV cache en int8, hiperconexiones en int8, tabla n-gram en IQ4_NL |
| Idiomas soportados | ja, en (según metadatos; capacidad multilingüe real del modelo base no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | blobs propietarios de onwx (`blobs/L*.wgt`, `.npz`, `ple_table.bin`); no disponibles en safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos y 35B parámetros totales, de los que unos 3B se calculan por token. La estructura repite la de Qwen3.6 (30 capas DeltaNet, 10 capas de atención) y añade tres elementos: hiperconexiones con cuatro flujos residuales cuya mezcla se hace en CPU con int8, una tabla de embeddings n-gram de 160 millones de filas en la segunda capa (IQ4_NL, 11,5 GB) que se mantiene en disco y se lee por filas, y una atención dispersa QSA que restringe la atención a 2.048 tokens. La puerta de salida de DeltaNet pasa de silu a sigmoid.

En la conversión a onwx, las capas se reparten entre la NPU (DeltaNet, atención, expertos y LM head, en 32 motores de IA) y la CPU (mezcla de hiperconexiones, n-gram, QSA y router). Los pesos se cuantizan a int4 con GPTQ calibrado con unos 4.000 tokens del README y el código de onwx; las matrices de atención se apilan en dos int4 (equivalente a ~8 bits) para compensar la sensibilidad a la cuantización, con KL de 0,07–0,10 frente al modelo fp32. La decodificación especulativa usa DFlash 2 (modelo borrador externo, hasta 8 tokens de verificación) o MTP (una capa que predice el siguiente token, 2 tokens de verificación) según la versión de onwx. No se informa del entrenamiento del modelo base (tokens, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto, razonamiento y matemáticas (modo de razonamiento con niveles low, high y xhigh).
- Generación de código.
- Visión: entrada de imágenes (image-text-to-text) con ViT de 27 capas; también admite fotogramas de vídeo.
- Tool calling / function calling.
- Modo de conversación multi-turno.
- Capacidades de agente y razonamiento multi-paso (soportado por el modelo base, sin detalles adicionales).
- Multilingüe, con soporte declarado para japonés e inglés.
- API compatible con OpenAI en `http://127.0.0.1:8100/v1`.
- Decodificación especulativa integrada (DFlash 2 o MTP) para más velocidad de generación.

## Casos de uso

- Atención al cliente multi-turno: el modelo maneja conversaciones largas con hasta 262.144 tokens de contexto, y su modo de razonamiento y tool calling permite consultar bases de conocimiento o sistemas internos.
- Asistente de código local en portátiles con Ryzen AI: la generación de código alcanza ~29 tok/s en Ryzen AI Max+ 395, suficiente para autocompletado y explicación de fragmentos sin GPU dedicada.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar facturas, capturas o diagramas junto a texto; la NPU procesa una imagen 512×512 en ~1,1 s.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden resumir o consultar contratos, manuales o informes extensos; el coste de lectura de prompt es de ~1.000–1.300 tok/s.
- Asistente de matemáticas y tutoría: la generación en matemáticas alcanza ~36–45 tok/s, útil para resolución paso a paso y explicación de problemas.
- Automatización de agentes con herramientas: el soporte de function calling y razonamiento multi-paso permite encadenar llamadas a APIs y acciones en pipelines de automatización local.
- Despliegue en equipos con memoria limitada: con los expertos en SSD usa ~9 GB de memoria y mantiene la misma calidad de respuesta a ~9–12 tok/s, viable en máquinas con 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son de rendimiento de inferencia en Ryzen AI Max+ 395 con onwx 2.5.0 (Windows 11):

| Metrica | Valor |
|---|---|
| Lectura de prompt (1K / 2K / 4K / 8K / 16K / 32K) | 984 / 1.224 / 1.320 / 1.281 / 1.215 / 1.219 tok/s |
| Tiempo hasta primer token (1K a 32K) | 1,0 / 1,6 / 2,9 / 6,0 / 12,6 / 25 s |
| Generación (DFlash 2, temperatura 0) | 17–20 tok/s (conversación), ~29 tok/s (código), 36–45 tok/s (matemáticas) |
| Generación sin especulación | ~15 tok/s |
| Con MTP (onwx ≤2.4) | ~16 → 20 tok/s (código), ~16 → 19–19,5 tok/s (inglés), ~16 → 17–18 tok/s (japonés) |
| Lectura de imagen 512×512 | ~1,1 s |
| Calidad (KL vs fp32) | ~0,07–0,10 (4.000 y 12.000 tokens); ~0,095 con redondeo Q4_K equivalente |
| Uso de memoria | ~22 GB + ~24 MB por 1K de contexto; ~9 GB con expertos en SSD |
| Tamaño de descarga | 33,6 GB (11,5 GB de tabla n-gram) |

Comparativa del propio autor frente a FastFlowLM 1.0.17 en el mismo equipo: 906 / 1.183 / 1.047 / 979 / 916 / 840 tok/s de lectura de prompt, inferior a onwx 2.5.0.

## Requisitos de hardware

- Hardware obligatorio: NPU XDNA2 de AMD Ryzen AI, es decir, Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395) o Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370). No es compatible con GPU NVIDIA ni con Ryzen sin NPU.
- CPU con AVX-512 obligatoria para las hiperconexiones y n-gram (Ryzen AI 300 y Max la incluyen).
- Sistema operativo: Windows 11 con driver NPU de AMD, o Ubuntu con driver amdxdna y XRT.
- Memoria: ~22 GB si todo reside en RAM; con expertos en SSD (4 GB en memoria) baja a ~9 GB.
- VRAM: no aplica; la inferencia se hace en NPU y CPU, sin GPU dedicada.
- Software: onwx 2.5.0 o superior recomendado (2.0.0–2.4.1 funciona con menos velocidad y sin DFlash 2; 1.x no carga el modelo).
- Despliegue: aplicación onwx con servidor y API OpenAI-compatible en `http://127.0.0.1:8100/v1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato de pesos.
- Latencia y throughput: ver tabla de benchmarks (lectura ~1.000–1.300 tok/s, generación ~15–45 tok/s según tarea y modo especulativo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262.144 tokens | fp32 de referencia; este modelo tiene KL ~0,07–0,10 frente a él | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-onwx (este) | 35B / 3B activos | 262.144 tokens | ~15–45 tok/s en Ryzen AI Max+ 395 | Apache 2.0 | Hugging Face (ryugyosoft/Qwen4-35B-A3B-onwx) |
| Qwen3.6 35B-A3B en onwx | 35B / 3B activos | no disponible | Base para el int4 heredado; KL ~0,004 con int4 estándar | no disponible | onwx (modelo previo) |
| FastFlowLM 1.0.17 (mismo equipo) | no disponible | no disponible | Lectura de prompt 906–1.183 tok/s (frente a 984–1.320) | no disponible | FastFlowLM |

No se dispone de comparativa de benchmarks de calidad frente a otros modelos del mismo tamaño (Llama, DeepSeek, Mistral, etc.) en la información provideda.

## Limitaciones y advertencias

- Solo funciona en NPU XDNA2 de AMD Ryzen AI; no es portable a GPU NVIDIA ni a GPUs AMD Radeon. Requiere Windows 11 o Ubuntu con amdxdna/XRT y CPU AVX-512.
- Los formatos de pesos son propietarios de onwx (`blobs/`); no hay GGUF ni safetensors, por lo que no se puede ejecutar en vLLM, llama.cpp, Ollama o TGI con este repositorio.
- La cuantización int4 introduce deriva frente a fp32 (KL ~0,07–0,10); el autor indica que Qwen4 es sensible a la cuantización y que se requirió doble int4 en atención y GPTQ en varias matrices.
- La decodificación especulativa (DFlash 2 y MTP) puede producir palabras distintas a las de la generación token a token en empates próximos, incluso a temperatura 0; MTP verifica con atención de un solo int4.
- La tabla n-gram de 11,5 GB se lee desde disco fila a fila; se recomienda SSD NVMe para no penalizar la latencia.
- El modelo base solo declara japonés e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- QSA limita la atención a 2.048 tokens; aunque el contexto sea de 262.144, la atención efectiva no es completa más allá de esa ventana.
- La licencia Apache 2.0 permite uso comercial, pero la aplicación onwx se distribuye por separado y sus condiciones no están detalladas en la información disponible.
- El modelo base Qwen4-35B-A3B es una arquitectura reciente de Qwen; el estado de su model card y de benchmarks oficiales no está disponible en esta ficha.
- Riesgo de alucinación genérico de los modelos de lenguaje; no se documentan sesgos específicos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onwx
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Tabla n-gram (referencia GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Instalador de onwx en Windows: https://huggingface.co/ryugyosoft/onwx/resolve/main/install.ps1
