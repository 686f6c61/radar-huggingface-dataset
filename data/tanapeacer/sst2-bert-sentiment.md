# TanaPeacer/sst2-bert-sentiment

## Resumen

`sst2-bert-sentiment` es un modelo de clasificación de sentimiento en ingles desarrollado por el usuario TanaPeacer. Se trata de un fine-tuning de `google-bert/bert-base-uncased` sobre el conjunto de datos GLUE SST-2, orientado a clasificar oraciones de resenas de peliculas como positivas o negativas. El modelo resuelve una tarea acotada de clasificacion binaria de texto y es relevante como ejemplo de ajuste fino ligero de BERT con un bucle de entrenamiento propio en PyTorch, sin recurrir a la API `Trainer` de la libreria transformers.

Arquitectonicamente es un transformer encoder BERT-base con 109.483.778 parametros totales (cifra real confirmada en los pesos safetensors) y una ventana de contexto de 512 tokens, la estandar de BERT-base. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0. El autor declara una precision del 93,2 % en el split de validacion de SST-2 (872 oraciones), un resultado competitivo para un ajuste de solo dos epocas sobre una GPU T4.

El modelo esta pensado para inferencia rapida y economica en tareas de analisis de sentimiento en ingles, con una huella de memoria reducida que permite desplegarlo en hardware de consumo. No obstante, su alcance es limitado: solo dos clases, solo ingles y entrenado exclusivamente con resenas de peliculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, no disponible el detalle exacto de capas/cabezas en la informacion) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estandar de BERT-base; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder con atencion bidireccional, y anade una cabeza de clasificacion para dos clases (negativo = 0, positivo = 1). El ajuste fino se realizo con un bucle de entrenamiento personalizado en PyTorch, sin usar la API `Trainer`. Los datos de entrenamiento son el conjunto de entrenamiento de SST-2, compuesto por 67.349 oraciones de resenas de peliculas. Se uso el optimizador AdamW con una tasa de aprendizaje de 5e-5, decaimiento lineal hasta cero sin warmup, tamano de lote de 32 con padding dinamico y dos epocas de entrenamiento sobre una GPU NVIDIA T4 en Google Colab. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un modelo de clasificacion.

No se documentan innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal; se trata de un ajuste fino convencional de BERT. El autor indica que el split de validacion no se uso para ajuste de hiperparametros, lo que refuerza la validez del 93,2 % reportado como metrica de evaluacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en oraciones en ingles.
- Generacion de etiquetas con puntuacion de confianza asociada (score) mediante el pipeline `text-classification`.
- Inferencia rapida y de baja latencia por el reducido tamano del modelo (109 M de parametros).
- Integracion sencilla con la libreria transformers y con text-embeddings-inference (etiqueta `text-embeddings-inference` presente).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio). No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Analisis de resenas de peliculas a escala: el modelo clasifica oraciones de resenas como positivas o negativas, adecuado para agregar opiniones de usuarios en plataformas de contenido audiovisual.
- Moderacion de comentarios: permite filtrar o priorizar comentarios segun su polaridad en foros y secciones de comentarios, con bajo coste computacional.
- Monitorizacion de reputacion de marca: procesar menciones y opiniones en ingles para detectar sentimiento negativo de forma automatizada.
- Etiquetado de datos para entrenamiento: usar el modelo como anotador automatico de sentimiento en corpus de resenas, reduciendo el esfuerzo manual.
- Enrutamiento de tickets de soporte: clasificar rapidamente el tono de mensajes de clientes para dirigirlos al equipo adecuado.
- Investigacion academica y experimentacion: servir como linea base ligera de clasificacion de sentimiento para comparar con modelos mayores o para prototipado rapido.
- Aplicaciones en tiempo real: su tamano reducido permite desplegarlo en entornos con recursos limitados o en el borde, con latencia baja.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Analisis de sentimiento | GLUE SST-2 | validation | Accuracy | 0,932 |

El autor indica que las etiquetas de test de SST-2 estan ocultas por el benchmark GLUE, por lo que se reporta la validacion (872 oraciones). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,5 GB en precision completa (fp32) para los pesos; con cuantizacion a int8 o fp16 se reduce a aproximadamente 0,2-0,3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entreno en una NVIDIA T4, que es suficiente para inferencia. A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference, endpoints compatibles; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos por oracion en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sst2-bert-sentiment | 109,5 M | 512 tokens | 93,2 % (validacion) | Apache 2.0 | Hugging Face |
| bert-base-uncased (base) | 109,5 M | 512 tokens | no disponible (sin ajuste SST-2) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2-english | no disponible | 512 tokens | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion de rendimiento queda limitada al valor declarado por el autor de este modelo. No se han encontrado en la busqueda web modelos comparables adicionales.

## Limitaciones y advertencias

- Solo dos clases: oraciones neutras o mixtas se fuerzan a positivo o negativo, normalmente con baja confianza.
- Sensible a errores tipograficos: las palabras mal escritas pueden no aportar senal de sentimiento y alterar la prediccion.
- Entrenado solo con resenas de peliculas, por lo que la precision puede ser menor en otros dominios (redes sociales, resenas de productos, etc.).
- Solo ingles; no soporta otros idiomas.
- Riesgo de alucinacion no aplica en sentido estricto (es clasificacion, no generacion), pero si puede producir etiquetas erroneas con alta confianza en textos fuera de dominio.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse con resenas de peliculas puede heredar sesgos del corpus SST-2.
- Licencia Apache 2.0 permite uso comercial con atribucion; no se documentan restricciones adicionales.
- El resultado del 93,2 % no esta verificado de forma independiente (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/TanaPeacer/sst2-bert-sentiment
- Repositorio de codigo y app de terminal: https://github.com/Tana-jouhou72/sst2-sentiment-app
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
