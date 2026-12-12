# typealias/Imagio-CoreML

## Resumen

Imagio-CoreML es una colección de ports a CoreML puro (`.mlpackage`, formato `mlprogram` para iOS 18 y macOS 15) de cuatro modelos de visión, optimizados para ejecutarse íntegramente en la Apple Neural Engine (ANE) de los chips de Apple. Lo desarrolla el usuario typealias y se publica bajo licencia Apache 2.0. Los modelos portados son BEN3 (segmentación y eliminación de fondo, basado en DINOv3 ViT-B/16 con cabecera DPT), el VAE de FLUX.1-schnell, el decodificador `FLUX.2-small-decoder` de Black Forest Labs (28M parámetros) y el superresolutor Kandinsky ImageSR 2.0 (DiT de 4.000 millones de parámetros y 50 bloques).

El objetivo del proyecto es conseguir una residencia del 100 % en la ANE, minimizar el consumo energético total (ANE más GPU) y superar la latencia de la GPU integrada del mismo chip, manteniendo la compatibilidad de memoria con un iPhone 16 Plus o iPhone Air (menos de 700 MiB de RAM pico en el caso del DiT). El autor reporta una verificación de calidad perceptual sobre 45 imágenes de stock diversas (10 dominios visuales, 30 reservadas para validación) frente a una referencia FP32, sin pérdida perceptual apreciable en las variantes recomendadas.

La relevancia actual del proyecto reside en que demuestra técnicas concretas para sortear limitaciones del compilador de CoreML y de la ANE (operaciones `gather` rechazadas, desbordamiento FP16 en LayerNorm, colapso de cuantización por valores atípicos en DINOv3, bug silencioso en concatenaciones de tres entradas) y las cuantifica con métricas de hardware (PMU de 29 registros de la ANE y lectura de potencia de GPU vía IOKit). No es un modelo de lenguaje: no genera texto ni soporta conversación; su ámbito es puramente la inferencia de visión sobre silicio Apple.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoreML `mlprogram` (iOS 18 / macOS 15); componentes subyacentes: BEN3 (ViT-B/16 DINOv3 + DPT), VAE de FLUX.1-schnell, decodificador ResNet de FLUX.2-small, DiT de Kandinsky ImageSR 2.0 (50 bloques) |
| Parametros totales | BEN3: no disponible en detalle; FLUX.2-small-decoder: 28M; Kandinsky DiT: 4,0B; VAE FLUX.1-schnell: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, sin contexto de texto) |
| Tipos de cuantizacion | FP16; W8A8 INT8 selectivo (solo DPT en BEN3, solo convoluciones ResNet 3×3 en FLUX.2-small-decoder); ablación W8A8 completo descartada |
| Idiomas soportados | no disponible (sin entrada ni salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlpackage` (CoreML); ports complementarios en `.aimodel` en `typealias/Imagio-CoreAI` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos desde cero: porta y reescribe grafos existentes para que el compilador de CoreML los ubique íntegramente en la ANE. BEN3 combina un backbone ViT-B/16 DINOv3 con una cabecera DPT de 30 convoluciones espaciales para segmentación de primer plano. El VAE de FLUX.1-schnell y el decodificador de FLUX.2-small (ResNet de 28M) reconstruyen imágenes latentes a píxeles. Kandinsky ImageSR 2.0 es un transformer de difusión (DiT) de 4.000 millones de parámetros y 50 bloques que hace superresolución.

Las innovaciones técnicas documentadas son varias. Para el DiT de Kandinsky, el autor sustituye `F.embedding(int32)` (operación `gather` rechazada por la ANE, que dejaba la residencia en 0 %) por una `Conv2d(26, 7*2560, 1)` con one-hot en FP16, logrando el 100 % de residencia. Divide la FFN `2560→10240→2560` en cuatro ramas `2560→2560→2560` sumadas (bit-idénticas) para mantener los intermedios en 20 MB dentro de la SRAM de la ANE, con una mejora de 2,65× (de 128,3 ms a 48,4 ms por bloque). Divide la atención de 20 cabezas en cuatro grupos de 5 cabezas (también bit-idéntico), reduciendo la latencia de atención 4,61× (de 376,9 ms a 81,8 ms por bloque, 14,75 s ahorrados en los 50 bloques). Aplica un escalado exacto de potencia de dos (S = 1/16) sobre el flujo residual para evitar el desbordamiento FP16 en LayerNorm (estado oculto pico de 48.457 a 3.024, error relativo L2 de 0,0150 frente a 0,0147 en FP32). Sustituye permutaciones de rango 6 por `Conv2d(16, 2560, k=2, s=2)` más `F.pixel_shuffle(2)`. Y trocea el modelo en 5 chunks de 10 bloques que se ejecutan en streaming secuencial en iPhone 16 Plus / Air con menos de 700 MiB de RAM pico.

En el plano de la cuantización, el autor documenta que un W8A8 completo en BEN3 colapsa a 4,66 dB de PSNR y 0,28 de IoU por los valores atípicos de DINOv3 (activaciones de hasta 12.512). La variante quirúrgica aplica INT8 solo a las 30 convoluciones del DPT y mantiene el ViT en FP16, recuperando 49,58 dB y 0,99754 de IoU. También corrige un bug del compilador de CoreML con `torch.cat` de tres entradas (prefusionando `cls_token` y `register_tokens` para que en tiempo de ejecución solo haya una concatenación de dos entradas), lo que elevó el MAE de la ANE de 8,80 dB a 61,76 dB (3.375×). Además, reproduce en hardware la muesca de prefetch KernelDMA de 1 MiB por núcleo descrita por Eileen Yoon: con D=2048 (1,0000 MiB/núcleo) la latencia es de 1,090 ms frente a 0,523 ms con D=2016 y 0,537 ms con D=2080 (penalización de 2,08×), y verifica mediante auditoría automática que ninguna capa cae en la muesca. No se documentan datos de entrenamiento propios ni procesos de RLHF/DPO, ya que se reutilizan pesos preentrenados de terceros.

## Capacidades

- Eliminación de fondo y segmentación de primer plano (BEN3) a 1024×1024, con máscara alfa y IoU de 0,99905 en la variante FP16.
- Superresolución de imágenes mediante Kandinsky ImageSR 2.0 (DiT de 4,0B, 50 bloques).
- Decodificación de latentes a píxeles con el VAE de FLUX.1-schnell y con FLUX.2-small-decoder (512×512 y 1024×1024 mediante 4 pasadas en mosaico).
- Ejecución 100 % en ANE con residencia verificada, sin reparto a CPU o GPU en las variantes publicadas.
- Inferencia en dispositivos móviles Apple (iPhone 16 Plus, iPhone Air) mediante streaming por chunks con menos de 700 MiB de RAM pico para el DiT.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión-lenguaje, audio ni modo thinking. Es exclusivamente un conjunto de modelos de visión para inferencia en silicio Apple.

## Casos de uso

- Eliminación de fondo en apps de fotografía para iOS y macOS: BEN3 a 1024×1024 con 100 % de residencia en ANE permite procesar retratos y productos en el dispositivo sin enviar imágenes a la nube, con 0,07 W de consumo de GPU y 45 mJ por inferencia.
- Edición fotográfica por lotes en Mac: el VAE de FLUX.1-schnell y el decodificador FLUX.2-small permiten decodificar latentes a 512×512 en 84,6 ms (11,8 FPS) y a 1024×1024 en unos 338 ms, adecuado para previsualizaciones rápidas en herramientas de retoque.
- Superresolución de imágenes médicas o de satélite en un MacBook: el DiT de Kandinsky de 4,0B se ejecuta 1,25× más rápido que la GPU del M4 Pro con entre 135× y 1.267× menos energía de GPU, lo que hace viable el escalado de lotes grandes con bajo consumo.
- Pipelines de generación de imágenes en dispositivos Apple: integración del VAE y del decodificador como etapa final de un flujo FLUX, sustituyendo la decodificación en GPU por ANE para reducir el consumo energético total del dispositivo.
- Procesamiento en streaming en iPhone: el troceado en 5 chunks de 10 bloques permite ejecutar el DiT de superresolución en un iPhone 16 Plus o iPhone Air con menos de 700 MiB de RAM, habilitando apps de mejora de imagen en tiempo casi real sin servidor.
- Herramientas de recorte automático para e-commerce: BEN3 con W8A8 quirúrgico (181,2 MiB, 49,58 dB, 0,99754 de IoU) ofrece un equilibrio entre tamaño y calidad para generar máscaras de producto en catálogos grandes en macOS.
- Investigación en eficiencia energética de aceleradores: los scripts de medición (PMU de 29 registros de la ANE, `libIOReport.dylib`, IOKit AGX) y las técnicas de split SRAM sirven como referencia para portar otros transformers a ANE.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre Apple M4 Pro (`h16g`, ANE v208.17), 45 imágenes de stock diversas frente a referencia FP32.

BEN3 (1024×1024):

| Modelo | Tamano | Residencia ANE | Latencia ANE | Potencia GPU | PSNR alfa | IoU | Boundary IoU |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ben3_ane_fp16` | 206,9 MiB | 100,0 % | 683,8 ms | 0,07 W (45 mJ) | 61,76 dB | 0,99905 | 0,9899 |
| `ben3_ane_w8a8_dpt_fp16vit` | 181,2 MiB | 100,0 % | 650,3 ms | 0,10 W (66 mJ) | 49,58 dB | 0,99754 | 0,9716 |
| `ben3_ane_w8a8_dpt_w8vit` | 104,3 MiB | 100,0 % | 645,3 ms | 0,16 W (106 mJ) | 45,37 dB | 0,99439 | 0,9590 |
| W8A8 completo (ablación, no publicado) | 104,1 MiB | 100,0 % | 625,4 ms | 0,10 W (61 mJ) | 4,66 dB | 0,2802 | 0,3669 |

Referencia GPU en BEN3: 524,5 ms a 23,35 W (12.390 mJ), es decir, entre 117× y 188× más energía que las variantes ANE.

FLUX.2-small-decoder (512×512): 84,6 ms (11,8 FPS) al 100 % en ANE, 2,42× más rápido que la GPU del M4 Pro (204,8 ms), con 1,47× menos energía DPE de la ANE y aproximadamente 770× menos energía de GPU (unos 7 mJ frente a 5.383 mJ), a 46,11 dB de PSNR y 0,99556 de SSIM. Cuatro pasadas en mosaico decodifican 1024×1024 en unos 338 ms (2,6× más rápido que la GPU).

Kandinsky DiT (4,0B, 50 bloques): 100 % de residencia en ANE, 1,25× más rápido que la GPU del M4 Pro, con entre 135× y 1.267× menos energía de GPU. Mejoras internas: FFN 2,65× más rápida (128,3 a 48,4 ms por bloque) y atención 4,61× más rápida (376,9 a 81,8 ms por bloque). Error relativo L2 en FP16 puro de 0,0150 frente a 0,0147 en FP32.

No se han publicado resultados de benchmarks estándar de visión (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelos.

## Requisitos de hardware

- Hardware de referencia y verificación: Apple M4 Pro (`h16g`, ANE de 16 núcleos, versión 208.17). El autor no documenta pruebas en otras variantes de chip.
- Compatibilidad declarada: iOS 18 o superior y macOS 15 o superior, con formato `mlprogram`.
- Dispositivos móviles objetivo: iPhone 16 Plus e iPhone Air; el DiT de Kandinsky se ejecuta en streaming con menos de 700 MiB de RAM pico.
- VRAM: no aplica en el sentido tradicional; el consumo es de memoria unificada. El DiT de 4,0B se sirve por chunks de 10 bloques para no exceder el presupuesto de RAM móvil.
- GPU: no necesaria para la inferencia (todo va a ANE); la GPU del M4 Pro se usa solo como línea base comparativa.
- Opciones de despliegue: CoreML en apps nativas iOS/macOS; ports complementarios en formato `.aimodel` (Apple Core AI) en `typealias/Imagio-CoreAI`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: BEN3 entre 645 y 684 ms por imagen de 1024×1024; FLUX.2-small-decoder a 11,8 FPS en 512×512; decodificación de 1024×1024 en unos 338 ms; DiT de Kandinsky con compilación de unos 34 s por chunk.
- Consumo: BEN3 entre 45 y 106 mJ de GPU por inferencia; decodificador FLUX.2-small en torno a 7 mJ de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Residencia ANE | Latencia (M4 Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Imagio-CoreML (BEN3 FP16) | no disponible | no aplica | 100,0 % | 683,8 ms (1024×1024) | Apache 2.0 | Hugging Face |
| Imagio-CoreML (Kandinsky DiT) | 4,0B | no aplica | 100,0 % | 1,25× más rápido que GPU M4 Pro | Apache 2.0 | Hugging Face |
| BEN3 original (upstream) | no disponible | no aplica | no aplica (PyTorch) | no disponible | no disponible | no disponible |
| Kandinsky ImageSR 2.0 original | 4,0B | no aplica | no aplica (PyTorch) | no disponible | no disponible | no disponible |
| FLUX.2-small-decoder original | 28M | no aplica | no aplica (PyTorch/GPU) | 204,8 ms (512×512, GPU M4 Pro) | no disponible | Hugging Face (black-forest-labs) |

No se dispone de datos de benchmarks comparables publicados para los modelos upstream en la información proporcionada; la comparación se limita a latencia y consumo medidos por el autor frente a la GPU del mismo chip.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts conversacionales y no soporta tool calling ni agentes.
- Los resultados de rendimiento y calidad proceden de un único entorno (Apple M4 Pro `h16g`, ANE v208.17) y de 45 imágenes; no hay validación en otros chips (M1, M2, M3, A17, A18) ni en otras versiones de CoreML.
- La cuantización W8A8 completa colapsa la calidad en BEN3 (4,66 dB, 0,28 de IoU); solo las variantes quirúrgicas son utilizables, y la variante `w8vit` baja a 45,37 dB y 0,9590 de Boundary IoU, lo que puede ser insuficiente en aplicaciones de recorte fino.
- El DiT de Kandinsky requiere streaming por chunks en móvil; la latencia total depende del número de chunks y de la compilación en el dispositivo (unos 34 s por chunk).
- El proyecto depende de bugs y comportamientos específicos del compilador de CoreML y del firmware de la ANE; actualizaciones de iOS o macOS podrían alterar la residencia o el rendimiento.
- No se documentan sesgos, ya que los modelos subyacentes son de visión; aun así, BEN3 puede heredar sesgos de DINOv3 en la segmentación de personas o productos, y el autor no publica una evaluación de sesgos.
- Riesgo de alucinación: no aplica en el sentido de texto, pero el DiT de superresolución puede generar detalles plausibles no presentes en la imagen original; el autor no cuantifica este riesgo.
- Licencia Apache 2.0 para los ports, pero los pesos subyacentes (BEN3, FLUX.1-schnell, FLUX.2-small-decoder, Kandinsky ImageSR 2.0) tienen sus propias licencias, que el autor no detalla; conviene verificar cada una antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin revisión independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/Imagio-CoreML
- Ports complementarios Apple Core AI (`.aimodel`): https://huggingface.co/typealias/Imagio-CoreAI
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
