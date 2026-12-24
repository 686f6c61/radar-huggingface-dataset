# tahamajs/bert-compressed-mha-attention-sst2

## Resumen

`tahamajs/bert-compressed-mha-attention-sst2` es un checkpoint experimental de clasificacion de sentimiento binaria (tarea SST-2 de GLUE) construido sobre `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `compressed_mha_attention` de la libreria NeuralOps, de complejidad subcuadratica O(N) u O(N log N). Lo publica Taha Majlesi (Hoosha AI) como parte de un "Attention Zoo" de variantes de atencion preentrenadas y destiladas sobre BERT.

El interes del modelo no es su rendimiento, sino su valor como sonda arquitectonica: se distribuye solo con los pesos de atencion y la cabeza de clasificacion en FP16 (unos 55 MB en `attention_weights.safetensors`), mientras que los pesos base congelados se reconstruyen desde `bert-base-uncased` mediante codigo remoto. La evaluacion publicada en la model card muestra una precision de 50,92 % en la particion de validacion de SST-2 (872 ejemplos), frente al 91,63 % del profesor BERT-base, es decir, un resultado cercano al azar que el propio autor etiqueta como "Subquadratic Probe".

Es relevante ahora como ejemplo de serializacion modular de pesos (solo atencion, sin duplicar el modelo base) y de destilacion con cache offline de representaciones que evita reservar VRAM del profesor, aunque no es un modelo apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion `compressed_mha_attention` subcuadratica (O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo solo almacena los pesos de atencion y la cabeza de clasificacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atencion serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) mas pesos base descargados de `bert-base-uncased`; requiere `trust_remote_code=True` |
| Libreria | neuralops (con shim para Hugging Face Transformers) |
| Tamano del repositorio | 0,4 GB |
| Tarea | Clasificacion de texto (sentimiento binario, SST-2) |
| Descargas / likes | 42 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parametros, y reemplaza la atencion multi-cabeza softmax estandar (coste cuadratico O(N^2)) por `compressed_mha_attention`, un mecanismo de atencion comprimida con escalado subcuadratico. Los pesos base permanecen congelados y se inicializan en tiempo de carga desde el checkpoint original de BERT; el repositorio solo contiene los parametros de atencion destilados y la cabeza de clasificacion, serializados en FP16.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una destilacion en dos etapas (alineamiento de subespacio oculto en la etapa 1 y KL sobre logits mas entropia cruzada de la tarea en la etapa 2) con cache offline de representaciones del profesor, lo que elimina la necesidad de asignar VRAM al modelo profesor. Segun la model card, se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 51,8 segundos, con 157 pasos de optimizacion, un throughput efectivo de 24.843,2 tokens por segundo y un pico de VRAM de 8.487 MB.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Inferencia mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Carga modular: reconstruye el modelo base congelado y aplica encima los pesos de atencion destilados.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, modo de razonamiento ni capacidades de agente: es exclusivamente un clasificador de secuencias.
- Capacidad multilingue limitada al ingles, heredada del tokenizador y del vocabulario de `bert-base-uncased`.

## Casos de uso

- Sonda de investigacion en atencion subcuadratica: sirve para comparar el comportamiento de `compressed_mha_attention` frente a la atencion softmax original en una tarea controlada (SST-2) y medir la degradacion introducida por el cambio de mecanismo.
- Banco de pruebas de destilacion modular: permite validar el protocolo de destilacion con cache offline de representaciones y la serializacion de solo pesos de atencion en un entorno de 24 GB de VRAM.
- Evaluacion de infraestructura de carga remota: util para probar flujos de `trust_remote_code` y reconstruccion en tiempo de carga de pesos base congelados desde el Hub.
- Prototipado de clasificadores de sentimiento en entornos de investigacion donde se acepta una precision cercana al azar para validar el pipeline completo antes de sustituir el checkpoint por uno entrenado de verdad.
- Referencia negativa en estudios de ablation: documenta el suelo de rendimiento (50,92 % de precision, entropia cruzada de 0,6954) de una sonda subcuadratica no convergida frente al profesor BERT-base (91,63 %).
- Pruebas de integracion de la libreria NeuralOps: verifica la API `load_pretrained_bert` y `load_surgeried_model` en pipelines de CI internos del proyecto.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre la particion de validacion de GLUE SST-2 (872 ejemplos de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Precision GLUE SST-2 | 91,63 % | 48,62 % | 50,92 % | +2,29 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,6954 | no disponible |

Telemetria de entrenamiento declarada: 51,8 s de duracion, 157 pasos de optimizacion, 24.843,2 tokens/s de throughput efectivo y 8.487 MB de VRAM pico en una RTX 3090. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio descarga unos 55 MB de pesos de atencion, pero la reconstruccion carga el BERT-base completo en FP32 (aproximadamente 440 MB de pesos, en torno a 1-1,5 GB de VRAM con activaciones para secuencias cortas).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor ejecuto el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` y la libreria `neuralops`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato de pesos modular con reconstruccion remota no es compatible de forma directa con esos servidores).
- Latencia y throughput: no se publican cifras de inferencia; el dato de 24.843,2 tokens/s corresponde al entrenamiento en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-compressed-mha-attention-sst2` | 110 M (solo atencion serializada) | No disponible (base 512) | 50,92 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos BERT de la misma familia y tarea; no se dispone de datos de benchmarks de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento cercano al azar: 50,92 % de precision en SST-2 frente al 91,63 % del profesor; el propio autor lo etiqueta como "Subquadratic Probe". No es apto para uso en produccion.
- Entropia cruzada de validacion elevada (0,6954 frente a 0,2428 del profesor), indicativa de logits poco calibrados.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) al cargar el modelo, lo que implica un riesgo de seguridad y de reproducibilidad en entornos no controlados.
- Dependencia de la libreria `neuralops` y de la descarga en tiempo de carga de `bert-base-uncased`; el repositorio no es autocontenido.
- Solo ingles y solo clasificacion binaria de sentimiento; no soporta otras tareas ni idiomas.
- Entrenamiento muy corto (157 pasos, 51,8 s), lo que sugiere una destilacion incompleta.
- Sesgos heredados de `bert-base-uncased` y del corpus SST-2 (resenas de cine en ingles), no evaluados en la model card.
- Riesgo de alucinacion no aplicable al ser un clasificador, pero si riesgo de predicciones erroneas sistematicas por el bajo rendimiento.
- Licencia MIT en el checkpoint, pero los pesos base de `bert-base-uncased` mantienen su propia licencia Apache 2.0; conviene revisar ambas antes de un uso comercial.
- La model card contiene dos bloques de citacion con URLs inconsistentes (una apunta a `Hooshaai/bert-compressed-mha-attention-sst2`), lo que dificulta la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-compressed-mha-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
