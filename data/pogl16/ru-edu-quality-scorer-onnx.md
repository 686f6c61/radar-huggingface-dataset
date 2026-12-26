# pogl16/ru-edu-quality-scorer-onnx

## Resumen

`ru-edu-quality-scorer-onnx` es un clasificador ligero de calidad de texto en ruso, desarrollado por el usuario pogl16 y publicado en Hugging Face. Su objetivo es filtrar contenido web rastreado (pretrain web-crawl) en funcion de una rubrica educativa puntuada de 0 a 5, de modo que solo se conserven los documentos con mayor valor educativo para el preentrenamiento de modelos de lenguaje en ruso.

El modelo se obtuvo por destilacion a partir de anotaciones de la rubrica educativa 0..5 generadas con GigaChat-2-Max, y exporta sus pesos a ONNX para inferencia de alto rendimiento. Su arquitectura es un clasificador de texto por n-gramas con embedding hasheado (`Hashed N-Gram Embedding + LayerNorm + Residual MLP`), sin mecanismo de atencion.

Su relevancia radica en el coste computacional: con 8228,1 KB de pesos ONNX declara hasta 257.569 documentos por segundo en CPU con ONNX Runtime (6.613,5 documentos por segundo en end-to-end con el hashing), lo que lo hace apto para filtrar corpus de escala web en infraestructura sin GPU. Se publica bajo licencia Apache 2.0, si bien el repositorio no registra descargas ni valoraciones en la fecha de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador sobre n-gramas con embedding hasheado, LayerNorm y MLP residual |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ya exportados en ONNX de 8228,1 KB) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado desde PyTorch) |

## Arquitectura y entrenamiento

El modelo no es un transformer: es un clasificador ligero compuesto por un embedding de n-gramas con hashing, seguido de normalizacion (`LayerNorm`) y una MLP con conexiones residuales que produce la prediccion sobre la rubrica 0..5. Se trata de una arquitectura de destilacion (distillation) que traslada las anotaciones de calidad educativa de GigaChat-2-Max a un clasificador mucho mas pequeno y adecuado para procesar millones de documentos.

Se desconoce el volumen de tokens o de documentos empleados en el entrenamiento, asi como la composicion del dataset de destilacion; la model card solo aporta las metricas de validacion y las tasas de procesamiento. No se menciona el uso de RLHF ni de DPO. La innovacion principal es la combinacion del hashing de n-gramas para reducir el coste por documento y la exportacion ONNX para aprovechar ONNX Runtime en CPU, lo que permite ejecutar el filtrado en paralelo y sin GPU.

## Capacidades

- Clasificacion binaria y por niveles de calidad educativa de texto en ruso, sobre una rubrica 0..5.
- Filtrado de umbral: ya se reporta una ROC-AUC para el umbral de calidad educativa >= 3.
- Inferencia en CPU con altas tasas de procesamiento.
- Soporte multilingue: solo ruso (`language: ru`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un generador.
- No se documentan capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Filtrado de corpus web en ruso para pretrain: aplicar el clasificador sobre documentos rastreados y descartar los que no alcancen el umbral >= 3 (ROC-AUC reportada de 0,7088) antes de incluirlos en un corpus de preentrenamiento.
- Limpieza de datasets a escala en infraestructura CPU: la tasa declarada de 257.569 documentos por segundo en ONNX Runtime permite procesar millones de documentos sin contactar con GPU.
- Pipeline de deduplicacion y control de calidad en la fase de ingest: integrar el scorer como paso previo al hashing/tokenizacion para reducir el coste de almacenamiento de documentos de baja calidad.
- Aprendizaje activo y muestreo: seleccionar los documentos en los extremos de la rubrica para revisarlos manualmente y refinar el propio filtro o crear datasets de evaluacion.
- Evaluacion de clasificadores de calidad: emplear el modelo como linea base pequena y comparar sus metricas (Spearman 0,3312, ROC-AUC 0,7088, Macro-F1 0,6349) contra clasificadores de mayor tamano.
- Reetiquetado de corpus de investigacion: usar la puntuacion continua de la rubrica para anotar corpus rusos y estudiar la relacion entre calidad del texto y resultados de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Spearman rho (validacion) | 0,3312 |
| ROC-AUC educativo (>= 3, validacion) | 0,7088 |
| Macro-F1 (validacion) | 0,6349 |
| Tamano ONNX | 8228,1 KB |
| Throughput ONNX Runtime CPU | 257.569 docs/s |
| Throughput end-to-end (con hashing) | 6.613,5 docs/s |

No se han publicado resultados de comparacion frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; el modelo no requiere GPU y sus pesos ocupan 8228,1 KB en ONNX.
- No se especifica VRAM ni GPU recomendada; por el tamano, cabe con holgura en cualquier GPU consumer, incluido iGPU, si se quiere ejecutar con CUDA o DirectML.
- Tasas reportadas: 257.569 docs/s en CPU con ONNX Runtime y 6.613,5 docs/s end-to-end incluyendo el hashing.
- Opciones de despliegue: ONNX Runtime (unico runtime documentado); no se documentan vLLM, llama.cpp, Ollama ni TGI por tratarse de un clasificador y no de un modelo generativo.
- Latencia: no disponible de forma aislada; se infiere del throughput declarado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ru-edu-quality-scorer-onnx` | Clasificador de calidad educativa en ruso (n-gramas + MLP) | no disponible | no disponible | Apache 2.0 | ONNX en Hugging Face |
| Clasificadores de calidad tipo FineWeb-Edu | Clasificadores de calidad educativa (generales/multilingue) | no disponible | no disponible (clasificador, sin ventana) | dependiente de cada modelo | Hugging Face |
| GigaChat-2-Max | LLM generativo usado como fuente de anotacion | no disponible | no disponible | no disponible | no disponible |

Comparativa con valores numericos no disponible: la informacion proporcionada solo incluye datos del propio modelo, sin resultados de modelo comparable.

## Limitaciones y advertencias

- Las metricas de validacion son moderadas: Spearman 0,3312 y Macro-F1 0,6349, por lo que la puntuacion de calidad debe usarse como filtro orientativo y no como etiqueta exacta.
- Solo esta entrenado para ruso (`language: ru`); no debe aplicarse a otros idiomas sin validacion.
- Es un clasificador sin capacidades generativas, sin razonamiento y sin ventana de contexto: procesos los documentos como bolsas de n-gramas hasheados.
- El modelo es una destilacion de anotaciones de GigaChat-2-Max, por lo que hereda los sesgos del profesor y de la rubrica de evaluacion.
- No hay informacion sobre el dataset de entrenamiento ni sobre sus sesgos demograficos o de dominio.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte del autor.
- Repositorio sin descargas ni valoraciones en la fecha de publicacion, con lo que no hay evidencia comunitaria de uso en produccion.
- El enlace de busqueda adicional devuelto no es relevante para el modelo y se descarta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pogl16/ru-edu-quality-scorer-onnx
