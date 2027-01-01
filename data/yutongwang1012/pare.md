# yutongwang1012/PARE

## Resumen

PARE (Pruning and Adaptive Routing for Efficient Video Generation) es un conjunto de checkpoints de cuatro pasos para generación de vídeo por difusión, construidos sobre el modelo base Wan2.1 de 14 000 millones de parámetros. Lo desarrolla un equipo académico encabezado por Yutong Wang (junto con Yunke Wang, Tianfan Xue, Yu Qiao, Yaohui Wang, Xinyuan Chen y Chang Xu), con paper en arXiv (2605.27336) y código en GitHub.

PARE combina poda (pruning) de la red de difusión con enrutamiento adaptativo (adaptive routing) y destilación de pasos (step-distillation) para reducir el coste de inferencia de la generación de vídeo, pasando de los decenas de pasos habituales en modelos de difusión a solo cuatro pasos. El repositorio publica dos variantes bf16: `pare-t2v-4step` (texto a vídeo) y `pare-i2v-4step` (imagen a vídeo, orientada a 480P).

Es relevante porque la generación de vídeo con modelos de 14B es intensiva en cómputo y VRAM; una reducción a cuatro pasos con checkpoints listos para usar con la librería `diffusers` y licencia Apache 2.0 facilita su evaluación y despliegue. El repositorio ocupa unos 43,2 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo basado en Wan2.1 (14B), con poda y enrutamiento adaptativo |
| Parametros totales | No disponible de forma explícita; el modelo base Wan2.1 tiene 14B (el checkpoint podado puede reducir este valor, sin dato publicado) |
| Parametros activos | No disponible (no es MoE según la información disponible; el enrutamiento es adaptativo, no de expertos) |
| Longitud de contexto | No disponible (no aplica en el sentido de contexto de texto; generación de vídeo por difusión) |
| Tipos de cuantizacion | No disponible; los checkpoints publicados están en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`, `config.json`) más `router.pt` |

## Arquitectura y entrenamiento

PARE parte de Wan2.1, un modelo de difusión de 14B para generación de vídeo, y aplica tres técnicas: poda de componentes de la red, enrutamiento adaptativo (un `router.pt` decide qué caminos o bloques se activan) y destilación de pasos para comprimir el proceso de muestreo a cuatro pasos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

El repositorio ofrece dos checkpoints bf16: `pare-t2v-4step` (~18,7 GiB) para texto a vídeo y `pare-i2v-4step` (~21,6 GiB) para imagen a vídeo (base Wan2.1-I2V-14B-480P). Se necesita descargar por separado el modelo base Wan2.1 correspondiente (`Wan2.1-T2V-14B` o `Wan2.1-I2V-14B-480P`) para inferir, que se pasa con `--model-dir`, mientras que el checkpoint PARE se indica con `--base`.

## Capacidades

- Generación de vídeo a partir de texto (t2v) en cuatro pasos.
- Generación de vídeo a partir de imagen (i2v) en cuatro pasos, orientada a resolución 480P.
- Inferencia acelerada por destilación de pasos (4 pasos en lugar del muestreo de difusión estándar).
- Poda y enrutamiento adaptativo para reducir cómputo en la red de difusión.
- Integración con la librería `diffusers` y ejecución mediante scripts propios (`scripts/launch.py`).
- Soporte de semillas fijas (`--seed`) para reproducibilidad.
- No se documentan capacidades de tool calling, agentes, visión general ni audio; la entrada visual es una imagen inicial en el caso i2v.

## Casos de uso

- Generación rápida de clips de vídeo a partir de texto en prototipos: la destilación a cuatro pasos reduce los tiempos de muestreo, útil para iterar prompts en fase de diseño.
- Imagen a vídeo para marketing y redes sociales: a partir de una imagen fija (por ejemplo, una foto de producto) se generan vídeos cortos con movimiento sutil y luz realista en 480P.
- Animar ilustraciones o fotografías para contenido editorial: el checkpoint i2v genera movimiento natural a partir de una sola imagen con indicaciones de prompt.
- Data augmentation para modelos de visión: generar variaciones de vídeo de escenas para ampliar datasets de entrenamiento.
- Evaluación de investigación en aceleración de difusión: el paper y los checkpoints sirven como referencia reproducible para comparar técnicas de poda y enrutamiento.
- Creación de fondos y montajes cinematográficos genéricos: prompts como tomas aéreas o paisajes generan clips de apoyo para edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los checkpoints bf16 ocupan ~18,7 GiB (t2v) y ~21,6 GiB (i2v); además hay que cargar el modelo base Wan2.1-14B, por lo que la inferencia en bf16 requiere GPUs con memoria muy alta (orientado a A100 80GB o H100 80GB), aunque el tamaño total del repo es 43,2 GB.
- GPU recomendadas: A100 80GB, H100 80GB o GPUs de datacenter similares; no se documenta ejecución en GPUs de consumo.
- Consumer GPU: no es viable en GPUs de consumo como RTX 4090 (24GB) sin cuantización adicional, que no está publicada.
- Opciones de despliegue: código PARE (`scripts/launch.py infer`), integración con `diffusers`; no se documentan exportaciones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la reducción a cuatro pasos reduce el coste frente al muestreo estándar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de inferencia | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARE T2V 4-step | base Wan2.1 14B, podado | 4 | no disponible | Apache 2.0 | HF yutumwang1012/PARE |
| PARE I2V 4-step | base Wan2.1-I2V-14B-480P, podado | 4 | no disponible | Apache 2.0 | HF yutumwang1012/PARE |
| Wan2.1-T2V-14B (base) | 14B | muestreo estándar (decenas de pasos) | no disponible | no disponible en esta ficha | repo base requerido por PARE |
| Wan2.1-I2V-14B-480P (base) | 14B | muestreo estándar | no disponible | no disponible en esta ficha | repo base requerido por PARE |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de difusión: prompts ambiguos pueden producir contenido inesperado o físicamente incoherente.
- Sesgos: no se documentan análisis de sesgo; el comportamiento depende del dataset de entrenamiento de Wan2.1.
- La inferencia requiere combinar el checkpoint PARE con el modelo base Wan2.1 correspondiente, lo que aumenta los requisitos de almacenamiento y VRAM.
- No hay datos publicados de benchmarks, latencia, throughput ni número de parámetros tras la poda.
- No se documentan idiomas soportados ni calidad multilingüe.
- Los pesos están en bf16; no se ofrecen versiones cuantizadas, lo que limita el despliegue en hardware de menor capacidad.
- Licencia Apache 2.0 permite uso comercial con las obligaciones de atribución y aviso; conviene verificar también la licencia del modelo base Wan2.1.
- El modelo es reciente (creado el 2026-12-29) y no presenta descargas ni validación comunitaria significativa (0 descargas, 1 like).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yutongwang1012/PARE
- Paper: https://arxiv.org/abs/2605.27336
- Código: https://github.com/hhhh1138/PARE
- Modelo base Wan2.1 (T2V-14B) indicado en la model card: `Wan2.1-T2V-14B`
- Modelo base Wan2.1 (I2V-14B-480P) indicado en la model card: `Wan2.1-I2V-14B-480P`
