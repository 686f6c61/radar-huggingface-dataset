# Spyridon/camembert-base-pii-fr

## Resumen

CamemBERT French PII NER es un modelo de clasificación de tokens (reconocimiento de entidades nombradas, NER) especializado en la detección de información personal identificable (PII) en textos en francés. Lo desarrolla el usuario Spyridon y se obtiene mediante ajuste fino del modelo base `almanach/camembert-base`, un transformer de estilo RoBERTa con 111 millones de parámetros entrenado originalmente sobre corpus franceses. El modelo resuelve un problema concreto: localizar y etiquetar 56 tipos de entidades sensibles (nombres, correos, teléfonos, IBAN, tarjetas de crédito, direcciones, identificadores cripto, etc.) para permitir la anonimización y el redactado automático de documentos.

La relevancia práctica del modelo radica en su taxonomía amplia y en su orientación deliberada hacia el recall: prefiere sobrerredactar antes que dejar escapar PII, un sesgo conservador adecuado para flujos de cumplimiento normativo (RGPD). Frente a los modelos NER genéricos, aquí las etiquetas están diseñadas específicamente para tareas de privacidad, con 113 etiquetas BIO derivadas de 56 tipos de entidad.

Se trata de un modelo pequeño (110 millones de parámetros, repositorio de 0,4 GB), ligero y desplegable en hardware modesto, con licencia MIT, lo que facilita su integración en pipelines de anonimización en producción. Su limitación principal es que solo cubre francés y que su rendimiento fuera de la distribución sintética de entrenamiento cae de forma notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de estilo RoBERTa (CamemBERT base) |
| Parametros totales | 110.118.257 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max sequence length usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantización estándar vía herramientas externas) |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `almanach/camembert-base`, un encoder transformer de tipo RoBERTa adaptado al francés con 111 millones de parámetros. Sobre esa base se aplica una cabeza de clasificación de tokens para resolver una tarea NER con esquema BIO: 56 tipos de entidad que se traducen en 113 etiquetas BIO. La taxonomía cubre nombres, datos de contacto, direcciones, identificadores financieros y fiscales, fechas, direcciones cripto, atributos personales y credenciales.

El ajuste fino se realizó sobre el subconjunto francés del dataset `ai4privacy/pii-masking-200k`, con 61.958 ejemplos. Los hiperparámetros fueron 3 épocas, batch size 16 con acumulación de gradiente de 2, learning rate 5e-5, weight decay 0,01 y longitud máxima de secuencia de 128 tokens. El entrenamiento se ejecutó en una única GPU NVIDIA A10G. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; es un ajuste fino supervisado convencional de clasificación de tokens.

## Capacidades

- Detección de PII en francés con 56 tipos de entidad y 113 etiquetas BIO.
- Reconocimiento de nombres (nombre, apellido, segundo nombre, prefijo, nombre de usuario).
- Detección de datos de contacto (email, teléfono, IMEI, URL, IP, IPv4, IPv6, MAC, user agent).
- Detección de direcciones (calle, ciudad, región, código postal, número de edificio, condado, dirección secundaria, coordenadas GPS, dirección ordinal).
- Identificadores y números sensibles (número de cuenta, IBAN, SSN, tarjeta de crédito, CVV, emisor de tarjeta, VIN, matrícula, BIC, número enmascarado, PIN).
- Fechas y horas (fecha, fecha de nacimiento, hora).
- Direcciones cripto (Bitcoin, Ethereum, Litecoin).
- Atributos personales (edad, género, sexo, color de ojos, altura, puesto de trabajo, área y tipo de empleo, empresa).
- Otras entidades (contraseña, importe, moneda y símbolos de moneda).
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multimodales: es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Anonimización de documentos PDF y ofimáticos: el modelo detecta spans de PII que un pipeline complementario mapea a las cajas de palabras del PDF y aplica anotaciones de redacción, tal como describe el autor en su pipeline asociado.
- Cumplimiento del RGPD en atención al cliente: procesar transcripciones o correos entrantes para localizar datos personales antes de almacenarlos o compartirlos con terceros, aprovechando el sesgo hacia el recall para minimizar fugas.
- Limpieza de datasets para entrenamiento: filtrar o enmascarar PII en corpus franceses antes de usarlos en el entrenamiento de modelos, con la ventaja de una taxonomía granular que distingue entre email, teléfono, IBAN o direcciones cripto.
- Redacción de registros financieros: detectar IBAN, números de tarjeta, BIC, CVV y PIN en extractos o tickets para su publicación o compartición segura.
- Enmascaramiento en logs y telemetría: identificar IP, MAC, user agent y credenciales en registros de aplicaciones antes de enviarlos a sistemas de observabilidad o almacenamiento a largo plazo.
- Preprocesado para revisión legal o sanitaria: localizar nombres, fechas de nacimiento y datos de contacto en expedientes antes de la revisión por terceros, reduciendo la exposición de información sensible.
- Enriquecimiento de herramientas DLP: integrar el modelo como componente de un sistema de prevención de pérdida de datos para clasificar y etiquetar contenido francés en tiempo real, dado su bajo coste computacional.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Conjunto de evaluacion | Precision | Recall | F1 |
|---|---|---|---|
| Split held-out (misma distribucion sintetica) | 0,94 | 0,95 | 0,94 |
| Out-of-distribution (`TheoDB/french-pii-eval`, taxonomia de 8 clases, span exact match) | 0,51 | 0,87 | 0,65 |

F1 por clase en el conjunto out-of-distribution:

| Clase | F1 |
|---|---|
| private_email | 0,93 |
| private_date | 0,82 |
| private_phone | 0,76 |
| private_address | 0,72 |
| account_number | 0,68 |
| private_person | 0,63 |
| private_url | 0,37 |
| secret | 0,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a un modelo NER.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los 110 millones de parámetros; menos de 0,3 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizó en una NVIDIA A10G. Para inferencia, una T4, L4 o incluso CPU son suficientes.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: pipeline de `transformers`, servidores de inferencia como TGI o vLLM (soporte de clasificación de tokens), y exportación a ONNX para entornos ligeros.
- Latencia y throughput: no se han publicado datos concretos en la información disponible; por el tamaño del modelo, se espera un throughput alto en GPU y decenas de milisegundos por secuencia de 128 tokens en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| Spyridon/camembert-base-pii-fr | 110 M | 128 | fr | NER PII (56 tipos) | MIT |
| almanach/camembert-base | 111 M | no disponible en la informacion | fr | Modelo base (MLM) | MIT |
| Modelos NER multilingues genericos (p. ej. XLM-R base) | ~278 M | 512 | multilingue | NER generico | MIT |

La comparación con alternativas concretas de NER PII en francés no está disponible en la información proporcionada. Frente al modelo base, este ajuste añade la cabeza de clasificación y la taxonomía específica de privacidad; frente a un NER genérico multilingüe, ofrece etiquetas mucho más granulares para PII pero limita el idioma al francés.

## Limitaciones y advertencias

- Solo soporta francés; no está entrenado ni evaluado para otros idiomas.
- La caída de rendimiento out-of-distribution es significativa: F1 de 0,65 frente a 0,94 en distribución, con clases débiles como `secret` (0,33) y `private_url` (0,37).
- El modelo sobrerredacta (recall 0,87 frente a precision 0,51 fuera de distribución), lo que puede generar falsos positivos y requerir revisión humana en flujos sensibles a la precisión.
- Entrenado sobre datos sintéticos (`ai4privacy/pii-masking-200k`), lo que puede introducir sesgos de distribución y limitar la generalización a texto real.
- Riesgo de alucinación de entidades: puede etiquetar como PII fragmentos que no lo son, especialmente en dominios alejados del corpus de entrenamiento.
- Longitud máxima de secuencia de 128 tokens en entrenamiento; documentos largos deben dividirse en fragmentos, con el riesgo de perder entidades a caballo entre fragmentos.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no exime del cumplimiento del RGPD ni de validar el modelo en el dominio concreto de producción.
- No es un modelo generativo: no puede explicar sus decisiones ni razonar sobre el contexto; su salida es únicamente un etiquetado de spans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spyridon/camembert-base-pii-fr
- Modelo base: https://huggingface.co/almanach/camembert-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4privacy/pii-masking-200k
- Dataset de evaluación out-of-distribution: https://huggingface.co/datasets/TheoDB/french-pii-eval
