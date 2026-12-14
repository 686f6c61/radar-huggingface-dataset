# rharini938/brain-tumor-cnn

## Resumen

Brain Tumor CNN es un modelo de clasificación de imágenes médicas desarrollado por Harini R (usuario `rharini938` en Hugging Face) que distingue entre resonancias magnéticas cerebrales con tumor y sin tumor. Se trata de una red neuronal convolucional (CNN) implementada con TensorFlow/Keras, distribuida en un único fichero de pesos `BrainTumor_12.h5` de aproximadamente 0,1 GB, con entrada RGB de 224 × 224 píxeles y salida binaria mediante activación sigmoide.

El modelo no es un modelo de lenguaje ni un transformer generativo, sino un clasificador de imagen supervisado. Su relevancia es exclusivamente educativa y de investigación: el autor declara explícitamente que no está validado para uso clínico y que sus predicciones no sustituyen la evaluación de profesionales médicos. La model card reporta una precisión de entrenamiento del 100 % y de validación del 99,67 %, si bien estos valores proceden del cuaderno original del proyecto y no han sido verificados de forma independiente.

Por su naturaleza, la ficha se centra en los aspectos propios de un clasificador CNN: arquitectura convolucional, preprocesado de imagen, umbral de decisión y limitaciones de generalización entre distintos escáneres y poblaciones. No dispone de contexto de tokens, cuantización, capacidades multilingües ni tool calling, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) con TensorFlow/Keras |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo Keras `.h5`) |
| Idiomas soportados | no disponible (no aplica: clasificación de imagen) |
| Licencia | other (sin términos concretos especificados en la model card) |
| Formato de pesos | `.h5` (HDF5 nativo de Keras) |
| Entrada | Imagen RGB 224 × 224 × 3, normalizada a [0, 1] |
| Salida | Probabilidad binaria con activación sigmoide (Tumor / No Tumor) |
| Umbral de decisión | 0,5 (según el ejemplo de la model card) |
| Framework | TensorFlow / Keras |
| Tamaño del repositorio | ~0,1 GB |
| Pipeline de Hugging Face | image-classification |

## Arquitectura y entrenamiento

La model card describe únicamente una CNN convolucional genérica implementada en TensorFlow/Keras, sin detallar el número de capas, filtros, bloques residuales ni funciones de activación intermedias. La entrada es una imagen RGB redimensionada a 224 × 224 píxeles y normalizada dividiendo entre 255, y la salida es una única neurona con activación sigmoide que representa la probabilidad de la clase tumor. El fichero distribuido es `BrainTumor_12.h5`, cargable con `tf.keras.models.load_model(..., compile=False)`.

No se especifican en la información disponible el número de tokens de entrenamiento (no aplica), el tamaño ni la composición del dataset de imágenes, la procedencia de las resonancias, si se aplicaron técnicas de aumento de datos, regularización, dropout o balanceo de clases. Tampoco se documenta si hubo ajuste fino, validación cruzada o calibración de probabilidades. El autor advierte que conviene confirmar el preprocesado original del cuaderno y el mapeo de etiquetas antes de reutilizar el ejemplo de inferencia, ya que el umbral 0,5 y la asignación "valor alto = tumor" son suposiciones del snippet, no garantías documentadas.

## Capacidades

- Clasificación binaria de imágenes de resonancia magnética cerebral en dos clases: "Yes Tumor" y "No Tumor".
- Procesamiento de imágenes RGB de 224 × 224 píxeles con normalización a [0, 1].
- Inferencia mediante `model.predict` de Keras, devolviendo una probabilidad escalar.
- Carga directa desde Hugging Face con `hf_hub_download` y el fichero `BrainTumor_12.h5`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Docencia en visión por computador: sirve como ejemplo práctico de pipeline completo (descarga de pesos, carga en Keras, preprocesado de imagen y predicción) para cursos introductorios de deep learning aplicado a imagen médica.
- Prototipado de investigación en clasificación de imágenes médicas: punto de partida para comparar arquitecturas CNN frente a modelos más modernos sobre el mismo dataset, siempre con validación independiente.
- Pruebas de integración de Hugging Face Hub con TensorFlow/Keras: útil para verificar flujos de descarga y carga de modelos `.h5` en entornos de CI o notebooks.
- Experimentos de sensibilidad al preprocesado: permite estudiar cómo afectan el redimensionado, la normalización y el umbral de decisión a las predicciones en imágenes de distintas fuentes.
- Demostraciones educativas de sesgo y generalización: útil para ilustrar por qué una precisión del 99,67 % en validación no implica rendimiento clínico en escáneres o poblaciones distintas.
- Evaluación de pipelines de aumento de datos: al ser un modelo pequeño, se puede reentrenar o ajustar rápidamente en un dataset propio para estudiar técnicas de data augmentation en imagen médica.

## Benchmarks y rendimiento

La model card únicamente reporta métricas del cuaderno original, no verificadas de forma independiente y no comparables con benchmarks estándar:

| Metrica | Valor reportado | Verificacion |
|---|---|---|
| Precision de entrenamiento | 100 % | No verificada |
| Precision de validacion | 99,67 % | No verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imagen binario. Tampoco se reportan métricas clínicas habituales como sensibilidad, especificidad, AUC-ROC, F1 por clase o matrices de confusión.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo CNN de ~0,1 GB en disco cabe holgadamente en cualquier GPU consumer con 4 GB o más, e incluso puede ejecutarse en CPU para inferencia puntual.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA RTX 3060, RTX 4090, A100 o H100 no aportan ventaja significativa frente a alternativas menores por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también en CPU y en entornos con poca memoria.
- Opciones de despliegue: TensorFlow Serving, Keras directo en Python, exportación a TensorFlow Lite o ONNX para entornos ligeros; no es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento o licencia. A continuación se indica la comparación cualitativa posible:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rharini938/brain-tumor-cnn | CNN binaria de imagen | no disponible | no aplica | other | Hugging Face |
| Alternativas CNN de clasificación de tumores cerebrales | CNN / transfer learning | no disponible | no aplica | variable | no disponible |
| Modelos de imagen médica con validación clínica | variable | no disponible | no aplica | variable | no disponible |

No disponible información verificable sobre benchmarks comunes con otras CNN de la misma categoría.

## Limitaciones y advertencias

- No es una herramienta de diagnóstico médico: el autor declara explícitamente que es solo para uso educativo y de investigación.
- No está validado clínicamente; las predicciones no sustituyen la evaluación de profesionales sanitarios.
- La precisión reportada (100 % entrenamiento, 99,67 % validación) procede del cuaderno original y no ha sido verificada de forma independiente; valores tan altos sugieren posible sobreajuste o fuga de datos en el conjunto de validación.
- Rendimiento potencialmente degradado en resonancias de distintos escáneres, protocolos, resoluciones o poblaciones respecto al dataset de entrenamiento.
- El mapeo de etiquetas y el umbral 0,5 son suposiciones del ejemplo de la model card; deben confirmarse contra el cuaderno original antes de usarse.
- La licencia es "other" sin términos concretos publicados, lo que impide determinar con certeza las restricciones de uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- No se documentan sesgos demográficos, de género, edad ni étnicos del dataset de entrenamiento, lo que impide evaluar su equidad.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí existe riesgo de clasificaciones erróneas con alta confianza.
- El repositorio no incluye información sobre el dataset, el código de entrenamiento ni métricas clínicas detalladas, lo que dificulta la reproducibilidad.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rharini938/brain-tumor-cnn
- Perfil de GitHub del autor: https://github.com/hariniqo
- Perfil de Hugging Face del autor: https://huggingface.co/rharini938
