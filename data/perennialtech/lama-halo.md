# perennialtech/lama-halo

## Resumen

LaMa-Halo es un modelo de inpainting especializado en el borrado de texto y efectos de sonido (SFX) en manga y comic, desarrollado por perennialtech como un finetune de `mayocream/lama-manga`. Su particularidad es que integra una cabeza de pre-mascarado `HaloDetectorUNet` de tres niveles que detecta los halos de texto que quedan fuera de las máscaras mal ajustadas, antes de pasar la imagen al backbone Big-LaMa de convolución de Fourier rápida (FFC) de 18 bloques. El resultado es un modelo de 51,45 M de parámetros (0,40 M de la cabeza de halo y 51,06 M del backbone) con un contexto de entrada dinámico que cubre formas de recorte de 512×512 hasta 768×768.

El modelo resuelve un problema concreto de los pipelines de traducción y limpieza de manga: cuando la máscara de texto no cubre el halo exterior que dejan los trazos, los inpainting clásicos dejan texto fantasma residual; si se dilata la máscara para evitarlo, se pinta arte limpio y se introduce tinte de color en tramas monocromas. LaMa-Halo reduce el texto residual entre un 46,9 % y un 17,1 % en máscaras con fugas y mantiene el error colateral en máscaras limpias en 0,011 L1 frente a 5,177 de una dilatación de +4 px, además de fijar la deriva de croma en 0,00.

Es relevante ahora porque se distribuye como un único grafo ONNX dinámico de 99,5 MiB con precisión mixta (cabeza de halo en FP32, backbone FFC doblado a FP16) que ejecuta las cuatro formas de despliegue en 24,2–56,2 ms medianos en una RTX 3080, sin dependencia de PyTorch en inferencia y con licencia MIT. Está pensado para integrarse en Koharu, la herramienta de perennialtech, pero el grafo ONNX es reutilizable en cualquier pipeline de limpieza de manga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `HaloDetectorUNet` de 3 niveles (pre-mascarado) + Big-LaMa `FFCResNetGenerator` de 18 bloques + bloqueo monocromo determinista en grafo |
| Parámetros totales | 51.454.660 (0,40 M cabeza de halo + 51,06 M backbone) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada dinámica con formas de recorte 512×512, 512×768, 768×512 y 768×768 |
| Tipos de cuantización | FP32 (checkpoint), FP16 mixto en ONNX dinámico (cabeza de halo y DFT ortogonales en FP32, backbone FFC con BN fusionado en FP16), motor TensorRT-RTX |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT (ver NOTICE) |
| Formato de pesos | safetensors, ONNX, TensorRT-RTX |

## Arquitectura y entrenamiento

El modelo encadena dos etapas. Primero, `HaloDetectorUNet` recibe una entrada de 5 canales (RGB enmascarado, máscara binaria y distancia euclídea con signo normalizada) y corre en FP32 para detectar halos de texto exterior infiltrados dentro de la banda `ring-6`, con umbrales `thr_pre = 0.50` y `thr_comp = 0.50`. La máscara expandida que produce alimenta después el backbone Big-LaMa `FFCResNetGenerator`, un modelo de 18 bloques con convolución de Fourier rápida que opera en FP16 con normalización por lotes fusionada. Los píxeles fuera de la región pintada se preservan exactos y un bloqueo monocromo determinista dentro del grafo fuerza la deriva de croma a 0,00 en páginas en blanco y negro.

El checkpoint original es FP32 (196,4 MiB, 1.024 tensores); la exportación ONNX dinámica ocupa 99,5 MiB y mantiene una L2 relativa máxima de 0,0090 frente a FP32, sin NaN en ninguna de las cuatro formas. La evaluación se hizo sobre un benchmark held-out con artistas disjuntos, equilibrado entre las cuatro formas de recorte y entre páginas en blanco y negro y en color: 1.600 recortes emparejados (800 máscaras limpias y 800 con fugas) y 1.200 recortes reales de manga con diálogo y SFX. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF o DPO, por tratarse de un modelo de imagen.

## Capacidades

- Inpainting de imagen a imagen sobre texto y SFX de manga y comic con máscaras imperfectas o ajustadas.
- Pre-mascarado automático de halos de texto exterior mediante `HaloDetectorUNet`, sin dilatar máscaras limpias.
- Preservación exacta de los píxeles fuera de la región pintada.
- Bloqueo determinista de tinte de color en páginas monocromas (croma p99 = 0,00).
- Soporte de cuatro formas de recorte dinámicas en un solo grafo: 512×512, 512×768, 768×512 y 768×768.
- Entrada de tres tensores (imagen RGB, máscara binaria, distancia con signo) y salida RGB compuesta en `[0, 1]`.
- Ejecución sin PyTorch mediante ONNX Runtime o TensorRT-RTX.
- No dispone de generación de texto, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Limpieza de texto en páginas de manga escaneadas: el modelo elimina el texto y su halo exterior con máscaras ajustadas sin pintar arte limpio, gracias a la cabeza de pre-mascarado que solo edita el 12,4 % de la banda `ring-6` frente al 68,8 % de una dilatación de +4 px.
- Pipelines de traducción automática de manga: tras la detección de bocadillos y OCR, LaMa-Halo borra el texto original y deja la página lista para rotular el texto traducido, con 23,3 % de texto residual real frente al 35,7 % del modelo base.
- Limpieza de SFX (efectos de sonido) en cómics: al cubrir también los halos de trazos de SFX, reduce el texto fantasma en recortes reales con diálogo y SFX, un caso donde el inpainting clásico suele dejar restos.
- Conservación de páginas en blanco y negro: el bloqueo monocromo determinista mantiene la croma p99 en 0,00, adecuado para archivos y digitalizaciones que no deben adquirir tinte.
- Procesamiento por lotes en producción: el grafo ONNX dinámico cubre las cuatro formas de recorte en un único archivo de 99,5 MiB y procesa 41,3 recortes/s a 512×512 o 17,8 recortes/s a 768×768 en una RTX 3080, lo que permite servir volumen alto sin cambiar de modelo.
- Despliegue en herramientas de edición (Koharu): el runner TensorRT-RTX sin PyTorch de `koharu/models/lama_halo.py` incluye el relleno simétrico, la transformada de distancia con signo y la inferencia, de modo que la integración en escritorio o servidor es directa.
- Restauración de recortes de comic en color: al soportar páginas en color además de monocromas, sirve para limpiar texto en cómics a color manteniendo el arte fuera de la máscara sin alteraciones.

## Benchmarks y rendimiento

Evaluación frente a `mayocream/lama-manga` en el benchmark held-out descrito (1.600 recortes emparejados y 1.200 recortes reales de manga):

| Modelo | Clean ring-6 L1 ↓ | Clean VGG ↓ | Leaky VGG ↓ | Leaky seam ↓ | Leaky flat RMS ↓ | Leaky residual text ↓ | Real residual text ↓ | Real ring edited ↓ | B&W chroma p99 ↓ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **LaMa-Halo** | 0.011 | **0.1725** | **0.2923** | **12.32** | **11.49** | **17.1%** | **23.3%** | 12.4% | **0.00** |
| `mayocream/lama-manga` (0 px) | **0.000** | 0.2250 | 0.4328 | 20.75 | 24.01 | 46.9% | 35.7% | 0.0% | 4.69 |
| `mayocream/lama-manga` (+4 px) | 5.177 | 0.2941 | 0.3463 | 15.19 | 16.33 | 21.4% | 23.5% | 68.8% | **0.00** |

Rendimiento del ONNX dinámico FP16 con TensorRT-RTX 1.8.2.18 (motor de 113,4 MiB, scratch de 343,1 MiB) en una NVIDIA GeForce RTX 3080 sobre 80 recortes reales:

| Forma de recorte | Latencia mediana en caliente | Throughput | L2 relativa máxima vs. FP32 | NaNs | B&W chroma p99 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 512 × 512 | 24.24 ms | 41.3 recortes/s | 0.0057 | 0 | 0.00 |
| 768 × 512 | 35.95 ms | 27.8 recortes/s | 0.0029 | 0 | 0.00 |
| 512 × 768 | 37.25 ms | 26.8 recortes/s | 0.0060 | 0 | 0.00 |
| 768 × 768 | 56.15 ms | 17.8 recortes/s | 0.0090 | 0 | 0.00 |

No se han publicado benchmarks de MMLU, HumanEval ni GSM8K por tratarse de un modelo de imagen.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX ocupa 99,5 MiB en disco y el checkpoint FP32 196,4 MiB; con TensorRT-RTX el motor es de 113,4 MiB y el scratch de 343,1 MiB, por lo que la huella de inferencia queda por debajo de 1 GB, aunque no se indica explícitamente la VRAM pico medida.
- GPUs recomendadas: NVIDIA GeForce RTX 3080 como referencia medida; cualquier GPU con soporte TensorRT-RTX o CUDA para ONNX Runtime debería servir dado el tamaño reducido.
- Cabe en GPU de consumo: sí, el modelo es de 51,45 M de parámetros y las latencias publicadas son de una RTX 3080 de consumo.
- Opciones de despliegue: ONNX Runtime con `CUDAExecutionProvider` o `CPUExecutionProvider`, TensorRT-RTX (runner sin PyTorch en `koharu/models/lama_halo.py`), y el checkpoint FP32 en safetensors para PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: 24,24 ms (41,3 recortes/s) a 512×512, 35,95 ms (27,8 recortes/s) a 768×512, 37,25 ms (26,8 recortes/s) a 512×768 y 56,15 ms (17,8 recortes/s) a 768×768 en RTX 3080 con TensorRT-RTX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Texto residual en máscaras con fugas | Error colateral en máscaras limpias | Tinte B&W (croma p99) | Licencia | Disponibilidad |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| **LaMa-Halo** | 51,45 M | 512×512 a 768×768, dinámico | 17,1 % | 0,011 L1 | 0,00 | MIT | Hugging Face (perennialtech/lama-halo) |
| `mayocream/lama-manga` (0 px) | no disponible | no disponible | 46,9 % | 0,000 L1 | 4,69 | no disponible | Hugging Face (mayocream/lama-manga) |
| `mayocream/lama-manga` (+4 px) | no disponible | no disponible | 21,4 % | 5,177 L1 | 0,00 | no disponible | Hugging Face (mayocream/lama-manga) |
| LaMa estándar (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base en dos configuraciones de máscara, que son los únicos datos publicados en la ficha; no hay cifras de terceros comparables en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación de arte: aunque la cabeza de halo detecta halos con umbral `thr_pre = 0.50` y `thr_comp = 0.50`, el texto residual en recortes reales sigue siendo del 23,3 %, por lo que conviene revisar manualmente las páginas en producción.
- Sesgos conocidos: no se documentan sesgos en la información disponible; el modelo está entrenado para manga y comic, por lo que no es fiable para fotografía u otros dominios.
- Limitaciones de forma: solo admite las cuatro formas de recorte indicadas (512×512, 512×768, 768×512, 768×768); fuera de ellas hay que rellenar simétricamente hasta la forma más pequeña que encaje.
- Dependencia del pipeline de máscara: requiere calcular la transformada de distancia euclídea con signo normalizada a `[-1, 1]` con divisor 64; un preprocesado incorrecto degrada la entrada de la cabeza de halo.
- Licencia MIT: permite uso comercial, pero hay que consultar el archivo NOTICE para las atribuciones heredadas del modelo base `mayocream/lama-manga`.
- Restricción de precisión: la cabeza de halo y las DFT ortogonales corren en FP32 dentro del ONNX; no se documenta el comportamiento si se fuerza todo a FP16.
- Idioma: no aplica, es un modelo de imagen; no realiza OCR ni traducción, solo borrado.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/lama-halo
- Modelo base: https://huggingface.co/mayocream/lama-manga
- Repositorio Koharu: https://github.com/perennialtech/koharu
- Runner de inferencia: https://github.com/perennialtech/koharu/blob/master/src/koharu/models/lama_halo.py
