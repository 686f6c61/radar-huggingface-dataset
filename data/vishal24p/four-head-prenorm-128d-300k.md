# vishal24p/four-head-prenorm-128d-300k

## Resumen

Four-Head Pre-LayerNorm Language Model — 300k es un modelo de lenguaje causal de tipo next-token entrenado desde cero por el usuario vishal24p y publicado en Hugging Face. Se trata de un experimento de escala muy reducida (4,4 millones de parametros) con arquitectura transformer Pre-LayerNorm, atencion multi-cabeza de 4 cabezas y un contexto maximo de 128 tokens. No es un modelo de chat ni esta instruido con RLHF: su unica funcion es continuar texto a partir de un prompt.

El modelo es relevante no por su rendimiento, que es propio de un prototipo educativo, sino como ejemplo reproducible de un pipeline completo de entrenamiento desde cero: tokenizador propio, arquitectura definida a mano, bucle de entrenamiento con AdamW y evaluacion con perdida de entropia cruzada sobre ventanas fijas. Su licencia MIT y su tamano (0,1 GB en el repositorio) lo hacen util para quienes quieren estudiar o replicar los fundamentos de un transformer causal sin depender de infraestructura grande.

Con 16.384 tokens de vocabulario, 128 dimensiones de embedding y 300.000 pasos de entrenamiento, el modelo alcanza una perplejidad de 116,27 y una precision top-1 del 22,41% sobre su split de validacion local. Estos numeros confirman que se trata de una prueba de concepto, no de una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Pre-LayerNorm con atencion multi-cabeza y MLP de dos capas GELU |
| Parametros totales | 4.408.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (checkpoint en PyTorch float, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible (la model card no documenta el idioma ni la composicion del dataset) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), checkpoint `model/exp13_prenorm_128d_300k.pt` |

Especificaciones adicionales de la model card: vocabulario de 16.384 tokens, dimension de embedding y de cabeza de 128, 4 cabezas de atencion con 32 caracteristicas por cabeza, embeddings de token y posicion aprendidos, y una capa de LayerNorm final antes de la proyeccion de salida.

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de transformer decoder-only: embeddings de token y de posicion aprendidos, auto-atencion causal multi-cabeza con 4 cabezas de 32 dimensiones cada una, un MLP de dos capas con activacion GELU, conexiones residuales alrededor de atencion y MLP, y LayerNorm aplicado antes de cada subbloque (Pre-LayerNorm) mas una LayerNorm final antes de la capa de salida. La ventana de contexto es de 128 tokens, coherente con el tamano de secuencia usado en entrenamiento.

El entrenamiento se realizo desde cero con entropia cruzada next-token, optimizador AdamW, tasa de aprendizaje 3e-4 y tamano de lote de 32 secuencias de 128 tokens, durante 300.000 pasos. El codigo lee los IDs de token de un fichero local `data/train.bin`; la model card indica explicitamente que el dataset de origen y su composicion no estan documentados en los ficheros del proyecto. No se menciona RLHF, DPO ni ningun ajuste posterior. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal: es una implementacion didactica del transformer estandar.

## Capacidades

- Generacion de texto por continuacion de prompt (next-token prediction), no instruccional ni conversacional.
- Auto-atencion causal con ventana de 128 tokens; la generacion mantiene solo los 128 tokens mas recientes de prompt y salida.
- Muestreo con temperatura 0,8 y top-k 50, con parada temprana en el token de fin de texto, hasta un maximo de 100 tokens nuevos.
- Tokenizador propio incluido en el repositorio (`tokenizer_model.json`, `tokenizer.py`, `pretokenizer.py`).
- Ejecucion en CUDA si esta disponible y en CPU en caso contrario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No hay informacion sobre capacidades multilingues; el idioma del corpus de entrenamiento no esta documentado.

## Casos de uso

- Estudio y docencia de transformers causales: el repositorio incluye `attention.py`, `tokenizer.py` y `generate.py`, lo que permite seguir paso a paso como se implementa atencion causal, LayerNorm previo y muestreo, y ejecutarlo en un portatil sin GPU.
- Replicacion de experimentos de ablacion: la model card compara la Experiment 13 (Pre-LayerNorm) con la Experiment 12 (perdida de validacion 4,7803 frente a 4,7559 a 300k pasos), lo que sirve como plantilla para disenar comparativas controladas de variantes arquitectonicas.
- Pruebas de infraestructura de entrenamiento: con 4,4 millones de parametros y lotes de 32x128, el modelo es adecuado para validar pipelines de datos binarios (`data/train.bin`), checkpoints y curvas de perdida antes de escalar a modelos mayores.
- Generacion de continuaciones de texto muy cortas en demos locales: el script interactivo permite introducir un prompt y obtener hasta 100 tokens nuevos, util para ilustrar el comportamiento de un modelo no instruido.
- Evaluacion de tokenizadores: al incluir un tokenizador propio con 16.384 tokens y ficheros de pre-tokenizacion, se puede analizar el efecto del vocabulario en la perplejidad y en la precision top-1.
- Banco de pruebas de cuantizacion y despliegue ligero: su tamano reducido permite experimentar con conversion a otros formatos y medir latencia en CPU sin coste de infraestructura.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre ventanas fijas: 1.024 ventanas equiespaciadas del fichero de validacion local, con 128 objetivos de prediccion cada una (131.072 tokens evaluados en total).

| Metrica | Resultado |
|---|---|
| Perdida de validacion | 4,7559 |
| Perplejidad | 116,27 |
| Precision top-1 | 22,41% |

Comparativa interna mencionada por el autor: la Experiment 12 alcanzo una perdida de validacion de 4,7803 a 300k pasos. La model card advierte que los historiales de entrenamiento no estaban completamente emparejados, por lo que la diferencia no puede atribuirse solo a LayerNorm.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; el checkpoint ocupa una fraccion del repositorio de 0,1 GB junto con el codigo y el tokenizador.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 10xx o superiores; el modelo cabe holgadamente en GPU de gama baja y en GPU integradas con soporte CUDA.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien se ejecuta en CPU, ya que el script usa CPU cuando CUDA no esta disponible.
- Opciones de despliegue: el repositorio proporciona un script propio (`generate.py`) basado en PyTorch; no se publican pesos en GGUF, no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros ni de comparativas publicadas por el autor. Como referencia cualitativa de la categoria (modelos transformer causales minimos entrenados desde cero con fines educativos), se puede situar frente a alternativas del mismo nicho:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Four-Head Pre-LayerNorm 128d 300k | 4,4 M | 128 tokens | MIT | PyTorch (.pt) | Prototipo didactico, sin instruccion |
| nanoGPT (Karpathy) | Configurable (desde ~10 M) | Configurable | MIT | PyTorch | Referencia educativa ampliamente usada; no es un checkpoint unico |
| GPT-2 small | 124 M | 1.024 tokens | MIT | PyTorch / safetensors | Modelo preentrenado real, ordenes de magnitud mayor |

La comparativa con modelos de produccion (Llama, Qwen, Mistral) no es significativa por diferencia de escala, contexto y datos de entrenamiento; no se han publicado metricas comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental de continuacion de texto: no esta instruido ni alineado, y la propia model card advierte de que la salida puede ser incoherente.
- Contexto muy corto (128 tokens), lo que impide tareas que requieran memoria de conversacion o documentos largos.
- Perplejidad de 116,27 y precision top-1 del 22,41%: el rendimiento es bajo incluso para su escala, coherente con un entrenamiento limitado y un dataset no documentado.
- La evaluacion se realizo sobre un unico split de validacion local y no establece comportamiento en otros dominios.
- El dataset de entrenamiento y el de validacion no se incluyen en la publicacion, por lo que no se puede auditar la composicion de los datos ni el idioma.
- Riesgo de sesgos y de contenido inexacto, sesgado o inseguro en el texto generado, segun la propia model card.
- Licencia MIT: permite uso comercial y modificacion sin restricciones, pero no hay garantias de idoneidad para produccion.
- No se publican pesos cuantizados ni integraciones con servidores de inferencia estandar, lo que limita su despliegue fuera del script incluido.

## Enlaces

- Hugging Face: https://huggingface.co/vishal24p/four-head-prenorm-128d-300k
- Ficheros del repositorio citados en la model card: `model/exp13_prenorm_128d_300k.pt`, `generate.py`, `attention.py`, `tokenizer.py`, `pretokenizer.py`, `tokenizer_model.json`, `graphs/training_loss.png`, `LICENSE`
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
