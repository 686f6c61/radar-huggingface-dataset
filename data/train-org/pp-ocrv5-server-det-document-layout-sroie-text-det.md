# train-org/pp-ocrv5-server-det-document-layout-sroie-text-det

## Resumen

`train-org/pp-ocrv5-server-det-document-layout-sroie-text-det` es un modelo de deteccion de texto derivado de PaddlePaddle/PP-OCRv5_server_det_safetensors, ajustado por el usuario `train-org` mediante Hugging Face Jobs sobre hardware `a10g-small`. Se trata de un detector de cajas de texto orientado a documentos, con posible aplicacion en tareas de layout documental y extraccion de campos en documentos tipo SROIE (recibos), aunque la model card no especifica la composicion del dataset de entrenamiento.

El modelo cuenta con 21.979.682 parametros (aproximadamente 22 millones) y se distribuye en formato safetensors con licencia Apache 2.0. Es un modelo pequeno, pensado para inferencia de deteccion de texto en pipelines OCR, no para generacion de lenguaje. Su relevancia practica esta limitada por la ausencia de documentacion sobre el dataset, los idiomas soportados y los casos de uso previstos, asi como por unos resultados de validacion modestos (Hmean 0.7801 en el ultimo checkpoint).

La model card es auto-generada por el Trainer y contiene secciones vacias ("More information needed") en descripcion, usos previstos y datos de entrenamiento, lo que reduce la trazabilidad del ajuste. No se han publicado resultados de benchmarks en el model-index (la lista de resultados esta vacia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de PP-OCRv5_server_det, detector de texto) |
| Parametros totales | 21.979.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de deteccion, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de PaddlePaddle/PP-OCRv5_server_det_safetensors, un detector de texto del ecosistema PaddleOCR. La model card no detalla la arquitectura interna (backbone, cabeza de deteccion, tipo de representacion de cajas), por lo que se indica como no disponible. El pipeline declarado es `object-detection` y la libreria es `transformers`, con 21.979.682 parametros.

El entrenamiento se realizo con Hugging Face Jobs en hardware `a10g-small`, con los siguientes hiperparametros: learning rate 0.0001, batch de entrenamiento 8, batch de evaluacion 1, semilla 42, optimizador AdamW torch fused (betas 0.9/0.999, epsilon 1e-08), scheduler coseno con warmup del 10 % y 320 pasos de entrenamiento. El dataset de entrenamiento no se especifica ("unknown dataset"). Las versiones de framework son Transformers 5.27.0, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de texto en imagenes de documentos (cajas de texto), segun el pipeline `object-detection` y el modelo base PP-OCRv5_server_det.
- Posible aplicacion a layout documental y extraccion de campos en documentos tipo SROIE, segun el nombre del modelo; no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Digitalizacion de recibos y facturas: el modelo puede detectar las regiones de texto en imagenes de documentos tipo SROIE para alimentar un OCR posterior y extraer campos como fecha, comercio o total; es adecuado por su tamano reducido (22 M de parametros) y su orientacion a deteccion en documentos.
- Preprocesado en pipelines OCR: integrado antes de un reconocedor de texto, permite localizar lineas y bloques de texto en escaneos; su licencia Apache 2.0 facilita su inclusion en productos comerciales.
- Analisis de layout documental: las cajas detectadas pueden usarse para inferir la estructura de un documento (cabecera, cuerpo, pie) en sistemas de gestion documental.
- Procesamiento por lotes en servidores modestos: con 22 M de parametros, cabe en GPUs de consumo y en CPU, lo que permite desplegarlo en entornos con recursos limitados para digitalizacion masiva.
- Extraccion de informacion en entornos de investigacion: util como linea base para experimentos de deteccion de texto en documentos, comparando con otros detectores del ecosistema PaddleOCR.
- Automatizacion de archivo documental: deteccion de zonas de texto para recortar y clasificar documentos escaneados en flujos de archivo y cumplimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion no especificado):

| Metrica | Valor (checkpoint final, paso 320) |
|---|---|
| Loss | 2.0406 |
| Precision | 0.8572 |
| Recall | 0.7157 |
| Hmean | 0.7801 |

Evolucion durante el entrenamiento:

| Epoca | Paso | Validation loss | Precision | Recall | Hmean |
|---|---|---|---|---|---|
| 1.0127 | 80 | 2.4072 | 0.8702 | 0.7527 | 0.8072 |
| 2.0253 | 160 | 2.1261 | 0.8655 | 0.7330 | 0.7938 |
| 3.0380 | 240 | 2.0903 | 0.8634 | 0.7271 | 0.7894 |
| 4.0506 | 320 | 2.0406 | 0.8572 | 0.7157 | 0.7801 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el model-index no contiene resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 21.979.682 parametros en fp32 el peso ocupa aproximadamente 88 MB, por lo que la VRAM necesaria es muy baja (por debajo de 1 GB en la mayoria de configuraciones, dependiendo del tamano de imagen y del batch).
- GPU recomendadas: el entrenamiento se realizo en `a10g-small`; para inferencia es suficiente cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A10G, A100 o H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: al estar en formato `transformers` con safetensors, puede servirse con la pipeline de object-detection de Transformers, con TGI si el pipeline es compatible, o exportarse a otros runtimes; no se documentan opciones especificas como vLLM, llama.cpp u Ollama (no aplicables a un detector de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pp-ocrv5-server-det-document-layout-sroie-text-det | 21.979.682 | no disponible | Hmean 0.7801 (validacion propia) | apache-2.0 | Hugging Face |
| PaddlePaddle/PP-OCRv5_server_det_safetensors (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros detectores PP-OCRv5 | no disponible | no disponible | no disponible | no disponible | Hugging Face / PaddleOCR |

No se dispone de datos publicados de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La model card es auto-generada y contiene secciones sin completar (descripcion, usos previstos, datos de entrenamiento), lo que impide conocer el dominio real de aplicacion y la composicion del dataset.
- El rendimiento en validacion es modesto y decrece a lo largo del entrenamiento: el Hmean baja de 0.8072 (paso 80) a 0.7801 (paso 320), con recall en descenso (0.7527 a 0.7157); el checkpoint final no es necesariamente el mejor.
- No se especifican los idiomas soportados ni el tipo de documentos usados en el ajuste; el uso en dominios distintos (documentos no tipo SROIE, otros idiomas) puede degradar el rendimiento.
- Riesgo de falsos negativos en la deteccion de texto (recall 0.7157), relevante en pipelines OCR donde una caja no detectada implica perdida de informacion.
- No hay informacion sobre sesgos, robustez ante ruido, rotaciones o imagenes de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base de PaddlePaddle conviene verificar las condiciones del modelo original antes de su explotacion en produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni razonamiento; no debe evaluarse con benchmarks de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/train-org/pp-ocrv5-server-det-document-layout-sroie-text-det
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det_safetensors
