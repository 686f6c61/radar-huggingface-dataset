# turkishai/modernbert-tr-pii-ner

## Resumen

ModernBERT-TR PII NER es un clasificador de tokens basado en modernbert-tr-base y afinado por el equipo de ytu-ce-cosmos para detectar informacion personal identificable (PII) en turco. El modelo tiene 149 millones de parametros y cubre 25 tipos de entidad orientados a la normativa KVKK (la ley turca de proteccion de datos) con 51 etiquetas BIO, lo que lo convierte en una herramienta especifica para anonimizacion y cumplimiento normativo en texto turco.

Su relevancia practica esta en el rendimiento: alcanza 80,85 +/- 0,19 % de micro-F2 con solapamiento en un conjunto de 300 documentos, y el checkpoint publicado logra un 81,01 %. La version cuantizada a int8 reduce ese valor a 71,90 %, un dato clave para decidir si usar pesos completos u optimizados. Ademas, la libreria admite formato ONNX y existe una distribucion en encoderfile para desplegar binarios autonomos.

Este repositorio concreto es un espejo comunitario de turkishai de ytu-ce-cosmos/modernbert-tr-pii-ner: no se han modificado los pesos y solo se han anadido atribuciones y documentacion de licencia. Conviene citar y referenciar el trabajo original en cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (heredado de ytu-ce-cosmos/modernbert-tr-base) |
| Parametros totales | 149.367.603 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (version cuantizada evaluada), ONNX, safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | token-classification |
| Etiquetas | 25 tipos de entidad KVKK, 51 etiquetas BIO |
| Modelo base | ytu-ce-cosmos/modernbert-tr-base |
| Tamano del repo | 1,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de ytu-ce-cosmos/modernbert-tr-base, un encoder ModernBERT en turco. Se entrena como clasificador de tokens con etiquetado BIO sobre 25 tipos de entidad orientados a KVKK. La carga de datos parte de una mezcla de 8.014 documentos: PDFs web en turco, decisiones judiciales anonimizadas, documentos sinteticos con etiquetado born-labeled y documentos sinteticos degradados por OCR; el cargador retuvo 7.763 documentos de entrenamiento. Las etiquetas de los documentos reales se generaron con un panel de hasta tres modelos.

Los hiperparametros reportados son: learning rate 2e-5, batch size 16, tres epocas, decaimiento coseno, 10 % de warmup, weight decay 0,01 y pesos de frecuencia inversa normalizados elevados a 0,3, con tres semillas. Se publican tanto el modelo en transformers como una variante cuantizada a int8 y binarios autonomos en encoderfile.

## Capacidades

- Reconocimiento de entidades nombradas (NER) especifico para PII en turco, con 25 tipos de entidad orientados a cumplimiento KVKK.
- Clasificacion de tokens con esquema BIO de 51 etiquetas (util para spans de multiples tokens).
- Soporte de entrada por palabras con `is_split_into_words=True` para conservar la primera etiqueta WordPiece por palabra.
- Pipeline `token-classification` con `aggregation_strategy` configurable.
- Exportacion a ONNX para inferencia optimizada.
- Binarios autonomos via encoderfile para despliegues sin dependencia del runtime de transformers.
- No se han documentado capacidades de generacion de texto, razonamiento, codigo, tool calling ni vision.

## Casos de uso

- Anonimizacion de contratos y expedientes legales: el modelo marca nombres, correos, telefonos y documentos identificativos en texto turco, permitiendo redactar o sustituir entidades antes de compartir documentos que contienen datos personales protegidos por KVKK.
- Cumplimiento normativo en departamentos de legal y DPO: deteccion automatica de PII en correos, formularios y PDFs para auditar si los conjuntos de datos cumplen con las exigencias de la ley turca.
- Redaccion previa a la ingesta de datos de entrenamiento: filtrar o tokenizar entidades personales en corpus turcos antes de introducirlos en pipelines de entrenamiento de modelos, reduciendo el riesgo de fuga de datos.
- Atencion al cliente: automaticamente ofuscar DNI, numeros de telefono y correos en conversaciones registradas para su almacenamiento o analisis posterior.
- Procesamiento de documentos OCR degradados: el entrenamiento incluye documentos sinteticos con OCR degradado, lo que lo hace util en escaneos de facturas o formularios turcos con ruido.
- Integracion en pipelines CI/CD de revision de codigo y configuraciones: bloquear el commit o despliegue de ficheros que contengan PII detectada en cadenas en turco.
- Servicios de anotacion en produccion: uso del checkpoint int8 u ONNX para bajo consumo de memoria y latencia en clasificacion masiva de documentos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Micro-F2 con solapamiento (conjunto de 300 documentos) | 80,85 % +/- 0,19 % |
| Checkpoint publicado | 81,01 % |
| Version int8 cuantizada | 71,90 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,6-0,9 GB para 149,4 M de parametros (safetensors ~0,6 GB), mas buffers y contexto.
- Modelo muy ligero: cabe en GPUs de consumo basicas (RTX 3060, RTX 4060, e incluso GPUs integradas o CPU).
- Despliegue recomendado en CPU para tareas de clasificacion de documentos en lote; para alta concurrencia, una GPU pequena es mas que suficiente.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime, encoderfile (binarios autonomos), y servidores compatibles con `endpoints_compatible`.
- No se ha informado de latencia ni throughput medidos en la informacion disponible.
- La version int8 reducen aproximadamente a 0,3 GB el requisito de memoria, aunque con una penalizacion de ~9 puntos de F2.

## Comparativa con modelos similares

No hay datos de benchmarks ni de modelos comparables (por ejemplo, otros NER turcos de PII) en la informacion proporcionada. Se puede apuntar como referencia interna al checkpoint base ytu-ce-cosmos/modernbert-tr-base, del que deriva, pero sin cifras comparativas publicadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| turkishai/modernbert-tr-pii-ner (espejo) | 149,4 M | no disponible | Apache-2.0 | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-pii-ner | 149,4 M | no disponible | Apache-2.0 | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-base | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; el uso de decisiones judiciales reales y documentos sinteticos puede introducir sesgos propios de esas fuentes.
- Riesgo de alucinacion: en clasificacion de tokens no hay generacion; el riesgo se traduce en falsos positivos o falsos negativos en la deteccion de PII.
- La cuantizacion int8 cae a 71,90 % de micro-F2 frente al 81,01 % del checkpoint no cuantizado; para entornos sensibles a la precision conviene evaluar si compensa.
- Idiomas: solo turco; no usar en otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero al ser un espejo comunitario se debe citar al autor original (ytu-ce-cosmos) y mantener las atribuciones.
- No se especifica la longitud de contexto soportada; documentos mas largos que la ventana deben dividirse en fragmentos.
- El repositorio espejo no ha sido validado por el equipo original; para produccion, preferir el repositorio de origen.

## Enlaces

- Repositorio espejo: https://huggingface.co/turkishai/modernbert-tr-pii-ner
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-pii-ner
- Recurso base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Binarios encoderfile: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-pii-ner-encoderfile
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
