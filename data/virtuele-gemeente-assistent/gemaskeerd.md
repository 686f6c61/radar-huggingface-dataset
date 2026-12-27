# virtuele-gemeente-assistent/gemaskeerd

## Resumen

GEMaskeerd es un modelo de clasificación de tokens (NER) especializado en detectar y enmascarar datos personales en mensajes de chat en neerlandés dirigidos a un ayuntamiento. Lo desarrolla la organización virtuele-gemeente-assistent, responsable del asistente virtual Gem para municipios neerlandeses, y es un ajuste fino del modelo multilingüe bardsai/eu-pii-anonimization-multilang-v3.

Se basa en arquitectura ModernBERT y se distribuye en ONNX cuantizado (309 MB) con un script auxiliar (`pii_detector.py`) que convierte la salida token a token en texto enmascarado en una sola llamada. El objetivo es limpiar los datos personales antes de que el mensaje llegue a un modelo de lenguaje, reduciendo el riesgo de tratar información sensible en producción.

Su relevancia práctica está en el perfil de despliegue: aproximadamente 21 ms por mensaje con 4 hilos de CPU y unos 1 GB de memoria sin GPU, lo que permite integrarlo como capa de preprocesado en un pipeline de atención ciudadana. Cubre 37 tipos de datos personales en distintos grupos (identidad, contacto, números, secretos, contexto y categorías especiales), con etiquetas placeholder en neerlandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), tarea token-classification (NER) |
| Parametros totales | 307.587.915 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (fichero `onnx/model_quantized.onnx`, 309 MB); el repo también contiene safetensors |
| Idiomas soportados | Neerlandés (nl), inglés (en), multilingüe |
| Licencia | EUPL-1.2 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), safetensors |
| Pipeline | token-classification |
| Modelo base | bardsai/eu-pii-anonimization-multilang-v3 |
| Etiquetas | 37 tipos de datos personales agrupados en identidad, contacto, números, secretos, contexto y categorías especiales |
| Librería | onnx (requiere `onnxruntime` y `tokenizers`) |
| Tamaño del repo | 5.6 GB |

## Arquitectura y entrenamiento

GEMaskeerd hereda la arquitectura de un encoder transformer moderno (ModernBERT según las etiquetas del repositorio) y conserva la tarea de etiquetado de secuencias (BIO/token classification) del modelo base. La red asigna a cada token una etiqueta de tipo de dato personal o "nada", y el módulo Python `pii_detector.py` agrupa los tokens contiguos en entidades, aplica umbrales por clase y sustituye cada entidad por un placeholder en neerlandés entre corchetes (`[NAAM]`, `[ADRES]`, `[TELEFOON]`, `[REKENINGNUMMER]`, etc.). Este script también expone los métodos `mask()`, `detect()` y parámetros como `after` (mensaje previo del chatbot, para clasificar respuestas de una sola palabra), `labels` (conjunto de tipos a sustituir), `thresholds` (puntaje mínimo por tipo) y `numbered` (para diferenciar varias personas con `[NAAM_1]`, `[NAAM_2]`).

El ajuste fino está orientado al registro informal de un chat ciudadano: texto en minúsculas, erratas, respuestas formadas únicamente por un nombre y nombres de múltiples orígenes. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Los únicos datos de rendimiento publicados provienen de mensajes inventados, no de conversaciones reales.

## Capacidades

- Detección y enmascarado de datos personales en texto de chat en neerlandés, en una sola llamada que devuelve la cadena enmascarada y la lista de entidades halladas (posición, etiqueta, puntaje, texto y placeholder).
- Clasificación en 37 tipos de datos personales: identidad, datos de contacto y ubicación, números de identificación, secretos, entidades de contexto y categorías especiales (salud, origen étnico, religión, opinión política, orientación sexual, afiliación sindical, datos de delitos).
- Distinción entre entidades a sustituir por defecto (`MASKED_BY_DEFAULT`) y entidades contextuales que se detectan pero se dejan en el texto para mantener la respuesta legible.
- Manejo de respuestas cortas (un nombre o una dirección) mediante el parámetro `after`, que aporta el mensaje del chatbot al que responde el ciudadano.
- Enumeración de personas (`numbered=True`) para conservar la coherencia: el mismo valor recibe el mismo placeholder numerado a lo largo de la conversación.
- Umbrales ajustables por tipo de entidad y umbrales alternativos para direcciones (0,3).
- Reglas deterministas adicionales para direcciones y números: una dirección o un número solo se considera entidad si contiene algún dígito.
- Ejecución en CPU sin GPU y con dependencias mínimas (`onnxruntime` y `tokenizers`).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo exclusivamente de etiquetado de secuencias.

## Casos de uso

- Enmascarado previo a un LLM en atención ciudadana: el modelo se coloca delante del assistente virtual (`detector.mask(texto)`) para sustituir nombres, direcciones, teléfonos, correos y números de identificación antes de que el mensaje llegue a un modelo de lenguaje, con un coste de unos 21 ms por mensaje en CPU.
- Cumplimiento del RGPD en logs y transcripciones: procesar los mensajes de chat almacenados para anonimizar el identificador de persona y los datos de contacto antes de registrarlos en sistemas de trazas o en conjunto de datos de analítica.
- Detección de BSN y documentos de identidad en formularios web: identificar `PERSON_IDENTIFIER`, `DOCUMENT_IDENTIFIER` y `ACCOUNT_IDENTIFIER` en campos de texto libre de trámites municipales para bloquear o redactar el envío.
- Enrutado y clasificación de consultas sensibles: usar `detect()` para localizar categorías especiales (salud, datos de delitos, religión) y decidir si la conversación requiere un flujo humano o un tratamiento específico, sin exponer el valor en el texto enmascarado.
- Evaluación de riesgo en tiempo real dentro de un chatbot: combinar la salida estructurada `found` (con `score` y `label`) con reglas de negocio para avisar al ciudadano de que no comparta datos personales como tarjetas o contraseñas.
- Redacción de correos y solicitudes a ciudadanos: aplicar un placeholder numerado (`numbered=True`) y, con el SDK `maskering-sdk`, restaurar los valores reales en la respuesta final del asistente para que la contestación contenga el nombre correcto.
- Anonimización de textos de cara a publicación o a entrenamiento de modelos internos: usar `labels=set(PLACEHOLDERS)` para sustituir también categorías especiales y municipios cuando el texto deba publicarse íntegramente anonimizado.
- Preprocesado para análisis de calidad y testeo adversarial: emitir informes de entidades detectadas sobre un conjunto de pruebas para medir cobertura por tipo antes de desplegar una nueva versión del asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible con formato de tabla (MMLU, HumanEval, GSM8K, etc.). La model card sí aporta tasas de detección sobre mensajes inventados:

| Tipo de dato | Tasa de detección declarada |
|---|---|
| Nombres | Aproximadamente 98 de 100 |
| Direcciones | 8 a 9 de cada 10 |
| Números (p. ej. número de expediente) | 86 de 100 |
| Organizaciones | 1 de cada 2 |
| Categorías especiales (p. ej. salud) | Entre 1 de cada 2 y 2 de cada 3 |

Latencia declarada: aproximadamente 21 ms por mensaje con 4 hilos de CPU y alrededor de 1 GB de memoria, sin GPU.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está pensado para ejecutarse en CPU.
- Memoria RAM: aproximadamente 1 GB en inferencia con 4 hilos de CPU (dato del autor).
- Fichero ONNX cuantizado: 309 MB; peso total del repositorio: 5,6 GB.
- GPU recomendadas: no son necesarias; no se publican recomendaciones de GPU (A100, H100, RTX 4090, etc.) ni rendimiento en GPU. El modelo cabe sin problema en cualquier GPU de consumo, pero el despliegue previsto es en CPU.
- Opciones de despliegue: `onnxruntime` con el módulo `pii_detector.py` del repositorio; en línea de comandos mediante `python pii_detector.py .` leyendo de `stdin`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no está documentada; el repositorio añade que la única librería declarada es `onnx`).
- Latencia y throughput: alrededor de 21 ms por mensaje en 4 hilos de CPU (por tanto, del orden de decenas de mensajes por segundo y núcleo en procesamiento secuencial); no se informa de throughput en lote.
- Integración complementaria: `maskering-sdk` (PyPI) para mantener el mapa de placeholders por conversación y restaurar los valores reales en la respuesta del modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| GEMaskeerd (virtuele-gemeente-assistent) | 307.587.915 | No disponible | nl, en, multilingüe | EUPL-1.2 | NER PII ajustado a chat municipal neerlandés, ONNX cuantizado |
| bardsai/eu-pii-anonimization-multilang-v3 (modelo base) | No disponible en la información | No disponible | Multilingüe | No disponible | Anonimización PII multilenguaje |
| maskering-sdk (herramienta complementaria, no modelo) | No aplica | No aplica | No disponible | No disponible | SDK de placeholders reversibles y reglas exactas para números |

No se dispone en la información proporcionada de resultados comparativos con otros detectores de PII ni de especificaciones de modelos alternativos de la misma categoría. Por tanto, la comparación de rendimiento cuantitativo queda marcada como no disponible.

## Limitaciones y advertencias

- Enmascarar no significa eliminar todo el riesgo: sobre mensajes inventados el modelo detecta aproximadamente el 98 % de los nombres, entre el 80 y el 90 % de las direcciones, el 86 % de los números tipo expediente, la mitad de las organizaciones y entre la mitad y dos tercios de las categorías especiales (por ejemplo, salud).
- No se ha medido rendimiento en conversaciones reales, solo en mensajes ficticios.
- Por defecto no se sustituyen las entidades contextuales ni las categorías especiales (municipio, organización, fecha, importe, URL, enfermedad), porque eliminarlas haría incomprensible la consulta; el usuario debe elegir explícitamente ampliar el conjunto de etiquetas si necesita anonimización total.
- El enmascarado no es reversible por sí mismo: si la respuesta final del modelo de lenguaje debe contener el nombre real o el número original, hace falta `maskering-sdk` para conservar el mapa por conversación y restaurar los valores.
- Cobertura lingüística centrada en neerlandés: aunque el modelo base es multilingüe y se declaran inglés y multilingüe, el ajuste fino y los placeholders están pensados para el registro informal neerlandés; la calidad en otros idiomas no está documentada.
- Riesgo de falsos negativos y de falsos positivos condicionado por los umbrales: el umbral por defecto es 0,5 para la mayoría de tipos y 0,3 para direcciones; bajarlo detecta más entidades y también genera más falsas alarmas.
- Riesgo de interpretación errónea de números: una dirección o un número solo se detecta si contiene algún dígito, de modo que referencias sin cifras no se enmascaran.
- Licencia EUPL-1.2 (licencia europea de código abierto): conlleva obligaciones de distribución de fuentes y de compatibilidad en obras derivadas; conviene revisar las condiciones antes de un despliegue comercial o de redistribución.
- El modelo está entrenado para mensajes de chat de ciudadanía y no se recomienda como única salvaguarda de privacidad, sino como una capa más dentro de un esquema de protección de datos.
- Descargas e interacciones muy bajas en Hugging Face en el momento de la ficha (2 descargas, 0 likes), lo que implica poca validación externa.
- El contexto máximo no está publicado; los textos muy largos pueden requerir fragmentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/virtuele-gemeente-assistent/gemaskeerd
- Modelo base: https://huggingface.co/bardsai/eu-pii-anonimization-multilang-v3
- Asistente virtual Gem (municipios neerlandeses): https://gitlab.com/virtuele-gemeente-assistent
- SDK complementario en PyPI: https://pypi.org/project/maskering-sdk/
