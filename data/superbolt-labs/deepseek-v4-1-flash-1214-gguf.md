# superbolt-labs/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una colección de cuantizaciones GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por SuperBolt Labs y orientada a su ejecución con llama.cpp. El modelo base es un transformer MoE (mixture of experts, mezcla de expertos) con arquitectura Engram y atención MLA (multi-head latent attention) comprimida, preparado para generación de texto y con capacidades multimodales mediante un proyector de visión acompañante. Su relevancia radica en que ofrece un abanico de cuantizaciones calibradas con importance matrix (imatrix) y verificadas mediante divergencia KL (KLD) de 6 dominios, de modo que el usuario puede elegir el compromiso entre tamaño en VRAM y fidelidad al modelo original.

Los autores proponen una escalera de tres variantes principales —`SB-MXFP4`, `SB-IQ3_S` e `SB-IQ2_XS`— que van desde 278,24 GiB hasta 156,44 GiB de pesos en GPU, acompañadas de un "engram" en BF16 sin cuantizar que se transmite en frío desde NVMe o RAM y no consume VRAM de GPU. La variante intermedia `SB-IQ2_XS` está diseñada específicamente para dos NVIDIA DGX Spark GB10 con 128 GiB de VRAM cada una, dejando aproximadamente 100 GiB libres para la caché KV.

El proyecto se publica bajo licencia MIT e incluye artefactos auxiliares como proyector multimodal, cabeza especulativa de borrador (dspark), importance matrix y recibos de verificación de la calidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA comprimida (40 capas comprimidas, dimensión latente 576) y arquitectura Engram |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible en la información proporcionada |
| Longitud de contexto | Hasta 1M tokens nativos por petición; capacidad agregada de KV según variante (4,24M a 15,5M tokens con caché Q8_0 y 512 GiB) |
| Tipos de cuantizacion | SB-MXFP4, SB-IQ3_S, SB-IQ2_XS (SB-IQ1_M descartado por superar el límite de KLD de 0,20 nats); KV cache en Q8_0, BF16 o Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (8 shards por variante), más artefactos BF16 para Engram, proyector multimodal y cabeza especulativa |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` es un transformer de mezcla de expertos con atención MLA comprimida: la caché KV se calcula sobre 40 capas comprimidas de dimensión latente 576, lo que permite una huella de KV notablemente reducida (23,91 KiB por token en Q8_0, 45,00 KiB en BF16 y 12,66 KiB en Q4_0). Incorpora además un mecanismo denominado Engram que la tarjeta de modelo describe como "Lossless Full-Precision BF16 Engram": una tabla que se mantiene en BF16 sin cuantizar y se carga desde NVMe o RAM mediante `--ple --load-mode mmap -lzm on`, sin consumir VRAM en GPU.

SuperBolt Labs no detalla el volumen ni la composición de los datos de entrenamiento del modelo original, ni si hubo RLHF, DPO o entrenamiento por refuerzo adicional; esa información no está disponible en la documentación citada. En cambio, sí documenta el proceso de cuantización: calibración con una importance matrix de 5 dominios disjunta (archivo `DeepSeek-V4.1-Flash-1214.clean.imatrix`, 1,5 GiB) y verificación mediante divergencia KL en FP64 sobre 6 dominios, con un umbral de aceptación máximo de 0,20 nats. Incluye una cabeza especulativa BF16 (`dspark`, 8,0 GiB) para decodificación especulativa, un proyector multimodal BF16 de 928 MiB y recibos de verificación en `ds41_gguf_kld_ladder.json`.

## Capacidades

- Generación de texto autoregresiva en el pipeline `text-generation`.
- Razonamiento y matemáticas, cubiertos explícitamente en la verificación por dominios (Math KLD entre 0,0133 y 0,0648 según variante).
- Generación de código, también recogida como dominio de verificación (Coding KLD entre 0,0208 y 0,0682).
- Uso de herramientas y function calling, con dominio de verificación dedicado (Tool-Use KLD entre 0,0210 y 0,0918), además del flag `--jinja` para plantillas de chat.
- Capacidades multimodales mediante el proyector `mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf` (visión).
- Decodificación especulativa soportada mediante la cabeza borrador `DeepSeek-V4.1-Flash-1214-dspark-BF16.gguf`.
- Gestión de contexto largo: hasta 1M tokens por petición y capacidad agregada de caché KV de varios millones de tokens para streams concurrentes.
- Ejecución distribuida vía RPC de llama.cpp (recipes orientadas a 2× DGX Spark GB10).

## Casos de uso

- Atención al cliente automatizada: el modelo soporta conversaciones multi-turno con contexto de hasta 1M tokens por petición, lo que permite mantener historiales largos y propagar política de empresa sin recortes agresivos; el modo `--jinja` facilita integrar plantillas de chat personalizadas.
- Generación de código en producción: el dominio Coding cuenta con una KLD de 0,0208 en `SB-MXFP4` y 0,0513 en `SB-IQ2_XS`, y el soporte de tool calling lo hace apto para integrarse en agentes de reparación de tests o pipelines de CI/CD con llamadas estructuradas.
- Razonamiento matemático y asistencia técnica: la variante `SB-MXFP4` exhibe una KLD de 0,0133 en el dominio Math, la más baja de la escalera; útil en flujos donde la exactitud aritmética es crítica.
- Agentes autónomos multi-paso: la combinación de ventana de contexto grande y uso de herramientas permite encadenar planes de varios pasos (búsqueda, cálculo, escritura) manteniendo trazabilidad dentro de la misma sesión.
- Procesamiento multimodal: el proyector de visión (`mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf`, 928 MiB) permite analizar documentos escaneados, capturas o diagramas combinados con texto largo, útil para extracción de información en expedientes extensos.
- Servido en clúster de dos DGX Spark GB10: la variante `SB-IQ2_XS` se ajusta a dos nodos de 128 GiB con ~100 GiB libres para KV, pensada para despliegues en infraestructura con NVMe rápido donde el Engram BF16 se sirve en frío.
- Decodificación de alto rendimiento en clústeres grandes: `SB-MXFP4` ofrece la mejor fidelidad (KLD 0,0357, Top-1 94,54 %) a cambio de 278,24 GiB de pesos, adecuada cuando la calidad es más importante que la huella.
- Evaluación y comparación de cuantizaciones: los recibos (`ds41_gguf_kld_ladder.json`) y la imatrix permiten reproducir el análisis y verificar el impacto de la cuantización por dominio antes de desplegar en producción.

## Benchmarks y rendimiento

La tarjeta facilita datos de fidelidad de cuantización medidos como divergencia KL (nats) y tasa de coincidencia Top-1 % frente al modelo original, no benchmarks de tareas clásicas tipo MMLU, HumanEval o GSM8K.

| Variante | VRAM en GPU | Tamaño en disco (con Engram) | Media KLD | Top-1 % | Math KLD | Coding KLD | Tool-Use KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| SB-MXFP4 | 278,24 GiB | 644,46 GiB | 0,0357 | 94,54 % | 0,0133 | 0,0208 | 0,0210 |
| SB-IQ3_S | 226,81 GiB | 593,03 GiB | 0,1043 | 92,96 % | 0,0648 | 0,0682 | 0,0918 |
| SB-IQ2_XS | 156,44 GiB | 522,66 GiB | 0,1114 | 91,26 % | 0,0324 | 0,0513 | 0,0768 |

Nota: `SB-IQ1_M` no se publica porque supera el umbral interno de 0,20 nats de KLD (medido en 0,2451 nats). Los resultados se obtuvieron con verificación en FP64 sobre 6 dominios en 2× NVIDIA DGX Spark GB10 y con la importancia matrix `DeepSeek-V4.1-Flash-1214.clean.imatrix` (1,5 GiB).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos en GPU, sin Engram): 156,44 GiB (SB-IQ2_XS), 226,81 GiB (SB-IQ3_S) y 278,24 GiB (SB-MXFP4).
- El Engram en BF16 (`DeepSeek-V4.1-Flash-1214-engram-BF16.gguf`, 366,22 GiB) se sirve desde NVMe/RAM con `--ple --load-mode mmap -lzm on` y no consume VRAM de GPU.
- GPUs recomendadas: 2× NVIDIA DGX Spark GB10 con 128 GiB cada una, donde `SB-IQ2_XS` deja aproximadamente 100 GiB libres para KV cache; `SB-IQ3_S` está orientada a clústeres con más VRAM; `SB-MXFP4` a clústeres multi-GPU de alta capacidad.
- No cabe en GPU de consumo: ni una RTX 4090 (24 GiB) ni una RTX 5090 pueden albergar las variantes publicadas, que requieren más de 150 GiB de VRAM solo para pesos.
- Opciones de despliegue: `llama.cpp` (llama-server) con soporte RPC para repartir capas entre nodos, `--jinja` para plantillas, flags `-fa 1`, `-ctk q8_0`, `-ctv q8_0` para cuantizar caché KV. Existen recetas y lanzadores en `superbolt-labs/recipes`.
- Latencia y throughput estimados: no disponibles en la información proporcionada, aunque el proyecto incluye una cabeza especulativa BF16 (`dspark`, 8,0 GiB) para acelerar la generación.
- Cálculo de la caché KV con Q8_0: 23,91 KiB por token y capa en Q8_0; 45,00 KiB en BF16; 12,66 KiB en Q4_0. En `SB-IQ2_XS` sobre 256 GiB de VRAM totales hay 96,6 GiB disponibles para KV (~4,24M tokens); sobre 512 GiB, 352,6 GiB (~15,5M tokens).

## Comparativa con modelos similares

| Aspecto | DeepSeek-V4.1-Flash-1214 (SB-IQ2_XS) | DeepSeek-V4.1-Flash-1214 (SB-MXFP4) | Modelos MoE de la categoría (referencia) |
|---|---|---|---|
| Parametros totales | No disponible | No disponible | No disponible |
| Contexto | 1M tokens nativos; varios millones en KV agregada | Igual | No disponible |
| Calidad medida | KLD 0,1114 nats; Top-1 91,26 % | KLD 0,0357 nats; Top-1 94,54 % | No disponible |
| VRAM mínima | 156,44 GiB + KV | 278,24 GiB + KV | Variable según cuantización |
| Licencia | MIT | MIT | Depende del modelo |
| Disponibilidad | Hugging Face (llama.cpp) | Hugging Face (llama.cpp) | Amplia en el ecosistema GGUF |

Las comparaciones con modelos alternativos de tamaño o tarea similares no están disponibles en la información proporcionada. Las cifras de la tabla permiten comparar únicamente entre las tres variantes publicadas de esta familia: `SB-MXFP4` es la más fiel (KLD 0,0357) y la más exigente en VRAM (278,24 GiB); `SB-IQ3_S` ofrece un punto intermedio (KLD 0,1043, 226,81 GiB); `SB-IQ2_XS` es la opción de menor huella (KLD 0,1114, 156,44 GiB).

## Limitaciones y advertencias

- Sesgos conocidos: la información proporcionada no incluye evaluación de sesgos; no disponible.
- Riesgo de alucinación: la verificación disponible mide fidelidad frente al modelo base (KLD y Top-1), no la tasa de alucinación absoluta. Las cuantizaciones más agresivas (SB-IQ2_XS) tienen mayor divergencia media (0,1114 nats) y Tool-Use (0,0768 nats), por lo que puede aparecer más deriva en tareas agénticas.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano y otros idiomas antes de un despliegue productivo.
- Contexto: el límite nativo por petición es 1M tokens, pero la caché KV efectiva depende de la VRAM disponible. En `SB-IQ2_XS` sobre 256 GiB totales solo quedan 96,6 GiB para KV (unas 4,24M tokens agregadas); superar el presupuesto implica reducción de concurrencia o de longitud.
- Restricciones de licencia: la tarjeta indica licencia MIT; conviene revisar además la licencia y términos del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- Requisitos de hardware: las variantes publicadas no caben en GPU de consumo; el proyecto está pensado para clústeres con 150 GiB o más de VRAM y NVMe rápido para el Engram BF16 (366,22 GiB en disco).
- El archivo `SB-IQ1_M` no se publica por motivos de calidad; no se recomienda fabricar cuantizaciones por debajo de `SB-IQ2_XS` sin verificación propia.
- No se han publicado resultados de benchmarks estándar del modelo base ni de las cuantizaciones; las cifras de calidad son relativas al modelo original y no comparables de forma directa con otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Colección SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/deepseek-v41-flash-1214-6b227bb4dca307cdeee7437a
- Recetas y lanzadores (GitHub): https://github.com/superbolt-labs/recipes
- Recibos de verificación: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-GGUF/resolve/main/ds41_gguf_kld_ladder.json
- Importance matrix: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-GGUF/resolve/main/DeepSeek-V4.1-Flash-1214.clean.imatrix
