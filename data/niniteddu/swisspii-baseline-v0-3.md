# Niniteddu/swisspii-baseline-v0.3

## Resumen
SwissPII Baseline v0.3 Experimental es un modelo de etiquetado de tokens (token classification) para deteccion de informacion personal (PII) en contextos suizos, publicado por el usuario Niniteddu en Hugging Face. Se obtiene mediante fine-tuning de FacebookAI/xlm-roberta-base y cubre cuatro idiomas: frances, aleman, italiano e ingles. Su proposito es identificar entidades como nombres, direcciones, numeros de identificacion suizos (AHV/AVS, UID), cuentas IBAN, telefonos o correos electronicos en textos multilingues.

El modelo tiene 277.473.819 parametros (los de xlm-roberta-base) y un repositorio de 1,1 GB en formato safetensors. El propio autor lo etiqueta como prototipo experimental de investigacion y no apto para produccion, lo que es relevante para cualquier evaluacion: se trata de una referencia inicial de la linea SwissPII, entrenada sobre datos sinteticos, y no de un detector validado en documentos reales.

Su relevancia actual radica en que aborda una tarea muy especifica (deteccion de PII con formatos suizos) en un entorno multilingue y con licencia MIT, algo poco comun en este nicho. No obstante, los propios resultados publicados limitan su uso a experimentacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base, token classification) |
| Parametros totales | 277.473.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (derivada de xlm-roberta-base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr, de, it, en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura XLM-RoBERTa base (encoder transformer con atencion bidireccional) adaptada a token classification. La cabeza de clasificacion etiqueta tokens con categorias de entidades PII en esquema BIO. El tokenizador mantiene el comportamiento original `fix_mistral_regex=False`, y cualquier modificacion de ese ajuste cambia los offsets de tokens y requiere una evaluacion de compatibilidad aparte.

El entrenamiento se realizo sobre un dataset sintetico generado por `SyntheticDatasetBuilder.build()` (version `build_v6` en los metadatos), con particiones de 2.344/784/784 muestras (train/validacion/test) disjuntas por identidad. Se aplico una epoca con semilla 42, batch size 4, AdamW y tasa de aprendizaje 2e-5, observando una perdida de entrenamiento de 0.2693 y de validacion de 0.0051. El entorno registrado fue PyTorch 2.16.0+cpu y Transformers 4.57.6, con revision base `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089`. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Deteccion de entidades PII en cuatro idiomas (frances, aleman, italiano e ingles) con etiquetado BIO.
- Categorias cubiertas: PERSON, CITY, EMAIL, AHV_AVS, ADDRESS, STREET, POSTAL_CODE, CANTON, PHONE, UID, IBAN, ORGANIZATION y DATE.
- Tarea de token classification integrable en pipelines de Transformers.
- Uso previsto en extraccion de texto de PDF y OCR a traves de la API HTTP experimental del proyecto SwissPII (deteccion por regex por defecto; el modelo neuronal requiere configuracion explicita).
- No dispone de capacidades conversacionales, tool calling, razonamiento multi-paso ni generacion libre; es un clasificador de tokens.

## Casos de uso
- Investigacion academica sobre deteccion de PII en textos multilingues suizos: sirve como punto de partida (baseline) para comparar approaches y construir modelos supervisados sobre datos reales etiquetados.
- Prototipado de pipelines de anonimizacion: puede integrarse como componente preliminar para localizar entidades sensibles antes de aplicar tecnicas de redaccion, siempre acompanado de validacion manual y de otros controles.
- Deteccion de identificadores suizos especificos (AHV/AVS, UID, IBAN, cantones, codigos postales): aprovecha el conocimiento del formato suizo en los cuatro idiomas oficiales y el ingles.
- Experimentacion con xlm-roberta-base para fine-tuning propio: el checkpoint y los metadatos de entrenamiento documentados (semilla, lr, batch size, revision) facilitan reproducir y adaptar el proceso a un corpus propio.
- Integracion en la API documental experimental del proyecto SwissPII: permite probar un flujo local de extraccion de PDF/OCR con deteccion de entidades como complemento al modo regex por defecto.
- Evaluacion comparativa de modelos NER multilingues en contexto suizo: util como referencia base frente a sistemas comerciales o modelos mayores en pruebas de laboratorio.
- Analisis exploratorio de texto de formularios y correspondencia administrativa en fr/de/it/en: el modelo puede marcar entidades candidatas para revision humana, sin uso autonomo en cumplimiento normativo.

## Benchmarks y rendimiento
Los resultados publicados corresponden al split de test sintetico y a un conjunto diagnostico de 12 ejemplos. Los F1 exactos por idioma en test sintetico fueron 1,0000 en los cuatro idiomas, sin secuencias BIO invalidas, pero las particiones comparten plantillas, por lo que ese dato no evidencia precision real. Los resultados del diagnostico (condicionales, excluyendo un tercio de los ejemplos con BIO invalido) son:

| Idioma | Evaluados / total | Precision | Recall | F1 | BIO invalido |
|---|---:|---:|---:|---:|---:|
| Frances | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Aleman | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Italiano | 2 / 3 | 0.6667 | 1.0000 | 0.8000 | 1 |
| Ingles | 2 / 3 | 0.2500 | 0.5000 | 0.3333 | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El diagnostico en ingles es demasiado pequeno para establecer fiabilidad.

## Requisitos de hardware
- VRAM estimada para inferencia en float32: aproximadamente 1,1 GB de pesos mas memoria de activaciones; en float16 ronda 0,55 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, etc.) puede ejecutar inferencia en float16 con comodidad; tambien es viable en CPU para lotes pequenos de texto.
- Cabe en GPU consumer (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en entornos sin GPU (el autor registro entrenamiento/evaluacion con PyTorch sobre CPU).
- Opciones de despliegue: pipeline de `transformers` (`token-classification`), servidor de inferencia compatible con endpoints de Hugging Face y despliegue en TGI. No se documenta conversion a GGUF/llama.cpp ni integracion con Ollama.
- Latencia y throughput: no disponible. Es un encoder de 278M parametros, por lo que se espera inferencia rapida por fragmento en GPU consumer, pero sin cifras publicadas no se puede confirmar.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| SwissPII Baseline v0.3 | 277,5 M | 512 (xlm-roberta-base) | fr, de, it, en | MIT | Hugging Face (27 descargas) | F1 condicional 0,80 (fr/de/it) y 0,33 (en) en diagnostico de 12 casos |
| FacebookAI/xlm-roberta-base | 278 M | 512 | 100 idiomas | MIT | Hugging Face | Multilingue generico (no PII) |
| Detectores NER multilingues comerciales/genericos | no disponible | no disponible | multiples | no disponible | varios | no disponible |

La comparativa cuantitativa con otros detectores de PII es limitada porque no se dispone de benchmarks publicados en la informacion proporcionada. Su ventaja diferencial es la especializacion en identificadores suizos y la licencia MIT; su desventaja, la falta de evaluacion en documentos reales.

## Limitaciones y advertencias
- Prototipo experimental de investigacion: el autor declara explicitamente que no es apto para produccion.
- Los datos de entrenamiento son sinteticos y repetitivos, con particiones que comparten plantillas; los F1 de 1,0000 en test sintetico no implican generalizacion a documentos reales ni a plantillas nuevas.
- Rendimiento muy debil en ingles en el diagnostico (F1 condicional 0,3333) y conjunto de evaluacion demasiado pequeno para conclusiones.
- Posibilidad de falsos positivos, falsos negativos, secuencias BIO invalidas y spans incompletos; los metricas de spans excluyen secuencias invalidas.
- Los identificadores sinteticos pueden coincidir con identificadores reales asignados; la validacion de formato y checksum no acredita titularidad ni asignacion.
- No debe usarse como unico mecanismo de anonimizacion, cumplimiento regulatorio, control de acceso ni proteccion de datos personales sensibles.
- Licencia MIT con la obligacion de mantener la atribucion y terminos de XLM-RoBERTa upstream.
- La API documental del proyecto no redacta ni anonimiza PDFs; la deteccion por defecto es por regex y el modelo neuronal solo se carga si se configura explicitamente.

## Enlaces
- Hugging Face: https://huggingface.co/Niniteddu/swisspii-baseline-v0.3
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Repositorio SwissPII: https://github.com/CarboniDavide/SwissPII
- Guia de la API documental: https://github.com/CarboniDavide/SwissPII/blob/main/docs/document_api.md
