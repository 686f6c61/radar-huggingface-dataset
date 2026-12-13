# Renesas/ResNet50-ONNX

## Resumen

ResNet50-ONNX es una distribución del modelo clásico ResNet50 V1 en formato ONNX FP32, publicada por Renesas Electronics y optimizada para su ejecución sobre la NPU NPX6 del SoC R-Car X5H, orientado a automoción. No es un modelo de lenguaje ni un transformer generativo: es una red convolucional residual de 50 capas para clasificación de imágenes en 1000 clases de ImageNet (ILSVRC2012). Su interés no reside en la arquitectura —ResNet50 es bien conocida desde 2015— sino en el empaquetado y la validación de rendimiento sobre hardware embebido de Renesas.

El repositorio entrega únicamente los pesos en FP32 ONNX (25,63 millones de parámetros, unos 0,1 GB). La conversión a INT8 la realizan automáticamente los runtimes de destino (ONNX Runtime con el Execution Provider propietario de Renesas, o el runtime nativo MWMX) en el momento de la carga, de modo que no se distribuye un fichero cuantizado separado.

Es relevante para equipos que desarrollan percepción visual en plataformas R-Car: la model card documenta latencias medidas en silicio real (3,23–3,74 ms por inferencia, 267–303 fps con un solo núcleo de NPU a 850 MHz) y precisión Top-1 de 81,3 % en FP32 y 73,0 % en INT8 sobre las 50.000 imágenes de validación de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 V1 (CNN residual de 50 capas, convolucional) |
| Parametros totales | 25,63 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 3 × 224 × 224) |
| Tipos de cuantizacion | FP32 en el artefacto distribuido; INT8 automático en carga por el runtime (sin fichero cuantizado separado) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32), fichero `fp32/resnet50_v1_12.onnx` |

## Arquitectura y entrenamiento

ResNet50 es una red neuronal convolucional con conexiones residuales (skip connections) que permite entrenar redes profundas sin degradación del gradiente. Consta de 50 capas con bloques bottleneck y termina en una capa fully-connected de 1000 salidas correspondientes a las clases de ImageNet ILSVRC2012. El modelo original fue entrenado por el equipo de Kaiming He et al. (Microsoft Research) y distribuido a través del ONNX Model Zoo como `resnet50-v1-12`, que es el modelo base declarado en esta ficha.

Renesas no ha reentrenado ni ajustado el modelo: los pesos son los de referencia del ONNX Model Zoo v1.12. La aportación del repositorio es la validación del grafo ONNX sobre la NPU NPX6-48K del R-Car X5H, incluyendo el particionado del grafo (126 nodos totales, 125 ejecutados en NPU y 1 en CPU con nodos Q/DQ insertados, es decir, 99,2 % de cobertura en NPU). No hay datos publicados sobre composición del dataset de entrenamiento más allá de ImageNet, ni sobre RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet (etiquetas estándar ILSVRC2012).
- Extracción de features visuales a partir de las activaciones intermedias (útil como backbone para tareas downstream, aunque el repo no documenta este uso).
- Inferencia de baja latencia sobre NPU embebida: 3,23 ms (MWMX) y 3,743 ms (ORT) por imagen a 850 MHz con un núcleo.
- Escalado a 12 núcleos de NPU en ORT: 2,957 ms de latencia y 338,2 fps, con la advertencia de que en modelos pequeños el overhead de CPU limita la ganancia.
- Ejecución INT8 automática sin paso de cuantización manual por parte del usuario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- No dispone de capacidades multilingües ni de modo thinking.

## Casos de uso

- Clasificación de escenas en sistemas de asistencia a la conducción: el modelo puede etiquetar el entorno (carretera, urbano, señalización) a partir del flujo de cámara, con 3,7 ms por frame en un solo núcleo de NPU, lo que deja margen dentro del presupuesto de 30-60 fps típico de un pipeline ADAS.
- Preprocesado visual en cabinas inteligentes: detección de objetos y contextos para activar políticas de seguridad (por ejemplo, clasificación de ocupación o entorno) ejecutándose en la NPU sin cargar la CPU del SoC.
- Backbone de features para modelos downstream en producción embebida: congelar las capas convolucionales y añadir una cabeza ligera para tareas específicas de dominio (detección de defectos, clasificación de material), aprovechando que el grafo ya está validado para NPX6.
- Inspección visual industrial en el borde: clasificación de piezas o defectos en línea de producción con 267-303 fps por núcleo, suficiente para cadenas de alta cadencia sin enviar imágenes a la nube.
- Filtrado y triaje previo en cámaras conectadas: descartar frames irrelevantes en el dispositivo antes de transmitir, reduciendo ancho de banda y coste de almacenamiento.
- Validación de pipelines de despliegue NPU: servir como modelo de referencia para verificar que el toolchain (ORT + EP de Renesas o MWMX) y el particionado del grafo funcionan correctamente antes de portar modelos propios más complejos.
- Benchmarking de hardware R-Car X5H: comparar latencia y precisión entre configuraciones de núcleos (1 vs 12) y runtimes (ORT vs MWMX) con cifras medidas en silicio real.

## Benchmarks y rendimiento

Datos medidos en hardware físico R-Car X5H (1 NPU, 1 núcleo AI, 850 MHz, batch 1, entrada 3 × 224 × 224), salvo donde se indique estimación:

| Runtime | Precisión | Latencia (ms) | Throughput (fps) | Tipo |
|---|---|---|---|---|
| ORT Custom NPU EP | INT8 (auto) | 3,743 | 267,2 | Medido |
| MWMX Runtime | INT8 (auto) | 3,23 | 303,0 | Medido |
| PPA Estimator | INT8 | 5,9 | — | Estimado (1066 MHz) |
| MWMX Runtime (2026-09-16) | INT8 (auto) | 3,36 | 297,4 | Medido |
| ORT Renesas EP v2.1.0, 12 núcleos | INT8 (auto) | 2,957 | 338,2 | Medido |

Precisión sobre ImageNet ILSVRC2012 validación (50.000 imágenes):

| Runtime / precisión | Top-1 | Top-5 | Notas |
|---|---|---|---|
| FP32 referencia | 81,3 % | 93,9 % | Ejecución FP32 nativa en ORT |
| ORT Custom NPU EP (INT8) | 73,0 % | 94,0 % | Auto-cast INT8, ejecución en NPU |
| MWMX Runtime (INT8) | — | — | No medido todavía |

Particionado del grafo en ORT v2.1.0: 126 nodos totales, 125 en NPU (99,2 %) y 1 en CPU (0,8 %, con nodos Q/DQ insertados). En la configuración de 12 núcleos, el tiempo de NPU baja a 1,768 ms pero el 40,2 % del tiempo total se va en CPU y overhead.

## Requisitos de hardware

- No requiere VRAM de GPU: está diseñado para ejecutarse en la NPU NPX6-48K integrada en el SoC R-Car X5H.
- Hardware imprescindible: placa Renesas R-Car X5H con NPU NPX6.
- Software: ONNX Runtime con el Renesas NPU Custom Execution Provider, o bien el paquete Renesas MWMX Runtime; además de la CLI de Hugging Face para descargar los pesos.
- No se documenta ejecución en GPU de consumo (RTX 4090, etc.) ni en A100/H100; el modelo es ONNX estándar y podría ejecutarse en CPU o GPU vía ONNX Runtime, pero no hay cifras publicadas para esos entornos.
- Despliegue: ORT con EP propietario o MWMX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador convolucional).
- Latencia y throughput medidos: 3,23-3,743 ms y 267-303 fps con un núcleo; 2,957 ms y 338,2 fps con 12 núcleos.
- Descarga: `hf download Renesas/ResNet50-ONNX --repo-type=model --include "fp32/*"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/ResNet50-ONNX (este) | 25,63 M | 3 × 224 × 224 | 81,3 % FP32 / 73,0 % INT8 NPU | Apache 2.0 | Hugging Face, optimizado para NPX6 |
| onnxmodelzoo/resnet50-v1-12 | 25,63 M | 3 × 224 × 224 | 81,3 % (referencia) | Apache 2.0 | ONNX Model Zoo / Hugging Face |
| ResNet50 estándar (torchvision, timm) | 25,6 M | 3 × 224 × 224 | ~76-80 % según receta | BSD / Apache 2.0 | Múltiples repositorios |

No se dispone de datos de benchmarks de alternativas comparables ejecutadas sobre la misma NPU NPX6, por lo que la comparación de latencia con otros modelos en ese hardware no está disponible.

## Limitaciones y advertencias

- Solo clasifica las 1000 clases de ImageNet; no genera texto, no razona y no soporta instrucciones.
- La cuantización INT8 automática degrada la precisión Top-1 en 8,3 puntos (de 81,3 % a 73,0 %); conviene validar el impacto en el dominio concreto antes de producción.
- El modelo no ha sido reentrenado ni ajustado por Renesas: hereda los sesgos y limitaciones del ResNet50 original de ImageNet (clases desequilibradas, sesgos culturales y de representación visual).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no hay calibración documentada.
- Dependencia de hardware propietario: el rendimiento documentado solo aplica a R-Car X5H con NPX6; en otros entornos las cifras no están publicadas.
- La precisión INT8 con el runtime MWMX no se ha medido todavía (aparece como "not yet measured" en la model card).
- El rendimiento con 12 núcleos no escala linealmente: el overhead de CPU y el particionado limitan la ganancia (40,2 % del tiempo en CPU con 12 núcleos).
- Licencia Apache 2.0 permite uso comercial, pero el runtime y el EP de Renesas son componentes separados con sus propias condiciones, no cubiertas por la licencia del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de validación de plataforma más que un modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Renesas/ResNet50-ONNX
- Modelo base: https://huggingface.co/onnxmodelzoo/resnet50-v1-12
- ONNX Model Zoo (repositorio): https://github.com/onnx/models
- Renesas Electronics (sitio corporativo): https://www.renesas.com/en
- Renesas, página de productos: https://www.renesas.com/en/products
- Renesas, acerca de la compañía: https://www.renesas.com/en/about
- Wikipedia, Renesas Electronics: https://en.wikipedia.org/wiki/Renesas_Electronics
