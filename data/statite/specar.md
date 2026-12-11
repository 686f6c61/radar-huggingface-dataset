# Statite/SpecAR

## Resumen

StrideAR (publicado originalmente como SpecAR) es un método de inferencia sin entrenamiento que acelera la generación de vídeo autorregresiva mediante decodificación especulativa sobre bloques de vídeo. Lo desarrolla Statite y no introduce nuevos pesos: reutiliza checkpoints públicos existentes y redistribuye la carga de cómputo entre un modelo "drafter" pequeño y un modelo "target" grande, asignando la mayoría de bloques al drafter y distribuyendo de forma uniforme un número limitado de bloques generados por el target.

El problema que resuelve es el coste computacional de la generación de vídeo autorregresiva de contexto largo: invocar el modelo grande para cada bloque resulta prohibitivo en latencia. StrideAR elimina el enrutamiento perceptual en línea (y su sobrecoste de scoring) y controla la longitud máxima de secuencia ininterrumpida de bloques redactados por el drafter, lo que permite aceleraciones de hasta 10,54× sobre Helios-Base 14B y 2,67× sobre Krea Realtime 14B en una H100, manteniendo métricas de calidad próximas al target-only.

Es relevante ahora porque demuestra que se puede acelerar la inferencia de vídeo sin reentrenar ni emplear modelos de recompensa auxiliares, con soporte para text-to-video, image-to-video y video-to-video, y compatibilidad con GPUs NVIDIA Hopper (H100) y Blackwell (B200) mediante selección automática de FlashAttention-3 o FlashAttention-4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Método de inferencia sobre backbones de vídeo autorregresivos (no es un modelo con pesos propios); combina target y drafter |
| Parámetros totales | Depende del backbone: 14B (Krea Realtime, Helios-Base) o 5B (LongLive-2.0); el drafter de Krea es Self-Forcing 1.3B DMD |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone; se evalúan rollouts de 36 bloques) |
| Tipos de cuantización | No disponible (la evaluación publicada usa BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 y CC-BY-NC-SA-4.0 combinadas (license: other) |
| Formato de pesos | No disponible (reutiliza los checkpoints originales de cada backbone) |

## Arquitectura y entrenamiento

StrideAR no entrena ni publica pesos nuevos: es una capa de orquestación de inferencia que opera sobre modelos autorregresivos de vídeo ya existentes. Para cada backbone define un par target/drafter: en `krea`, el target es Krea Realtime 14B y el drafter es Self-Forcing 1.3B DMD; en `helios`, el target es Helios-Base 14B y el drafter es Helios-Distilled 14B; en `longlive`, el target es LongLive-2.0 5B con generador de 4 pasos y el drafter es la misma red con la LoRA DMD de 2 pasos de NVIDIA. El método asigna la mayoría de bloques al drafter y reparte uniformemente un número limitado de bloques generados por el target a lo largo del vídeo, controlando la racha máxima de bloques redactados mediante el parámetro k.

La innovación técnica principal es la eliminación del enrutamiento perceptual en línea y del coste de scoring asociado, sustituyéndolo por una política de bloques estriados determinista. La implementación es única para Hopper y Blackwell: selecciona automáticamente FlashAttention-3 en H100 y FlashAttention-4 en B200 sin conversión de modelo ni implementación separada. La evaluación publicada emplea rollouts de 36 bloques a 832×480, precisión BF16, cinco pasos de denoising y FlashAttention-3.

## Capacidades

- Generación de vídeo text-to-video sobre Krea Realtime 14B, Helios-Base 14B y LongLive-2.0 5B.
- Generación image-to-video y video-to-video sobre Krea Realtime 14B.
- Aceleración de inferencia sin reentrenamiento ni modelos de recompensa auxiliares.
- Control de la relación calidad/latencia mediante el parámetro k (k=2, k=5, k=7 evaluados).
- Ejecución en NVIDIA Hopper (H100) y Blackwell (B200) con selección automática de FlashAttention.
- Integración con ComfyUI mediante el repositorio ComfyUI-StrideAR.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No se documentan capacidades de agentes, razonamiento multi-paso ni multilingües.

## Casos de uso

- Generación de vídeo en producción con latencia interactiva: usando StrideAR con k=2 sobre Krea Realtime 14B en B200 se alcanzan 23,1 FPS, por encima de los 16 FPS de reproducción, lo que permite servir vídeo generado en tiempo real.
- Prototipado rápido de clips text-to-video: con k=2 en H100 se reduce la latencia media de 87,6 s a 32,8 s para 26,6 segundos de vídeo, adecuado para iteración de prompts.
- Generación de vídeo de contexto largo: en Helios-Base 14B, un vídeo de 74 segundos pasa de 2911,5 s a 276,2 s con k=2, lo que hace viable la generación de secuencias largas en pipelines por lotes.
- Edición y transformación de vídeo (video-to-video) sobre Krea Realtime 14B, aprovechando la aceleración para reducir el coste por clip editado.
- Flujos creativos en ComfyUI: la extensión ComfyUI-StrideAR permite a artistas y diseñadores usar la aceleración dentro de un grafo visual sin modificar los checkpoints.
- Investigación en decodificación especulativa para difusión de vídeo: el método sirve como referencia reproducible para comparar políticas de bloques estriados frente a enrutamiento perceptual (SDVG) en entornos académicos.
- Despliegue en clústeres con A100: con k=2 se obtienen 6,6 FPS frente a 2,1 FPS del target-only, útil para entornos con GPUs Ampere ya existentes.

## Benchmarks y rendimiento

Krea Realtime 14B en H100, vídeo de 26,6 s, 150 prompts:

| Método | Latencia media | Aceleración | VisionReward | Quality-6 |
|---|---:|---:|---:|---:|
| Target-only | 87,6 s | 1,00× | 0,0914 | 78,06 |
| SDVG, k=2 | 56,8 s | 1,54× | 0,0855 | 76,95 |
| StrideAR, k=2 | 32,8 s | 2,67× | 0,0876 | 77,25 |
| StrideAR, k=5 | 39,0 s | 2,25× | 0,0943 | 77,32 |
| StrideAR, k=7 | 42,9 s | 2,04× | 0,0972 | 77,85 |

Helios-Base 14B en H100, vídeo de 74 s a 640×384, 150 prompts:

| Método | Latencia media | Aceleración |
|---|---:|---:|
| Target-only | 2911,5 s | 1,00× |
| SDVG, k=2 | 507,3 s | 5,74× |
| StrideAR, k=2 | 276,2 s | 10,54× |
| StrideAR, k=5 | 509,6 s | 5,71× |
| StrideAR, k=7 | 666,5 s | 4,37× |

Krea Realtime 14B en B200, vídeo de 26,6 s (media de cuatro prompts, FlashAttention-4):

| Método | Latencia media | FPS | Aceleración |
|---|---:|---:|---:|
| Target-only | 51,8 s | 8,2 | 1,00× |
| StrideAR, k=2 | 18,5 s | 23,1 | 2,81× |
| StrideAR, k=5 | 21,6 s | 19,7 | 2,40× |
| StrideAR, k=7 | 23,7 s | 18,0 | 2,19× |

Krea Realtime 14B en A100, vídeo de 26,6 s (media de cuatro prompts, seed 42, FlashAttention-2):

| Método | Latencia media | FPS | Aceleración |
|---|---:|---:|---:|
| Target-only | 200,2 s | 2,1 | 1,00× |
| StrideAR, k=2 | 64,1 s | 6,6 | 3,12× |
| StrideAR, k=5 | 76,7 s | 5,6 | 2,61× |
| StrideAR, k=7 | 85,0 s | 5,0 | 2,36× |

LongLive-2.0 5B en H100 a 1280×704 (cinco prompts, seed 42):

| Método | FPS 16 s (aceleración) | Quality-6 16 s | FPS 32 s (aceleración) | Quality-6 32 s |
|---|---:|---:|---:|---:|
| Target-only 4 pasos | 25,17 (1,00×) | 81,85 | 24,60 (1,00×) | 81,00 |
| StrideAR, k=2 | 38,01 (1,51×) | 81,16 | 39,00 (1,59×) | 79,55 |
| StrideAR, k=5 | 32,99 (1,31×) | 81,38 | 36,10 (1,47×) | 80,36 |
| StrideAR, k=7 | 30,18 (1,20×) | 81,32 | 34,37 (1,40×) | 81,58 |
| Drafter-only 2 pasos | 41,73 (1,66×) | 79,83 | 40,86 (1,66×) | 79,79 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los backbones de 14B en BF16 requieren del orden de decenas de GB, y la evaluación publicada usa H100 de 80 GB y B200.
- GPUs recomendadas: NVIDIA H100 (Hopper) y B200 (Blackwell) como plataformas de referencia; A100 (Ampere) validada con FlashAttention-2.
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: implementación propia de Statite, repositorio GitHub StrideAR y extensión ComfyUI-StrideAR; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a vídeo).
- Latencia y throughput: en B200 con Krea Realtime 14B y k=2 se alcanzan 23,1 FPS; en H100 con k=2, 32,8 s para 26,6 s de vídeo; en A100 con k=2, 6,6 FPS.

## Comparativa con modelos similares

| Sistema | Tipo | Backbone | Aceleración máxima publicada | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| StrideAR | Aceleración de inferencia | Krea Realtime 14B, Helios-Base 14B, LongLive-2.0 5B | 10,54× (Helios), 2,67× (Krea) | 99,7% de Quality-6 a k=7 en Krea | Apache-2.0 + CC-BY-NC-SA-4.0 | GitHub, ComfyUI, paper |
| SDVG | Aceleración de inferencia | Mismos backbones | 5,74× (Helios), 1,54× (Krea) | Ligeramente inferior a StrideAR en los puntos evaluados | No disponible | Referencia en paper |
| Target-only (Krea Realtime 14B) | Generación de vídeo autorregresiva | Krea Realtime 14B | 1,00× | Línea base | Según backbone | Hugging Face (krea/krea-realtime-video) |
| Drafter-only (LongLive 2 pasos) | Generación de vídeo rápida | LongLive-2.0 5B | 1,66× | Quality-6 de 79,83 frente a 81,85 | Según backbone | Hugging Face |

## Limitaciones y advertencias

- No es un modelo con pesos propios: su comportamiento y calidad dependen enteramente de los backbones target y drafter, que deben descargarse por separado.
- La aceleración implica una pérdida de calidad medible: en Krea Realtime 14B, todos los puntos operativos quedan ligeramente por debajo del target-only en Quality-6 (77,25–77,85 frente a 78,06).
- Las mediciones en B200 y A100 son benchmarks de investigación separados del preprint y no forman parte de la receta de instalación publicada; la calidad no se midió en B200.
- Los resultados en LongLive-2.0 se basan en cinco prompts, por lo que las diferencias de calidad pueden reflejar el tamaño de la muestra.
- Licencia combinada Apache-2.0 y CC-BY-NC-SA-4.0: la componente no comercial restringe el uso comercial; debe revisarse el enlace de licencia del repositorio antes de desplegar en producción.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser un método de generación de vídeo, hereda los sesgos y limitaciones de los backbones subyacentes.
- Soporte de hardware limitado a NVIDIA Hopper, Blackwell y Ampere validado; no hay evidencia de funcionamiento en GPUs de consumo ni en aceleradores de otros fabricantes.

## Enlaces

- Hugging Face: https://huggingface.co/Statite/SpecAR
- Página del proyecto: https://statite.ai/stridear/
- Paper: https://statite.ai/stridear/stridear.pdf
- Preprint anterior (SpecAR): https://statite.ai/stridear/specar.pdf
- GitHub: https://github.com/statite-ai/StrideAR
- Extensión ComfyUI: https://github.com/statite-ai/ComfyUI-StrideAR
- Licencia: https://github.com/statite-ai/StrideAR#license
- Backbone Krea Realtime 14B: https://huggingface.co/krea/krea-realtime-video
- Drafter Self-Forcing 1.3B DMD: https://huggingface.co/gdhe17/Self-Forcing
- Backbone Helios-Base 14B: https://huggingface.co/BestWishYsh/Helios-Base
- Drafter Helios-Distilled 14B: https://huggingface.co/BestWishYsh/Helios-Distilled
