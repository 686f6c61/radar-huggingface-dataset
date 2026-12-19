# Tamarillo/ai-image-forensics-guard-small

## Resumen

Tamarillo/ai-image-forensics-guard-small (v3) es un clasificador binario de imagenes disenado para forense digital: distingue imagenes generadas por IA ("artificial") de fotografias reales ("human"). Lo desarrolla Tamarillo y se construye sobre el backbone SigLIP2-Base (google/siglip2-base-patch16-224), con 92,9 millones de parametros y entrada fija de 224x224 RGB. Su pipeline es `image-classification` y se expone como un `SiglipForImageClassification` estandar, sin necesidad de `trust_remote_code`.

La relevancia del modelo radica en su enfoque de evaluacion estricta fuera de distribucion (OOD): se entrena con descomposicion ortogonal de subespacios SVD (metodo *Effort*, ICML 2025) y destilacion de caracteristicas desde un teacher SigLIP2-Large-384 de 316,3M. Con solo 92,9M de parametros alcanza un EER medio del 18,69% en cuatro suites OOD externas, superando a modelos mas grandes como haywoodsloan-195m (20,06%) o Ateeqq (23,23%). Es un modelo pequeno, rapido y con licencia Apache-2.0, pensado para despliegue en produccion y en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SiglipForImageClassification (transformer de vision SigLIP2) |
| Parametros totales | 92.885.762 (92,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de imagen, entrada 224x224 RGB) |
| Tipos de cuantizacion | FP16 ONNX (171,8 MB); INT8 dinamico no publicado por deriva de paridad |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del backbone `google/siglip2-base-patch16-224`, un transformer de vision con patch size 16 y resolucion de entrada 224x224. Sobre el se aplica el metodo *Effort* Orthogonal SVD Subspace Decomposition (ICML 2025) con `keep_ratio=0.80`, fusionado sin coste adicional en el `SiglipForImageClassification` estandar. El entrenamiento combina destilacion de conocimiento de caracteristicas (1.024 dimensiones en la capa penultima) y destilacion de logits desde un teacher SigLIP2-Large-384 de 316,3M de parametros, tambien entrenado con *Effort*-SVD.

Los datos de entrenamiento provienen de dos conjuntos abiertos del propio autor: `Tamarillo/ai-image-forensics-bfree-2026` y `Tamarillo/dit-image-forensics-2026`. La evaluacion se realiza sobre suites deduplicadas por SHA256 exacto. No se especifica en la informacion disponible el numero total de tokens ni la composicion detallada del dataset, ni si hubo RLHF o DPO (no aplica en clasificacion de imagen).

## Capacidades

- Clasificacion binaria de imagenes: etiquetas `0: artificial` y `1: human`.
- Deteccion de imagenes generadas por IA (deepfake y sinteticas) en resolucion 224x224 RGB.
- Inferencia zero-shot sobre generadores no vistos durante el entrenamiento (evaluacion OOD estricta).
- Robustez frente a recompresion social (redimensionado bilineal a 512px, JPEG Q45, WebP Q55).
- Compatible con el pipeline `image-classification` de Transformers y con endpoints de Hugging Face.
- Exportacion ONNX FP16 con paridad verificada sobre 64 muestras.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni multilingues.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar imagenes subidas por usuarios para marcar posibles sinteticas antes de su publicacion, usando la salida binaria del modelo con umbral ajustable segun la tasa de falsos positivos tolerable.
- Verificacion periodistica: comprobar la autenticidad de imagenes virales antes de publicarlas, aprovechando su buen rendimiento en el conjunto OpenFake Reddit (EER 23,00%) y en imagenes recompresadas por redes sociales (EER 20,46%).
- Deteccion de fraude documental: filtrar imagenes adjuntas en procesos KYC o reclamaciones de seguros para detectar manipulaciones generativas, con el modelo ejecutandose en CPU o GPU de gama baja.
- Pipelines de confianza y seguridad (guardrails): integrar el detector como primera capa de un sistema de moderacion multimodal, dado que el SDK `tamarillo-guardrails` y los demos en navegador ya existen.
- Analisis forense en navegador: desplegar la variante ONNX FP16 (171,8 MB) en el cliente para clasificar imagenes localmente sin enviar datos a servidores, gracias a la paridad verificada y a la latencia de 97,3 ms en CPU de 4 hilos.
- Investigacion en deteccion de IA: usar el modelo como baseline reproducible y ligero en estudios comparativos de generadores, ya que el autor publica los conjuntos de evaluacion y los resultados detallados.
- Clasificacion por lotes en servidores: procesar grandes volumenes de imagenes con el modelo en FP16 sobre GPU, aprovechando su tamano reducido (92,9M) para alta concurrencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] | Mean EER (menor es mejor) | 0,18691 |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,88485 |
| OOD OpenFake Core | EER | 0,22400 |
| OOD OpenFake Reddit | EER | 0,23000 |
| OOD Synthbuster | EER | 0,08900 |
| OOD Social-Recompressed | EER | 0,20464 |
| Held-Out CommFor-Eval (86+ generadores) | EER | 0,16500 |

Comparaciones declaradas por el autor en la model card: v3 mejora en 4,10 puntos porcentuales el EER 4Z respecto a la v2 (22,79%) con el mismo tamano y resolucion; supera a haywoodsloan-195m (20,06%) y a Ateeqq (23,23%). El autor reconoce que queda por detras de haywoodsloan (13,15%) y Ateeqq (17,05%) en OpenFake Core limpio, y que rinde peor en el generador no visto flux.2-klein-9b (AUC 0,644).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en FP16 (pesos de 171,8 MB) mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien funciona en CPU (97,3 ms por imagen en FP32 con 4 hilos).
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: Transformers (pipeline `image-classification`), ONNX Runtime (FP16), endpoints de Hugging Face; el autor ofrece demos en navegador via ONNX/WASM para la variante tiny.
- Latencia y throughput estimados: 97,3 ms por imagen en CPU de 4 hilos (FP32); no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER 4Z | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-small (v3) | 92,9M | 224x224 | 18,69% | Apache-2.0 | Hugging Face |
| Tamarillo/ai-image-forensics-guard-base | 316,3M | no disponible | 18,19% | Apache-2.0 | Hugging Face |
| Tamarillo/ai-image-forensics-guard-tiny | 21,8M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| haywoodsloan-195m | 195M | no disponible | 20,06% | no disponible | Hugging Face |
| Ateeqq | no disponible | no disponible | 23,23% | no disponible | Hugging Face |

Los datos de haywoodsloan-195m y Ateeqq provienen de las comparaciones declaradas por el autor en la model card; no se dispone de verificacion independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; el EER del 18,69% implica una tasa de error considerable en escenarios OOD.
- Rendimiento desigual segun generador: el autor reconoce dificultades en generadores no vistos como flux.2-klein-9b (AUC 0,644) y un rendimiento inferior a competidores en OpenFake Core limpio (EER 22,40%).
- Posible solapamiento perceptual: aunque la deduplicacion SHA256 elimina duplicados exactos, el autor advierte que no puede descartarse al 100% la existencia de near-duplicates perceptuales o recomprimidos entre corpus web.
- Cuantizacion INT8 dinamica en ONNX no publicada por deriva de paridad; solo se garantiza FP16.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- Caveat de produccion: los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente; conviene validar sobre datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Backbone base: https://huggingface.co/google/siglip2-base-patch16-224
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
