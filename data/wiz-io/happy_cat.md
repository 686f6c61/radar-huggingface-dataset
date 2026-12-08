# wiz-io/happy_cat

## Resumen

happy_cat es un clasificador de imágenes binario que determina si un gato parece feliz o triste. Lo publica el usuario wiz-io en Hugging Face y se construye sobre la base de un Vision Transformer preentrenado, google/vit-base-patch16-224-in21k, del que congela todas las capas y entrena únicamente una cabeza de clasificación lineal sobre las características extraídas. El modelo tiene 85.800.194 parámetros y ocupa 0,3 GB en el repositorio, lo que lo convierte en un artefacto ligero y fácil de desplegar.

El interés de esta ficha no está en el rendimiento, sino en su valor como ejemplo didáctico de ajuste de un ViT con muy pocos datos: 480 imágenes de entrenamiento y 120 de test, con una precisión del 93,8 % en entrenamiento y del 72,5 % en test. Esa brecha de más de 20 puntos indica sobreajuste claro y, junto con la advertencia del autor de que las etiquetas se generaron automáticamente, obliga a tratar el modelo como una prueba de concepto y no como una herramienta de producción.

No se trata, por tanto, de un modelo generativo ni de un modelo de lenguaje: es un clasificador de imágenes de dos clases, sin capacidades de texto, razonamiento, código ni tool calling. Su relevancia es la de un caso práctico de transferencia de aprendizaje sobre ViT para tareas de clasificación visual muy específicas y con presupuesto de datos mínimo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224, preentrenado en ImageNet-21k) con cabeza de clasificación lineal |
| Parámetros totales | 85.800.194 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224 px) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | BSD |
| Formato de pesos | safetensors, compatible con transformers |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de google/vit-base-patch16-224-in21k, un transformer de visión con parches de 16x16 píxeles sobre imágenes de 224x224 y 12 capas de encoder. Todas las capas del backbone permanecen congeladas: solo se entrena una cabeza de clasificación lineal que proyecta el vector CLS del ViT a dos clases (feliz, triste). Esta estrategia de linear probing reduce el coste de entrenamiento a minutos en una GPU de consumo y limita los parámetros entrenables a la dimensión de la cabeza.

Los datos provienen del dataset wiz-io/cat_images, con 480 imágenes de entrenamiento y 120 de test, y las etiquetas se generaron de forma automática, según advierte el propio autor. No se documenta el número de tokens ni la composición detallada del dataset, ni si hubo aumento de datos, regularización o ajuste de hiperparámetros. El entrenamiento se ejecuta en el Space wiz-io/cat_mode, que también sirve una interfaz de demostración. No se mencionan innovaciones técnicas como decodificación especulativa, atención lineal ni RLHF/DPO; no aplican a esta categoría de modelo.

## Capacidades

- Clasificación de imágenes en dos clases: predice si un gato parece feliz o triste.
- Extracción de características visuales mediante el backbone ViT-Base preentrenado.
- Integración directa con el pipeline image-classification de transformers.
- Compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.

## Casos de uso

- Demostración educativa de linear probing sobre ViT: sirve para ilustrar en un curso o tutorial cómo congelar un backbone preentrenado y entrenar solo una cabeza de clasificación con 480 imágenes, midiendo la brecha entre train y test.
- Prototipado rápido de clasificadores de atributos visuales: el mismo patrón (ViT congelado más cabeza lineal) se puede replicar para otras etiquetas subjetivas, como estado de ánimo de mascotas o calidad de una foto, antes de invertir en un ajuste completo.
- Filtrado preliminar en un conjunto de imágenes de gatos: para separar candidatas "alegres" en un banco de imágenes o en una app de mascotas, aceptando la tasa de error del 27,5 % en test y con revisión humana posterior.
- Prueba de integración del pipeline image-classification en una aplicación: al ser un modelo pequeño y con endpoints_compatible, permite validar el flujo de carga, inferencia y respuesta de la API sin coste de infraestructura.
- Generación de datasets aumentados con etiquetas débiles: sus predicciones pueden usarse como pseudoetiquetas para prefiltrar imágenes antes de un etiquetado manual, siempre con verificación.
- Ejemplo de despliegue en el Space wiz-io/cat_mode: sirve como referencia para montar una demo web de clasificación de imágenes con Gradio o Streamlit sobre un modelo de 0,3 GB.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son las métricas de precisión sobre los splits del dataset de entrenamiento:

| Split | Imágenes | Precisión |
|---|---|---|
| train | 480 | 93,8 % |
| test | 120 | 72,5 % |

No se han publicado resultados de benchmarks estándar (ImageNet, MMLU, HumanEval, GSM8K u otros) en la información disponible. El test tiene solo 120 imágenes, por lo que el intervalo de confianza de la precisión del 72,5 % es amplio y la métrica debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos más activaciones de una imagen de 224x224, en torno a 1 GB en total.
- VRAM estimada en fp16: alrededor de 0,2 GB de pesos; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque las de gama alta están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de transformers, Hugging Face Inference Endpoints, el Space wiz-io/cat_mode; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiz-io/happy_cat | 85,8 M | Clasificación binaria de emoción en gatos | Imagen 224x224 | BSD | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Extracción de características y clasificación ImageNet-21k | Imagen 224x224 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224 | 85,8 M | Clasificación ImageNet-1k (1000 clases) | Imagen 224x224 | Apache 2.0 | Hugging Face |

La comparación relevante es con el modelo base del que deriva: happy_cat comparte arquitectura y número de parámetros con google/vit-base-patch16-224-in21k, pero sustituye la cabeza de 21.000 clases por una de dos clases y cambia la licencia a BSD. Frente a un clasificador genérico de ImageNet, happy_cat está especializado en una etiqueta concreta y subjetiva, con el coste de un rendimiento en test notablemente inferior. No se conocen otros modelos públicos comparables específicos para emoción en gatos en la información disponible.

## Limitaciones y advertencias

- Sobreajuste evidente: 93,8 % en train frente a 72,5 % en test, una brecha de 21,3 puntos con solo 480 imágenes de entrenamiento.
- Etiquetas generadas automáticamente: el propio autor advierte de que las etiquetas del dataset de origen se produjeron de forma automática, por lo que el modelo aprende y reproduce esos errores.
- Conjunto de test muy pequeño (120 imágenes): la métrica del 72,5 % tiene un margen de error amplio y no es representativa de un uso general.
- Subjetividad de la tarea: "feliz" y "triste" en gatos no son categorías objetivas; el modelo refleja el criterio del etiquetado automático, no una verdad biológica.
- Dominio estrecho: solo gatos; no se ha validado con otras especies, razas, iluminaciones o encuadres.
- Sin información sobre sesgos demográficos o de otro tipo, ni sobre robustez ante imágenes adversarias.
- Licencia BSD: permite uso comercial con atribución, pero al derivar de un modelo Apache 2.0 conviene revisar las obligaciones de atribución del modelo base.
- No apto para producción sin validación adicional: el autor lo describe explícitamente como un modelo de prueba pequeño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiz-io/happy_cat
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset de entrenamiento: https://huggingface.co/datasets/wiz-io/cat_images
- Space de entrenamiento y demo: https://huggingface.co/spaces/wiz-io/cat_mode
