# tayyab995/surfaceguard-weights

## Resumen

SurfaceGuard AI es un conjunto de pesos entrenados para segmentacion pixel a pixel de defectos en superficies de acero industrial. Lo desarrolla Mohammad Tayyab (usuario `tayyab995`, estudiante del BS in Data Science del IIT Madras) y se publica bajo licencia MIT en Hugging Face. El modelo resuelve un problema de inspeccion visual automatizada: detectar y localizar cuatro clases de defectos (`defect_a` a `defect_d`) en tiras de acero de 128 × 800 pixeles, una tarea tipica de control de calidad en lineas de produccion siderurgica.

El repositorio contiene tres checkpoints de arquitecturas distintas: un `smp.Unet` con encoder EfficientNet-B4 (20,2 M de parametros), un `smp.Unet` con encoder SegFormer MiT-B3 (47,3 M de parametros) y una U-Net escrita desde cero (7,8 M de parametros) como linea base. Los dos primeros se combinan en un ensamble con pesos 0,305 y 0,695 respectivamente, con test-time augmentation (identidad, flip horizontal y flip vertical) y filtrado posterior por clase.

Es relevante ahora porque ofrece un pipeline completo y reproducible (codigo en GitHub, demo en Streamlit, pesos abiertos con licencia permisiva) para un caso de uso industrial concreto, con un resultado publicado de 0,73275 en la competicion de Kaggle `industrial-surface-defect-detection` (puesto 83 de 1.429 participantes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de dos `smp.Unet` (encoders EfficientNet-B4 y SegFormer MiT-B3) mas una U-Net custom |
| Parametros totales | 20,2 M (B4) + 47,3 M (MiT-B3) + 7,8 M (scratch); el ensamble activo suma 67,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 128 × 800 pixeles, 1 canal) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `state_dict`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de segmentacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, diccionario con `model`, `epoch`, `name`, `ema`, `aug2`) |
| Tamano del repositorio | 0,3 GB |
| Entrada | Imagen de 1 canal, 128 × 800 pixeles, normalizada como `(x/255 - 0.5)/0.5` |
| Salidas | 4 clases de mascara de segmentacion + cabeza de presencia de 4 clases |

## Arquitectura y entrenamiento

Los dos miembros principales del ensamble son U-Nets de la libreria `segmentation_models_pytorch` (`smp.Unet`) con encoders preentrenados distintos: EfficientNet-B4 y SegFormer MiT-B3. Ambos reciben imagenes de un solo canal (escala de grises) de 128 × 800 pixeles y producen dos cabezas: una mascara de segmentacion con cuatro clases de defecto y una cabeza de presencia de cuatro clases. El tercer checkpoint es una U-Net escrita desde cero con 7,8 M de parametros, pensada como linea base y opcion de demostracion.

El entrenamiento se realizo sobre el dataset de Kaggle `industrial-surface-defect-detection`. La inferencia combina test-time augmentation (predicciones con imagen original, flip horizontal y flip vertical promediadas), mezcla ponderada de los dos modelos (0,305 para B4 y 0,695 para MiT-B3) y un filtrado por clase con umbral, compuerta (`gate`) y area minima (`min_area`). No se especifican en la model card el numero de tokens, el numero de epocas, la composicion exacta del dataset ni si se emplearon tecnicas de ajuste fino adicionales mas alla del entrenamiento supervisado con metrica Dice.

## Capacidades

- Segmentacion semantica pixel a pixel de defectos superficiales en imagenes de acero de 128 × 800 pixeles.
- Clasificacion de cuatro clases de defecto (`defect_a`, `defect_b`, `defect_c`, `defect_d`) mediante mascara y cabeza de presencia.
- Deteccion de presencia de defecto por clase, util para alertas binarias en linea de produccion.
- Inferencia con test-time augmentation (identidad, flip horizontal, flip vertical) para reducir varianza.
- Filtrado post-proceso por umbral, compuerta y area minima para eliminar falsos positivos de pequeno tamano.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Inspeccion en linea de tiras de acero: el modelo procesa imagenes de 128 × 800 pixeles capturadas por camaras lineales en la salida de laminacion y devuelve mascaras de defecto por clase, permitiendo descartar o marcar bobinas en tiempo real.
- Control de calidad automatizado en planta: la cabeza de presencia de cuatro clases permite generar alertas binarias por tipo de defecto sin necesidad de post-procesar la mascara completa, integrable en sistemas SCADA o MES.
- Clasificacion y trazabilidad de defectos: al separar `defect_a` a `defect_d`, el operador puede asociar cada defecto a una causa probable (rodillos, tension, inclusiones) y registrar estadisticas por turno.
- Demo interactiva para validacion con clientes: el repositorio incluye una app Streamlit publica que permite subir imagenes y visualizar la mascara predicha, util para presentar el sistema antes de desplegarlo en planta.
- Punto de partida para fine-tuning en otros materiales: al estar bajo licencia MIT y con codigo abierto, se puede reentrenar la U-Net o los encoders sobre datasets propios de defectos en aluminio, vidrio o tejidos.
- Investigacion academica en segmentacion industrial: los tres checkpoints (incluida la U-Net desde cero de 7,8 M) sirven como lineas base comparables para experimentos de segmentacion con pocos datos.
- Integracion en pipelines de vision con PyTorch: los pesos son `state_dict` estandar cargables con `torch.load` y `build_model`, lo que facilita su inclusion en servicios de inferencia existentes basados en PyTorch.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Kaggle `industrial-surface-defect-detection` (score publico) | 0,73275 |
| Ranking en la competicion | 83 / 1.429 |
| Validacion out-of-fit del blend entrenado solo con train | 0,7699 |
| Metrica declarada en la model card | Dice |

No se han publicado resultados desglosados por clase ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el miembro mayor (MiT-B3, 47,3 M de parametros) ocupa aproximadamente 190 MB en FP32; el ensamble completo con B4 y MiT-B3 ronda los 270 MB de pesos, mas activaciones de una imagen de 128 × 800, por lo que cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GTX 1650 pueden ejecutar la inferencia. Para despliegue en servidor, A100 o H100 no son necesarias pero permitirian alto throughput por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (unico formato publicado), exportacion manual a ONNX o TorchScript para servir con Triton o similar; no hay versiones GGUF, Ollama ni vLLM porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 67,5 M de parametros y entrada de 128 × 800 se espera latencia de milisegundos por imagen en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard AI (ensamble B4 + MiT-B3) | 67,5 M (suma) | Imagen 128 × 800, 1 canal | 0,73275 en Kaggle; 0,7699 en validacion out-of-fit | MIT | Pesos en Hugging Face, codigo en GitHub |
| U-Net clasica (Ronneberger et al.) | ~7-30 M segun variante | Imagen variable | no disponible | MIT / BSD | Multiples implementaciones abiertas |
| EfficientNet-B4 + decoder (smp.Unet) | 20,2 M | Imagen variable | Miembro del ensamble, peso 0,305 | MIT (smp) | Disponible via `segmentation_models_pytorch` |
| SegFormer MiT-B3 + decoder (smp.Unet) | 47,3 M | Imagen variable | Miembro del ensamble, peso 0,695 | MIT (smp) | Disponible via `segmentation_models_pytorch` |

No se dispone de comparativas publicadas frente a otros modelos especificos de deteccion de defectos industriales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para tiras de acero de 128 × 800 pixeles y un canal; no se garantiza su generalizacion a otras resoluciones, materiales o condiciones de iluminacion sin reentrenamiento.
- No hay informacion sobre sesgos del dataset ni sobre la distribucion de clases de defecto, lo que impide evaluar el equilibrio de rendimiento entre `defect_a` y `defect_d`.
- Riesgo de alucinacion en el sentido de falsos positivos en texturas de acero que se parezcan a defectos; el pipeline mitiga esto con filtrado por umbral, compuerta y area minima, pero no lo elimina.
- El score de Kaggle (0,73275) y el de validacion out-of-fit (0,7699) no son directamente comparables entre si ni constituyen una evaluacion independiente.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte; el codigo de inferencia vive en un repositorio externo de GitHub que debe revisarse para produccion.
- No se publican pesos en formatos optimizados (ONNX, TensorRT, GGUF), por lo que el despliegue en entornos sin PyTorch requiere conversion manual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se especifican requisitos de version de PyTorch ni de `segmentation_models_pytorch`, lo que puede causar incompatibilidades al cargar los `state_dict`.

## Enlaces

- Hugging Face: https://huggingface.co/tayyab995/surfaceguard-weights
- Repositorio GitHub: https://github.com/23f3000174/surfaceguard-ai
- Demo Streamlit: https://23f3000174-surfaceguard-ai-app-c15lwn.streamlit.app
- Dataset de entrenamiento: `industrial-surface-defect-detection` en Kaggle (referenciado en la model card, sin URL directa en la informacion disponible)
