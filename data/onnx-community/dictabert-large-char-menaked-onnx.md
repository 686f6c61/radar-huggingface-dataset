# onnx-community/dictabert-large-char-menaked-ONNX

## Resumen

DictaBERT-large-char-menaked es un modelo de clasificación de tokens a nivel de carácter especializado en la restauración de nikud (puntuación vocálica del hebreo) y de los puntos distintivos shin/sin. Lo desarrolla Dicta (dicta-il), una iniciativa israelí centrada en procesamiento de lenguaje natural hebreo, y esta ficha describe la conversión a ONNX publicada por la comunidad onnx-community para su uso con Transformers.js, incluido el motor de ML integrado en Firefox.

El modelo resuelve un problema muy concreto del hebreo escrito: el texto moderno se publica habitualmente sin nikud (ktiv male), lo que genera ambigüedad en la lectura y la pronunciación. DictaBERT-large-char-menaked predice, para cada carácter de la entrada, la clase de nikud correspondiente (29 clases) y el punto shin/sin (2 clases), lo que permite reconstruir la vocalización y desambiguar letras homógrafas.

La relevancia de esta variante ONNX es operativa: los pesos originales de Dicta se mantienen sin cambios en fp32, pero se empaquetan en formato ONNX para poder ejecutarse en el navegador mediante Transformers.js, sin backend de Python ni GPU. El repositorio ocupa 1,2 GB y la licencia es CC BY 4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), clasificación de tokens a nivel de carácter |
| Parametros totales | no disponible (variante "large" de DictaBERT; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo BERT; el límite práctico lo fija la longitud de secuencia configurada, no publicada en la informacion disponible) |
| Tipos de cuantizacion | pesos en fp32 (sin cuantizar) en esta exportación ONNX |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (repo de 1,2 GB), con soporte para Transformers.js |
| Modelo base | dicta-il/dictabert-large-char-menaked (revision 4dfc20b94565d7868e1c8c00bf039d38c071a062) |
| Pipeline | token-classification |
| Etiquetas de salida | 58 clases combinadas (29 de nikud x 2 de shin/sin) |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo BERT en su variante large, adaptado a clasificación de tokens sobre caracteres en lugar de subpalabras. El tokenizador es de nivel de carácter: el token i (tras el token [CLS]) corresponde al carácter i-1 de la entrada una vez eliminadas las marcas combinantes. El modelo original produce dos cabezas de salida, una de 29 clases de nikud y otra de 2 clases para el punto shin/sin; esta exportación las fusiona en una única salida de 58 etiquetas con la convención `N{n}S{s}` en el índice `2*n + s`, de modo que el logit de cada etiqueta combinada es la suma del logit de nikud y del de shin. La etiqueta de mayor probabilidad equivale exactamente al par de predicciones original.

Un detalle relevante del etiquetado: la clase 1 de `nikud_classes` (`<MAT_LECT>`) marca una letra (alef, vav o yod) que se omite en la escritura ktiv haser, lo que permite al modelo señalar material lectivo no representado explícitamente. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo ajuste fino con RLHF o DPO. Los pesos de esta conversión son los de Dicta sin modificar, en fp32, por lo que no hay una etapa adicional de entrenamiento en la exportación.

## Capacidades

- Predicción de nikud (puntuación vocálica) carácter a carácter sobre texto hebreo sin vocalizar.
- Predicción del punto distintivo shin/sin para desambiguar ש.
- Detección de letras omitidas en ktiv haser mediante la clase `<MAT_LECT>`.
- Clasificación de tokens a nivel de carácter, adecuada para tareas de restauración diacrítica y normalización ortográfica.
- Ejecución en navegador mediante Transformers.js, incluido el motor de ML integrado en Firefox.
- No soporta tool calling ni function calling: es un modelo de clasificación, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüe: no; está entrenado exclusivamente para hebreo.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Vocalización automática de textos hebreos para materiales educativos: el modelo añade nikud carácter a carácter, lo que permite generar versiones vocalizadas de libros de texto o material escolar sin intervención manual.
- Preparación de corpus para TTS en hebreo: un sintetizador de voz necesita la vocalización y la distinción shin/sin para pronunciar correctamente; este modelo actúa como paso previo de preprocesado en el pipeline.
- Desambiguación de homógrafos en buscadores y recuperación de información: restaurar el nikud reduce la ambigüedad léxica y mejora la coincidencia entre consultas y documentos en hebreo.
- Enriquecimiento de textos litúrgicos y bíblicos: la clase `<MAT_LECT>` permite identificar letras omitidas en ktiv haser, útil para herramientas de estudio de texto masorético.
- Aplicaciones web sin backend: al estar en ONNX y ser compatible con Transformers.js, puede integrarse en una extensión o página que vocalice texto en el propio navegador del usuario, sin enviar datos a un servidor.
- Normalización en pipelines de OCR de documentos hebreos: tras el reconocimiento óptico, el modelo restaura la vocalización y corrige la falta de puntos shin/sin antes de indexar el contenido.
- Herramientas de accesibilidad para lectores con dificultades: la vocalización automática facilita la lectura a personas que necesitan el nikud explícito para interpretar correctamente el texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ONNX ocupa 1,2 GB con pesos en fp32; la memoria de inferencia depende de la longitud de secuencia, pero al tratarse de un BERT large el grueso del coste está en los pesos.
- Inferencia en CPU viable: el modelo está pensado para ejecutarse en el navegador mediante Transformers.js, sin GPU.
- GPU recomendadas: no aplica de forma estricta; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraría la inferencia si se usa un runtime ONNX con soporte CUDA, aunque no es un requisito.
- Cabe en GPU consumer sin problema por tamaño, si bien el escenario objetivo es la ejecución en CPU dentro del navegador.
- Opciones de despliegue: Transformers.js (navegador, incluido el motor de ML de Firefox), runtime ONNX Runtime (CPU o GPU), y cualquier stack que consuma ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onnx-community/dictabert-large-char-menaked-ONNX | no disponible (BERT large) | no disponible | Nikud y shin/sin a nivel de carácter, hebreo | CC BY 4.0 | ONNX, Transformers.js |
| dicta-il/dictabert-large-char-menaked | no disponible (BERT large) | no disponible | Nikud y shin/sin a nivel de carácter, hebreo | CC BY 4.0 | PyTorch (Hugging Face) |
| Otros modelos de nikud en hebreo | no disponible | no disponible | Vocalización hebrea | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está cubierta en la información proporcionada; los datos de rendimiento comparado no están disponibles.

## Limitaciones y advertencias

- Modelo específico de hebreo: no funciona con otros idiomas y no debe esperarse transferencia a lenguas semíticas distintas.
- Es un modelo de clasificación de tokens, no generativo: no produce texto libre, solo etiquetas por carácter.
- Riesgo de error en palabras raras, nombres propios, neologismos y texto con ortografía no estándar, donde la vocalización puede ser ambigua incluso para hablantes nativos.
- La salida combinada de 58 etiquetas exige interpretar correctamente la convención `N{n}S{s}`; un uso incorrecto del índice puede producir lecturas erróneas del par nikud/shin.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución a Dicta y a la conversión de onnx-community; conviene revisar los términos de la licencia del modelo base.
- No se dispone de información sobre sesgos específicos del corpus de entrenamiento ni sobre evaluación de robustez.
- Al ejecutarse en el navegador, el rendimiento depende del dispositivo del usuario; no hay datos publicados de latencia para esta exportación.
- La fecha de creación del repositorio indicada en los metadatos (2026-12-04) debe tratarse con cautela; no se dispone de información adicional que la confirme.

## Enlaces

- Repositorio ONNX: https://huggingface.co/onnx-community/dictabert-large-char-menaked-ONNX
- Modelo base: https://huggingface.co/dicta-il/dictabert-large-char-menaked
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
