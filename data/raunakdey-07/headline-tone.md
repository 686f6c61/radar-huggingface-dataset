# raunakdey-07/headline-tone

## Resumen

Headline tone es un modelo de clasificación de texto muy pequeño (basado en all-MiniLM-L6-v2) afinado para determinar si un titular financiero es una buena noticia, mala noticia o neutra para una empresa concreta cotizada en la Bolsa Nacional de India (NSE). Lo desarrolla el usuario raunakdey-07 y se publica en formato ONNX con pesos de 8 bits, con un tamaño de repositorio de 23 MB y capacidad de ejecución en CPU.

El problema que resuelve es el análisis de sentimiento a nivel de entidad sobre titulares de noticias financieras indias: reemplaza el nombre de la empresa por la máscara `[MASK]` antes de clasificar, de modo que evalúa la redacción del titular y no el nombre de la compañía. Se entrenó sobre el dataset SEntFiN 1.0 (10.753 titulares etiquetados por anotadores humanos) más unas 500 noticias sintéticas.

Es relevante por su ligereza y por estar integrado en la web de investigación Fin-alysis, lo que lo hace útil para pipelines de análisis de noticias a escala con recursos de CPU muy limitados. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (estilo MiniLM), backbone all-MiniLM-L6-v2 con cabeza de clasificación de 3 clases (negative, neutral, positive) |
| Parametros totales | No disponible (repo de 23 MB, con pesos en 8 bits; el backbone all-MiniLM-L6-v2 tiene aproximadamente 22.7 millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; hereda la ventana de all-MiniLM-L6-v2 (hasta 512 tokens en la práctica) |
| Tipos de cuantizacion | Pesos almacenados en 8 bits (int8), formato ONNX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (pesos cuantizados a 8 bits) |

## Arquitectura y entrenamiento

El modelo parte del backbone sentence-transformers/all-MiniLM-L6-v2, un transformer compacto orientado a embeddings de frases. Sobre él se añade una cabeza de clasificación de tres clases y se afina (finetune) para la tarea de tono de titular con salida en el orden negativo, neutro, positivo.

Los datos provienen de SEntFiN 1.0 (MIT, 10.753 titulares financieros indios etiquetados por humanos por cada empresa mencionada) y de unas 500 noticias sintéticas para temas poco cubiertos por la prensa real, como cartas de reguladores farmacéuticos. La partición de entrenamiento y test se hace por empresa, de modo que las compañías del test nunca aparecen en entrenamiento. Tras el afinado, los pesos se almacenan en 8 bits en formato ONNX para reducir tamaño y permitir inferencia en CPU. No consta el uso de RLHF o DPO; el único procesamiento especial es el enmascarado del nombre de la empresa con `[MASK]` antes de la inferencia.

## Capacidades

- Clasificación de sentimiento de titulares financieros en tres etiquetas: negativo, neutro y positivo.
- Análisis de sentimiento a nivel de entidad: determina el tono del titular respecto a una empresa concreta indicada por el usuario.
- Integración sencilla mediante onnxruntime y tokenizers, pensada para ejecución en CPU.
- Solo admite inglés y texto de titular (no artículos completos).
- No es un modelo generativo: no produce texto ni razonamiento, únicamente etiquetas.
- No consta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Monitorización de prensa para carteras de la Bolsa Nacional de India (NSE): clasificar titulares diarios por empresa y detectar sesgos de tono en tiempo real gracias a la ejecución en CPU sin GPU.
- Detección de noticias positivas para alertas: filtrar titulares de una lista de seguimiento y notificar solo los que el modelo predice como positivos para una compañía concreta.
- Análisis de correlación con movimientos de precio: alimentar un pipeline que asocie titulares clasificados con retornos diarios para construir series de sentimiento por valor.
- Investigación académica sobre discourse financiero: usar el modelo en estudios sobre la cobertura de empresas indias, aprovechando que la evaluación se hace por empresas no vistas en entrenamiento.
- Enmascarado de nombres para análisis imparcial: sustituir el nombre de la empresa por `[MASK]` y evaluar si el tono del redactor varía según la compañía.
- Integración en un motor de búsqueda de noticias: ordenar o etiquetar listas de titulares por tono para personalizar resultados en plataformas de investigación como Fin-alysis.
- Pre-procesamiento ligero en servicios serverless: el tamaño de 23 MB y el formato ONNX permiten desplegar en funciones Lambda o contenedores sin GPU.

## Benchmarks y rendimiento

Datos declarados en la model card:

| Test | Titulares | Modelo | Macro F1 | Accuracy |
|---|---|---|---|---|
| SEntFiN, empresas fuera del entrenamiento | 2.450 | Lista de palabras (baseline) | 0.568 | 57,8 % |
| SEntFiN, empresas fuera del entrenamiento | 2.450 | Este modelo | 0.825 | 82,4 % |
| Diciembre de 2026 | 185 | Lista de palabras (baseline) | 0.628 | 65,4 % |
| Diciembre de 2026 | 185 | Este modelo | 0.764 | 76,2 % |

Nota: las filas de diciembre de 2026 están etiquetadas por un asistente de IA y el autor las considera provisionales.

## Requisitos de hardware

- VRAM: no requiere GPU; el repositorio ocupa 23 MB con pesos en 8 bits y está diseñado para ejecutarse en CPU.
- GPU recomendadas: ninguna; ejecución en CPU por diseño.
- Compatibilidad con GPU de consumo: irrelevante para su escala; no está optimizado para GPU.
- Opciones de despliegue: onnxruntime (la vía documentada) con tokenizers<1 y numpy; puede servirse desde contenedores ligeros o funciones serverless.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas cuantitativas con modelos de la misma categoría en la información proporcionada (el único punto de comparación es un baseline de lista de palabras, no un modelo de lenguaje).

| Modelo | Parámetros | Contexto | Macro F1 (SEntFiN out-of-company) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Headline tone (este modelo) | ~22,7M (backbone) | hasta 512 tokens | 0.825 | Apache 2.0 | Hugging Face / ONNX |
| Baseline lista de palabras | no aplica | no aplica | 0.568 | — | — |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo lee el titular, no el artículo, y no predice el comportamiento futuro del precio de la acción; no constituye asesoramiento financiero.
- Sesgo temporal: la mayoría de los titulares de entrenamiento abarcan de 2002 a 2017.
- Sesgo lingüístico: todos los datos están en inglés; no cubre titulares en hindi ni en otras lenguas indias.
- Riesgo de alucinación y errores de clasificación: la model card reconoce fallos como interpretar como neutro «bags Rs 900 crore order from railways».
- El etiquetado de las 500 noticias sintéticas puede introducir artefactos.
- La evaluación de diciembre de 2026 se basa en etiquetas generadas por IA y es provisional.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican condiciones adicionales.
- El formato ONNX con pesos en 8 bits puede degradar la precisión respecto a un modelo sin cuantizar; no se informa de la pérdida de precisión exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raunakdey-07/headline-tone
- Modelo base all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset SEntFiN 1.0: https://github.com/pyRis/SEntFiN
- Código de entrenamiento: https://github.com/raunakdey-07/fin-alysis/tree/main/scripts/tone
- Aplicación Fin-alysis: https://fin-alysis.vercel.app/?symbol=ITC
