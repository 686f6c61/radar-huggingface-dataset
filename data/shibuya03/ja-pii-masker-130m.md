# shibuya03/ja-pii-masker-130m

## Resumen

ja-pii-masker-130m es un modelo de clasificación de tokens especializado en la detección y enmascarado de información personal identificable (PII) en textos en japonés, con soporte para texto mixto japonés-inglés. Lo desarrolla el usuario independiente shibuya03 y se distribuye con licencia MIT. Resuelve un problema concreto: la necesidad de anonimizar datos sensibles (nombres, direcciones, teléfonos, correos, números de tarjeta, My Number, etc.) antes de compartir textos con LLM, registrar logs o reutilizar datos de clientes.

El modelo se construye sobre sbintuitions/modernbert-ja-30m, un encoder ModernBERT en japonés, y se afina como token classification para 12 etiquetas de PII. Con 132.416.025 parámetros (la variante grande de una familia que también incluye un modelo de 37M), está pensado para ejecutarse en CPU sin GPU, lo que lo hace apto para preprocesado en pipelines de producción de bajo coste.

Su relevancia actual radica en que cubre una laguna práctica: la mayoría de detectores de PII multilingües están entrenados sobre datos sintéticos en inglés o chino-japonés-coreano y rinden peor en japonés natural; este modelo reporta métricas específicas sobre texto japonés escrito por personas, con una tasa de "ocultación" (overlap recall) del 97,3 % en su conjunto ciego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para token classification |
| Parámetros totales | 132.416.025 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (max_length usado en la inferencia de referencia; el base ModernBERT-ja-30m admite contexto largo, pero no se especifica el máximo exacto para este fine-tune) |
| Tipos de cuantización | ONNX int8 (`onnx/model_quantized.onnx`); pesos safetensors en fp32/fp16 según repo |
| Idiomas soportados | japonés (ja), inglés (en), texto mixto ja-en |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (incluye versión int8) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-30m, un encoder ModernBERT preentrenado en japonés, y se afina mediante token classification con una cabeza de clasificación sobre las representaciones contextuales. La tarea es NER de 12 etiquetas: PERSON, ADDRESS, POSTAL_CODE, PHONE, EMAIL, BIRTHDATE, MYNUMBER, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, PASSPORT y DRIVER_LICENSE. El pipeline es `token-classification` y el repo incluye un script auxiliar `pii.py` (sin dependencias) que mejora la precisión al recortar tratamientos honoríficos (さん, 様) y fusionar fragmentos numéricos.

El entrenamiento se realizó exclusivamente en CPU (3 épocas, learning rate 5e-5, batch 16) sobre aproximadamente 18.000 frases generadas a partir de unas 2.900 plantillas (consultas de atención al cliente, transcripciones de llamadas, ámbito médico, RR. HH., administración pública, inmobiliario, redes sociales, correo empresarial, logs y texto mixto con inglés) rellenadas con PII falsa generada con Faker y listas propias de apellidos y nombres (700 cada una). Las plantillas y las frases de test fueron redactadas con Claude; no se usaron datos personales reales. No se menciona RLHF ni DPO: es un fine-tune supervisado de clasificación.

## Capacidades

- Detección de 12 tipos de PII en japonés y en texto mixto japonés-inglés: nombres, direcciones, códigos postales, teléfonos, correos, fechas de nacimiento, My Number, tarjetas de crédito, cuentas bancarias, IP, pasaportes y permisos de conducir.
- Clasificación a nivel de token con offsets, apta para enmascarado selectivo (sustitución por etiquetas tipo `[PERSON]`).
- Distinción deliberada de falsos positivos: no enmascara nombres de famosos, personajes históricos, nombres de empresas, topónimos sueltos ni números de pedido o códigos de producto.
- Manejo de variantes de formato: teléfonos con +81, paréntesis, ancho completo y notación leída en voz alta; fechas en era occidental y era japonesa; direcciones en caracteres latinos.
- Inferencia en CPU sin GPU: unos 29 ms por frase en la variante de 130M (6 hilos, medición del autor).
- Exportación ONNX e int8 para despliegue ligero con onnxruntime.
- No soporta tool calling, agentes ni generación de texto: es un modelo exclusivamente extractivo de etiquetado.

## Casos de uso

- Anonimización previa a LLM: se pasa el texto del usuario por el detector y se sustituyen las entidades por etiquetas antes de enviarlo a un modelo generativo, evitando filtrar PII a terceros. El bajo coste en CPU permite hacerlo en línea.
- Enmascarado de logs y trazas: integrado como paso previo al almacenamiento de logs de aplicación o de chat, reduce el riesgo de retención de datos personales en sistemas de observabilidad.
- Cumplimiento normativo en Japón: la ley de protección de información personal (個人情報保護法) y las guías de la APPI exigen minimizar datos; el modelo facilita el scrub de ficheros antes de compartirlos entre departamentos o con proveedores.
- Compartición de datasets de atención al cliente: anonimización de transcripciones de llamadas y correos para su uso en analítica o entrenamiento interno sin exponer a los clientes.
- Preprocesado en pipelines de OCR: aunque el autor advierte de que el OCR degradado reduce la precisión, el modelo sirve como primera pasada sobre documentos escaneados para localizar y tapar campos sensibles antes de la revisión humana.
- Filtrado en herramientas de soporte y ticketing: detección automática de PII en el texto libre de tickets para enrutar, redactar o restringir el acceso según el contenido.
- Enmascarado en texto mixto ja-en: útil en empresas japonesas con documentación bilingüe donde aparecen correos, IP y nombres en alfabeto latino junto a texto japonés.

## Benchmarks y rendimiento

Evaluación del autor sobre dos conjuntos escritos a mano (unos 25 % de frases trampa sin PII):

| Métrica | test (250 frases) | blind (300 frases) |
|---|---|---|
| F1 de coincidencia exacta | 0,964 | 0,889 |
| Precisión | 0,953 | 0,863 |
| Recall | 0,975 | 0,917 |
| Overlap recall (proporción ocultada) | 1,000 | 0,973 |

F1 por etiqueta en el conjunto blind:

| Etiqueta | F1 | Casos |
|---|---|---|
| PERSON | 0,88 | 213 |
| ADDRESS | 0,77 | 48 |
| POSTAL_CODE | 0,86 | 17 |
| PHONE | 0,96 | 57 |
| EMAIL | 0,99 | 36 |
| BIRTHDATE | 0,91 | 39 |
| MYNUMBER | 1,00 | 6 |
| CREDIT_CARD | 0,95 | 10 |
| BANK_ACCOUNT | 0,80 | 13 |
| IP_ADDRESS | 0,82 | 23 |
| PASSPORT | 0,89 | 12 |
| DRIVER_LICENSE | 1,00 | 7 |

Comparativa del autor (F1 a nivel de carácter, CPU 6 hilos):

| Modelo | Parámetros | F1 (blind) | Recall (blind) | F1 (ai4privacy ja) | ms/frase |
|---|---|---|---|---|---|
| ja-pii-masker-30m | 37M | 0,966 | 0,974 | 0,967 | 6–9 |
| ja-pii-masker-130m | 132M | 0,964 | 0,973 | 0,934 | 29–44 |
| CheezOne/pii-detector-…-small | 149M | 0,848 | 0,800 | 0,998 | 23–30 |
| OpenMed-PII-Japanese-BigMed-Large-560M | 560M | 0,795 | 0,727 | 0,833 | 73–136 |
| OpenMed-PII-Japanese-NomicMed-Large-395M | 395M | 0,779 | 0,713 | 0,751 | 101–222 |

El autor advierte de que el conjunto blind es suyo (condición favorable) y de que el resultado de CheezOne en ai4privacy probablemente refleja solapamiento con su distribución de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 para los 132M de parámetros; en la práctica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU con al menos 1–2 GB libres (GTX 1650, RTX 3060, RTX 4090, A100, H100) sirve; el modelo no aprovecha la GPU de forma significativa frente a CPU.
- CPU: el autor reporta unos 29 ms por frase en la variante de 130M con 6 hilos (la de 30M baja a 6–9 ms). Un Ryzen 7 7700X3D con 4 hilos es suficiente para uso interactivo.
- Despliegue: transformers (`pipeline("token-classification")`), onnxruntime (versión ONNX e int8 incluida), y compatible con Inference Endpoints (`endpoints_compatible` en los tags). No se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Throughput: no publicado más allá de las latencias por frase indicadas; al ser un encoder pequeño, el batching en CPU escala razonablemente.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | F1 en japonés natural (blind) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-pii-masker-130m | 132M | ja, en | 0,964 (F1 carácter) | MIT | Hugging Face |
| ja-pii-masker-30m | 37M | ja, en | 0,966 (F1 carácter) | MIT | Hugging Face |
| CheezOne/pii-detector-chinese-japanese-korean-english-small | 149M | zh, ja, ko, en | 0,848 (F1 carácter) | no disponible en la información | Hugging Face |
| OpenMed-PII-Japanese-BigMed-Large-560M-v1 | 560M | ja | 0,795 (F1 carácter) | no disponible en la información | Hugging Face |

El modelo de 130M no supera de forma clara a su hermano de 30M en el conjunto blind (0,964 frente a 0,966), pero mejora el recall en el conjunto ai4privacy (0,975 frente a 0,969) y ofrece mayor capacidad para contextos y variantes más complejas. Frente a los modelos de 395M y 560M de OpenMed, la diferencia en texto japonés natural es notable (0,96 frente a 0,78–0,80).

## Limitaciones y advertencias

- No es perfecto: el autor recomienda combinar con revisión humana en usos críticos y ampliar los rangos detectados o complementar con expresiones regulares para reducir fugas.
- El entrenamiento es totalmente sintético (plantillas y Faker); textos muy degradados, dialectos, OCR de baja calidad o formatos atípicos pueden reducir la precisión.
- La decisión de no enmascarar a famosos depende del contexto y produce tanto falsos negativos como falsos positivos.
- Los tratamientos honoríficos (さん, 様) quedan fuera del rango por diseño; los apodos se recortan parcialmente (por ejemplo, "ちーちゃん" solo enmascara "ちー").
- La evaluación se hizo sobre conjuntos propios, lo que favorece al modelo en la comparativa; los resultados en dominios distintos pueden ser inferiores.
- Licencia MIT: permite uso comercial, pero al ser un modelo derivado de ModernBERT-ja-30m conviene verificar las condiciones del modelo base (también MIT según la model card).
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling; su única salida es el etiquetado de tokens.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibuya03/ja-pii-masker-130m
- Variante de 30M: https://huggingface.co/shibuya03/ja-pii-masker-30m
- Demo en Spaces: https://huggingface.co/spaces/shibuya03/ja-pii-masker
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Dataset de entrenamiento: https://huggingface.co/datasets/shibuya03/ja-pii-masking-synth
- Modelos comparados: https://huggingface.co/CheezOne/pii-detector-chinese-japanese-korean-english-small, https://huggingface.co/OpenMed/OpenMed-PII-Japanese-BigMed-Large-560M-v1, https://huggingface.co/OpenMed/OpenMed-PII-Japanese-NomicMed-Large-395M-v1
- Dataset de referencia de la comparativa: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
