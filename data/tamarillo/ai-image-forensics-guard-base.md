# Tamarillo/ai-image-forensics-guard-base

## Resumen

Tamarillo/ai-image-forensics-guard-base (v3) es un clasificador de imagenes disenado para la deteccion forense de imagenes generadas por IA y deepfakes. Lo desarrolla Tamarillo y se construye sobre el backbone `google/siglip2-large-patch16-384`, con 316,3 millones de parametros y una entrada RGB de 384x384 pixeles. Su tarea es binaria: clasificar una imagen como `artificial` (generada por IA) o `human` (fotografia real).

El modelo destaca por su enfoque de entrenamiento basado en la descomposicion ortogonal de subespacios SVD de Effort (ICML 2025), que congela el 85 % de las componentes singulares semanticas de las proyecciones de atencion y reincorpora el subespacio residual de falsificacion como capas `nn.Linear` estandar, sin sobrecoste en inferencia. Se distribuye bajo licencia Apache-2.0, con pesos en safetensors y ONNX (FP32 y FP16), y es compatible con `SiglipForImageClassification` sin necesidad de `trust_remote_code`.

Su relevancia actual radica en que ofrece deteccion zero-shot fuera de distribucion con un EER medio del 18,19 % en un conjunto de cuatro suites externas y un AUC de 0,890, compitiendo con detectores mas ligeros y con modelos de terceros en escenarios de imagenes recomprimidas y redes sociales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SiglipForImageClassification (transformer de vision SigLIP2 con cabeza de clasificacion binaria) |
| Parametros totales | 316.285.954 (316,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada 384x384 RGB) |
| Tipos de cuantizacion | FP32 y FP16 en ONNX (607,9 MB en FP16); safetensors en el repo |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo parte del backbone `google/siglip2-large-patch16-384`, un encoder de vision SigLIP2 con parches de 16x16 y resolucion de entrada de 384x384, al que se anade una cabeza de clasificacion binaria con etiquetas `0: artificial` y `1: human`. La innovacion principal es el metodo de entrenamiento Effort-SVD (ICML 2025): se descompone en valores singulares cada proyeccion de atencion del encoder, se congelan las componentes singulares de mayor rango que capturan semantica generica (con `keep_ratio=0.85`) y se entrena exclusivamente el subespacio ortogonal residual, orientado a las trazas de falsificacion. Al finalizar, ese subespacio se fusiona de vuelta en capas `nn.Linear` convencionales, de modo que la inferencia no requiere operaciones adicionales.

Los datos de entrenamiento provienen de los conjuntos abiertos `Tamarillo/ai-image-forensics-bfree-2026` y `Tamarillo/dit-image-forensics-2026`, orientados a forense de imagenes generadas por modelos de difusion. La evaluacion se realiza sobre suites externas con deduplicacion exacta por SHA256, aunque el autor advierte que no puede descartarse por completo la presencia de near-duplicates perceptuales o recomprimidos en fotografias reales extraidas de la web. No se detalla en la informacion disponible el numero exacto de tokens, imagenes ni el uso de RLHF/DPO, que no aplican a un clasificador de vision.

## Capacidades

- Clasificacion binaria de imagenes en `artificial` frente a `human` con una unica pasada de inferencia.
- Deteccion zero-shot fuera de distribucion de imagenes generadas por modelos de difusion no vistos durante el entrenamiento.
- Deteccion de imagenes recomprimidas y procedentes de redes sociales (suite Social-Recompressed).
- Robustez en conjuntos cientificos y de benchmark como Synthbuster y CommFor-Eval.
- Compatibilidad directa con `transformers` (`SiglipForImageClassification`, sin `trust_remote_code`).
- Exportacion ONNX FP32 y FP16 con paridad verificada sobre 64 muestras, apta para despliegue en CPU y entornos con recursos limitados.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni multimodalidad texto-imagen; es exclusivamente un detector de imagenes.

## Casos de uso

- Moderacion de contenido en plataformas: filtrar imagenes sinteticas antes de publicacion usando el clasificador en un pipeline de ingesta; el modelo ofrece un EER del 11,65 % en CommFor-Eval con mas de 86 generadores, adecuado como primera capa de triaje.
- Verificacion periodistica: comprobar la autenticidad de imagenes recibidas por redacciones, especialmente en escenarios de recomprimido y redistribucion en redes sociales, donde el modelo mantiene un EER del 20,7 %.
- Deteccion de deepfakes en imagenes de perfil: analizar avatares y fotos de usuario en servicios de confianza o KYC, aprovechando la etiqueta binaria directa y la salida de logits para umbralizar segun el riesgo.
- Forense digital en investigacion: peritaje de material grafico en casos de fraude documental o desinformacion, con la ventaja de ser un modelo abierto y auditable bajo Apache-2.0.
- Integracion en navegador o cliente ligero: la variante ONNX FP16 (607,9 MB) permite despliegue en servidor CPU; para navegador el autor recomienda sus hermanos `small` (92,9 M) o `tiny` (21,8 M).
- Monitorizacion de mercados o marketplaces: detectar imagenes de producto generadas por IA en catalogos, con la ventaja de que el modelo generaliza a generadores 2025-2026 no vistos en entrenamiento.
- Auditoria de datasets: etiquetar automaticamente grandes volumenes de imagenes para limpiar corpus de entrenamiento antes de reutilizarlos en otros proyectos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros):

| Tarea / Suite | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] Mean | EER (menor es mejor) | 0,18185 (18,19 %) |
| 4-Suite External OOD [4Z] Mean | ROC-AUC | 0,88991 |
| OOD OpenFake Core | EER | 0,224 |
| OOD OpenFake Reddit | EER | 0,21562 |
| OOD Synthbuster | EER | 0,0805 |
| OOD Social-Recompressed | EER | 0,20729 |
| Held-Out CommFor-Eval (86+ generadores) | EER | 0,1165 |

Segun la model card, el modelo ocupa el primer puesto global entre 10 modelos comparados en el EER medio de 4 suites OOD, con 18,19 % frente al 19,34 % de la version v2 del mismo modelo, 20,06 % de `haywoodsloan-195m` y 23,23 % de `Ateeqq`. En Synthbuster obtiene el mejor EER (8,05 %) y en Shuttle-3 2026 reporta 0,00 %. En OpenFake Core, sin embargo, queda por detras de `haywoodsloan` (13,15 %) y `Ateeqq` (17,05 %).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 y 0,65 GB en FP16 para los pesos, mas el overhead de activaciones para entradas 384x384 (no se publica una cifra exacta).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En CPU, el autor reporta 1151 ms por imagen en FP16 ONNX.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` (via `SiglipForImageClassification`), ONNX Runtime (FP32 y FP16), y despliegue en endpoints compatibles del Hub. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque el modelo no es de lenguaje.
- Latencia y throughput: 1151 ms por imagen en CPU segun el autor; no se publican cifras de latencia en GPU. Para presupuestos de CPU ajustados, el autor recomienda `Tamarillo/ai-image-forensics-guard-small` (97,3 ms en CPU, 18,69 % 4Z EER) o `tiny` (21,8 M, 43,9 MB FP16 para navegador).

## Comparativa con modelos similares

| Modelo | Parametros | 4Z EER | OpenFake Core EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-base (v3) | 316,3 M | 18,19 % | 22,40 % | Apache-2.0 | Hugging Face |
| Tamarillo/ai-image-forensics-guard-small (v3) | 92,9 M | 18,69 % | no disponible | Apache-2.0 | Hugging Face |
| Tamarillo/ai-image-forensics-guard-base (v2) | 93,2 M | 19,34 % | no disponible | Apache-2.0 | Hugging Face (revision `c1b8ba5d`) |
| haywoodsloan-195m | 195 M (aprox.) | 20,06 % | 13,15 % | no disponible | no disponible |
| Ateeqq | no disponible | 23,23 % | 17,05 % | no disponible | no disponible |

Los datos de comparativa proceden de la propia model card del autor. El modelo base v3 mejora en EER medio a todas las alternativas citadas, pero pierde frente a `haywoodsloan-195m` y `Ateeqq` en OpenFake Core, lo que sugiere un sesgo hacia la deteccion de imagenes recomprimidas y de redes sociales en lugar de generadores limpios de alta fidelidad.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo rinde peor en imagenes limpias de generadores frontera (OpenFake Core, 22,40 % EER) que en imagenes recomprimidas o de redes sociales; el autor reconoce dificultades especificas con `flux.2-klein-9b` (AUC 0,570).
- Riesgo de alucinacion: no aplica en sentido generativo, pero existe riesgo de falsos positivos y falsos negativos; con EER en torno al 18-22 % en varios escenarios, no debe usarse como unica fuente de decision en contextos de alta criticidad.
- Limitaciones de contexto o idioma: el modelo es exclusivamente de vision y no procesa texto; no se especifican idiomas porque no aplica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; conviene revisar la nota del autor sobre near-duplicates perceptuales en los datos de evaluacion.
- Caveat para produccion: la evaluacion la declara el propio autor y figura como no verificada; el conjunto de pruebas puede contener near-duplicates perceptuales con el corpus de entrenamiento, por lo que las cifras reales en produccion pueden diferir.
- El modelo tiene 316,3 M de parametros y 1151 ms por imagen en CPU; para despliegues de alto throughput o en navegador, el autor recomienda explicitamente las variantes `small` o `tiny`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
- Dataset de entrenamiento 1: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset de entrenamiento 2: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal de forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Variante ligera: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Variante minima: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Paper de referencia del metodo Effort-SVD (ICML 2025): no disponible en la informacion proporcionada.
