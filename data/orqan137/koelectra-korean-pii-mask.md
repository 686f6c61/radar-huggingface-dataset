# orqan137/KoELECTRA-Korean-PII-Mask

## Resumen

KoELECTRA Korean PII Mask es un modelo encoder de tipo ELECTRA afinado para el reconocimiento y enmascarado de entidades nombradas (NER) en coreano, con especial enfasis en la deteccion de nombres de personas y datos personales identificables (PII). Lo desarrolla el autor independiente orqan137 como un fine-tune del encoder monologg/koelectra-base-v3-discriminator, un modelo base ya veterano dentro del ecosistema coreano. La propuesta no es un modelo generativo, sino una herramienta compacta de preprocesado de documentos orientada a la redaccion asistida antes de indexar, compartir o revisar manualmente textos en coreano.

El modelo combina dos capas de deteccion: por un lado, una cabeza de clasificacion de tokens con 13 etiquetas BIO que cubre seis tipos de entidad (PS, LC, OG, DT, TI, QT), entrenada sobre el dataset KLUE; por otro, reglas de formato independientes que detectan correos electronicos, telefonos coreanos y cadenas con forma de numero de registro de residente (RRN). El resultado se devuelve como texto enmascarado con etiquetas como `<PERSON>` y una lista de spans con offsets de caracteres, tipo y puntuacion.

Su relevancia es practica: ofrece una alternativa pequena (112 millones de parametros, repo de 0,4 GB) y ejecutable en CPU para tareas de redaccion de PII en coreano, con un contrato de entrada y salida explicito y un wrapper propio. El autor advierte de forma explicita que no garantiza el anonimizado y que requiere revision humana (`review_required` siempre es `true`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer, discriminador) |
| Parametros totales | 112.340.749 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens por ventana; ventanas deslizantes de 192 caracteres con solapamiento de 32 |
| Tipos de cuantizacion | no disponible (entrenado y verificado en FP32 sobre CPU) |
| Idiomas soportados | coreano (ko) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un KoELECTRA de 12 capas, tamano oculto 768 y 12 cabezas de atencion, sobre el que se anade una nueva cabeza de clasificacion de tokens con 13 etiquetas BIO que cubre los tipos PS (persona), LC (localizacion), OG (organizacion), DT (fecha), TI (tiempo) y QT (cantidad). Se entrenaron los 112.340.749 parametros, incluido el encoder, partiendo de la inicializacion del encoder upstream fijado (monologg/koelectra-base-v3-discriminator), sin reutilizar checkpoints previos de NER ni de analisis de sentimiento.

El entrenamiento consistio en tres epocas y 1.782 pasos de optimizador con AdamW a tasa de aprendizaje 5e-5, batch de 32, weight decay 0.01, gradient clipping 1.0 y semilla 137; la epoca 3 se selecciono por F1 estricto de spans en desarrollo. Los datos provienen del dataset KLUE: tras limpieza, el train original de 21.008 se convirtio en 19.001 de entrenamiento mas 2.000 de desarrollo, y la validacion original de 5.000 quedo en 4.999 de test tras eliminar solapamientos normalizados. Una innovacion tecnica destacable es que la entrada es la concatenacion de los tokens de caracteres crudos de KLUE (nunca la columna `sentence` anotada), y que el ID de vocabulario 34000 (`[unused0]`) se reutiliza para representar el espacio en blanco, preservando entidades que cruzan espacios sin ampliar el vocabulario.

## Capacidades

- Reconocimiento de nombres de personas en coreano como entidad principal, con umbral por defecto de 0,93.
- Deteccion opcional de otras cinco entidades (LC, OG, DT, TI, QT) activables de forma explicita con umbral 0,5.
- Enmascarado por reglas de formato de correos electronicos (`<EMAIL>`), telefonos coreanos (`<PHONE>`) y cadenas con forma de RRN (`<RRN>`), independiente del NER aprendido.
- Procesamiento de documentos largos mediante ventanas deslizantes de 192 caracteres con solapamiento de 32 y promediado de predicciones por caracter.
- Salida estructurada con offsets de caracteres originales `[start,end)`, tipo de entidad, fuente (`ner_model` o `format_rule`) y puntuacion.
- Indicador `review_required` que siempre devuelve `true` para forzar revision humana.
- Ejecucion local en CPU en FP32, sin enviar texto del documento a servicios externos y con desactivacion de codigo remoto personalizado.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un clasificador de tokens.

## Casos de uso

- Preprocesado de documentos antes de indexar: el modelo enmascara nombres y correos en textos coreanos antes de enviarlos a un motor de busqueda o a un pipeline de embeddings, reduciendo la exposicion de PII en el indice.
- Revision asistida de contratos y formularios: se ejecuta sobre documentos con datos de personas fisicas para resaltar los spans que un revisor humano debe confirmar, aprovechando la salida estructurada con offsets y puntuaciones.
- Cumplimiento y minimizacion de datos: en flujos de tratamiento de documentacion coreana, el modelo sirve como primera pasada de redaccion de correos, telefonos y RRN antes del almacenamiento, con la advertencia de que no sustituye una garantia de anonimizado.
- Limpieza de datasets para entrenamiento: permite eliminar o enmascarar nombres de personas de corpus coreanos antes de compartirlos o publicarlos, usando el umbral 0,93 para reducir falsos positivos.
- Despliegue en entornos con recursos limitados: al ser un encoder de 112 millones de parametros ejecutable en CPU en FP32, encaja en servicios de backend sin GPU o en procesos batch nocturnos de grandes volumenes de texto.
- Integracion en herramientas de ofimatica o editores: el wrapper permite llamar al modelo desde una aplicacion local en Python para resaltar PII en tiempo de edicion, sin dependencia de APIs externas.
- Auditoria de logs y tickets de soporte: se puede aplicar a registros de atencion al cliente en coreano para detectar nombres y contactos antes de conservarlos o analizarlos.

## Benchmarks y rendimiento

Evaluacion del autor sobre 4.999 frases de validacion de KLUE NER filtradas, con coincidencia exacta de offset de caracteres y tipo de entidad (evaluacion de proyecto, no puntuacion oficial del leaderboard KLUE):

| Ambito / politica | Precision | Recall | F1 | Falsa alarma en frases sin nombre de persona |
|---|---:|---:|---:|---:|
| Seis tipos de entidad, sin filtrar | 79,38% | 84,17% | 81,70% | — |
| Nombres de persona, sin filtrar | 84,58% | 85,04% | 84,80% | 4,73% |
| Nombres de persona, umbral liberado 0,93 | 94,43% | 76,77% | 84,69% | 1,29% |

Las falsas alarmas se miden sobre 2.177 frases sin entidad de persona gold y son una tasa a nivel de frase, no de token ni de documento completo. Con el umbral liberado, 3.391 spans de persona son correctos, 200 predicciones son incorrectas y 1.026 spans gold se pierden. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: al tratarse de un encoder de 112 millones de parametros en FP32, la inferencia cabe holgadamente en menos de 1 GB de memoria; en CPU no requiere GPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o una RTX 3060 sobran para este modelo. En servidor, A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de memoria libre; tambien funciona en CPU.
- Opciones de despliegue: el autor proporciona un wrapper Python (`korean_pii_mask.py`) con dependencias fijadas en `requirements-cpu-lock.txt`; al ser un modelo transformers estandar, puede servirse con TGI, vLLM o un pipeline de transformers, aunque el autor advierte que el pipeline generico `token-classification` no reproduce su preprocesado de caracteres y espacios, por lo que recomienda usar el wrapper.
- Latencia y throughput: no disponible; solo se documenta la verificacion de inferencia en CPU FP32 con el lock de dependencias parcheado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoELECTRA Korean PII Mask (orqan137) | 112,3 M | 256 tokens por ventana | NER coreano + reglas PII | CC BY-SA 4.0 | Hugging Face |
| monologg/koelectra-base-v3-discriminator | ~112 M | 512 tokens (BERT estandar) | Encoder base coreano | no disponible en la informacion | Hugging Face |
| Modelos NER coreanos basados en KLUE-BERT | no disponible | no disponible | NER coreano | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye resultados de terceros comparables. No disponible para el resto de alternativas.

## Limitaciones y advertencias

- No garantiza el anonimizado: el propio autor lo indica y `review_required` siempre es `true`; pueden existir omisiones y sobremascarado.
- Las puntuaciones son la confianza media softmax de los tokens, no probabilidades calibradas.
- Las reglas de RRN solo comprueban formato y fecha, no la validez de identidad ni el checksum, y no cubren todos los formatos de documentos de identidad coreanos.
- Calidad en documentos largos no evaluada mediante benchmark; el procesamiento por ventanas de 192 caracteres puede degradar la coherencia en textos extensos.
- El modelo rechaza ventanas que superen los 256 tokens en lugar de truncar silenciosamente, lo que puede requerir gestion adicional en produccion.
- Solo soporta coreano; no hay capacidades multilingues.
- Licencia CC BY-SA 4.0: impone atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial y la distribucion de adaptaciones.
- Riesgo de sesgos y alucinacion propio de un NER: falsos positivos en palabras ambiguas y nombres poco frecuentes; los ejemplos de la model card son ilustrativos y no constituyen un benchmark.
- Modelo base antiguo (KoELECTRA-base-v3), no una arquitectura de ultima generacion; el autor lo reconoce explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/KoELECTRA-Korean-PII-Mask
- Modelo base: https://huggingface.co/monologg/koelectra-base-v3-discriminator
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- README en coreano (referenciado en la model card): README_KO.md
- Guia de reproduccion (referenciada): REPRODUCTION.md
- Politica de seguridad (referenciada): SECURITY.md
