# Younicorn/ms-marco-MiniLM-L-6-v2-CT2

## Resumen

ms-marco-MiniLM-L-6-v2-CT2 es una conversion a CTranslate2 del cross-encoder `cross-encoder/ms-marco-MiniLM-L-6-v2`, publicada por el usuario Younicorn. Se trata de un modelo de reranking de pasajes disenado para reordenar resultados de recuperacion documental (por ejemplo, los devueltos por un retriever como BM25 o un modelo denso) puntuando pares consulta-documento. El modelo original es un MiniLM-L6 de 6 capas afinado sobre el conjunto MS MARCO para la tarea de reranking.

La relevancia de esta publicacion radica en el formato: CTranslate2 es un runtime de inferencia optimizado para CPU y GPU que permite cargar el mismo modelo con distintas precisiones en tiempo de carga. El repositorio incluye dos carpetas (`float16/` y `int8_float16/`) con pesos ya convertidos, lo que reduce la friccion de despliegue en pipelines de busqueda y RAG. El tamano total del repositorio es de aproximadamente 0,1 GB.

No se dispone de informacion sobre el pipeline declarado, los idiomas soportados ni el numero exacto de parametros en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en MiniLM-L6 (transformer, 6 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder derivado de `cross-encoder/ms-marco-MiniLM-L-6-v2`, que a su vez parte de una arquitectura MiniLM de 6 capas. Los cross-encoders procesan conjuntamente la consulta y el documento como una sola secuencia, produciendo una puntuacion de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. El modelo base fue afinado sobre el conjunto MS MARCO para la tarea de reranking de pasajes.

La publicacion de Younicorn no aporta detalles sobre el proceso de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica de esta version concreta es la conversion a CTranslate2: el repositorio almacena dos variantes de pesos y permite seleccionar el tipo de computo en el momento de la carga, incluyendo tipos int8 y bfloat16 no almacenados explicitamente. Segun la model card, la carpeta `float16/` puede cargarse como cualquiera de los tipos float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este ultimo para CPU Intel), mientras que `int8_float16/` ocupa la mitad de espacio y se carga como tipos int8.

## Capacidades

- Reranking de pasajes: puntua pares consulta-documento para reordenar resultados de recuperacion.
- Integracion en pipelines de busqueda y RAG como etapa de segunda fase tras un retriever.
- Inferencia en CPU y GPU mediante CTranslate2 con seleccion de precision en carga.
- Ejecucion con cuantizacion int8 para reducir huella de memoria y tamano de descarga.
- Soporte de tipos de computo float16, bfloat16, int8 y float32 segun la carpeta cargada.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los N mejores candidatos con un retriever (BM25 o denso), el modelo reordena los pasajes por relevancia antes de pasarlos al LLM generador, mejorando la precision del contexto inyectado.
- Busqueda empresarial: reordenar resultados de un indice interno de documentos para que los mas relevantes aparezcan primero en la interfaz de busqueda.
- Sistemas de preguntas y respuestas extractivas: seleccionar el pasaje que contiene la respuesta antes de extraerla, reduciendo falsos positivos del retriever.
- Despliegue en CPU sin GPU: gracias a la conversion CTranslate2 y a la variante int8, el modelo puede ejecutarse en servidores sin acelerador grafico con una huella de memoria reducida.
- Filtrado de candidatos en motores de recomendacion de contenido textual: puntuar la afinidad entre una consulta o perfil y un conjunto de documentos candidatos.
- Evaluacion offline de relevancia: generar puntuaciones de relevancia para conjuntos de pares consulta-documento en tareas de evaluacion de sistemas de recuperacion.

## Benchmarks y rendimiento

La model card proporciona resultados de calidad y rendimiento medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, cada carpeta con su propio tipo de computo. La metrica de calidad es nDCG@10 en el conjunto reranking squad-en.

| Carpeta | Tamano | Ejecucion | Calidad (nDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `float16/` | 47 MB | CUDA, CPU | 95,69 | 32,8 queries/s (GPU) | 281 MB |
| `int8_float16/` | 25 MB | CUDA, CPU | 95,69 | 28,4 queries/s (GPU) | 281 MB |

La memoria indicada corresponde al consumo del proceso con carga ligera; lotes mayores incrementan el uso. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 281 MB de memoria de proceso en carga ligera segun la model card, con lotes mayores requiriendo mas memoria.
- GPU recomendadas: la medicion de referencia se realizo en una NVIDIA RTX 4070 Ti (12 GB); el modelo es lo suficientemente pequeno para caber en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 47 MB (float16) o 25 MB (int8_float16).
- Opciones de despliegue: CTranslate2 (runtime nativo del formato), con soporte CUDA y CPU; no se documentan otros formatos como GGUF, Ollama o vLLM.
- Latencia y throughput: 32,8 queries/s en GPU con la variante float16 y 28,4 queries/s con int8_float16, medidos en una RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10 squad-en) | Licencia | Formato |
|---|---|---|---|---|---|
| ms-marco-MiniLM-L-6-v2-CT2 | no disponible | no disponible | 95,69 % | Apache 2.0 | CTranslate2 |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch (safetensors) |
| Otras variantes de reranking MiniLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base `cross-encoder/ms-marco-MiniLM-L-6-v2`, del que esta publicacion es una conversion a CTranslate2. No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de reranking, no un modelo generativo: no produce texto ni responde preguntas directamente.
- No se documentan los idiomas soportados; el modelo base esta entrenado principalmente para ingles (conjunto MS MARCO y evaluacion squad-en).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (limitado en una tarea de puntuacion) ni comportamiento fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- El repositorio tiene un numero muy bajo de descargas (47) y ningun like, lo que sugiere poca validacion comunitaria; conviene evaluar el modelo en el dominio objetivo antes de usarlo en produccion.
- La longitud de contexto no esta documentada, lo que limita saber el tamano maximo de par consulta-documento que puede procesarse.
- El rendimiento medido (32,8 queries/s) corresponde a una carga ligera; cargas en produccion con lotes mayores pueden degradar la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/ms-marco-MiniLM-L-6-v2-CT2
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- CTranslate2: https://github.com/OpenNMT/CTranslate2
