# Niniteddu/swisspii-baseline-v0.3

## Resumen

SwissPII Baseline v0.3 es un modelo experimental de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en contextos suizos. Lo desarrolla el usuario Niniteddu y se presenta como un prototipo de investigacion, no listo para produccion. Esta afinado a partir de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingue con 277.473.819 parametros de pesos completos, y cubre cuatro idiomas: frances, aleman, italiano e ingles.

El modelo resuelve la tarea de token classification para localizar entidades como personas, direcciones, telefonos, IBAN, numeros AHV/AVS (identificador de la seguridad social suiza), UID, cantones, codigos postales, organizaciones y fechas. Su relevancia radica en abordar un nicho poco cubierto: la deteccion de PII con terminologia y formatos especificos del sistema administrativo y financiero suizo, en un pais con cuatro idiomas oficiales.

Es importante senalar que se trata de un baseline temprano con cero descargas y cero likes en el Hub, entrenado exclusivamente con datos sinteticos, por lo que sus metricas no deben interpretarse como evidencia de rendimiento en documentos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 277.473.819 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (XLM-RoBERTa base admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Frances (fr), aleman (de), italiano (it), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura XLM-RoBERTa base, un transformer encoder multilingue preentrenado por Facebook AI. Sobre el checkpoint base `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089` se realizo un fine-tuning para token classification con 13 categorias de entidad: PERSON, CITY, EMAIL, AHV_AVS, ADDRESS, STREET, POSTAL_CODE, CANTON, PHONE, UID, IBAN, ORGANIZATION y DATE.

El entrenamiento se llevo a cabo sobre el dataset sintetico generado por `SyntheticDatasetBuilder.build_v6`, con splits de 2.344/784/784 muestras (train/validation/test) disjuntos por identidad pero que comparten plantillas y valores. Se ejecuto una epoca con semilla 42, batch size 4 y optimizador AdamW con learning rate 2e-5, obteniendo una train loss de 0.2693 y una validation loss de 0.0051. El entorno registrado fue PyTorch 2.16.0+cpu y Transformers 4.57.6. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con una tarea discriminativa de etiquetado de tokens. El tokenizer mantiene el comportamiento original `fix_mistral_regex=False`, y cambiarlo altera los offsets de tokens.

## Capacidades

- Deteccion de entidades nombradas en cuatro idiomas (fr, de, it, en) mediante token classification.
- Reconocimiento de 13 categorias de PII: PERSON, CITY, EMAIL, AHV_AVS, ADDRESS, STREET, POSTAL_CODE, CANTON, PHONE, UID, IBAN, ORGANIZATION y DATE.
- Identificacion de formatos administrativos y financieros suizos especificos (AHV/AVS, UID, IBAN, cantones).
- Salida a nivel de token con etiquetado BIO, apta para pipelines de extraccion de spans.
- Compatible con la libreria `transformers` y con `endpoints_compatible` segun los tags del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; es un modelo puramente discriminativo de etiquetado.

## Casos de uso

- Anonimizacion previa a procesamiento de documentos: el modelo puede marcar spans de PII en textos administrativos suizos antes de pasarlos a un LLM o a un sistema de almacenamiento, reduciendo la exposicion de datos personales.
- Enmascarado en pipelines de cumplimiento (RGPD/LPD suiza): integrado como paso previo de preprocesado para localizar nombres, direcciones, IBAN y numeros AHV antes de auditorias o registros.
- Deteccion de datos sensibles en correos y formularios: clasificacion de campos de contacto (EMAIL, PHONE, ADDRESS, POSTAL_CODE) en formularios multilingues suizos.
- Investigacion en NLP multilingue: baseline reproducible para comparar tecnicas de NER de PII en un contexto con cuatro idiomas oficiales.
- Prototipado de sistemas de redaccion o redaccion automatica: localizacion de entidades a sustituir por marcadores en documentos legales o financieros.
- Analisis de corpus sinteticos: validacion de pipelines de generacion de datos sinteticos mediante la comparacion de spans detectados frente a etiquetas conocidas.
- Filtrado de datos de entrenamiento: marcado de registros con PII en datasets internos antes de su uso para entrenar otros modelos.

## Benchmarks y rendimiento

El autor reporta resultados en el split de test sintetico y en un conjunto diagnostico de 12 ejemplos. El F1 exact-span de 1.0000 en cada idioma sobre el test sintetico no constituye evidencia de rendimiento real, ya que los splits comparten plantillas.

| Conjunto | Idioma | Evaluados / total | Precision | Recall | F1 | BIO invalido |
|---|---|---:|---:|---:|---:|---:|
| Diagnostico (12 ejemplos) | Frances | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Diagnostico (12 ejemplos) | Aleman | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Diagnostico (12 ejemplos) | Italiano | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Diagnostico (12 ejemplos) | Ingles | 2 / 3 | 0.2500 | 0.5000 | 0.3333 | 1 |

Las metricas condicionales excluyen un tercio de los ejemplos por idioma (secuencias BIO invalidas) y no deben interpretarse como rendimiento global. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos mas overhead de activaciones y tokenizer; en fp16/bf16 se reduce a unos 0,55 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precision reducida; modelos como RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) y tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), servidores de inferencia compatibles con `endpoints_compatible`; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwissPII Baseline v0.3 | 277,5 M | No disponible (base 512) | NER de PII (fr/de/it/en) | MIT | Hugging Face, experimental |
| XLM-RoBERTa base | 278 M | 512 | Encoder multilingue generico | MIT | Hugging Face |
| Modelos NER suizos especializados | No disponible | No disponible | NER generalista | No disponible | No disponible en la informacion proporcionada |

El modelo no tiene alternativas directamente comparables documentadas en la informacion proporcionada. Su principal referencia es el checkpoint base `FacebookAI/xlm-roberta-base`, del que hereda arquitectura y licencia, con la diferencia de estar afinado especificamente para PII suiza en cuatro idiomas.

## Limitaciones y advertencias

- Modelo experimental y prototipo de investigacion: el propio autor lo declara no listo para produccion.
- Entrenado exclusivamente con datos sinteticos y repetitivos; las plantillas se comparten entre splits, por lo que el F1 de 1.0000 en test no demuestra generalizacion a documentos reales.
- Los identificadores sinteticos pueden coincidir con identificadores reales asignados y deben tratarse con cautela.
- Se observan secuencias BIO invalidas en el conjunto diagnostico (1 de cada 3 ejemplos por idioma), lo que indica inestabilidad en la decodificacion de spans.
- El conjunto diagnostico en ingles es demasiado pequeno para establecer fiabilidad de deteccion en ese idioma (F1 de 0.3333 sobre 2 ejemplos evaluados).
- Posibles falsos positivos, falsos negativos y spans incompletos; la validacion de formato o checksum no establece propiedad ni asignacion real.
- No debe usarse como unico mecanismo de anonimizacion, cumplimiento regulatorio, control de acceso ni proteccion de informacion personal sensible.
- Licencia MIT, pero debe conservarse la atribucion y los terminos del modelo upstream XLM-RoBERTa.
- Cambiar el comportamiento del tokenizer (`fix_mistral_regex`) altera los offsets de tokens y requiere una evaluacion de compatibilidad separada.

## Enlaces

- Hugging Face: https://huggingface.co/Niniteddu/swisspii-baseline-v0.3
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
