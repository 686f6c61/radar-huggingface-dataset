# tahamajs/bert-naive-svd-sst2

## Resumen

`tahamajs/bert-naive-svd-sst2` es un checkpoint de clasificacion de secuencias derivado de `bert-base-uncased` (110 millones de parametros) en el que las 12 capas de atencion softmax cuadratica se han sustituido por un mecanismo de atencion subcuadratico denominado `naive_svd`, implementado en la libreria NeuralOps. El modelo esta especializado en analisis de sentimiento binario sobre la tarea SST-2 del benchmark GLUE y se distribuye con licencia MIT.

El checkpoint se ha obtenido mediante un protocolo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation), con el modelo docente `bert-base-uncased` congelado y sin asignacion de VRAM en el proceso de entrenamiento, ejecutado fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB durante 50 segundos y 278 pasos de optimizacion. Tras la destilacion, la precision en la particion de validacion de SST-2 pasa del 51,38 % al 90,37 %, frente al 91,63 % del docente.

Su relevancia practica reside en dos factores: la serializacion modular de pesos, que almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB) en lugar del modelo completo (~450 MB), y la reduccion de la complejidad computacional de la atencion a orden lineal o cuasi-lineal. Es, por tanto, una pieza orientada a experimentacion con mecanismos de atencion eficientes mas que a un clasificador de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion subcuadratica `naive_svd` en las 12 capas |
| Parametros totales | 110 millones (arquitectura base BERT-base); pesos serializados: atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, no especificada en la model card) |
| Tipos de cuantizacion | FP16 para los pesos de atencion; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (serializacion `attention_only_fp16`) con codigo remoto `modeling_neuralops_bert.py` |
| Tarea | Clasificacion de texto (sentimiento binario, SST-2) |
| Libreria | `neuralops` (compatible con `transformers` mediante `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de la topologia estandar de BERT-base: 12 capas de encoder, atencion multi-cabeza y representaciones ocultas de 768 dimensiones. La modificacion principal consiste en reemplazar la atencion softmax cuadratica $O(N^2)$ por el mecanismo `naive_svd`, que segun la model card opera con complejidad operativa efectiva $O(N)$ o $O(N \log N)$. El mecanismo se aplica en las 12 capas, de modo que la totalidad de la pila atencional queda sustituida.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con alineamiento de representaciones en cache en lugar de ejecutar el docente en linea, lo que evita reservar memoria GPU para el modelo profesor. El proceso se divide en dos fases: la primera alinea el subespacio de estados ocultos y la segunda combina divergencia KL sobre logits con entropia cruzada de la tarea. Se ejecuto en una RTX 3090 de 24 GB (arquitectura Ampere), con 278 pasos de optimizacion, 50 segundos de duracion total, un rendimiento efectivo de 45.511,8 tokens por segundo y un pico de VRAM de 23.021 MB. No se documentan detalles sobre composicion del corpus de entrenamiento mas alla del uso de GLUE y SST-2, ni sobre tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles sobre textos cortos (criticas, resenas, opiniones).
- Inferencia con atencion de complejidad subcuadratica, lo que reduce el coste teorico en secuencias largas respecto a BERT-base estandar.
- Carga modular: los pesos de atencion se reconstruyen sobre el modelo base congelado `bert-base-uncased` mediante el shim de codigo remoto.
- Compatible con `AutoModelForSequenceClassification` de `transformers` con `trust_remote_code=True`.
- Integracion con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica opiniones positivas o negativas en ingles con una precision declarada del 90,37 % en SST-2, adecuado para etiquetado masivo de resenas cortas.
- Filtrado previo en canales de soporte: clasificar mensajes de clientes en tono positivo o negativo antes de enrutarlos a un humano o a un sistema de triaje, aprovechando la atencion subcuadratica para lotes de secuencias largas.
- Monitorizacion de reputacion en redes sociales: procesar volumenes altos de mensajes cortos en ingles y agregar la polaridad por franja temporal, con un coste de almacenamiento de pesos de solo ~55 MB.
- Experimentacion en investigacion sobre atencion eficiente: servir como linea base reproducible para comparar `naive_svd` frente a atencion softmax estandar, dado que el checkpoint publica resultados pre y post destilacion.
- Destilacion sobre nuevos dominios: reutilizar el esqueleto de atencion `naive_svd` ya destilado como inicializacion para ajustar tareas de clasificacion binaria en otros datasets.
- Evaluacion comparativa de librerias: medir la sobrecarga de cargar pesos de atencion modulares con codigo remoto frente a checkpoints completos en pipelines de CI, comprobando el comportamiento de `trust_remote_code`.
- Prototipado en entornos con VRAM limitada: al no requerir el docente en memoria durante la carga y almacenar solo los adaptadores de atencion, encaja en configuraciones de una sola GPU consumer para pruebas de inferencia.

## Benchmarks y rendimiento

Evaluacion declarada por el autor sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Docente (`bert-base-uncased`) | Estudiante antes de destilacion | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision en SST-2 | 91,63 % | 51,38 % | 90,37 % | +38,99 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,2904 | no aplica |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se aportan mediciones de latencia o throughput de inferencia, solo las del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar sobre la base `bert-base-uncased` (110 millones de parametros), la huella en FP32 ronda los 0,45 GB de pesos y en FP16 en torno a 0,22 GB, sin contar activaciones ni el pico de carga.
- GPU recomendadas: el checkpoint se entreno en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 23.021 MB durante el proceso de destilacion; para inferencia no se especifican GPU objetivo.
- Cabida en GPU consumer: si, cualquier GPU consumer con al menos 1-2 GB de VRAM disponible por instancia deberia ser suficiente para inferencia, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para inferencia. En entrenamiento se registraron 45.511,8 tokens por segundo en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prestacion SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-naive-svd-sst2` | 110 M (pesos de atencion ~55 MB) | no disponible | 90,37 % (validacion) | MIT | Hugging Face, libreria `neuralops` |
| `bert-base-uncased` (docente) | 110 M | 512 tokens en la configuracion estandar | 91,63 % (validacion, segun la model card) | Apache 2.0 | Hugging Face, `transformers` |
| BERT-base ajustado en SST-2 estandar | 110 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Alternativas de atencion lineal comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos numericos verificables en la informacion disponible es con el propio docente `bert-base-uncased`: el estudiante pierde 1,26 puntos porcentuales de precision en SST-2 a cambio de una serializacion mucho menor y una atencion de complejidad reducida.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Esta especializado exclusivamente en clasificacion binaria de sentimiento (SST-2); no garantiza un comportamiento correcto en otras tareas de clasificacion o en dominios alejados del corpus de entrenamiento.
- El resultado de 90,37 % corresponde a la particion de validacion de SST-2 declarada por el autor; no se ha verificado de forma independiente.
- Requiere `trust_remote_code=True` y ejecuta codigo Python remoto (`modeling_neuralops_bert.py`) en el momento de la carga, lo que implica un riesgo de seguridad y de reproducibilidad en entornos de produccion.
- Depende de `bert-base-uncased` como base congelada: sin acceso a ese repositorio, la carga completa falla.
- La documentacion mezcla dos organizaciones distintas (`tahamajs` y Hoosha AI/Hooshaai) en el README y en la cita, lo que puede dificultar la trazabilidad de la version.
- El estado del repo es muy reciente y con muy poca adopcion (38 descargas, 0 likes a fecha de actualizacion), por lo que no hay validacion comunitaria ni informes de fallos.
- No hay datos publicados de sesgos, tasas de alucinacion (no aplica en clasificacion), latencia ni robustez fuera de dominio.
- La licencia MIT permite uso comercial, pero al tratarse de un checkpoint con codigo remoto conviene auditar dicho codigo antes de integrarlo en produccion.
- No se documenta la longitud de contexto efectiva tras sustituir la atencion; las garantias de calidad mas alla de 512 tokens no estan establecidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-naive-svd-sst2
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Checkpoint con identificador alternativo citado en la model card: https://huggingface.co/Hooshaai/bert-naive-svd-sst2
