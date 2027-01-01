# thestashthai/Agnes-3.1-Flash-NVFP4-Basalt

## Resumen

Agnes-3.1-Flash-NVFP4-Basalt es un paquete de conversión y reempaquetado del modelo Agnes-3.1-Flash-NVFP4 (cuantizado en NVFP4 por IteraCompute a partir de Agnes-AI/Agnes-3.1-Flash) en el formato de contenedor único `.basalt` v2, publicado por el usuario thestashthai. No implica ningún entrenamiento ni ajuste de pesos: es exclusivamente un cambio de formato y empaquetado para ejecutarse de forma nativa en el motor de inferencia Basalt (`qwen4exp`, versión `v0.10.0+`) sobre GPUs NVIDIA Blackwell (SM120).

El modelo subyacente es un diseño MoE con 48 capas en disposición looped-MoE, derivado de la arquitectura Qwen4-35B-A3B, con capacidad de razonamiento, generación de código y entrada imagen-texto. El pack integra dos drafters para decodificación especulativa: el MTP incorporado (cuantización Q2_0) y el bloque DFlash 2 de RadixArk, con taps de capa desplazados `+8` para alinearse con el layout de 48 capas.

Su relevancia ahora es que permite ejecutar un MoE de gran tamaño en GPUs consumer Blackwell de 12 GB de VRAM (configuración validada en RTX 5070) mediante cuantización NVFP4 de expertos, tabla PLE en RAM o SSD y reparto de prefill entre CPU y GPU. El repositorio ocupa 38,3 GB y el archivo `.basalt` único pesa 35,632 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (looped-MoE, 48 capas, derivada de Qwen4-35B-A3B) |
| Parametros totales | no disponible (48 × 256 expertos enrutados top-8) |
| Parametros activos | no disponible (top-8 de 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, grupo 16) para expertos; FP8-E4M3 para PLE; Q8_0 embeddings; IQ4_NL tabla PLE; int8 en proyecciones densas y head; Q2_0 en drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (contenedor único `--one-copy`, 20 secciones) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Flash es un MoE de 48 capas con enrutamiento top-8 sobre 256 expertos por capa y estructura "looped": las capas L16..19, L20..23 y L24..27 son bit-idénticas (SHA-256, `DIFFER=0`), aunque el runtime actual de Basalt las desenrolla en el layout de 48 capas. El pack conserva los expertos NVFP4 bit a bit desde IteraCompute/Agnes-3.1-Flash-NVFP4, con cuantización W4A16 de grupo 16 y un SQNR medio de 20,50 dB, más la tabla PLE en FP8-E4M3.

No se ha realizado entrenamiento ni modificación del motor C++ en este pack. El contenedor incluye dos mecanismos de decodificación especulativa: un drafter MTP interno (secciones `mtp/dense`, `mtp/experts` en Q2_0, `mtp/draft_vocab`) y el bloque DFlash 2 de RadixArk (401,5 MiB) con taps de capa objetivo `[27, 31, 35, 39, 43]`, desplazados `+8` respecto a los 40 niveles de Qwen4-35B-A3B para alinear con el layout looped de 48 capas de Agnes. También se incluye un perfil de colocación de expertos (`qwen4exp-48x256.prof`, mapeo 48×256). No hay información sobre número de tokens de entrenamiento ni métodos de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento (etiquetado como `reasoning`).
- Generación de código (etiquetado como `coding`).
- Procesamiento de entrada imagen-texto (`pipeline_tag: image-text-to-text`, con secciones `vision/mmproj` y `vision/text_vocab`).
- Decodificación especulativa con dos drafters intercambiables: DFlash 2 y MTP.
- Protocolo de chat `qwen4`.
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible explícitamente, aunque existe la etiqueta `reasoning`.

## Casos de uso

- Inferencia local en GPU consumer Blackwell: el pack está optimizado para ejecutarse en una RTX 5070 de 12 GB con KV en NVFP4 y tabla PLE en RAM (10,73 GiB) o en SSD (`--ple-io direct`), permitiendo usar un MoE grande en hardware de gama media.
- Despliegue con decodificación especulativa: la integración del drafter DFlash 2 y del MTP permite reducir la latencia por token en tareas de generación de texto y código.
- Generación de código asistida en local: el etiquetado `coding` y el soporte de protocolo `qwen4` lo hacen apto para asistentes de código dentro de un flujo de desarrollo sin salida a la nube.
- Tareas de razonamiento con contexto de chat: el perfil de expertos y el protocolo de chat permiten servir conversaciones con el motor Basalt (`basalt serve`).
- Análisis de imágenes con texto: la sección `vision/mmproj` y `vision/text_vocab` habilitan entrada multimodal imagen-texto.
- Benchmark y reproducción de rendimiento: `basalt-bench` permite medir throughput de una sola petición para comparar configuraciones de drafter (DFlash2 frente a MTP) y de PLE (RAM frente a SSD).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se indica un valor cerrado; la configuración validada es una RTX 5070 de 12 GB con `--kv nvfp4`, `--vram-reserve-mib 128` y reparto de prefill en CPU (`--prefill-cpu-share 0.3`).
- RAM: 10,73 GiB cuando la tabla PLE se carga en RAM con `--ple-io ram`; en modo `--ple-io direct` la PLE se lee de SSD y reduce el requisito de RAM.
- Almacenamiento: archivo `.basalt` de 35,632 GiB (38,3 GB totales del repositorio).
- GPUs: arquitectura NVIDIA Blackwell SM120; se menciona explícitamente RTX 5070 de 12 GB. No hay datos para A100, H100 ni otras GPUs.
- Opciones de despliegue: motor Basalt `qwen4exp` (v0.10.0+) mediante `basalt serve` y `basalt-bench`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se ofrece `basalt-bench` para medirlos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-NVFP4-Basalt (este pack) | MoE looped 48L + drafted DFlash2/MTP | 48×256 expertos top-8 (total no disponible) | no disponible | Apache 2.0 | Hugging Face |
| Agnes-AI/Agnes-3.1-Flash | MoE looped 48L | no disponible | no disponible | Apache 2.0 | Hugging Face |
| IteraCompute/Agnes-3.1-Flash-NVFP4 | MoE looped NVFP4 | no disponible | no disponible | Apache 2.0 | Hugging Face (formato original) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Qwen4-35B-A3B (40L) + drafter DFlash2 | 35B totales, 3B activos (según nomenclatura) | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un pack de conversión de formato, no un modelo nuevo: el rendimiento depende íntegramente del modelo base y del motor Basalt.
- Requiere el motor Basalt `qwen4exp` v0.10.0+ y GPUs NVIDIA Blackwell (SM120); no funcionará en arquitecturas anteriores.
- El runtime actual desenrolla las capas looped en 48 capas en lugar de compartir pesos, por lo que existe duplicación de VRAM (estimada en unos 360 MiB de dense más slots de caché de expertos duplicados).
- No hay datos sobre idiomas, contexto máximo ni benchmarks, por lo que la evaluación en producción exige medir con `basalt-bench`.
- Riesgo de alucinación y sesgos: no hay información específica; son los propios del modelo base Agnes-3.1-Flash.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del motor Basalt (MIT).

## Enlaces

- https://huggingface.co/thestashthai/Agnes-3.1-Flash-NVFP4-Basalt
- https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- https://huggingface.co/IteraCompute/Agnes-3.1-Flash-NVFP4
- https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/jesdga95/basalt
