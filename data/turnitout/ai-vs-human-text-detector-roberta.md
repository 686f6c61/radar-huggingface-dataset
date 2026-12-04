# Turnitout/ai-vs-human-text-detector-roberta

## Resumen

El modelo `Turnitout/ai-vs-human-text-detector-roberta` es un clasificador binario de texto obtenido mediante fine-tuning de `roberta-base` sobre una tarea de deteccion de texto generado por inteligencia artificial frente a texto escrito por humanos. Lo publica el usuario Turnitout en Hugging Face y su proposito es servir como componente de moderacion, filtrado o auditoria de contenido en pipelines donde interese etiquetar la procedencia de un fragmento de texto.

Arquitectura transformer encoder de tipo RoBERTa, con 124,6 millones de parametros totales y una ventana de contexto heredada de `roberta-base` (512 tokens posicionales). Se distribuye en formato safetensors y ONNX, con licencia MIT, lo que facilita su integracion tanto en entornos Python basados en Transformers como en runtimes de inferencia optimizados tipo ONNX Runtime.

Es relevante por su tamano reducido, que permite ejecutarlo en CPU o en GPUs de consumo con latencia baja, y por su licencia permisiva para uso comercial. Ahora bien, se trata de un modelo con cero descargas y un unico like en el momento de la consulta, sin resultados de benchmarks publicados, por lo que debe evaluarse con cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base), clasificacion binaria |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de roberta-base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Etiquetas de salida | 0 = AI-generated, 1 = human-written |
| Tamano del repo | 0,6 GB |
| Modelo base | FacebookAI/roberta-base |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de `roberta-base`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con 124,6 millones de parametros. Sobre ese backbone se anade una cabeza de clasificacion para una tarea binaria: distinguir texto generado por IA (etiqueta 0) de texto humano (etiqueta 1). Al ser un encoder bidireccional, no genera texto: solo puntua secuencias completas, lo que lo hace adecuado para clasificacion por documento o por fragmento.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o data augmentation. Se atribuye el codigo de entrenamiento original y el dataset al repositorio `Taab-cyber/AI-vs-Human-Text-Detector-RoBERTa` (licencia MIT), pero no se aportan cifras de entrenamiento, hiperparametros ni curvas de validacion. No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, algo esperable en un modelo encoder de este tipo.

## Capacidades

- Clasificacion binaria de texto: etiqueta cada fragmento como generado por IA (0) o escrito por humano (1), con una puntuacion de confianza asociada.
- Deteccion de contenido sintetico en ingles: orientado a textos en lengua inglesa segun la etiqueta `language: en`.
- Integracion sencilla via `transformers.pipeline("text-classification")` y via ONNX Runtime.
- Ejecucion en CPU y GPU de consumo por su tamano reducido (124,6 M de parametros).
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, vision ni audio.
- No es un modelo multilingue: fuera del ingles su comportamiento no esta documentado ni validado.
- No incluye modo thinking ni etiquetas think.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar comentarios, resenas o publicaciones para marcar posibles textos generados por IA antes de la revision humana, aprovechando la baja latencia del encoder en CPU.
- Auditoria de trabajos academicos: prefiltrar entregas sospechosas de generacion automatica en ingles para que un revisor humano confirme el caso, usando la puntuacion de confianza como senal auxiliar.
- Control de calidad en pipelines editoriales: etiquetar articulos o descripciones de producto recibidas de terceros y detectar contenido sintetico no declarado antes de publicar.
- Filtrado de datasets de entrenamiento: separar muestras humanas de muestras generadas por IA al construir corpus para otros modelos, con procesamiento por lotes en ONNX Runtime.
- Deteccion de spam y granjas de contenido: marcar textos generados masivamente en foros o marketplaces como primer filtro de un sistema antifraude.
- Investigacion sobre deteccion de IA: servir como linea base ligera y reproducible (licencia MIT) para comparar con detectores mas grandes o especificos de dominio.
- Enriquecimiento de pipelines de analitica de contenido: anadir una etiqueta de procedencia a cada documento indexado para segmentar metricas por origen del texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni comparaciones con otros detectores, y tampoco se aportan curvas de validacion del proceso de fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,5 GB para pesos mas activaciones de una secuencia de 512 tokens; en FP16 aproximadamente 0,25 GB mas activaciones.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con latencias de decenas de milisegundos por fragmento.
- GPUs de datacenter (A100, H100) innecesarias para inferencia; utiles solo para reentrenamiento o evaluacion masiva.
- Opciones de despliegue: Transformers con `pipeline`, ONNX Runtime (el repo incluye pesos ONNX), TorchServe, FastAPI con batching, o integracion en servicios serverless.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.
- Despliegue en llama.cpp, Ollama o vLLM no aplica: son runtimes orientados a modelos generativos, no a clasificadores encoder de este tipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turnitout/ai-vs-human-text-detector-roberta | 124,6 M | 512 tokens (heredado) | Deteccion IA vs humano (binaria) | MIT | Hugging Face, 0 descargas |
| Modelos de deteccion tipo GPTZero / OpenAI detector | no disponible (propietarios) | no disponible | Deteccion IA vs humano | propietaria | API comercial |
| Detectores academicos basados en RoBERTa-large | ~355 M | 512 tokens | Deteccion IA vs humano | variable | Hugging Face / papers |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de precision, recall ni robustez; el modelo tiene cero descargas y un unico like, lo que impide inferir calidad por adopcion.
- Riesgo alto de falsos positivos y negativos: los detectores de texto IA son sensibles al dominio, al estilo y a la longitud del fragmento; textos humanos formales o textos IA editados pueden clasificarse mal.
- Solo ingles: no hay validacion en castellano ni en otros idiomas; su uso fuera del ingles no esta respaldado.
- Limite de contexto de 512 tokens: textos mas largos deben truncarse o dividirse, lo que puede degradar la clasificacion.
- Sesgos desconocidos: la model card no documenta la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos por genero, origen o estilo.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de sobreconfianza en la puntuacion de salida.
- Licencia MIT permisiva para uso comercial, pero sin garantias del autor; conviene verificar la procedencia del dataset de entrenamiento antes de un despliegue en produccion.
- Fecha de creacion y actualizacion en 2026: verificar que el modelo sigue disponible y que no ha sido retirado o reemplazado.
- No sustituye la revision humana en contextos con consecuencias academicas, legales o laborales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turnitout/ai-vs-human-text-detector-roberta
- Demo Space: https://huggingface.co/spaces/Jackk6789/ai-vs-human-text-detector
- Codigo y atribucion del dataset original: https://github.com/Taab-cyber/AI-vs-Human-Text-Detector-RoBERTa
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
