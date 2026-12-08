# rolf-mozilla/form-autofill-head

## Resumen

`rolf-mozilla/form-autofill-head` es la cabeza de clasificación (fusion head) del sistema de autocompletado de formularios que Mozilla integra en Firefox. No es un modelo de lenguaje generativo, sino un clasificador ligero que recibe embeddings ya fusionados y produce logits sobre 66 clases correspondientes a campos de formulario. Se distribuye como un único fichero ONNX de 3,05 MB pensado para ejecutarse en el navegador mediante transformers.js.

El modelo está diseñado para emparejarse con el codificador `rolf-mozilla/form-autofill-embed` en la misma revisión: el codificador genera cinco vectores por muestra (contexto actual, anterior y siguiente, más dos diferencias) que se concatenan en un tensor de 1920 dimensiones; esta cabeza los proyecta a 66 logits que indican qué tipo de campo es cada input del formulario (nombre, correo, teléfono, dirección, etc.).

Su relevancia es práctica: permite clasificar campos de formulario localmente, sin enviar datos a un servidor, con un coste computacional mínimo y verificado numéricamente frente a la implementación de referencia en safetensors. La licencia Apache 2.0 facilita su reutilización e integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red feed-forward de dos capas: Linear(1920→384) → GELU → Linear(384→66) |
| Parametros totales | No disponible (pesos en ONNX de 3,05 MB; estimación aproximada de ~762.000 parámetros por cálculo 1920×384 + 384×66) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del codificador asociado; la cabeza opera sobre un vector fijo de 1920 dimensiones) |
| Tipos de cuantizacion | No disponible (el modelo se publica en fp32) |
| Idiomas soportados | No disponible (la model card indica "worldwide", sin listado explícito) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (single-file, fp32) |

## Arquitectura y entrenamiento

La cabeza es una red neuronal de dos capas totalmente conectadas: una proyección de 1920 a 384 dimensiones, una activación GELU y una proyección final de 384 a 66 clases. El vector de entrada de 1920 dimensiones se construye concatenando cinco componentes de 384 dimensiones cada uno: el embedding del campo actual (`e_cur`), el del campo anterior (`e_prev`), el del siguiente (`e_next`), y las diferencias `e_cur−e_prev` y `e_cur−e_next`. Esta construcción permite al clasificador incorporar información de contexto posicional dentro del formulario.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card solo indica que el modelo se ha verificado numéricamente frente a la cabeza de referencia en safetensors: la diferencia máxima de logits es de 8,1e-6 y no hay discrepancias de argmax sobre 2.560 muestras, lo que garantiza equivalencia funcional con la implementación original.

## Capacidades

- Clasificación de campos de formulario en 66 clases (tipos de campo como nombre, correo, teléfono, dirección, etc.).
- Extracción de características (`feature-extraction`) sobre el vector fusionado de entrada.
- Clasificación de texto (`text-classification`) según el pipeline declarado.
- Ejecución en navegador mediante transformers.js y ONNX Runtime Web.
- Inferencia local sin conexión, apta para entornos con requisitos de privacidad.
- Integración con el codificador `form-autofill-embed` para el pipeline completo de autocompletado.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Autocompletado de formularios en Firefox: la cabeza clasifica cada campo de un formulario web para que el navegador sugiera el dato correcto del usuario (nombre, correo, dirección) sin salir del dispositivo.
- Extensiones de navegador con relleno de formularios: integrada vía transformers.js, permite a desarrolladores de extensiones ofrecer autocompletado local con un modelo de 3 MB y sin dependencias de servidor.
- Procesamiento por lotes de formularios en backend: al ser un ONNX pequeño, puede ejecutarse en CPU para clasificar campos de formularios capturados o analizados fuera del navegador.
- Investigación en clasificación de campos web: sirve como cabeza de referencia para experimentos sobre representaciones contextuales de campos de formulario.
- Aplicaciones de accesibilidad: ayuda a identificar la semántica de campos en formularios mal etiquetados, mejorando la experiencia con lectores de pantalla.
- Pipelines de extracción de datos estructurados: combinada con el codificador, permite mapear campos de formularios a esquemas de datos de contacto o dirección.
- Despliegue en entornos con restricciones de privacidad: al no requerir envío de datos a la nube, encaja en contextos regulados donde el contenido de los formularios no puede salir del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la verificación de equivalencia numérica con la implementación de referencia: diferencia máxima de logits de 8,1e-6 y cero discrepancias de argmax sobre 2.560 muestras.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB en fp32 (3,05 MB de pesos ONNX más buffers de activación para lotes pequeños).
- GPU recomendadas: no requiere GPU; está pensado para ejecución en CPU o en el navegador.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles; también funciona en CPU sin aceleración.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime (CPU/GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos por muestra en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (cabezas de clasificación de campos de formulario empaquetadas para navegador).

## Limitaciones y advertencias

- Depende obligatoriamente del codificador `rolf-mozilla/form-autofill-embed` en la revisión correspondiente; no funciona de forma autónoma.
- Requiere que la entrada sea un vector fusionado de 1920 dimensiones con el formato exacto especificado; cualquier desviación invalida la clasificación.
- No se documentan sesgos conocidos ni el dataset de entrenamiento, lo que dificulta evaluar su comportamiento en dominios o idiomas no representados.
- Riesgo de clasificación errónea en formularios con estructuras atípicas, campos sin etiqueta o contextos alejados de la distribución de entrenamiento.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y las condiciones del codificador asociado antes de desplegar el pipeline completo.
- El modelo se publica en fp32; no se documentan versiones cuantizadas, lo que limita optimizaciones adicionales de tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rolf-mozilla/form-autofill-head
- Codificador asociado: https://huggingface.co/rolf-mozilla/form-autofill-embed
