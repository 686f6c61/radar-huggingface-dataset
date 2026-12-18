# YeniA14/vit-frijol

## Resumen

vit-frijol es un modelo de clasificación de imágenes basado en Vision Transformer (ViT), desarrollado por el usuario YeniA14 y publicado en Hugging Face. El modelo parte del checkpoint preentrenado google/vit-base-patch16-224-in21k y se ha ajustado mediante transfer learning para identificar enfermedades en hojas de fríjol, clasificando cada imagen en tres categorías: angular_leaf_spot (mancha angular de la hoja), bean_rust (roya del fríjol) y healthy (hoja sana).

Se trata de un proyecto académico con fines educativos, entrenado sobre el dataset público AI-Lab-Makerere/beans (1034 imágenes de entrenamiento, 133 de validación y 128 de prueba). Con 85,8 millones de parámetros y un tamaño de repositorio de 0,7 GB, el modelo reporta una exactitud del 99,25 % en validación y del 98,44 % en prueba tras solo 3 épocas de ajuste.

Su relevancia es limitada fuera del ámbito didáctico: sirve como ejemplo reproducible de transfer learning en visión por computador con Transformers y Hugging Face, pero no está pensado para diagnóstico agrícola profesional ni para uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224, preentrenado en ImageNet-21k) |
| Parametros totales | 85.800.963 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 224x224 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ViT-Base con parches de 16x16 píxeles y resolución de entrada de 224x224, partiendo del checkpoint google/vit-base-patch16-224-in21k, preentrenado en ImageNet-21k. Sobre esa base se aplicó transfer learning para una tarea de clasificación de 3 clases, sustituyendo la cabeza de clasificación original.

El ajuste se realizó durante 3 épocas con un batch size de 16 y una tasa de aprendizaje de 2e-4, sobre el dataset AI-Lab-Makerere/beans (1034 imágenes de entrenamiento, 133 de validación y 128 de prueba). No se documenta el uso de técnicas de aumento de datos, regularización adicional, RLHF ni optimizaciones de inferencia como decodificación especulativa. El entrenamiento se llevó a cabo con Python, PyTorch, Transformers y Google Colab.

## Capacidades

- Clasificación de imágenes de hojas de fríjol en tres clases: angular_leaf_spot, bean_rust y healthy.
- Extracción de características visuales mediante el encoder ViT preentrenado en ImageNet-21k.
- Inferencia mediante la librería Transformers (pipeline image-classification).
- Compatible con Hugging Face Inference Endpoints (tag endpoints_compatible).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o vídeo.

## Casos de uso

- Clasificación demostrativa de hojas de fríjol en notebooks educativos: el modelo permite ilustrar el flujo completo de transfer learning con Transformers, desde la carga del dataset hasta la evaluación, gracias a su tamaño manejable (85,8 M de parámetros) y a su integración directa con la librería.
- Prototipado de pipelines de visión por computador: sirve como punto de partida para construir un clasificador de imágenes en un entorno de investigación o docencia, sustituyendo la cabeza de clasificación por nuevas clases si se dispone de datos etiquetados.
- Evaluación comparativa de arquitecturas ViT: al estar basado en google/vit-base-patch16-224-in21k, permite comparar el efecto del ajuste fino frente al modelo base en una tarea concreta de clasificación de 3 clases.
- Demostración de despliegue en Hugging Face: el tag endpoints_compatible facilita mostrar cómo publicar un modelo de clasificación de imágenes como endpoint de inferencia en la plataforma.
- Ejercicio de análisis de errores: con 128 imágenes de prueba y una exactitud del 98,44 %, el modelo permite estudiar los casos de confusión entre angular_leaf_spot, bean_rust y healthy en un contexto académico.
- Base para experimentos de aumento de datos y ajuste de hiperparámetros: al haberse entrenado solo 3 épocas con batch size 16 y learning rate 2e-4, el modelo constituye una línea base para probar configuraciones alternativas y medir su impacto en validación y prueba.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los de validación y prueba sobre el dataset Beans:

| Conjunto | Metrica | Valor |
|---|---|---|
| Validación | Exactitud | 99,25 % |
| Prueba | Exactitud | 98,44 % |
| Prueba | Loss | 0,0559 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos (85,8 M de parámetros x 4 bytes), más overhead de activaciones y del procesador de imágenes; en la práctica, menos de 1 GB en GPU.
- VRAM estimada en fp16/bf16: aproximadamente 0,17 GB para pesos, con overhead adicional mínimo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs consumer como GTX 1650, RTX 3050, RTX 4090 o superiores, así como en A100/H100 si se despliega junto a otros modelos.
- También puede ejecutarse en CPU para inferencia puntual, dado su tamaño reducido.
- Opciones de despliegue: pipeline de Transformers, Hugging Face Inference Endpoints (tag endpoints_compatible), TorchServe o cualquier servidor compatible con modelos de visión de Transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YeniA14/vit-frijol | 85,8 M | Imagen 224x224 | 98,44 % exactitud en prueba (dataset Beans) | No disponible | Hugging Face (57 descargas) |
| google/vit-base-patch16-224-in21k | 86 M (aprox.) | Imagen 224x224 | Preentrenado en ImageNet-21k; no clasifica las 3 clases de fríjol sin ajuste | No disponible en la información | Hugging Face |
| Modelos ViT ajustados al dataset Beans (otros autores) | ~86 M | Imagen 224x224 | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma tarea.

## Limitaciones y advertencias

- Entrenado únicamente con el dataset Beans (1034 imágenes de entrenamiento), por lo que su generalización fuera de esa distribución es incierta.
- El propio autor indica que no debe utilizarse para diagnóstico agrícola profesional.
- La exactitud reportada (98,44 % en prueba con 128 imágenes) procede de un conjunto de prueba pequeño, lo que limita la fiabilidad estadística de la métrica.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de sobreajuste al dataset original y de degradación ante condiciones de iluminación, fondo o variedades de fríjol distintas a las del conjunto de entrenamiento.
- No se documentan sesgos específicos, pero al tratarse de un modelo académico con datos limitados no se han realizado auditorías de sesgo.
- El modelo solo clasifica tres clases; no detecta otras enfermedades ni proporciona información adicional sobre la planta.
- No se especifican requisitos de preprocesado más allá del procesador estándar de ViT; el uso de imágenes con resoluciones o formatos distintos a 224x224 requiere aplicar el procesador correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YeniA14/vit-frijol
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset Beans: https://huggingface.co/datasets/AI-Lab-Makerere/beans
