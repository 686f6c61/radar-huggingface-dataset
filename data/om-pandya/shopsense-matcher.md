# Om-Pandya/shopsense-matcher

## Resumen

ShopSense matcher es un cross-encoder de clasificacion de texto desarrollado por Om-Pandya que evalua si dos titulos de producto se refieren al mismo articulo. Se construye mediante fine-tuning del modelo `cross-encoder/ms-marco-MiniLM-L6-v2` y se distribuye exportado a ONNX junto con su tokenizer, lo que facilita su integracion en pipelines de inferencia ligeros sin dependencia de frameworks de deep learning pesados.

El modelo aborda el problema de entity matching en catalogos de comercio electronico, un caso clasico de resolucion de entidades donde los titulos de producto presentan variaciones de formato, abreviaturas y ruido. La model card declara explicitamente un estado de "research use": no alcanza el objetivo de precision de 0.95 o superior ni supera el baseline de fuzzy matching en F1, y en el umbral decidido (0.9646) solo recupera entre el 2 y el 14 por ciento de las coincidencias reales. Por ello, el proyecto ShopSense mantiene fuzzy matching como metodo por defecto.

Con aproximadamente 0.1 GB de repositorio y basado en MiniLM-L6 (un transformer encoder de 6 capas), el modelo es muy ligero y apto para despliegue en CPU. Su relevancia actual es limitada por su bajo recall, pero resulta un ejemplo util de fine-tuning de cross-encoders para entity matching y de exportacion ONNX para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer encoder (MiniLM-L6) |
| Parametros totales | no disponible (base MiniLM-L6, aproximadamente 22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportado a ONNX) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) con tokenizer |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par de textos (dos titulos de producto) y produce una puntuacion de similitud o clasificacion. Parte de `cross-encoder/ms-marco-MiniLM-L6-v2`, un transformer encoder de 6 capas y dimension oculta 384, originalmente entrenado para ranking de pasajes. El fine-tuning adapta ese espacio de representacion a la tarea de entity matching de productos, y el resultado se exporta a ONNX para inferencia optimizada.

Los datos de entrenamiento combinan los benchmarks de resolucion de entidades de la Universidad de Leipzig Abt-Buy y Amazon-Google (licencia CC BY 4.0) con pares de titulos de producto etiquetados manualmente por el equipo. WDC Products se reserva exclusivamente para evaluacion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles.

## Capacidades

- Clasificacion de pares de titulos de producto: determina si dos cadenas describen el mismo articulo mediante una puntuacion de similitud.
- Entity matching y deduplicacion: util para consolidar registros duplicados en catalogos.
- Inferencia en CPU: el formato ONNX y el tamano reducido del modelo permiten ejecucion sin GPU.
- Idioma: unicamente ingles, segun la model card.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No ofrece vision, audio ni otras modalidades.

## Casos de uso

- Deduplicacion de catalogos: comparar pares de titulos de producto para detectar duplicados antes de publicar un catalogo, usando el modelo como filtro de alta precision en el umbral 0.9646.
- Enriquecimiento de fichas de producto: emparejar titulos de proveedores con entradas existentes en la base de datos interna, aceptando solo las coincidencias de alta confianza y delegando el resto a fuzzy matching.
- Normalizacion de feeds de terceros: procesar listados de marketplaces y alinear variantes de nombre del mismo producto entre fuentes.
- Auditoria de calidad de datos: identificar pares sospechosos de ser el mismo articulo para revision manual, aprovechando la alta precision del umbral configurado.
- Preprocesamiento en pipelines ONNX: integrar el modelo en servicios ligeros de clasificacion sin GPU, dado su formato de exportacion y tamano reducido.
- Investigacion en entity matching: servir como baseline reproducible de cross-encoder fine-tuneado sobre Abt-Buy y Amazon-Google para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo no alcanza su objetivo de precision de 0.95 o superior ni supera el baseline de fuzzy matching en F1, y que en el umbral 0.9646 recupera entre el 2 y el 14 por ciento de las coincidencias. Los resultados completos se remiten a la tarjeta 1 de `ml/MODELS.md` en el repositorio de ShopSense (IT314 Group 13), no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un modelo de aproximadamente 22,7 M de parametros; en la practica cabe en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650 o superior) puede ejecutarlo, aunque no aporta ventaja significativa frente a CPU para este tamano.
- Cabe en cualquier GPU consumer y en la mayoria de entornos CPU sin aceleracion.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), integracion en servicios Python con `onnxruntime` y el tokenizer incluido. No se documentan despliegues con vLLM, TGI o llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShopSense matcher | aprox. 22,7 M | no disponible | Entity matching de productos | Apache-2.0 | Hugging Face, ONNX |
| cross-encoder/ms-marco-MiniLM-L6-v2 | aprox. 22,7 M | 512 tokens (tipico en MiniLM) | Ranking de pasajes | Apache-2.0 | Hugging Face |
| all-MiniLM-L6-v2 | aprox. 22,7 M | 256 tokens (tipico) | Embeddings de frases | Apache-2.0 | Hugging Face |

La comparativa con alternativas especificas de entity matching de productos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de investigacion: no cumple el objetivo de precision de 0.95 ni supera el baseline de fuzzy matching en F1; el proyecto original usa fuzzy matching por defecto.
- Recall muy bajo en el umbral decidido (0.9646): solo recupera entre el 2 y el 14 por ciento de las coincidencias reales.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Entrenado con datos de benchmarks academicos y etiquetado manual del equipo, lo que puede no generalizar a catalogos reales de otros dominios.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion.
- Licencia Apache-2.0 permite uso comercial, pero el estado de investigacion y el bajo recall desaconsejan su uso en produccion sin validacion adicional.
- No se documentan sesgos especificos ni limitaciones de contexto; el modelo base MiniLM suele limitarse a 512 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Om-Pandya/shopsense-matcher
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Benchmarks de resolucion de entidades de la Universidad de Leipzig (Abt-Buy, Amazon-Google, WDC Products): no disponible en la informacion proporcionada
- Repositorio ShopSense (IT314 Group 13), referencia a `ml/MODELS.md`: no disponible en la informacion proporcionada
