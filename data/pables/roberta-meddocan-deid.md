# pables/roberta-meddocan-deid

## Resumen

`pables/roberta-meddocan-deid` es un modelo de clasificación de tokens (token classification) basado en RoBERTa, especializado en la desidentificación de informes clínicos en español. Lo desarrolla el usuario pables y parte del modelo base `PlanTL-GOB-ES/roberta-base-biomedical-clinical-es`, sobre el que se ha realizado un ajuste fino con el corpus MEDDOCAN para detectar 22 tipos de datos personales: nombres, edades, fechas, direcciones, números de identificación, datos de contacto, hospitales y otros.

El modelo tiene 125.422.125 parámetros (un transformer encoder tipo RoBERTa-base) y está orientado a una tarea concreta de privacidad: enmascarar datos personales en texto clínico antes de compartirlo o procesarlo. Su rasgo diferencial es que fue entrenado y seleccionado para minimizar el número de entidades personales que quedan sin cubrir (fugas), no para maximizar F1. Incluye un punto de operación de alta recall guardado en `operating_point.json` que reduce las fugas al 0,11 % en el conjunto de test de MEDDOCAN, a costa de un sobre-enmascaramiento del 1,07 %.

Es relevante porque la desidentificación de datos clínicos es un requisito habitual en proyectos de investigación y despliegues sanitarios, y este modelo ofrece una alternativa ligera (0,5 GB de repositorio) y ejecutable en GPU consumer, con documentación explícita de sus límites y de cómo reproducir sus resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) |
| Parametros totales | 125.422.125 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana, con solapamiento de 128 tokens entre ventanas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (español) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer encoder tipo RoBERTa-base adaptado a clasificación de tokens con 22 etiquetas de entidades personales. El modelo base `PlanTL-GOB-ES/roberta-base-biomedical-clinical-es` aporta el preentrenamiento en dominio biomédico y clínico en español. El ajuste fino se realizó sobre el corpus MEDDOCAN: 500 informes para entrenamiento y 250 para seleccionar la época y el umbral, reservando 250 informes de test que se evaluaron una sola vez al final.

El procedimiento de entrada divide los informes largos en ventanas de 512 tokens con solapamiento de 128, y asigna la etiqueta al primer subword de cada palabra. La receta de entrenamiento emplea learning rate 5e-5, batch de 16 ventanas, 10 % de warm-up, weight decay 0.01, 10 épocas y semilla 42; se conservó la época 7 por ser la de menor tasa de fuga en dev. El coste de entrenamiento fue de unos 7 minutos en una T4 y la inferencia tarda 16 ms por informe en la misma GPU. La innovación destacable no es arquitectónica, sino de decisión: un umbral sobre la probabilidad de la etiqueta `O` que permite operar en modo de alta recall, dejando sin enmascarar una palabra solo si P(O) alcanza dicho umbral.

## Capacidades

- Detección de 22 tipos de datos personales en texto clínico en español: nombres, edades, fechas, direcciones, números de identificación, datos de contacto, hospitales y otros.
- Clasificación de tokens a nivel de palabra, con etiquetas asignadas al primer subword.
- Procesamiento de informes largos mediante ventanas de 512 tokens con solapamiento de 128.
- Modo de alta recall configurable mediante umbral sobre P(O), orientado a maximizar la cobertura de enmascaramiento.
- Salida de probabilidades por palabra, lo que permite construir spans de entidades y aplicar reglas de enmascaramiento.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente de clasificación de tokens.
- Capacidad multilingüe limitada al español (idioma declarado: es).

## Casos de uso

- Anonimización previa a la publicación de informes clínicos: el modelo detecta nombres, fechas, identificadores y contactos en informes en español y permite enmascararlos antes de compartir el texto con terceros o incluirlo en un dataset de investigación.
- Preparación de datasets clínicos para investigación: se aplica el modo de alta recall para reducir al mínimo las entidades personales que quedan sin cubrir antes de liberar o analizar los datos, con revisión humana posterior.
- Cumplimiento de requisitos de privacidad en pipelines de datos sanitarios: integrado como paso previo a procesos de extracción de información o entrenamiento de modelos, enmascara datos personales en texto que va a salir del entorno controlado.
- Preprocesamiento para sistemas de NLP clínico: se usa como filtro de desidentificación antes de pasar informes a modelos de resumen, codificación CIE o extracción de entidades clínicas, evitando que datos personales entren en etapas posteriores.
- Revisión asistida de textos antes de su uso en demos o entornos de desarrollo: el modelo marca las entidades personales para que un revisor las confirme o ajuste, aprovechando su salida a nivel de palabra.
- Evaluación comparativa de enfoques de desidentificación: el repositorio del autor incluye comparación con un CRF y un LLM local, por lo que el modelo sirve como referencia reproducible en estudios de desidentificación clínica en español.

## Benchmarks y rendimiento

Resultados en el conjunto de test de MEDDOCAN (250 informes, 5.661 entidades). Una entidad cuenta como fugada si queda sin cubrir alguna de sus letras o dígitos, independientemente del tipo asignado. El sobre-enmascaramiento es la proporción de letras y dígitos ordinarios que se enmascaran.

| Configuracion | Entidades fugadas [IC 95 %] | Informes sin fuga | Sobre-enmascaramiento | Strict F1 |
|---|---:|---:|---:|---:|
| Por defecto (etiqueta más probable) | 1,22 % [0,69; 1,96] | 84,0 % | 0,10 % | 0,955 |
| Alta recall (umbral sobre P(O)) | 0,11 % [0,03; 0,20] | 97,6 % | 1,07 % | 0,826 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 125 M de parámetros en fp32 el modelo ocupa aproximadamente 0,5 GB de pesos, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: el autor reporta entrenamiento e inferencia en una T4 (16 ms por informe). Por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: sí, con amplio margen.
- Opciones de despliegue: transformers con `AutoModelForTokenClassification` y `AutoTokenizer`; el autor recomienda usar el código de su repositorio (`encode_docs`, `predict_window_probs`, `spans_from_probs`, `word_probs`) en lugar de un `pipeline("token-classification")` genérico, porque este último divide las palabras de forma distinta, no aplica ventanas a informes largos ni usa el umbral.
- Latencia y throughput estimados: 16 ms por informe en T4 según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pables/roberta-meddocan-deid | 125,4 M | 512 tokens por ventana (solapamiento 128) | Desidentificación clínica en español (22 tipos) | Apache 2.0 | Hugging Face |
| PlanTL-GOB-ES/roberta-base-biomedical-clinical-es | 125 M aprox. | 512 tokens | Modelo base biomédico/clínico en español (no ajustado a desidentificación) | Apache 2.0 | Hugging Face |
| CRF (comparado en el repositorio del autor) | no disponible | no disponible | Desidentificación clínica en español | no disponible | Repositorio del autor |
| LLM local (comparado en el repositorio del autor) | no disponible | no disponible | Desidentificación clínica en español | no disponible | Repositorio del autor |

No se dispone de resultados numéricos de los comparadores en la información proporcionada; el autor indica que su repositorio incluye una comparación con un CRF y un LLM local, pero no se detallan sus cifras.

## Limitaciones y advertencias

- No apto para uso sin supervisión: el modelo no detecta todo, por lo que una persona debe revisar la salida.
- Entrenado con datos personales sintéticos sobre informes de casos publicados, no con historiales hospitalarios reales. Gran parte de los datos aparece en cabeceras ordenadas, por lo que cabe esperar peores resultados en notas clínicas reales hasta que se valide.
- Los tipos raros son débiles: en la configuración por defecto nunca predice profesiones, números de fax, centros de salud ni el tipo "other". El tipo `ID_EMPLEO_PERSONAL_SANITARIO` no tenía ejemplos de entrenamiento.
- En el modo de alta recall, los tipos y los límites de las entidades son menos fiables: está pensado para enmascarar, no para extraer información.
- Se entrenó una sola vez, por lo que los intervalos de confianza no cubren la aleatoriedad del entrenamiento.
- El uso de `pipeline("token-classification")` estándar invalida los resultados reportados: no segmenta las palabras igual, no aplica ventanas a informes largos ni usa el umbral de `operating_point.json`.
- Licencia Apache 2.0: permite uso comercial, pero el corpus MEDDOCAN tiene licencia CC BY 4.0 y debe respetarse su atribución.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de falsos negativos (entidades personales no enmascaradas) y de sobre-enmascaramiento en modo de alta recall.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pables/roberta-meddocan-deid
- Modelo base: https://huggingface.co/PlanTL-GOB-ES/roberta-base-biomedical-clinical-es
- Demo (Space): https://huggingface.co/spaces/pables/deidentify-spanish-clinical-reports
- Código y comparación con CRF y LLM local: https://github.com/pables-g/de-identifying-clinical-reports
- Corpus MEDDOCAN (Zenodo): https://zenodo.org/records/4279323
- Referencia del corpus: M. Marimon et al., *Automatic De-identification of Medical Texts in Spanish: the MEDDOCAN Track, Corpus, Guidelines, Methods and Evaluation of Results*, IberLEF@SEPLN 2019, pp. 618–638.
