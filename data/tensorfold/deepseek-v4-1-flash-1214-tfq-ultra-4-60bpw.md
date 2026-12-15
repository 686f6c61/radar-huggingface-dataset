# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw es un checkpoint cuantizado del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por TensorFold. Se trata de una cuantizacion de precision mixta en formato propietario TFQ v6 (TFP6, int8 nativo con FLAG_A8_HADAMARD) que comprime exclusivamente las capas MoE enrutadas a una tasa exacta de 4.6000 bits por peso, dejando intactos el resto de componentes del modelo original.

El modelo base es un transformer MoE con 40 capas, 384 expertos enrutados con top-6, un experto compartido en FP8, atencion CSA2/SWA con indexadores dispersos, Hyper-Connections de 4 flujos, tablas Engram en las capas L01 y L14, torre de vision y un drafter MTP DSpark de 3 capas. El checkpoint cuantizado ocupa 175.1 GB en el repositorio y requiere 308.9 GiB de memoria GPU residente para su despliegue completo.

Su relevancia radica en que demuestra que es posible reducir el peso de las capas MoE de un modelo de gran escala manteniendo una fidelidad alta frente al checkpoint oficial en FP64 (KL global de 0.0305 y top-1 del 95.6% sobre 49.104 tokens de evaluacion), con rendimiento nativo en Apple M5 Ultra y soporte para CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion CSA2/SWA, indexadores dispersos, Hyper-Connections de 4 flujos y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 384 expertos enrutados top-6 + 1 experto compartido FP8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ v6 / TFP6 a 4.6000 bpw (4.6111 bpw en disco), int8 nativo con FLAG_A8_HADAMARD; componentes no MoE en FP8 y precision original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (.tffp6 para capas MoE, .safetensors para el resto) |

## Arquitectura y entrenamiento

El checkpoint no ha sido entrenado desde cero: es una cuantizacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. La arquitectura del modelo base combina 40 capas con 384 expertos enrutados (top-6) y un experto compartido en FP8, atencion CSA2/SWA con indexadores dispersos para seleccion de contexto, Hyper-Connections de 4 flujos, tablas Engram en L01 y L14, torre de vision y un drafter MTP DSpark de 3 capas para decodificacion especulativa.

La cuantizacion se realizo mediante calibracion LDLQ-H secuencial de 2 etapas sobre las 40 capas, con Hessianas ponderadas por `w^2` por experto, calibradas sobre 196.608 tokens balanceados en cuatro dominios (codigo, matematicas, prosa y chat). Se aplico un MCKP temperado con Jacobiano SwiGLU para asignar tasas entre 3.5 y 6.0 bpw (L00, L01, L38 y L39 a 5.00 bpw; L02 a L37 a 4.56 bpw), junto con optimizacion de escalas, busqueda de escalas y agrupacion de grupos SU. Todos los componentes no MoE (atencion, expertos compartidos FP8, Hyper-Connections, Engram, embeddings, LM head, torre de vision y drafter DSpark) se mantienen sin tocar respecto a la release oficial.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision intacta.
- Razonamiento y matematicas (evaluado en dominio math con top-1 del 96.97%).
- Generacion de codigo (top-1 del 97.34% en dominio code).
- Decodificacion especulativa nativa mediante el drafter DSpark MTP de 3 capas.
- Capacidades MoE con 384 expertos enrutados top-6 y un experto compartido.
- Soporte de inferencia en Apple Silicon (Metal 4) y CUDA.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo asistida: el modelo mantiene un top-1 del 97.34% en el dominio de codigo frente al checkpoint oficial, por lo que es adecuado para autocompletado y generacion de funciones en entornos de desarrollo con GPU de gran memoria.
- Razonamiento matematico: con un top-1 del 96.97% en el dominio math, puede emplearse en resolucion de problemas simbolicos y explicaciones paso a paso donde la fidelidad frente al modelo original sea critica.
- Analisis de documentos con imagenes: la torre de vision intacta permite extraer informacion de capturas, diagramas o documentos escaneados combinando texto e imagen en el mismo pipeline.
- Servicio de chat conversacional: el pipeline conversational y el chat_template incluido permiten desplegar un asistente multi-turno, aunque el contexto maximo no esta documentado.
- Evaluacion comparativa de cuantizaciones: el manifiesto tfq6_manifest.json y las metricas KL publicadas lo convierten en una referencia para estudiar el impacto de la cuantizacion MoE a 4.6 bpw.
- Prototipado en Apple Silicon: con 39.96 tok/s en decodificacion sola y hasta 84.78 tok/s en codigo con DSpark activo en un M5 Ultra de 512 GiB, es viable para desarrollo local en estaciones de trabajo de gran memoria.
- Investigacion sobre decodificacion especulativa: el drafter DSpark incluido permite medir tasas de aceptacion (86.6% en codigo) y ganancias de throughput en distintos dominios.

## Benchmarks y rendimiento

Evaluacion de calidad sobre 49.104 tokens held-out disjuntos (12.276 por dominio: code, math, prose, chat) frente al checkpoint oficial en KL FP64 de vocabulario completo (129.280 tokens):

| Precision | KL global | Rev-KL | Top-1 | Top-5 | PPL (Base -> TFQ6) | Delta PPL | Code KL / Top-1 | Math KL / Top-1 | Prose KL / Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TFQ6 A8 | 0.030475 | 0.030785 | 95.615% | 99.833% | 2.7842 -> 2.7953 | +0.397% | 0.01867 / 97.34% | 0.02585 / 96.97% | 0.03873 / 94.78% |
| TFQ6 A16 | 0.034772 | 0.034338 | 95.288% | 99.788% | 2.7842 -> 2.7946 | +0.373% | 0.02442 / 96.81% | 0.02506 / 96.71% | 0.03992 / 94.58% |

SNR de capas MoE en las 40 capas: minimo 23.49 dB, mediana 32.45 dB, media 33.22 dB, maximo 46.66 dB.

Rendimiento en Apple M5 Ultra (80 nucleos, 512 GiB) con TensorFold Metal 4:

| Escenario | Throughput |
|---|---:|
| Decodificacion sola (--no-drafts) | 39.96 tok/s (24.2 ms de suelo de verificacion) |
| DSpark especulativo en codigo | 84.78 tok/s (86.6% de aceptacion) |
| DSpark especulativo en matematicas | 71.56-79.5 tok/s |
| Resumen con contexto de 2k | 74.83 tok/s (266.8 tok/s en prefill) |
| Media directa en 4 dominios | 66.02 tok/s |

Paridad de kernel FP64 en GPU: coseno 0.9999966 (1 fila), 0.9999973 (4 filas), 20/20 bit-equal en Metal 4 concurrente.

## Requisitos de hardware

- VRAM residente en GPU: 308.9 GiB (291.80 GiB de capas MoE .tffp6 + 17.17 GiB de componentes no MoE y DSpark).
- Los shards Engram (model-00047 y model-00048) se transmiten desde disco sin ocupar RAM de GPU.
- Tamano del repositorio: 175.1 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; el footprint de 308.9 GiB exige soluciones de memoria agregada (por ejemplo, nodos multi-GPU o estaciones con memoria unificada de gran capacidad).
- Apple Silicon: probado en Apple M5 Ultra de 80 nucleos y 512 GiB con Metal 4.
- CUDA: soportado segun las etiquetas del repositorio, sin cifras de rendimiento publicadas.
- Opciones de despliegue: servidor nativo TensorFold (`tensorfold-dsv41`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24.2 ms de suelo de verificacion en decodificacion; 39.96 tok/s en decodificacion sola y hasta 84.78 tok/s con DSpark en codigo sobre M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base oficial) | no disponible | no disponible | Referencia FP64 (PPL 2.7842) | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw | no disponible (MoE 384 expertos top-6) | no disponible | KL 0.0305, top-1 95.615%, PPL 2.7953 | MIT | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | MIT (heredada) | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: KL global de 0.0305 y delta de perplejidad de +0.397% frente al checkpoint oficial.
- El rendimiento publicado en Apple M5 Ultra corresponde a una release inicial de Metal 4 y puede variar segun la version del runtime.
- El requisito de 308.9 GiB de memoria GPU residente limita el despliegue a infraestructura de gran capacidad; no cabe en GPU de consumo.
- No se documentan la longitud de contexto, los idiomas soportados ni el numero de parametros totales y activos.
- El formato .tffp6 es propietario de TensorFold; la inferencia depende de su servidor `tensorfold-dsv41` y no se confirma compatibilidad con runtimes estandar.
- La licencia MIT del checkpoint hereda las condiciones del modelo base; conviene revisar la licencia y los terminos de uso del modelo original antes de un despliegue comercial.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en produccion.
- No se han publicado evaluaciones de sesgos ni de alucinacion en la informacion disponible.
- El campo `inference: false` en la model card indica que el repositorio no esta pensado para inferencia directa con las herramientas estandar de Hugging Face.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-4.60bpw/blob/main/LICENSE
