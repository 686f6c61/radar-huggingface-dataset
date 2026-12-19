# Noor-Khan/noor-vision-v1.0

## Resumen

Noor Vision v1.0 es un Vision Transformer (ViT) de 4.771.082 parámetros entrenado desde cero por Noorullah Zamindar (Noor-Khan) sobre el conjunto de datos CIFAR-10. Forma parte del portfolio de modelos pequenos del autor, junto a Noor Nano v1.0 (10,5M, texto), Noor Mini v1.0 (25,2M, texto) y Noor Wiki v1.0 (25,2M, WikiText-2), y es el primer modelo de vision de la serie.

El modelo resuelve una tarea acotada: clasificacion de imagenes de 32x32 pixeles en 10 clases (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion). No es un modelo de vision general ni un modelo multimodal: no procesa lenguaje natural, no tiene capacidades de generacion de texto ni de instrucciones, y su unico proposito declarado es la clasificacion de imagenes pequenas y el aprendizaje de como se entrena un ViT de extremo a extremo.

Su relevancia es limitada pero clara en el ambito educativo y de prototipado: sirve como referencia reproducible de un pipeline completo de entrenamiento de ViT (arquitectura, hiperparametros, datos y resultados publicados) con una huella de computo minima (unos 50 minutos en una GPU de portatil RTX 5060).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), 6 capas, d_model 256, 8 cabezas, MLP GELU de 1024, patch 4x4, embedding posicional aprendido, token de clase, pre-LayerNorm |
| Parametros totales | 4.771.082 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 32x32 con parches 4x4) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (solo nombres de clase en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer clasico: divide la imagen de 32x32 en parches de 4x4 (64 parches por imagen), los proyecta a un espacio de dimension 256, anade un embedding posicional aprendido y un token de clase, y pasa la secuencia por 6 capas de atencion con 8 cabezas, normalizacion pre-LayerNorm y un MLP con activacion GELU de dimension 1024. La cabeza de clasificacion produce 10 logits, uno por clase de CIFAR-10.

El entrenamiento se realizo desde inicializacion aleatoria (sin preentrenamiento, sin fine-tuning y sin destilacion de otro modelo) sobre CIFAR-10: 45.000 imagenes de entrenamiento, 5.000 de validacion y 10.000 de test. Se uso AdamW con learning rate 3e-3, schedule coseno con 500 pasos de warmup, precision bf16, batch de 256 y 50 epocas (8.800 pasos), completadas en unos 50 minutos (aproximadamente 60 segundos por epoca) en una NVIDIA GeForce RTX 5060 Laptop GPU con 8,55 GB de VRAM bajo Windows 11, Python 3.11.9 y torch 2.15.0+cu132. No se menciona RLHF, DPO ni ninguna tecnica de alineacion; no aplica en un modelo de clasificacion.

## Capacidades

- Clasificacion de imagenes de 32x32 pixeles en 10 clases de CIFAR-10: airplane, automobile, bird, cat, deer, dog, frog, horse, ship y truck.
- Inferencia sobre una sola imagen o sobre lotes (el script de inferencia del proyecto admite `--num-samples` y `--image`).
- Salida de logits/clase predicha en ingles; no genera texto ni descripciones.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: las etiquetas de clase estan solo en ingles.
- Sin modo de razonamiento (thinking), sin vision multimodal, sin audio ni video.
- Sin preentrenamiento ni instruction tuning: es un clasificador puro entrenado desde cero.

## Casos de uso

- Clasificacion rapida de miniaturas 32x32 en prototipos: util para validar un pipeline de datos de imagen en resolucion muy baja antes de invertir en un modelo mayor; el modelo cabe en cualquier GPU y la inferencia es inmediata.
- Educacion y formacion en Vision Transformers: el proyecto publica arquitectura, hiperparametros, curva de entrenamiento y resultados por clase, lo que lo convierte en una referencia reproducible para explicar el entrenamiento de un ViT desde cero en menos de una hora.
- Pruebas de integracion de pipelines PyTorch: al ser un checkpoint pequeno con licencia MIT, sirve como modelo de humo (smoke test) para verificar carga de pesos, preprocesado y servido de un endpoint de clasificacion.
- Benchmark de infraestructura de inferencia: con 4,8M de parametros es adecuado para medir latencia base, throughput y overhead de frameworks (TorchScript, ONNX, etc.) sin que el modelo sea el cuello de botella.
- Clasificacion de recortes de baja resolucion en entornos con recursos muy limitados (CPU, dispositivos embebidos): el modelo ocupa pocos megabytes y puede ejecutarse sin GPU.
- Filtrado preliminar de imagenes en datasets de investigacion: para separar categorias gruesas (vehiculos frente a animales, por ejemplo) en fases tempranas de curación de datos, aceptando la precision limitada del modelo.
- Demostraciones docentes de comparacion de arquitecturas: permite contrastar un ViT pequeno con CNN clasicas sobre CIFAR-10 usando los mismos datos y presupuesto de computo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (entrenamiento del 29 de noviembre de 2026, 50 epocas sobre CIFAR-10):

| Split | Loss | Accuracy |
|---|---|---|
| Validacion | 0.7557 | 0.7534 |
| Test | 0.7547 | 0.7542 |

Evolucion del entrenamiento: train loss de 2,29 a 0,5032; train accuracy de 0,148 a 0,819. Val accuracy en la epoca 1: 0,4072; epoca 8: 0,4566; epoca 48: 0,7508; epoca 50: 0,7534. La linea base aleatoria es del 10 %.

Precision por clase en test:

| Clase | Accuracy |
|---|---|
| airplane | 0.787 |
| automobile | 0.843 |
| bird | 0.659 |
| cat | 0.540 |
| deer | 0.732 |
| dog | 0.697 |
| frog | 0.828 |
| horse | 0.787 |
| ship | 0.849 |
| truck | 0.820 |

La clase mas dificil es cat (0,540), coherente con la confusion esperada entre gato y perro. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan unos pocos megabytes (4,77M de parametros en bf16/fp32) y el pico depende del tamano de lote.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entreno en una NVIDIA GeForce RTX 5060 Laptop GPU con 8,55 GB de VRAM, pero el modelo es sobredimensionado para ese hardware.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 30xx/40xx/50xx, GTX 16xx) e incluso en CPU.
- Opciones de despliegue: el proyecto usa PyTorch y un script `scripts/inference.py` con `--checkpoint`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision). Exportacion a TorchScript/ONNX no esta documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los modelos de la misma familia del autor son:

| Modelo | Parametros | Modalidad | Datos | Licencia |
|---|---|---|---|---|
| Noor Vision v1.0 | 4.771.082 | Vision (clasificacion) | CIFAR-10 | MIT |
| Noor Nano v1.0 | 10,5M | Texto | no disponible | no disponible |
| Noor Mini v1.0 | 25,2M | Texto | no disponible | no disponible |
| Noor Wiki v1.0 | 25,2M | Texto | WikiText-2 | no disponible |

No se han publicado comparativas con ViTs de referencia (por ejemplo, ViT-Tiny o variantes de la literatura) en la informacion disponible.

## Limitaciones y advertencias

- Tamano y datos muy limitados: 4,8M de parametros entrenados solo sobre imagenes CIFAR-10 de 32x32; la precision esta acotada por ambos factores.
- Confusion entre clases similares: el autor advierte explicitamente de confusiones entre cat/dog y automobile/truck (cat obtiene 0,540 en test).
- No es un modelo de vision general: no debe usarse para imagenes de mayor resolucion, deteccion de objetos, segmentacion ni tareas fuera de las 10 clases de CIFAR-10.
- Sin preentrenamiento, sin instruction tuning y sin alineacion de seguridad: no hay garantias de robustez ante entradas fuera de distribucion.
- Solo etiquetas en ingles; el modelo no procesa texto ni instrucciones.
- No debe usarse para decisiones sensibles: el autor lo desaconseja de forma explicita.
- Licencia del modelo MIT, pero los datos de entrenamiento (CIFAR-10) tienen su propia licencia; el autor recomienda consultar la licencia oficial del dataset antes de un uso comercial.
- Riesgo de alucinacion en el sentido habitual no aplica (no genera texto), pero si existe riesgo de clasificacion erronea con alta confianza en imagenes ambiguas o fuera de dominio.
- El repositorio figura con 0,0 GB de tamano y 51 descargas en el momento de la consulta; la disponibilidad de los pesos en el Hub debe verificarse antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-vision-v1.0
- Repositorio del proyecto (referenciado en la model card como "see repo"): no disponible como URL en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
