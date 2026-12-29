# Nishanthax/voltron-64m

## Resumen

Voltron-64m es un transformer decoder-only de 64.584.960 parametros entrenado desde cero por un unico autor (Nishanthax) sobre computo gratuito, como experimento de referencia sobre los limites de un modelo de lenguaje de tamano reducido. No es un fine-tune de ningun modelo existente: incluye su propio tokenizador BPE a nivel de byte de 8.192 tokens y una arquitectura PyTorch minima incluida en el repositorio (`model.py`).

El modelo tiene 12 capas, 640 dimensiones ocultas, 10 cabezas de atencion y una ventana de contexto de 512 tokens, con embeddings ligados a la cabeza de salida. Se ha entrenado sobre un corpus propio de 1.500 millones de tokens mezclado a partir de datos de instrucciones con licencias permisivas (FLAN v2, OpenOrca, fineweb-edu, Dolly 15k, oasst1 y pares propios). El checkpoint publicado corresponde al paso 52.500, con 645.120.000 tokens vistos y una perdida de validacion de 2,7369 sobre 2.000.000 tokens reservados.

Su relevancia es documental y metodologica mas que practica: el autor publica explicitamente que el modelo obtiene 0/70 en un conjunto de evaluacion fijo de 70 items (conversacion, codigo, matematicas, conocimiento y hindi romanizado), y distribuye junto a los pesos el conjunto de evaluacion y el script de puntuacion para que el resultado sea verificable. Resulta util como linea base para estudiar el escalado y los limites de los modelos pequenos, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, PyTorch (12 capas, 640 dim ocultas, 10 cabezas) |
| Parametros totales | 64.584.960 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | Ingles (en), hindi (hi) |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | safetensors (float16, 129.179.096 bytes) |
| Tokenizador | BPE a nivel de byte, 8.192 tokens |
| Checkpoint | Paso 52.500, 645.120.000 tokens vistos |
| Perdida de validacion | 2,7369 sobre 2.000.000 tokens retenidos |
| Tamano del repo | ~0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional sin innovaciones tecnicas destacadas: 12 capas, 640 dimensiones de embedding, 10 cabezas de atencion y contexto de 512 tokens. Los embeddings de entrada (`wte.weight`) estan ligados a la cabeza de salida (`head.weight`), de modo que esa matriz no se almacena dos veces en el fichero safetensors. El modelo se carga con `load_file` de safetensors y el modulo `GPT` proporcionado en `model.py` (unos 4 KB), que acepta los parametros `n_layer`, `n_embd` y `n_head`.

El entrenamiento se realizo desde cero en una GPU Kaggle T4 gratuita, en float16, con batch de 24 x 512 y un rendimiento aproximado de 25.000 tokens por segundo. El corpus propio suma 1.500 millones de tokens, construido a partir de datos de instrucciones con licencias permisivas: FLAN v2 (~795M tokens, Apache-2.0), OpenOrca (~409M, MIT), una muestra de fineweb-edu (~391M, ODC-BY), Dolly 15k (2,86M, CC-BY-SA-3.0), oasst1 (2,56M, Apache-2.0) y 2.052 pares de instruccion propios. No se documenta uso de RLHF ni DPO, ni tecnicas de decodificacion especulativa o atencion lineal. El formato de prompt empleado es `<|user|> pregunta <|assistant|>`.

## Capacidades

- Continuacion de texto a partir de un prompt, en modo greedy o top-k.
- Reproduccion de la forma superficial de una respuesta a instruccion, incluidos los tokens de formato (`<|user|>`, `<|assistant|>`) con los que se entreno.
- Capacidad de generacion en ingles y, segun la model card, en hindi; el propio autor reporta 0/10 en el subconjunto de hindi romanizado del test fijo.
- No hay soporte documentado de tool calling ni de function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- No hay modo de pensamiento (*thinking mode*), vision, audio ni otras modalidades.
- No responde preguntas: en la evaluacion propia repite la pregunta y continua con texto no relacionado.

## Casos de uso

- Linea base de investigacion en escalado: sirve para comparar curvas de perdida frente a tamano de modelo y tokens vistos en experimentos de modelos desde cero, dado que el autor hace publicos checkpoint, tokenizador y datos de entrenamiento.
- Estudio de la relacion entre corpus de instrucciones y capacidad emergente: con 645M tokens vistos y el desglose de fuentes publico, permite analizar por que un modelo entrena la estructura del formato de respuesta sin adquirir contenido factual.
- Verificacion reproducible de evaluaciones: el repositorio incluye `eval/eval_set.jsonl` (70 items fijos) y `eval/run_eval.py`, por lo que se puede reproducir el 0/70 y usarlo como referencia al validar scripts de evaluacion propios.
- Pruebas unitarias de pipelines de carga de safetensors: los pesos en float16 con embeddings ligados y el codigo `model.py` de 4 KB permiten comprobar en pocos segundos la correccion de un flujo de carga y generacion greedy en un entorno minimo.
- Entrenamiento de referencia para docencia: el proceso completo (tokenizador BPE de 8.192 tokens, 12 capas, 640 de dimension, 512 de contexto, entrenamiento en T4 a 25.000 tokens/s) es replicable con computo gratuito y sirve como practica de laboratorio.
- Pruebas de infraestructura de inferencia a baja escala: al ocupar 129 MB en float16, el modelo es adecuado para validar configuraciones de despliegue, benchmarking de latencia de arranque o pruebas de humo de librerias antes de pasar a modelos reales.
- Demostracion en articulos y charlas sobre limites de los modelos pequenos: el propio autor lo publica como registro de lo que un modelo de 64M no puede hacer, con numeros verificables.

## Benchmarks y rendimiento

La unica evaluacion publicada por el autor es un test fijo de 70 items, con 0 aciertos:

| Benchmark (test fijo propio) | Resultado |
|---|---|
| Total | 0/70 |
| Conversacion | 0/10 |
| Codigo | 0/10 |
| Matematicas | 0/20 |
| Conocimiento | 0/20 |
| Hindi romanizado | 0/10 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La perdida de validacion reportada es 2,7369 sobre 2.000.000 tokens retenidos del final del corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 130 MB para los pesos en float16; en la practica, el uso total con el tokenizador y los tensores intermedios de contexto 512 es del orden de unos cientos de MB, aunque no hay mediciones publicadas.
- GPU recomendadas: cualquier GPU con soporte float16; el autor lo entreno en una T4 de Kaggle. Tambien se puede ejecutar en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU moderna e incluso en iGPUs, dado el tamano de 64M parametros. No hay datos de latencia medidos.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI; la unica ruta publicada es cargar `model.safetensors` con safetensors y el modulo `model.py` en PyTorch, con decodificacion greedy o top-k.
- Throughput de entrenamiento de referencia: ~25.000 tokens/s en una T4 en float16 con batch 24 x 512. No se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voltron-64m | 64,58M | 512 | 0/70 en test propio de 70 items; perdida val. 2,7369 | Apache-2.0 | Hugging Face |
| GPT-2 small (referencia habitual de este tamano) | 124M | 1024 | no disponible en esta informacion | MIT | Hugging Face |
| TinyStories / modelos pequenos de entrenamiento desde cero | no disponible | no disponible | no disponible en esta informacion | variable | Hugging Face |

No se dispone de datos de benchmarks comparables publicados en la informacion proporcionada para modelos del mismo tamano en la misma tarea; la comparativa se limita a parametros, contexto, licencia y disponibilidad. Cualquier comparacion de rendimiento con GPT-2 u otros modelos pequenos requeriria ejecutar el script de evaluacion del autor sobre ellos, algo no reportado.

## Limitaciones y advertencias

- No responde preguntas ni sigue instrucciones: 0/70 en el test fijo del autor; en la practica repite la pregunta y continua con texto no relacionado.
- No tiene conocimiento factual ni capacidad aritmetica segun la propia model card.
- Contexto muy corto (512 tokens), lo que impide conversaciones multi-turno largas o documentos extensos.
- Riesgo de alucinacion alto por construccion: al no disponer de contenido aprendido, la continuacion generada no esta anclada en hechos.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus procede de conjuntos de instrucciones publicos (FLAN v2, OpenOrca, fineweb-edu, Dolly, oasst1) cuyos sesgos no se han medido en esta model card.
- Cobertura idiomatica limitada: se declara en e hi, pero el subconjunto de hindi romanizado obtiene 0/10.
- Licencia: pesos y codigo bajo Apache-2.0; los datos de entrenamiento mantienen sus licencias originales (mit, odc-by, cc-by-sa-3.0, apache-2.0), lo que debe tenerse en cuenta en caso de redistribuir derivados.
- Caveat de produccion: el autor lo publica explicitamente como registro de limites, no como modelo utilizable en aplicaciones reales. No usar en sistemas con usuarios finales.
- Pesos en float16 sin cuantizaciones publicadas; no hay soporte declarado para motores de inferencia optimizados.
- El repo es reciente (creado el 2026-12-29) y no tiene descargas ni likes registrados; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Nishanthax/voltron-64m
- Repositorio de evaluacion y script de puntuacion: incluidos en el propio repo de Hugging Face (`eval/eval_set.jsonl`, `eval/run_eval.py`)
- Codigo de arquitectura: `model.py` en el mismo repositorio
- Paper, blog o demo adicionales: no disponibles
