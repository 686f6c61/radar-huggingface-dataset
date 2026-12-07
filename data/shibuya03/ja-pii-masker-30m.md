# shibuya03/ja-pii-masker-30m

## Resumen

ja-pii-masker-30m es un modelo de clasificación de tokens especializado en la detección de información personal identificable (PII) en textos en japonés, con soporte parcial para texto mixto japonés-inglés. Lo desarrolla el usuario independiente shibuya03 y se construye mediante fine-tuning del modelo base sbintuitions/modernbert-ja-30m, un ModernBERT adaptado al japonés de aproximadamente 37 millones de parámetros. Su propósito es localizar y permitir enmascarar doce categorías de datos sensibles antes de que el texto se procese, se registre o se comparta.

El modelo resuelve un problema práctico de cumplimiento y privacidad: la necesidad de anonimizar documentos, registros y conversaciones antes de introducirlos en sistemas LLM, almacenarlos en logs o compartirlos con terceros. Frente a alternativas multilingües de mayor tamaño (entre 150 y 560 millones de parámetros), apuesta por un diseño compacto que funciona en CPU sin GPU, con latencias del orden de 6 a 9 milisegundos por frase según las mediciones del autor.

Su relevancia actual radica en la combinación de tamaño reducido, licencia MIT y disponibilidad en formatos safetensors y ONNX (incluida una variante cuantizada int8), lo que facilita su integración en pipelines de preprocesamiento ligeros. No obstante, conviene señalar que el repositorio presenta cero descargas y cero likes en el momento de la consulta, y que las evaluaciones proceden exclusivamente del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning para token classification |
| Parametros totales | 36.777.753 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a max_length 2048 |
| Tipos de cuantizacion | ONNX int8 (onnx/model_quantized.onnx); safetensors en precision original |
| Idiomas soportados | japones (ja) e ingles (en), con enfasis en texto mixto ja-en |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (tambien ONNX int8) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-30m, un encoder ModernBERT de 37 millones de parámetros adaptado al japonés, y se ajusta como cabecera de clasificación de tokens con doce etiquetas de PII: PERSON, ADDRESS, POSTAL_CODE, PHONE, EMAIL, BIRTHDATE, MYNUMBER, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, PASSPORT y DRIVER_LICENSE. La salida es una secuencia de etiquetas por token que, mediante una función de decodificación incluida (pii.py), se agrupa en spans y se enmascara.

El entrenamiento se realizó exclusivamente en CPU durante tres épocas, con learning rate 5e-5 y batch de 16. El corpus es sintético: aproximadamente 2.900 plantillas (consultas de atención al cliente, transcripciones de llamadas, contextos médico, de recursos humanos, administrativo, inmobiliario, redes sociales, correo empresarial y logs, entre otros) rellenadas con datos falsos generados mediante Faker y listas propias de 700 apellidos y 700 nombres, hasta unas 18.000 frases. Las plantillas y los conjuntos de evaluación fueron redactados con Claude y no contienen información personal real. El autor indica que el modelo se entrenó para no enmascarar nombres de personajes famosos, nombres de empresas, topónimos aislados ni números de pedido o códigos de producto.

## Capacidades

- Detección de doce tipos de PII en japonés: nombres de persona, direcciones, códigos postales, teléfonos, correo electrónico, fechas de nacimiento, número de tarjeta My Number, tarjetas de crédito, cuentas bancarias, direcciones IP (v4 y v6), pasaportes y permisos de conducir.
- Procesamiento de texto mixto japonés-inglés, incluidos nombres en romaji y direcciones en alfabeto latino.
- Manejo de variantes de formato: prefijo +81, paréntesis, ancho completo, fechas en calendario occidental y japonés, y notación de ocho dígitos.
- Discriminación contextual para evitar falsos positivos en nombres de famosos, empresas, topónimos y códigos de pedido.
- Decodificación de spans con recorte de tratamientos honoríficos (san, sama) y fusión de fragmentos numéricos mediante el script pii.py incluido.
- Inferencia en CPU sin GPU, con variante ONNX ejecutable solo con onnxruntime.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Anonimización previa a LLM: se ejecuta el detector sobre el prompt del usuario y se sustituyen los spans detectados por marcadores como [PERSON] o [EMAIL] antes de enviar el texto a un modelo generativo, reduciendo la exposición de datos personales a servicios externos.
- Saneado de logs y trazas: se procesan líneas de registro de aplicaciones o de atención al cliente para eliminar teléfonos, correos y direcciones IP antes de almacenarlas o enviarlas a un sistema de observabilidad.
- Cumplimiento en atención al cliente: se enmascaran transcripciones de llamadas y correos de soporte antes de compartirlos con equipos de analítica o de calidad, apoyándose en la detección de nombres, direcciones y datos de contacto.
- Preparación de datasets: se filtran y anonimizan corpus japoneses recopilados para entrenamiento o evaluación, detectando identificadores como My Number, cuentas bancarias o pasaportes.
- Despliegue en el borde o en entornos sin GPU: gracias a su tamaño y a la variante ONNX int8, puede ejecutarse en servidores modestos o en portátiles, con latencias declaradas de 6 a 9 ms por frase en CPU.
- Enmascarado interactivo en navegador: el autor publica una demo en Hugging Face Spaces en la que el texto no sale del cliente, adecuada para pruebas de concepto y para usuarios que no quieren enviar datos a un servidor.
- Preprocesamiento en pipelines de moderación o DLP: integrado como paso previo en sistemas de prevención de fuga de datos, combinado con expresiones regulares para reforzar la cobertura de números y formatos reglados.

## Benchmarks y rendimiento

El autor publica evaluaciones sobre dos conjuntos escritos manualmente, con aproximadamente un 25 % de frases trampa sin PII:

| Metrica | test (250 frases) | blind (300 frases) |
|---|---|---|
| F1 de coincidencia exacta | 0.964 | 0.889 |
| Precision | 0.953 | 0.863 |
| Recall | 0.975 | 0.917 |
| Recall por solapamiento (spans cubiertos) | 1.000 | 0.973 |

F1 por etiqueta en el conjunto blind:

| Etiqueta | F1 | Casos |
|---|---|---|
| PERSON | 0.88 | 213 |
| ADDRESS | 0.77 | 48 |
| POSTAL_CODE | 0.86 | 17 |
| PHONE | 0.96 | 57 |
| EMAIL | 0.99 | 36 |
| BIRTHDATE | 0.91 | 39 |
| MYNUMBER | 1.00 | 6 |
| CREDIT_CARD | 0.95 | 10 |
| BANK_ACCOUNT | 0.80 | 13 |
| IP_ADDRESS | 0.82 | 23 |
| PASSPORT | 0.89 | 12 |
| DRIVER_LICENSE | 1.00 | 7 |

Comparativa publicada por el autor con métrica a nivel de carácter (CPU, 6 hilos):

| Modelo | Parametros | F1 caracter (blind) | Recall (blind) | ms/frase (blind) |
|---|---|---|---|---|
| ja-pii-masker-30m | 37M | 0.966 | 0.974 | 6 |
| ja-pii-masker-130m | 132M | 0.964 | 0.973 | 29 |
| CheezOne/pii-detector-...-small | 149M | 0.848 | 0.800 | 23 |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | 0.795 | 0.727 | 73 |
| OpenMed-PII-Japanese-NomicMed-Large-395M-v1 | 395M | 0.779 | 0.713 | 101 |

En el conjunto derivado de ai4privacy (1.000 frases de validación japonesa), el modelo obtiene F1 de carácter 0.967 y 9 ms por frase, frente a 0.998 del modelo de CheezOne (que probablemente se entrenó con datos de la misma familia) y 0.833 y 0.751 de los modelos de OpenMed. El autor advierte que el conjunto blind es de su propia creación y favorece a su modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precisión original para los 37 millones de parámetros; la variante ONNX int8 reduce aún más el consumo, aunque el autor no publica cifras exactas de memoria.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria es suficiente. Funciona en CPU.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna e incluso en sistemas sin GPU dedicada.
- Despliegue: transformers (pipeline de token-classification), onnxruntime con los pesos ONNX incluidos, y el script pii.py sin dependencias para la decodificación de spans. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 6 ms por frase en el conjunto blind y 9 ms en el conjunto de ai4privacy, medidos en CPU con 6 hilos; el autor cita unos 8 ms por frase en un Ryzen 7 7700X3D con 4 hilos. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 caracter (blind) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-pii-masker-30m | 37M | no disponible | 0.966 | MIT | Hugging Face, safetensors y ONNX |
| ja-pii-masker-130m | 132M | no disponible | 0.964 | no disponible en la informacion | Hugging Face |
| CheezOne/pii-detector-chinese-japanese-korean-english-small | 149M | no disponible | 0.848 | no disponible en la informacion | Hugging Face |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | no disponible | 0.795 | no disponible en la informacion | Hugging Face |

El modelo de 30M ofrece la mejor relación entre precisión y latencia en la comparativa del autor, con un F1 de carácter ligeramente superior al de su variante de 130M y muy por encima de los modelos multilingües de mayor tamaño, a costa de un rendimiento menor en el conjunto de ai4privacy frente al modelo de CheezOne. La licencia MIT es la más permisiva de la tabla.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es perfecto y recomienda combinarlo con revisión humana en usos críticos, ampliando los spans detectados o complementándolo con expresiones regulares.
- El entrenamiento es completamente sintético; el rendimiento puede degradarse en texto muy deteriorado, dialectos, OCR de baja calidad o dominios alejados de las plantillas.
- La decisión de no enmascarar nombres de famosos depende del contexto y puede producir tanto omisiones como enmascarados excesivos.
- Los tratamientos honoríficos no se incluyen en el span, y los apodos pueden quedar parcialmente enmascarados (el autor cita el caso de «chi-chan», donde solo se oculta «chi-»).
- Las métricas publicadas proceden del autor y el conjunto blind fue creado por él mismo, por lo que pueden estar sesgadas a su favor; no hay evaluaciones independientes.
- El repositorio registra cero descargas y cero likes, y el modelo se creó en diciembre de 2026, por lo que su adopción y validación externa son inexistentes por ahora.
- El soporte de inglés es parcial y orientado a texto mixto; no está pensado como detector monolingüe de inglés.
- No se documenta la longitud de contexto efectiva del modelo base; el ejemplo de uso trunca a 2048 tokens, lo que limita el procesamiento de documentos largos sin fragmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibuya03/ja-pii-masker-30m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Variante de 130M: https://huggingface.co/shibuya03/ja-pii-masker-130m
- Demo en el navegador: https://huggingface.co/spaces/shibuya03/ja-pii-masker
- Dataset de entrenamiento: https://huggingface.co/datasets/shibuya03/ja-pii-masking-synth
- Modelo comparable de CheezOne: https://huggingface.co/CheezOne/pii-detector-chinese-japanese-korean-english-small
- Modelo comparable de OpenMed (BigMed): https://huggingface.co/OpenMed/OpenMed-PII-Japanese-BigMed-Large-560M-v1
- Modelo comparable de OpenMed (NomicMed): https://huggingface.co/OpenMed/OpenMed-PII-Japanese-NomicMed-Large-395M-v1
