# RUNorm/RUNorm_v2

## Resumen

RUNorm v2 es un conjunto de pesos para el paquete Python `runorm` (versión 2), una herramienta de normalización de texto en ruso orientada a la síntesis de voz (TTS). Convierte números, fechas, importes monetarios, unidades de medida, abreviaturas y texto en alfabeto latino a palabras en ruso con las declinaciones correctas, resolviendo ambigüedades que dependen del contexto.

El repositorio no contiene un único modelo generativo, sino cuatro artefactos de un pipeline: un clasificador de slots (34,4 M parámetros), un modelo "reader" que decide cómo expandir abreviaturas y leer ciertos tokens (40,9 M parámetros), un transliterador kirílico basado en un char-RoFormer propio (8,6 M parámetros) y grafos ONNX para ejecución en CPU. El clasificador y el reader parten de `deepvk/RuModernBERT-small`, ajustado por separado para cada tarea.

Es relevante para desarrolladores que construyen sistemas TTS en ruso: la normalización es un paso obligatorio antes de la síntesis y los enfoques basados solo en reglas fallan en casos dependientes de contexto (casos gramaticales, abreviaturas polisémicas, latinismos fuera de diccionario). RUNorm v2 combina reglas y diccionarios con modelos neuronales pequeños, de forma que puede ejecutarse en CPU sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos: clasificador de slots y reader sobre `deepvk/RuModernBERT-small` (encoder tipo BERT/RoBERTa moderno) + transliterador char-RoFormer propio; grafos ONNX para CPU |
| Parámetros totales | 83,9 M sumando los tres modelos neuronales (34,4 M + 40,9 M + 8,6 M); el repositorio pesa 0,6 GB |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; se distribuyen grafos ONNX para CPU, sin cuantizaciones documentadas |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT (código, datos y pesos) |
| Formato de pesos | ONNX (grafo para CPU) y pesos del paquete `runorm` en subdirectorios (`case_clf_prod/`, `reader_prod/`, `tag_translit/`, `onnx/`); el formato exacto de los pesos no ONNX no está detallado en la información disponible |

## Arquitectura y entrenamiento

El pipeline se compone de tres modelos neuronales y una capa de reglas y diccionarios que viaja dentro del propio paquete `runorm`. El clasificador de slots (`case_clf_prod`, 34,4 M de parámetros) predice tipo, caso, género y número de los tokens numéricos y simbólicos. El reader (`reader_prod`, 40,9 M) elige la expansión de abreviaturas y el modo de lectura. Ambos se obtuvieron ajustando `deepvk/RuModernBERT-small` de forma independiente, por lo que sus backbones no son compartidos. El transliterador (`tag_translit`, 8,6 M) es un char-RoFormer entrenado desde cero, sin preentrenamiento, que asigna una etiqueta de lectura a cada letra latina.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición de los datasets ni si se emplearon técnicas de alineamiento como RLHF o DPO. El autor indica que el origen de los datos de entrenamiento está desglosado archivo por archivo en el fichero NOTICE del repositorio de código: parte de los diccionarios deriva de Wikipedia y Google TN (CC BY-SA 4.0) y las lecturas de palabras inglesas se generaron con espeak-ng. Los modelos neuronales son opcionales: con `RUNorm(ml=False)` el pipeline funciona solo con reglas y diccionarios, y las redes se reservan para los casos en que el contexto es determinante.

## Capacidades

- Normalización de texto ruso para TTS: expansión de números, fechas, importes monetarios y unidades de medida a palabras con la declinación correcta.
- Resolución de casos gramaticales ambiguos dependientes de contexto (por ejemplo, el caso exigido por una construcción preposicional).
- Expansión de abreviaturas, incluida la desambiguación de abreviaturas polisémicas según el contexto.
- Transliteración y lectura de texto en alfabeto latino fuera de diccionario mediante un modelo carácter a carácter.
- Funcionamiento en modo solo reglas (`RUNorm(ml=False)`) cuando no se dispone de los pesos neuronales.
- Ejecución en CPU mediante grafos ONNX, sin necesidad de GPU.
- Compatibilidad hacia atrás con la API de RUNorm v1 (`RUNorm().load(model_size="big", device="cpu", workdir=...)`).
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes: es un componente especializado de preprocesado.

## Casos de uso

- Preprocesado de texto para TTS en ruso: insertar `rn.norm(texto)` como paso previo al sintetizador para que "15 450 ₽" se lea como "пятнадцать тысяч четыреста пятьдесят рублей" y no como dígitos sueltos. Es el caso de uso principal declarado por el autor.
- Locución automática de noticias y boletines: los textos periodísticos contienen fechas, cifras y abreviaturas (№, руб., тыс.) que el modelo expande con la declinación adecuada antes de pasar al motor de voz.
- Audiolibros y narración de documentos: normalización de importes, unidades y fechas en textos largos donde las reglas fijas fallan por contexto gramatical.
- Asistentes de voz y sistemas de respuesta hablada: lectura correcta de direcciones, números de pedido o referencias alfanuméricas que mezclan cirílico y latín.
- Integración en pipelines de accesibilidad: conversión de contenidos escritos (facturas, extractos, formularios) a audio para usuarios con discapacidad visual, donde la precisión en importes y fechas es crítica.
- Servicios de atención telefónica automatizada en ruso: normalización de respuestas generadas por plantillas antes de la síntesis, con ejecución en CPU en el propio servidor de telefonía.
- Evaluación y depuración de motores TTS: uso del pipeline como referencia para comparar cómo distintos sintetizadores interpretan números y abreviaturas.

## Benchmarks y rendimiento

El autor publica métricas de evaluación del pipeline completo, no benchmarks académicos estándar:

| Evaluación | Resultado |
|---|---|
| Coincidencia exacta por carácter sobre 12 800 líneas de 52 dominios cotidianos | 84,3 % |
| Coincidencia exacta excluyendo discrepancias de política deliberada (estilo de fracciones, latinismos en la salida) | 88,8 % |
| Entidades leídas correctamente sobre 501 líneas de texto real con anotación manual | 87,4 % |
| Líneas sin ningún error sobre las mismas 501 líneas | 86,0 % |
| Líneas con corrupción del texto | 1 de 501 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto; el repositorio incluye grafos ONNX específicos para CPU (297 MB) y el paquete permite `device="cpu"`.
- VRAM estimada: no aplica en el modo CPU; no se documenta requisito de GPU.
- GPU recomendadas: no disponible; no se menciona soporte GPU en la información proporcionada.
- Cabe en cualquier equipo consumer: el conjunto completo de pesos ocupa 0,6 GB y el modo solo reglas no requiere descarga de modelos.
- Opciones de despliegue: paquete Python `runorm` desde PyPI (descarga automática del repositorio en la primera llamada), ejecución con ONNX Runtime en CPU y modo `ml=False` sin pesos neuronales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de normalización de texto ruso para TTS con datos públicos de parámetros, contexto y rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RUNorm v2 | 83,9 M (tres modelos) | no disponible | MIT | Hugging Face + PyPI |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una versión temprana: el autor advierte explícitamente de que la API no está congelada y las métricas cambian entre versiones.
- Solo cubre ruso; no hay soporte multilingüe más allá de la lectura de latinismos.
- Riesgo de errores en construcciones ambiguas: la tasa de entidades leídas correctamente es del 87,4 % en texto real anotado, por lo que en producción conviene validar los dominios propios.
- La expansión de abreviaturas y la lectura de latinismos depende de los modelos neuronales; en modo `ml=False` estos casos se resuelven solo con reglas y diccionarios y pueden degradarse.
- Origen de datos con obligaciones de atribución: parte de los diccionarios deriva de Wikipedia y Google TN bajo CC BY-SA 4.0 y las lecturas inglesas de espeak-ng; el autor remite al fichero NOTICE del repositorio de código para el desglose por archivo.
- La licencia MIT del repositorio no elimina las obligaciones de las licencias de los datos de origen; conviene revisar el NOTICE antes de redistribuir.
- No es un modelo de propósito general: no genera texto ni razona, por lo que no debe emplearse fuera del ámbito de normalización.
- No se documentan límites de longitud de entrada ni comportamiento con entradas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/RUNorm/RUNorm_v2
- Paquete PyPI: https://pypi.org/project/runorm/
- Repositorio de código con NOTICE: https://github.com/Den4ikAI/runorm
- Modelo base del clasificador y el reader: `deepvk/RuModernBERT-small` (referenciado en la model card; no se proporciona URL directa en la información disponible)
