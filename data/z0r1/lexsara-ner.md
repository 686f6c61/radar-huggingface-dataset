# Z0r1/lexsara-ner

## Resumen

lexsara-ner es un modelo de reconocimiento de entidades nombradas (NER) en italiano, especializado en la deteccion de datos personales en documentos. Lo desarrolla LABOTECH y se distribuye bajo el identificador Z0r1/lexsara-ner en Hugging Face. Su funcion es identificar informacion personal dentro de textos legales o administrativos italianos, y forma parte del programa LexSara.

El modelo se construye sobre FacebookAI/xlm-roberta-base, un transformer encoder multilingue de aproximadamente 278 millones de parametros, y se exporta en formato ONNX con cuantizacion int8. La tarea declarada es token-classification y el unico idioma soportado es el italiano. Su relevancia practica es limitada fuera de su ecosistema: la licencia labotech-lexsara restringe el uso exclusivamente al programa LexSara, y el entrenamiento se realizo unicamente con datos sinteticos generados por LABOTECH.

El repositorio ocupa 0,3 GB e incluye el archivo model.onnx en int8, config.json y el tokenizer original de xlm-roberta-base. No se han publicado datos de benchmarks ni metricas de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | no disponible (modelo base XLM-RoBERTa base, ~278 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base soporta hasta 512 tokens) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | italiano (it) |
| Licencia | labotech-lexsara (uso restringido a LexSara) |
| Formato de pesos | ONNX (model.onnx, int8) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer con atencion bidireccional disenado para clasificacion de tokens y tareas de comprension. Sobre esa base se ha realizado un ajuste fino para token-classification orientado a la deteccion de datos personales en documentos italianos. La inferencia se distribuye en ONNX cuantizado a int8, lo que reduce el tamano del artefacto y facilita el despliegue en entornos con recursos limitados.

Segun la model card, el entrenamiento se realizo exclusivamente con ejemplos sinteticos generados por el generador de LABOTECH, sin datasets de terceros ni datos reales. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de optimizacion como RLHF o DPO (en un encoder de clasificacion de tokens no son habituales). Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion int8 y la exportacion a ONNX.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en italiano mediante token-classification.
- Deteccion de datos personales en documentos italianos, segun la descripcion del autor.
- Inferencia en formato ONNX int8, adecuada para despliegue ligero.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue: no disponible; el modelo declara unicamente italiano.
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.

## Casos de uso

- Anonimizacion de documentos legales italianos: el modelo puede etiquetar tokens que corresponden a datos personales en contratos o expedientes, permitiendo enmascararlos antes de compartir el documento. Es adecuado porque su tarea declarada es precisamente la deteccion de datos personales en italiano.
- Cumplimiento normativo en flujos documentales: integrado en un pipeline de procesamiento de documentos, puede marcar entidades sensibles para revision humana antes de almacenar o exportar informacion.
- Preprocesado para sistemas de gestion documental: al ejecutarse como ONNX int8, puede desplegarse en servidores modestos para etiquetar lotes de documentos italianos en procesos batch.
- Depuracion de corpus antes de entrenamiento: puede usarse para localizar y filtrar datos personales en conjuntos de textos italianos recopilados internamente.
- Revision asistida en el programa LexSara: su caso de uso previsto por el autor es su integracion dentro de LexSara, donde actua como componente de reconocimiento de entidades.
- Prototipado de extraccion de entidades en italiano: sirve como punto de partida para experimentar con token-classification sobre XLM-RoBERTa en un dominio concreto, siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un ONNX int8 de un modelo base de ~278 M de parametros, el artefacto ocupa una fraccion de los 0,3 GB del repositorio; la inferencia cabe holgadamente en CPU y en GPUs de gama baja.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| lexsara-ner | ~278 M (base XLM-R) | no disponible (base: 512) | italiano | labotech-lexsara (uso solo en LexSara) | ONNX int8 |
| FacebookAI/xlm-roberta-base | ~278 M | 512 | multilingue | MIT | PyTorch / safetensors |
| Modelos NER italianos basados en XLM-R | variable | variable | italiano | variable | variable |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. Frente a su modelo base, lexsara-ner anade un ajuste fino para NER en italiano y exportacion ONNX int8, pero restringe la licencia a un unico programa.

## Limitaciones y advertencias

- Licencia restrictiva: labotech-lexsara permite el uso unicamente dentro del programa LexSara; no es apta para uso comercial general ni para integracion en productos de terceros.
- Entrenamiento solo con datos sinteticos: el modelo puede generalizar peor a documentos reales que un modelo entrenado con corpus reales; no se han publicado metricas que lo avalen.
- Riesgo de alucinacion y falsos positivos/negativos en la etiquetacion: al ser un clasificador de tokens sin evaluacion publicada, no hay garantias cuantificadas de precision o recall.
- Cobertura linguistica limitada al italiano; no se declara soporte para otras lenguas.
- Longitud de contexto no documentada en la ficha; el modelo base XLM-RoBERTa esta limitado a 512 tokens, lo que obliga a trocear documentos largos.
- Sin benchmarks ni evaluacion publicada: no es posible comparar su rendimiento con alternativas de forma objetiva.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; soporte y mantenimiento no garantizados.
- El tokenizer no se incluye como archivo propio en el repositorio; se remite al tokenizer original de xlm-roberta-base, lo que exige disponer de el por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z0r1/lexsara-ner
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
