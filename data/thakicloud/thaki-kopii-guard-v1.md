# ThakiCloud/Thaki-KoPII-Guard-v1

## Resumen

Thaki-KoPII-Guard-v1 es un modelo de etiquetado de tokens (token-classification) en coreano especializado en la deteccion de informacion personal identificable (PII). Lo desarrolla ThakiCloud como un fine-tune de `klue/roberta-base` sobre el corpus sintetico K-PII-Bench, con 110.055.973 parametros totales y un tamano de repositorio de 0,4 GB en formato safetensors.

El modelo etiqueta 18 tipos de PII coreana (nombres, telefonos, numeros de registro de residente, direcciones, cuentas bancarias, etc.) a nivel de span de caracteres con esquema BIO, de modo que sistemas posteriores puedan enmascararlos. Su relevancia ahora radica en que ofrece una linea base abierta y reproducible para filtrado de PII en coreano, un idioma con relativamente pocos recursos publicos de este tipo, aunque el propio autor lo etiqueta explicitamente como una release de investigacion no certificada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (`klue/roberta-base`), token classification con etiquetas BIO |
| Parametros totales | 110.055.973 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (tokenizer BERT heredado de KLUE); ventanas de 550 caracteres con stride 400 y <=384 tokens en modo hibrido |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `klue/roberta-base`, un encoder de transformers unidireccional en el sentido de que es bidireccional pero no autoregresivo, orientado a clasificacion de secuencias y etiquetado de tokens. Sobre la cabeza de token classification se definen 18 tipos en esquema BIO: `PERSON, EMAIL_ADDRESS, KR_PHONE_NUMBER, KR_RRN, KR_BANK_ACCOUNT, KR_DRIVER_LICENSE, KR_PASSPORT, KR_NHIS, KR_VEHICLE_PLATE, KR_LOCATION, CREDIT_CARD, IP_ADDRESS, URL, USERNAME, ORGANIZATION, NRP, DATE_OF_BIRTH, PERSONAL_ATTRIBUTE`. El tokenizador es `BertTokenizer`, heredado de KLUE.

El entrenamiento se realizo sobre el corpus sintetico K-PII-Bench, con 28.147 documentos de desarrollo y 28.142 de test. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se usaron tecnicas de RLHF o DPO (sugerido por la naturaleza de token classification, se trata de fine-tuning supervisado clasico). El autor describe un modo hibrido en `kopii_guard.py` que combina el NER entrenado con reglas deterministas para RRN, correo electronico, telefono movil e IPv4 (las reglas ganan en caso de solapamiento), evaluado en ventanas de 550 caracteres con stride 400 y un maximo de 384 tokens. En el split de desarrollo, el modo NER puro y el hibrido difieren en 0,0001 de F1 (0,98532 frente a 0,98533), pero en frases sinteticas adicionales el modo hibrido produce mas etiquetas de tipo correctas (75,9 % frente a 71,7 %).

## Capacidades

- Deteccion y etiquetado de PII en coreano a nivel de span de caracteres con 18 categorias BIO.
- Reconocimiento de entidades de tipo numero (RRN, telefono, cuenta bancaria, tarjeta de credito, pasaporte, permiso de conducir, matricula de vehiculo, numero de seguro de salud) y de texto libre (nombre, organizacion, ubicacion, fecha de nacimiento, atributo personal).
- Deteccion de identificadores tecnicos: direccion IP, URL, nombre de usuario y correo electronico.
- Soporte de enmascaramiento posterior mediante el wrapper `KoPIIGuard.review()`, que devuelve `redacted_text` y `spans`.
- Modo hibrido con reglas deterministas para RRN, correo electronico, telefono movil e IPv4.
- No documenta soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo de razonamiento.

## Casos de uso

- Enmascaramiento de PII en documentos internos: el modelo etiqueta spans y permite sustituirlos por marcadores antes de almacenar o enviar texto a sistemas de terceros. Es adecuado porque su modo hibrido alcanza 0,9840 de F1 en el test de K-PII-Bench con recall de 0,9935.
- Redaccion previa a logs y telemetria: en pipelines de observabilidad puede procesar ventanas de 550 caracteres con stride 400 a 4 ms por documento en GPU, suficiente para filtrar flujos de texto antes de indexarlos.
- Anonimizacion en tareas de anotacion humana: el modelo reduce el esfuerzo de revision humana al devolver spans con offsets de caracteres, aunque requiere revisar falsos positivos (10,9 % de documentos con al menos uno).
- Filtro de PII en tuberias de ingestión de datos para entrenamiento en coreano: con 0,9935 de recall en el benchmark sintetico, captura casi todas las entidades de los documentos de prueba, lo que ayuda a excluir datos personales antes de construir datasets.
- Deteccion de credenciales y datos sensibles en texto libre (correos, IPs, URLs, numeros de tarjeta) en aplicaciones de moderacion o cumplimiento; los identificadores estructurados alcanzan F1 1,000 en el test.
- Preprocesado de corpus legales o sanitarios coreanos: el modelo reconoce RRN, NHIS y nombres de personas y organizaciones, lo que permite construir indices de acceso restringido separando contenido identificable del anonimizado.

## Benchmarks y rendimiento

Metrica: coincidencia exacta de span `(start, end, type)`, micro-promediada, sin credito parcial. Test `track_a` de K-PII-Bench (28.142 documentos), evaluado una sola vez.

| Metrica | Regex baseline | KoPII-Guard (hibrido) |
|---|---|---|
| Precision de entidad | 0,9995 | 0,9747 |
| Recall de entidad | 0,1928 | 0,9935 |
| F1 de entidad | 0,3232 | 0,9840 |
| Documentos con >=1 entidad perdida | 1,000 | 0,0274 |
| Documentos con >=1 falso positivo | 0,0004 | 0,1088 |

Desglose por tipo (test):

| Tipo | P | R | F1 |
|---|---|---|---|
| CREDIT_CARD, DATE_OF_BIRTH, EMAIL_ADDRESS, IP_ADDRESS, KR_BANK_ACCOUNT, KR_DRIVER_LICENSE, KR_PASSPORT, KR_RRN, KR_VEHICLE_PLATE, URL | 1,000 | 1,000 | 1,000 |
| KR_PHONE_NUMBER | 0,999 | 1,000 | 0,999 |
| NRP | 0,998 | 0,998 | 0,998 |
| KR_NHIS | 1,000 | 0,995 | 0,997 |
| PERSON | 0,958 | 0,986 | 0,972 |
| ORGANIZATION | 0,926 | 0,985 | 0,955 |
| KR_LOCATION | 0,876 | 0,986 | 0,928 |

Segunda comprobacion sobre frases sinteticas propias (576 frases con palabra de contexto + 200 frases normales, sin revision humana):

| Medida | Modelo | Hibrido |
|---|---|---|
| Deteccion de algun dato personal | 99,7 % | 99,7 % |
| Enmascarado completo | 84,2 % | 84,2 % |
| Tipo correcto (cualquier etiqueta solapada) | 71,7 % | 75,9 % |
| Frases normales con algo enmascarado | 10 % | 10 % |
| Telefonos con tipo correcto (48) | 27 | 39 |
| RRN con tipo correcto (48) | 36 | 48 |

Latencia: GPU en modo hibrido, p50 4,07 ms / p95 4,22 ms por documento; CPU con 4 hilos, forward NER con entrada de 34 tokens, p50 26 ms / p95 30 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,44 GB en float32 (110 M parametros) y aproximadamente 0,22 GB en fp16; no se documentan valores medidos por el autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM puede servir; en el benchmark hibrido se reportan 4,07 ms por documento en GPU, aunque no se especifica el modelo de GPU empleado.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU con 4 hilos (26 ms por forward de 34 tokens).
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, wrapper `kopii_guard.py` de este repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato safetensors no es GGUF, por lo que llama.cpp no es una via directa sin conversión.
- Latencia y throughput estimados: los reportados arriba; no se proporciona throughput agregado en tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (deteccion de PII en coreano) ni resultados de terceros.

## Limitaciones y advertencias

- Estado de investigacion: el propio autor no certifica el modelo para produccion; los numeros provienen exclusivamente del benchmark sintetico K-PII-Bench y no de documentos reales.
- Sobreenmascarado: 10,9 % de los documentos de test contienen al menos un falso positivo; los FP se concentran en PERSON (1.757), KR_LOCATION (719) y ORGANIZATION (634).
- Perdidas concentradas en nombres: 579 de las 784 entidades perdidas (74 %) son PERSON.
- Defectos conocidos sobre frases sinteticas adicionales: etiqueta de cuenta bancaria con precision 25 % (36 aciertos, 109 predicciones incorrectas); numero de seguro de salud con tipo correcto solo en 16 de 48 y, en un conjunto de 1.032 frases, solo 17 de 132 predicciones correctas (12,9 %); tarjeta de credito con tipo correcto en 10 de 48; matriculas con digitos de ancho completo con 0 de 13 detectadas.
- Datos sinteticos: documentos reales con ruido de OCR, scripts mixtos, formas de nombre poco frecuentes y contexto superior a 512 tokens pueden degradar el rendimiento.
- Sin intervalos de confianza: no se calculo IC emparejado frente a la linea base por no conservarse predicciones por documento en la ejecucion sellada.
- Memorizacion: la model card no afirma que el modelo no haya memorizado informacion personal (los datos de entrenamiento son sinteticos, segun la informacion disponible).
- Licencia CC-BY-SA-4.0: obliga a atribucion y a compartir adaptaciones bajo la misma licencia, lo que condiciona el uso comercial derivado.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-KoPII-Guard-v1
- Model card en coreano (referenciada): https://huggingface.co/ThakiCloud/Thaki-KoPII-Guard-v1/blob/main/MODEL_CARD.ko.md
- Script de modo hibrido (referenciado en el repo): https://huggingface.co/ThakiCloud/Thaki-KoPII-Guard-v1/blob/main/kopii_guard.py
- Dataset K-PII-Bench (referenciado): https://huggingface.co/datasets/woohyun212/k-pii-bench
- Modelo base KLUE RoBERTa (referenciado): https://huggingface.co/klue/roberta-base
- Paper referenciado en tags: https://arxiv.org/abs/2105.09680
