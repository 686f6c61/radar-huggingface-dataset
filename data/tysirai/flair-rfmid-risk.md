# tysirai/FLAIR-RFMiD-Risk

## Resumen

FLAIR-RFMiD-Risk es un modelo de clasificación multiclase de imagenes de fondo de ojo (retinografia), publicado por el usuario tysirai bajo el formato de modelos "hosted" de la plataforma TysirAI. El modelo combina el encoder FLAIR (Foundation Language-Image Model of the Retina), desarrollado por Silva-Rodriguez et al. y publicado en Medical Image Analysis (2025), con una cabeza lineal de regresión logística entrenada para predecir el riesgo de enfermedad retiniana en el conjunto de datos RFMiD (normal o anormal).

El encoder FLAIR, de aproximadamente 24,6 millones de parametros, se mantiene congelado y se utiliza como extractor de caracteristicas; sobre esas caracteristicas se ajusta una regresión logística con estandarización integrada y regularización C = 1e-05, entrenada sobre las 1.920 imagenes del split oficial de entrenamiento de RFMiD. El modelo se distribuye con licencia Apache-2.0 y está pensado exclusivamente para investigación, no para diagnóstico clínico.

Su relevancia radica en que demuestra un patrón de reutilización eficiente de un encoder fundacional de retina: en lugar de reentrenar toda la red, se congela el encoder y se ajusta una cabeza lineal ligera, obteniendo un AUROC de 0,980 en el split de test de RFMiD (con la advertencia importante de solapamiento entre entrenamiento y test, detallada más abajo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR (vision-lenguaje fundacional de retina) congelado + cabeza lineal de regresión logística |
| Parametros totales | 24.610.754 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: varios (datasets públicos del paper FLAIR) y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes médicas compuesto por dos partes. La primera es el encoder FLAIR, un modelo fundacional de visión-lenguaje para retina que codifica conocimiento experto mediante supervisión textual, descrito en el paper de Silva-Rodriguez et al. (Medical Image Analysis 99, 103357, 2025). Este encoder se mantiene congelado y actúa como extractor de características de las imágenes de fondo de ojo. La segunda parte es una cabeza de clasificación binaria (riesgo normal o anormal) implementada como regresión logística de scikit-learn sobre características estandarizadas, con la estandarización plegada dentro de la cabeza.

El entrenamiento de la cabeza se realizó sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD, con el parámetro de regularización C = 1e-05 seleccionado mediante AUROC sobre el split oficial de validación. La receta concreta se documenta en `src/tysirai/packs/retina/recipes/flair-rfmid-risk-v1.yaml`. Cabe destacar que el encoder fue preentrenado con los datasets públicos del paper FLAIR, incluyendo imágenes de RFMiD (también del split de test), lo que introduce solapamiento entre preentrenamiento y evaluación.

## Capacidades

- Clasificación multiclase de imágenes de fondo de ojo para evaluar riesgo de enfermedad retiniana (normal o anormal).
- Salida con logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta (`cls:label`, opcional).
- Entrada de tipo imagen (`images`), procesada en lotes (tensor B, C).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (modelo de visión).
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Cribado preliminar de retinopatía en investigación: el modelo clasifica retinografías como normales o anormales con un AUROC de 0,980 en el test de RFMiD, adecuado para estudios de tamizaje poblacional en entornos de investigación.
- Evaluación de pipelines de clasificación médica: sirve como referencia para comparar enfoques de transferencia con encoder congelado frente a fine-tuning completo en tareas de retina.
- Prototipado rápido de sistemas de triaje: al ser una cabeza lineal ligera sobre un encoder congelado, permite iterar sobre umbrales de decisión y métricas sin reentrenar la red.
- Validación de metodologías de evaluación: útil para estudiar el impacto del solapamiento entre datos de preentrenamiento y test en métricas reportadas.
- Docencia e investigación en modelos fundacionales médicos: ejemplo reproducible de cómo adaptar un encoder visión-lenguaje a una tarea de clasificación con datos limitados (1.920 imágenes).
- Integración en entornos TysirAI: el modelo se carga mediante `tysirai.load("hf://tysirai/FLAIR-RFMiD-Risk@v1")` y se invoca con `model(images=images)`, facilitando su uso en pipelines de la plataforma.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC (test RFMiD, protocolo retina/rfmid-risk@v1) | 0,980 (IC 95%: 0,971 a 0,988) |
| Accuracy | 0,792 |
| Balanced accuracy | 0,504 |
| Macro F1 | 0,449 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 24,6 millones de parámetros y pesos en safetensors (tamaño del repo 0,1 GB), la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con al menos 4-8 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: carga mediante la librería `tysirai` (`tysirai.load`); no se documentan opciones de vLLM, llama.cpp, Ollama o TGI (el modelo es de visión y no de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/FLAIR-RFMiD-Risk | 24,6 M | No aplica (visión) | AUROC 0,980 en RFMiD test (con solapamiento) | Apache-2.0 | Hugging Face (hosted TysirAI) |
| jusiro2/FLAIR (encoder original) | No disponible | No aplica (visión) | No disponible en la información | No disponible | Hugging Face |
| Modelos comparables de clasificación de retina | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Solapamiento entre entrenamiento y test: el encoder fue preentrenado con imágenes de RFMiD, incluyendo el split de test, por lo que las métricas reportadas no corresponden a un modelo que nunca vio esas imágenes.
- Balanced accuracy de 0,504 y macro F1 de 0,449 indican un rendimiento pobre en clases minoritarias pese al AUROC alto; el modelo puede estar sesgado hacia la clase mayoritaria.
- Uso exclusivamente en investigación; no apto para diagnóstico clínico.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí riesgo de falsos negativos y positivos en cribado.
- Limitaciones de contexto o idioma no aplican (modelo de visión).
- Restricciones de licencia: Apache-2.0 para código y pesos, pero los datos de entrenamiento tienen licencias variadas (CC-BY-4.0 para RFMiD y otras de los datasets del paper FLAIR), lo que puede condicionar usos comerciales.
- No se documentan sesgos conocidos específicos ni análisis de subgrupos demográficos.
- El modelo depende de la plataforma TysirAI para su carga e inferencia según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/FLAIR-RFMiD-Risk
- Paper FLAIR: Silva-Rodriguez et al., A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision, Medical Image Analysis 99, 103357, 2025
- Código original: https://github.com/jusiro/FLAIR
- Pesos originales del encoder: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
