# perennialtech/lama-halo

## Resumen

LaMa-Halo es un modelo de inpainting especializado en texto y efectos de sonido (SFX) de manga, desarrollado por perennialtech. Se construye como un fine-tune de `mayocream/lama-manga` (una implementación Big-LaMa de 18 bloques con generador `FFCResNetGenerator`) al que se le añade una cabeza de pre-enmascarado `HaloDetectorUNet` de tres niveles integrada en el propio grafo. El conjunto completo suma 51.454.660 parámetros y está disenado específicamente para la herramienta Koharu del mismo autor.

El modelo aborda un problema concreto del pipeline de traducción y limpieza de manga: detectar automáticamente las regiones que contienen texto o SFX (incluidas las "halos" o márgenes contaminados alrededor de los trazos) y reconstruir la imagen subyacente sin dejar residuos de tinta ni artefactos de costura. Frente al modelo base, la evaluación publicada muestra mejoras sustanciales en métricas de residuo de texto y costura cuando las máscaras son imperfectas o "leaky", que es el caso habitual en producción.

Su relevancia actual radica en que se distribuye en múltiples formatos listos para despliegue (SafeTensors FP32, ONNX dinámico y TensorRT-RTX) con una latencia medida de 24 a 56 ms por recorte en una RTX 3080, lo que lo hace utilizable en pipelines interactivos de edición de manga con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FFCResNetGenerator (Big-LaMa, 18 bloques) + HaloDetectorUNet de 3 niveles |
| Parametros totales | 51.454.660 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; recortes de 512x512 a 768x768) |
| Tipos de cuantizacion | FP32 (SafeTensors); FP16 para el backbone FFC en el grafo ONNX/TensorRT-RTX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, TensorRT-RTX |

## Arquitectura y entrenamiento

El modelo combina dos componentes en un único grafo de inferencia. El backbone es un `FFCResNetGenerator` de 18 bloques, la arquitectura Fast Fourier Convolution de Big-LaMa procedente de `advimman/lama` (Apache-2.0), heredada a través de `mayocream/lama-manga`. Sobre él se integra una cabeza `HaloDetectorUNet` de tres niveles que genera una máscara de pre-enmascarado antes de la reconstrucción, de modo que la red puede detectar y cubrir automáticamente los márgenes contaminados alrededor del texto o SFX en lugar de depender únicamente de la máscara proporcionada por el usuario.

El grafo ONNX incluido (`onnx/lama-halo-dynamic.onnx`, 99,5 MiB) acepta formas dinámicas de 512x512 a 768x768 y aplica varias optimizaciones: detector de halo en FP32, backbone FFC con batch-norm plegado a FP16 y DFT orto dinámicas en FP32, bloqueo determinista de monocromía sobre los píxeles pintados y paso directo exacto de la entrada fuera de la región pintada. No se detalla en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO, que en cualquier caso no aplican a un modelo de inpainting.

## Capacidades

- Inpainting de imágenes de manga para eliminar texto y efectos de sonido (SFX).
- Detección automática de halos y márgenes contaminados mediante la cabeza `HaloDetectorUNet` integrada.
- Reconstrucción de fondos con coherencia de costura en recortes de 512x512, 512x768, 768x512 y 768x768.
- Preservación determinista de monocromía en páginas en blanco y negro (chroma p99 = 0,00).
- Paso directo exacto de los píxeles no enmascarados, sin alteración de la región conservada.
- Soporte de máscaras imperfectas ("leaky masks") con menor residuo de texto que el modelo base.
- Interfaz ONNX con cuatro tensores: `image`, `mask`, `signed_dist` y `output`.

## Casos de uso

- Limpieza automática de páginas de manga en pipelines de traducción: el modelo detecta y elimina texto y SFX con su cabeza de pre-enmascarado, reduciendo la intervención manual sobre las máscaras de los traductores.
- Edición interactiva en Koharu: integrado en la herramienta del autor, permite limpiar viñetas a demanda con latencias de 24 a 56 ms por recorte en una RTX 3080, adecuado para flujos de trabajo en tiempo real.
- Limpieza por lotes de catálogos editoriales: con el grafo ONNX dinámico y TensorRT-RTX se alcanzan entre 17,8 y 41,3 recortes por segundo según la forma, lo que permite procesar volúmenes completos en minutos.
- Reconstrucción de fondos en páginas en color: la métrica de chroma p99 = 0,00 en páginas en blanco y negro y el rendimiento medido sobre recortes reales con diálogo y SFX lo hacen adecuado para fondos con tramas y degradados.
- Servicio de inpainting como API: el formato ONNX con formas dinámicas y la licencia MIT permiten desplegar el modelo detrás de un servicio HTTP sin restricciones de uso comercial.
- Restauración de scans con máscaras imperfectas: el modelo supera al base en escenarios "leaky" (residuo de texto 17,1 % frente a 46,9 %), habitual cuando las máscaras provienen de OCR o de detección automática.
- Integración en pipelines de prepublicación: la salida con paso directo exacto fuera de la máscara permite componer el resultado sobre la página original sin riesgo de degradar regiones no editadas.

## Benchmarks y rendimiento

Evaluación frente a `mayocream/lama-manga` sobre 1.600 recortes emparejados (800 con máscaras limpias y 800 con máscaras "leaky") más 1.200 recortes reales de manga con diálogo y SFX, equilibrados entre las cuatro formas de recorte y entre páginas en blanco y negro y en color:

| Modelo | Clean ring-6 L1 ↓ | Clean VGG ↓ | Leaky VGG ↓ | Leaky seam ↓ | Leaky flat RMS ↓ | Leaky residual text ↓ | Real residual text ↓ | Real ring edited ↓ | B&W chroma p99 ↓ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **LaMa-Halo** | **0.011** | **0.1725** | **0.2923** | **12.32** | **11.49** | **17.1%** | **23.3%** | 12.4% | **0.00** |
| mayocream/lama-manga (0 px) | **0.000** | 0.2250 | 0.4328 | 20.75 | 24.01 | 46.9% | 35.7% | 0.0% | 4.69 |
| mayocream/lama-manga (+4 px) | 5.177 | 0.2941 | 0.3463 | 15.19 | 16.33 | 21.4% | 23.5% | 68.8% | **0.00** |

Rendimiento del grafo ONNX dinámico en FP16 con TensorRT-RTX 1.8.2.18 (motor de 113,4 MiB, scratch de 343,1 MiB) sobre 80 recortes reales en una NVIDIA GeForce RTX 3080:

| Forma de recorte | Latencia mediana en caliente | Throughput | Max rel L2 vs. FP32 | NaNs | B&W chroma p99 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 512 × 512 | **24.24 ms** | 41.3 crops/s | 0.0057 | 0 | 0.00 |
| 768 × 512 | **35.95 ms** | 27.8 crops/s | 0.0029 | 0 | 0.00 |
| 512 × 768 | **37.25 ms** | 26.8 crops/s | 0.0060 | 0 | 0.00 |
| 768 × 768 | **56.15 ms** | 17.8 crops/s | 0.0090 | 0 | 0.00 |

## Requisitos de hardware

- Pesos completos en FP32 de 51,4 M de parámetros: caben holgadamente en cualquier GPU consumer, con un consumo de VRAM estimado inferior a 1 GB para el modelo en sí.
- Motor TensorRT-RTX medido: 113,4 MiB de engine y 343,1 MiB de scratch sobre RTX 3080, muy por debajo de los 10 GB de esa tarjeta.
- GPU de referencia en la evaluación: NVIDIA GeForce RTX 3080, con latencias de 24,24 a 56,15 ms por recorte.
- Cabe en GPU consumer de gama media y alta; no se han publicado mediciones en A100, H100 ni RTX 4090 en la información disponible.
- Opciones de despliegue: PyTorch/LibTorch con `model.safetensors`, ONNX Runtime y TensorRT-RTX con `onnx/lama-halo-dynamic.onnx`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Throughput medido: 41,3 recortes/s en 512x512 y 17,8 recortes/s en 768x768.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Enfoque | Residuo de texto (leaky) | Residuo de texto (real) |
| :--- | ---: | :--- | :--- | ---: | ---: |
| LaMa-Halo | 51.454.660 | MIT | Inpainting de manga con detección de halos | 17.1% | 23.3% |
| mayocream/lama-manga (0 px) | no disponible | MIT | Inpainting de manga sin detección de halos | 46.9% | 35.7% |
| mayocream/lama-manga (+4 px) | no disponible | MIT | Inpainting de manga con dilatación de máscara | 21.4% | 23.5% |

No se dispone de datos sobre otros modelos de inpainting de manga comparables (como alternativas de LaMa genéricas o modelos de difusión de inpainting) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en manga; su comportamiento fuera de ese dominio (fotografía, ilustración genérica) no se ha documentado.
- No se han publicado evaluaciones sobre sesgos, idiomas o diversidad de estilos de dibujo.
- La métrica "Real ring edited" es peor que la del modelo base sin dilatación (12,4 % frente a 0,0 %), lo que indica que modifica algo más de píxeles dentro del anillo evaluado; puede ser relevante en aplicaciones donde la fidelidad fuera de la máscara sea crítica.
- El rendimiento medido corresponde a una RTX 3080 con TensorRT-RTX 1.8.2.18; otros backends o GPUs pueden variar.
- Aunque la licencia del modelo es MIT, la arquitectura FFC ResNet proviene de `advimman/lama` bajo Apache-2.0; es necesario revisar el archivo NOTICE del repositorio para cumplir con las atribuciones.
- No se han publicado datos sobre cuantización a 8 bits o 4 bits, ni sobre el comportamiento del grafo ONNX con formas fuera del rango 512x512-768x768.
- El repositorio tiene 0 likes y 372 descargas, con creación y última actualización el 24 y el 27 de diciembre de 2026 respectivamente; el modelo es muy reciente y no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perennialtech/lama-halo
- Modelo base: https://huggingface.co/mayocream/lama-manga
- Herramienta Koharu: https://github.com/perennialtech/koharu
- Arquitectura LaMa (upstream): https://github.com/advimman/lama
- Gráfico de benchmarks: assets/benchmarks.svg (en el repositorio del modelo)
- Atribuciones de licencia: NOTICE (en el repositorio del modelo)
