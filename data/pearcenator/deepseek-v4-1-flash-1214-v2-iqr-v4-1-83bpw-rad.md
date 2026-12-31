# Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD es una cuantización comunitaria publicada por el usuario Pearcenator sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, empaquetada en un contenedor propietario `.rad` de la librería Radiance. Se trata de un checkpoint multimodal de tipo image-text-to-text (torre de visión completa en BF16 y tronco de lenguaje cuantizado con un promedio ponderado de 1,83 bits por peso), pensado para ejecutarse en configuraciones multi-GPU AMD RDNA4 de 32 GiB (concretamente Radeon AI PRO R9700) mediante tensor parallelism de 2 y 4 vías con `Radiance v2.13.0 + TP4-Lab`.

El modelo incorpora un esquema mixto en el que el tronco (`blk.0..39`) usa IQR-V4 a ratios variables ponderados por tráfico, mientras que el drafter especulativo DSpark (`blk.40..42`) conserva su formato nativo MXFP4 sin pérdida, junto con atención MLA y expertos compartidos en INT8 rotado (`i8a8h`), cabeza de lenguaje IQ8R y tabla Engram en `IQ4_NL`. El contenedor ocupa 236,20 GiB (253.613.703.168 bytes) y se distribuye bajo licencia MIT, lo que reduce drásticamente la huella de memoria del modelo original a costa de una pérdida de calidad considerable.

Su relevancia ahora es doble: por una parte, demuestra hasta dónde se puede comprimir un modelo de esta familia para caber en hardware de consumo profesional (64 o 128 GiB de VRAM totales); por otra, el propio autor lo ha marcado como obsoleto y no recomendado para producción, ya que la KLD medida contra el checkpoint nativo (0,2244 de media, 86,54 % de acuerdo Top-1 sobre 149.229 tokens) supera con creces el umbral de calidad autoimpuesto de 0,035.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text): tronco DeepSeek-V4.1-Flash con MLA, expertos compartidos, capa Engram y drafter especulativo DSpark nativo en MXFP4 |
| Parametros totales | No disponible (el contenedor pesa 253.613.703.168 bytes a 1,83 bpw; el número de parámetros del modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 512K en configuración TP4 (16 secuencias, KV FP8); 128K en configuración TP2 (4 secuencias) |
| Tipos de cuantizacion | IQR-V4 mixto por ratios ponderados por tráfico (media 1,83 bpw), MXFP4 nativo en DSpark, INT8 rotado (`i8a8h`) en MLA y expertos compartidos, IQ8R en la cabeza LM, IQ4_NL en Engram, BF16 en la torre de visión |
| Idiomas soportados | No disponible (campo `languages` vacío en la model card) |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor propietario de Radiance, con plantilla de chat minja integrada); no hay GGUF ni safetensors publicados |

## Arquitectura y entrenamiento

El modelo sigue el diseño del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer multimodal con atención de latente múltiple (MLA) y expertos compartidos, al que se añade una tabla Engram y un drafter especulativo DSpark en tres bloques (`blk.40..42`). La cuantización no es uniforme: el tronco principal (`blk.0..39`) se comprime con IQR-V4 en un esquema de ratios mixtos ponderados por el tráfico de tokens, mientras que los bloques del drafter conservan el formato MXFP4 nativo del modelo original de forma sin pérdida. La torre de visión se mantiene íntegramente en BF16 y la tabla Engram se cuantiza a `IQ4_NL`.

En el plano de entrenamiento, no se aporta información sobre el preentrenamiento del modelo base ni sobre procesos de RLHF o DPO; el trabajo del autor se limita a la cuantización, reconstrucción de la plantilla de chat minja y perfiles de enrutamiento de expertos por capa (`ds41-1214-live-expert-profile-43l.json`). Se incluye además una cabeza de confianza estática (`dspark-conf.bin`, 537.616 bytes) entrenada para ajustar dinámicamente la profundidad de verificación por token del drafter DSpark. La compilación requiere `Radiance v2.13.0 + TP4-Lab` con ABI 53; el modo de guiado GLP v3 (`hc_fold_pre_engram`) exige `num-speculative-tokens: 0` y no puede convivir con DSpark.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text: procesa imágenes mediante la torre de visión BF16 y textos de entrada.
- Decodificación especulativa integrada mediante DSpark, con verificación adaptativa por token usando la cabeza de confianza entrenada, lo que eleva el throughput de decode.
- Atención MLA y ventana efectiva larga: hasta 512K tokens de contexto en configuraciones TP4 y 128K en TP2.
- Razonamiento matemático, edición de archivos, JSON, resumen, código, razonamiento estructurado y chat, según las categorías medidas en BetterBench (math, file_edit, json, summarization, code, reasoning, chat, prose).
- Plantilla de chat minja específica para DeepSeek-V4.1-Flash embebida en el contenedor.
- Concurrencia multi-stream: hasta 16 secuencias en TP4 y 4 en TP2.
- Soporte de tool calling / function calling y modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües declaradas: no disponible (campo de idiomas vacío).
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluación en laboratorio de cuantizaciones extremas de gran tamaño: investigadores que analizan el compromiso entre bits por peso (1,83 bpw) y KLD pueden comparar resultados con los JSON de BetterBench publicados, los perfiles de enrutamiento y la receta `.recipe` incluida en el repo.
- Despliegue en clústeres de consumo profesional AMD: sobre 4x R9700 (128 GiB VRAM, 256 GiB RAM) el modelo sirve 512K de contexto con 130,2 tok/s de decode y 7.613–7.710 tok/s de prefill a 64K, lo que permite prototipar asistentes de documentos largos o tareas de repositorio completo sin hardware NVIDIA.
- Configuraciones compactas de 2x R9700 (64 GiB VRAM, 128 GiB RAM): con contexto 128K y 4 secuencias, alcanza 58,3 tok/s de decode y 3.127–3.629 tok/s de prefill en 16K/32K/64K, suficiente para servidores de desarrollo con presupuesto de hardware reducido y sin vertido de expertos a NVMe.
- Generación asistida de código y edición de archivos en entornos locales: la categoría `file_edit` mide 69,4 tok/s y `code` 60,8 tok/s en TP2, lo que lo hace adecuado para un copiloto local que propone parches sobre el árbol de trabajo con ventanas de 128K-512K.
- Extracción y validación de JSON estructurado: con 69,2 tok/s en `json` y 69,2 t/s en TP2, puede usarse como extractor de entidades o generador de salidas estructuradas en pipelines internos de datos.
- Resumen de documentos largos y análisis de imágenes en un único pipeline: al ser image-text-to-text, puede resumir informes con figuras y tablas aprovechando la torre de visión BF16 y el contexto largo.
- Investigación sobre decodificación especulativa basada en drafter nativo MXFP4: el par DSpark + `dspark-conf.bin` es material reproducible para estudiar profundidades adaptativas de verificación y su efecto en la latencia p99 (27,5 ms en las pruebas de 5 pasadas).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KLD vs checkpoint nativo (149.229 tokens, `--kld-top 0`) | 0,2244 de media | Verificación de referencia completa; por encima del techo de calidad de 0,035 fijado por el autor |
| Acuerdo Top-1 vs nativo | 86,54 % | Mide la fidelidad de la cuantización frente al original |
| KLD (Engram IQ4_NL vs Engram E4M3 nativo, 16.812 posiciones, 13 documentos largos) | 0,011615 de media; p99 0,089795 | Delta **solo** de la tabla Engram sobre el mismo tronco de 1,83 bpw; no es KLD de modelo completo |
| Acuerdo Top-1 (delta Engram) | 94,71 % | Sobre el mismo tronco |
| Perplejidad (delta Engram) | 6,0148 (0,99789x frente a Engram E4M3) | Sobre el mismo tronco |
| Decode combinado, 4x R9700 | 130,2 tok/s | Stack lossless `v2.13.0 + TP4-Lab`, límite de 210 W, `tp-wire: exact` |
| Concurrencia, 4x R9700 | 214,1 tok/s a c=4; 232,4 tok/s a c=8 | Throughput agregado |
| Prefill frío 64K, 4x R9700 | 7.613–7.710 tok/s | `prefill-staging: "off"`, KV FP8 de 512K |
| Referencia 5 pasadas (4x R9700) | 127,7 tok/s decode; 27,5 ms p99; 91,6 ms TTFT | Prefill 16K 6.640, 32K 7.213, 64K 7.620 tok/s |
| Referencia 20 pasadas (4x R9700) | 121,9 tok/s decode; 26,8 ms p99; 91,2 ms TTFT | c=8 240,3 tok/s, 64K PF 7.451,4 tok/s |
| Decode combinado, 2x R9700 | 58,3 tok/s (59,4 tok/s con page cache v2.12.1) | 120/120 tareas OK, sin vertido a NVMe |
| Detalle por categoría, 2x R9700 | math 70,6; file_edit 69,4; json 69,2; summarization 63,1; code 60,8; reasoning 48,0; chat 46,3; prose 45,7 tok/s | BetterBench 26.12.2.2 |
| Prefill frío, 2x R9700 | 16K 3.127; 32K 3.569; 64K 3.629 tok/s | `v2.12.1` page cache |

Los benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) no se han publicado en la información disponible. Las únicas métricas de calidad son las de KLD y acuerdo Top-1 descritas.

## Requisitos de hardware

- VRAM: el contenedor pesa 236,20 GiB, por lo que necesita al menos 256 GiB de RAM/VRAM combinados; las configuraciones verificadas son 4x 32 GiB RDNA4 (128 GiB VRAM) con 256 GiB de RAM y 2x 32 GiB RDNA4 (64 GiB VRAM) con 128 GiB de RAM.
- GPU objetivo: AMD Radeon AI PRO R9700 (RDNA4). El límite estricto de 210 W y el modo `tp-wire: exact` forman parte de la configuración verificada.
- GPU de consumo: no cabe en GPU de consumo individual (RTX 4090, etc.); requiere al menos dos aceleradores de 32 GiB con paralelismo tensorial.
- Requisitos de memoria auxiliar: la tabla Engram se mantiene residente en RAM; se aplica fijación de expertos en VRAM rutinizados por perfil (`ds41-1214-live-expert-profile-43l.json`) y sin vertido de expertos a NVMe en las configuraciones validadas.
- Opciones de despliegue: `Radiance v2.13.0 + TP4-Lab` (ABI 53), bien desde el repositorio `Pearcenator/RadianceTP4-Lab` (rama `main`) o mediante la imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que el formato `.rad` es propio.
- Latencia y throughput: 27,5 ms p99 y 91,6 ms TTFT en TP4 (4x R9700, 512K); 130,2 tok/s de decode y 232,4 tok/s con c=8. En TP2, 58,3 tok/s de decode y 3.629 tok/s de prefill a 64K.
- Matriz de configuración: el repositorio incluye `configs/matrix/` con 20 celdas (`tp1..tp4` por 64, 96, 128, 192, 256 GiB de RAM).

## Comparativa con modelos similares

| Modelo | Tamano / cuantizacion | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 V2 IQR-V4 1,83 bpw (este) | Contenedor de 236,20 GiB a 1,83 bpw | Hasta 512K (TP4) | KLD nativa 0,2244; Top-1 86,54 %; marcado como obsoleto | MIT | Hugging Face, formato `.rad`, librería Radiance |
| DeepSeek-V4.1-Flash-1214 V1 (mencionado en la model card) | 2,08 bpw; contenedor 15,74 GiB mayor que V2 | No disponible | No disponible para KLD nativa (el 0,073 citado era delta cuant-a-cuant, no contra nativo) | No disponible | No disponible como ID independiente |
| DeepSeek-V4.1-Flash-1214 V3 `IQ3R-4R` (anunciado, en construcción) | ~3,19 bpw con Engram FP8 nativo intacto | No disponible | Objetivo: KLD nativa ≤ 0,035 | No disponible | Pendiente de publicación y verificación |
| Checkpoint nativo `deepseek-ai/DeepSeek-V4.1-Flash-1214` | No disponible | No disponible | Referencia de calidad (KLD 0) | No disponible | Hugging Face (`deepseek-ai/...`), no publicado en este repositorio |

No hay en la información proporcionada modelos de la competencia (de otros desarrolladores) con los que comparar en el mismo rango de tamaño y tarea; las únicas alternativas documentadas son versiones del propio proceso de cuantización.

## Limitaciones y advertencias

- Marcado explícitamente como **deprecated y no recomendado para producción**: la KLD contra el checkpoint nativo es 0,2244, frente al umbral de calidad de 0,035 que el propio autor exige. La cifra de 0,073 que circulaba era un delta entre cuantizaciones, no una KLD de referencia nativa.
- La compresión `u1` agresiva incrementa el número de tokens de razonamiento generados, lo que empeora latencia, coste y precisión efectiva en tareas de pensamiento largo.
- Requisitos infrecuentes: dos o cuatro GPU RDNA4 de 32 GiB, `Radiance v2.13.0 + TP4-Lab` con ABI 53 y el formato `.rad`; el ecosistema de despliegue abierto habitual (vLLM, llama.cpp, Ollama, TGI) no es compatible.
- Riesgo de alucinación y deriva semántica por la pérdida de 14,5 puntos de acuerdo Top-1 en el espacio de vocabulario completo.
- La métrica de 0,011615 de KLD corresponde únicamente a la tabla Engram y no debe interpretarse como una evaluación de calidad del modelo completo.
- El modo GLP v3 (`hc_fold_pre_engram`) es incompatible con DSpark y exige desactivar la decodificación especulativa (`num-speculative-tokens: 0`).
- Licencia MIT en el contenedor, pero no se documentan restricciones de licencia del modelo base ni el idioma de los datos; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Idioma y multilingüismo: no declarados, por lo que el comportamiento en castellano u otros idiomas no está garantizado por la model card.
- Sin resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K): no se puede comparar de forma homogénea con otros modelos.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de despliegue RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen de contenedor: ghcr.io/pearcenator/radiance-tp4-lab:latest
- Archivo principal: `deepseek-v4.1-flash-1214-tp4-phaseb-b5-mxfp4.rad` (SHA-256 `74bc19845a50c344f7bf1986024e7af53ec766e95415918075057564e26af281`)
- Cabeza de confianza DSpark: `dspark-conf.bin` (SHA-256 `17c15eada98032d3f87f1a34f71309a300958577066318ff1ea1f3fa12b23837`)
- Plantilla de chat: `deepseek41-1214-minja.jinja`
- Configuraciones: `configs/tp4-ds41-256gib.yaml`, `configs/tp2-2x32gb-128gib-128k.yaml`, `configs/matrix/`
- Benchmarks: `benchmarks/` (BetterBench 26.12.2.2, TP4 20 pasadas, TP2 5 pasadas, `benchmarks/kld-w7c-b5mx-vs-e4m3-long16k.json`)
- Receta de cuantización: `ds41-phaseb-tp4-mxfp4-draft.recipe`
