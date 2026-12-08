# rolf-mozilla/form-autofill-embed

## Resumen

`form-autofill-embed` es un codificador de características (feature extraction) desarrollado por rolf-mozilla para el sistema de autocompletado de formularios de direcciones de Firefox. Se trata de un modelo BERT derivado de Multilingual-MiniLM, podado a 4 capas y con un vocabulario reducido de 14.596 tokens, que forma parte de un conjunto de dos piezas junto con `rolf-mozilla/form-autofill-head`. Su función concreta es generar embeddings de campos de formulario que, combinados con el contexto (campo anterior y siguiente), permiten clasificar cada campo dentro de una taxonomía de 66 etiquetas.

La versión 1.0.0 unifica los antiguos modelos separados multilingüe (v0.3.4), alemán (v0.3.5) e inglés (v0.3.6) en un único modelo "worldwide". El modelo está diseñado para ejecutarse en el navegador mediante transformers.js con pesos ONNX cuantizados a int8, con un tamaño total de descarga de 17,62 MB, lo que lo hace adecuado para inferencia local en el cliente sin dependencia de servicios externos.

Su relevancia radica en que demuestra un caso de uso de modelos de lenguaje compactos en producción dentro de un navegador: clasificación de campos de formulario con contexto multilingüe, cuantización int8 prácticamente sin pérdida y una arquitectura de triple codificador que incorpora información contextual de campos vecinos. La ficha se limita a la información publicada en la model card; no hay datos de entrenamiento detallados ni benchmarks estándar (MMLU, GLUE, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (Multilingual-MiniLM podado a 4 capas) |
| Parametros totales | no disponible (tamano int8: encoder 13,30 MB + tokenizer 1,24 MB + head 3,05 MB = 17,62 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (per-channel + reduce_range); se evaluó 4-bit y se descartó |
| Idiomas soportados | multilingüe (worldwide); pruebas en japones, aleman, polaco, ingles y 41 locales de cola |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js) |
| Vocabulario | 14.596 tokens |
| Taxonomia de salida | 66 etiquetas |
| Pooling | media enmascarada sobre `last_hidden_state` |
| Entrada del head fusionado | 1920 = concat[cur, prev, next, cur−prev, cur−next] |

## Arquitectura y entrenamiento

El modelo es un codificador BERT de tipo MiniLM multilingüe podado a 4 capas y con vocabulario reducido a 14.596 tokens. Forma parte de un sistema de "triple encoder": cada campo de formulario se codifica junto con su contexto (campo anterior y siguiente), y las representaciones se concatenan en un vector de 1920 dimensiones (cur, prev, next, cur−prev, cur−next) que alimenta un head de clasificación de dos cabezas (`twoHead = true`) con 66 etiquetas. El pooling es una media enmascarada sobre `last_hidden_state`. Las características de entrada declaradas son `regex_hint`, `select_option` e `input_attributes` (modelo con hints).

No se detalla en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO; esa información no está disponible. Sí se indica que los datos de evaluación incluyen slices específicos por idioma (japones, aleman, polaco, ingles, 41 locales de cola) y que el modelo se entrena etiquetando campos de furigana como `other` para desincentivar su relleno incorrecto, aunque la cobertura es parcial. La cuantización int8 se describe como prácticamente sin pérdida (desviación máxima de 0,11 puntos sobre ~26.000 filas de held-out), y la cuantización de 4 bits se descartó porque omite la tabla de embeddings y resulta en un tamaño mayor (28,4 MB) sin ganancia de precisión.

## Capacidades

- Extracción de características (feature extraction) para clasificación de campos de formulario de direcciones.
- Codificación contextual de triple entrada: incorpora campo actual, anterior y siguiente.
- Clasificación multilingüe en 66 etiquetas de campos de dirección.
- Soporte de hints mediante regex y atributos de entrada (`regex_hint`, `select_option`, `input_attributes`).
- Ejecución en navegador mediante transformers.js con pesos ONNX int8.
- Manejo parcial de furigana japonesa (objetivo de entrenamiento, no garantía).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente de extracción de características.

## Casos de uso

- Autocompletado de direcciones en Firefox: el modelo clasifica cada campo del formulario (nombre, dirección, código postal, etc.) para que el navegador rellene los datos del usuario de forma automática y local.
- Relleno de formularios en páginas multilingües: al ser un modelo worldwide, cubre formularios en japones, aleman, polaco, ingles y 41 locales adicionales sin necesidad de modelos separados por idioma.
- Procesamiento en el cliente sin servidor: con 17,62 MB en int8 y ejecución vía transformers.js, la inferencia ocurre en el navegador, lo que preserva la privacidad de los datos del usuario.
- Clasificación de campos en formularios de comercio electrónico: identifica campos de dirección de envío y facturación para agilizar el checkout.
- Integración en extensiones o navegadores basados en Firefox: el par encoder+head se puede desplegar como conjunto para autocompletado de direcciones en productos derivados.
- Evaluación de pipelines de autocompletado: sirve como referencia para medir precisión por idioma y por tipo de campo en conjuntos held-out.
- Investigación en clasificación de formularios: la arquitectura de triple encoder con contexto de campos vecinos es reutilizable para tareas de etiquetado secuencial de campos.

## Benchmarks y rendimiento

Resultados de precisión en held-out publicados en la model card:

| Slice | v1.0.0 | v0.3.4 (multilingue) |
|---|---|---|
| Japones (951 filas, 101 formularios, 62 dominios) | 94,1% | 79,1% |
| Aleman (16.113 filas, 2.479 formularios disjuntos por dominio) | 96,8% | 92,9% |
| Polaco (7.838 filas) | 96,3% | 90,3% |
| Idiomas de cola (3.577 filas, 41 locales) | 90,4% | 90,0% |
| Tail gold (1.375 filas, 1.092 formularios) | 71,1% | 66,9% |
| Ingles (878 filas) | 95,3% | 95,6% |

En aleman, el modelo está estadísticamente empatado con el especialista aleman v0.3.5 en los únicos datos limpios para ambos (789 filas, p=0,81). No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo corre en el navegador con un tamaño de descarga de 17,62 MB en int8.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para ejecución en CPU del cliente vía transformers.js.
- Cabe en cualquier dispositivo con navegador moderno; no necesita GPU de consumo.
- Opciones de despliegue: transformers.js (ONNX) en el navegador; el par encoder+head debe desplegarse junto en la misma revisión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| form-autofill-embed v1.0.0 | 4 capas MiniLM, vocab 14.596 | no disponible | Apache 2.0 | Clasificación de campos de formulario, multilingüe |
| form-autofill-embed v0.3.4 (multilingue) | no disponible | no disponible | Apache 2.0 | Versión anterior, superada por v1.0.0 |
| form-autofill-head | no disponible | no disponible | Apache 2.0 | Head de clasificación complementario |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente de extracción de características; no genera texto ni razona de forma general.
- La supresión de furigana japonesa es parcial: en el corpus de prueba de Firefox, 9 de 10 campos `phonetic-*` seguían clasificándose como `given-name`/`family-name`, y campos como `lastNameKana` y `phoneticFamilyName` se rellenan en la práctica. Tratar la supresión como objetivo de entrenamiento, no como contrato.
- No se documentan sesgos conocidos ni riesgos de alucinación; al ser un clasificador, el riesgo principal es la clasificación errónea de campos.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la compatibilidad con el par encoder+head en la misma revisión.
- No hay datos sobre longitud de contexto máxima ni sobre el número de tokens de entrenamiento.
- El modelo está pensado para el ecosistema Firefox y transformers.js; su uso fuera de ese entorno requiere validación adicional.
- La cobertura de idiomas de cola es limitada (71,1% en tail gold), lo que puede afectar a formularios poco comunes.

## Enlaces

- Hugging Face: https://huggingface.co/rolf-mozilla/form-autofill-embed
- Modelo complementario (head): https://huggingface.co/rolf-mozilla/form-autofill-head
