# RenaissanceLabsEU/practice-coder-1.5b-mlx

## Resumen

practice-coder-1.5b-mlx es un ajuste fino por LoRA del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por Renaissance Labs (RenaissanceLabsEU) y publicado en formato MLX cuantizado a 4 bits. Su proposito no es tanto ser un asistente de codigo generalista como servir de linea base reproducible de aprendizaje supervisado (SFT) sobre el conjunto de datos Practice, un banco de 22 entornos de trabajo humano no estrictamente informatico (enfermeria, silvicultura, arqueologia, urbanismo, economia, demografia, psicometria, horticultura, procesado de alimentos, textiles, saneamiento, emisiones, higiene laboral, ciencia politica, logica y edicion en sueco). El modelo recibe una instruccion y una vista previa de los ficheros del espacio de trabajo, y debe generar un unico script de Python de biblioteca estandar que lea `/app` y escriba `/app/answer.json`, evaluado por un verificador determinista oculto.

Arquitectonicamente hereda el transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct, con 1.543.714.304 parametros totales, y anade un adaptador LoRA de rango 8 sobre 16 capas (5,276 millones de parametros entrenables, el 0,342 % del total) que posteriormente se fusiona en un checkpoint MLX de 4 bits. El modelo base aporta una ventana de contexto de 32.768 tokens, aunque el entrenamiento se realizo con `max_seq_length=3072` y la evaluacion con `max_tokens=2048`.

Su relevancia actual es metodologica: el autor lo presenta explicitamente como un "antes vs. despues" medible sobre tareas retenidas, para identificar cuellos de botella de ingenieria (como la truncacion de secuencias en solucionadores multi-familia) de cara a la version 2 y a futuras ejecuciones de RLVR (refuerzo con recompensas verificables). Los resultados son modestos pero honestos: pasa de 0,0000 a 0,1523 de recompensa media en una porcion estratificada de 66 tareas, resolviendo exactamente 8 de 66 (12,1 %), frente a 0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA y fusion posterior en MLX 4 bits |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con `max_seq_length=3072`; evaluacion con `max_tokens=2048` |
| Tipos de cuantizacion | 4 bits (MLX); formato MLX cuantizado |
| Idiomas soportados | Ingles (en) y sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); tamano del repositorio 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit`, cuantizado desde `Qwen/Qwen2.5-Coder-1.5B-Instruct`. Sobre esa base se aplico un ajuste fino LoRA con `mlx-lm` sobre 16 capas, rango 8, con `--mask-prompt` y `--grad-checkpoint`, resultando en 5.276.000 parametros entrenables (0,342 % de los 1.540 millones). El entrenamiento uso el split `train` del dataset `RenaissanceLabsEU/practice` (1.672 ejemplos de entrenamiento y 176 de validacion, estratificados por entorno). Los hiperparametros fueron `batch_size=1`, acumulacion de gradiente de 4 pasos (lote efectivo 4), 300 iteraciones (1.200 ejemplos, aproximadamente 0,72 epocas), tasa de aprendizaje 2e-4 con optimizador Adam y longitud maxima de secuencia 3.072. El entrenamiento completo se ejecuto en un Apple M5 con 32 GB de memoria unificada en unos 13 minutos, a un ritmo de 450-520 tokens por segundo.

La curva de perdida muestra un descenso marcado: `val_loss` de 1,056 en el paso 1 a 0,553 en el paso 100, y a 0,069 en el paso 300, con `train_loss` de 0,077 en ese mismo paso. La integridad de la separacion entre entrenamiento y evaluacion se verifico con la herramienta `grader-audit`: 0 identificadores duplicados, 0 solapamientos de semilla o de carga util entre train y eval, 528/528 oraculos de evaluacion superados y 0/2.772 fallos adversariales del verificador. El prompt de entrenamiento sigue la plantilla de chat de Qwen2.5, con un mensaje de sistema que instruye al modelo a devolver un unico bloque de codigo Python de biblioteca estandar, y un mensaje de usuario con el contenido de `instruction.md` y una vista previa del espacio de trabajo (hasta 1.800 caracteres por fichero y 5.500 en total).

## Capacidades

- Generacion de codigo Python de biblioteca estandar: produce scripts autocontenidos que leen ficheros del directorio de trabajo y escriben un `answer.json` estructurado.
- Razonamiento sobre tareas de dominio no informatico: el entrenamiento cubre enfermeria, silvicultura, arqueologia, urbanismo, economia, demografia, psicometria, horticultura, procesado de alimentos, textiles, saneamiento, emisiones, higiene laboral, ciencia politica y logica.
- Procesamiento de documentos estructurados: interpreta instrucciones en Markdown y vistas previas de ficheros del espacio de trabajo para derivar la logica del script.
- Soporte limitado de sueco: tres entornos del dataset (`swedish-copy-briefs`, `swedish-proofreading`, `swedish-rewriting`) estan orientados a edicion y reescritura en sueco, aunque el rendimiento medido en ellos es nulo en la evaluacion.
- Formato de salida fijo: bloque de codigo Python delimitado, lo que facilita el parseo automatico en pipelines.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento extendido (thinking mode) ni capacidades de vision o audio.
- No se documenta soporte de agentes multi-paso mas alla de la generacion de un unico script.

## Casos de uso

- Generacion de scripts de analisis de datos de dominio: el modelo puede producir un script Python que lea ficheros CSV o JSON de un directorio y calcule indicadores (por ejemplo, un indice de precios o una tabla de vida), adecuado porque fue entrenado exactamente sobre ese patron de entrada y salida.
- Automatizacion de tareas administrativas verificables: en entornos como `grower-desk` o `seat-count`, el modelo genera codigo que aplica reglas deterministas y escribe la respuesta en `answer.json`, lo que permite integrarlo en flujos con verificacion automatica.
- Prototipado rapido de solucionadores para nuevos entornos Harbor: sirve como linea base SFT para medir cuanto mejora un ajuste fino respecto al modelo base antes de invertir en RLVR.
- Investigacion en evaluacion de modelos: util como referencia reproducible para estudiar truncacion de secuencias, tasas de error en tiempo de ejecucion y fallos de generacion de codigo en tareas de dificultad 1 a 3.
- Procesamiento de textos en sueco con estructura fija: aunque el rendimiento medido es bajo, el modelo esta expuesto a tareas de reescritura y correccion, por lo que puede emplearse en experimentos controlados de adaptacion linguistica.
- Educacion y formacion en ingenieria de prompts: permite demostrar de forma empirica como un ajuste LoRA de bajo rango (0,342 % de parametros) altera el comportamiento de un modelo de 1,5B en tareas estructuradas.
- Despliegue en hardware Apple Silicon: al estar en formato MLX 4 bits y ocupar 0,9 GB, puede ejecutarse localmente en un Mac con memoria unificada para pruebas de inferencia sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion sobre una porcion estratificada de 66 tareas retenidas del split `eval` (3 tareas por entorno en los 22 entornos, dificultades 1 a 3, decodificacion voraz, `max_tokens=2048`, ejecucion en copia temporal aislada con `python3 -I` y calificacion por `tests/verify.py`):

| Modelo | Recompensa media | Resueltas exactas (`reward == 1.0`) | Resueltas en tareas que caben en 2.048 tokens (42 tareas) | Desglose de fallos |
|---|---:|---:|---:|---|
| `mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit` (base) | 0,0000 | 0/66 (0,0 %) | 0/42 (0,0 %) | graded: 6, no_answer_json: 2, no_code: 9, runtime_error: 49 |
| `RenaissanceLabsEU/practice-coder-1.5b-mlx` (LoRA SFT) | 0,1523 | 8/66 (12,1 %) | 8/42 (19,0 %) | graded: 13, no_code: 25, runtime_error: 28 |

Desglose por entorno (split `eval`, 3 tareas por entorno):

| Entorno | Base resueltas (recompensa media) | Ajustado resueltas (recompensa media) | Estado tras SFT |
|---|---:|---:|---|
| `argument-check` | 0/3 (0,00) | 0/3 (0,00) | runtime_error: 3 |
| `class-test` | 0/3 (0,00) | 0/3 (0,00) | no_code: 3 |
| `emissions-inventory` | 0/3 (0,00) | 0/3 (0,00) | no_code: 2, runtime_error: 1 |
| `exposure-assessment` | 0/3 (0,00) | 0/3 (0,00) | no_code: 2, runtime_error: 1 |
| `fishery-log` | 0/3 (0,00) | 0/3 (0,00) | runtime_error: 3 |
| `food-batch` | 0/3 (0,00) | 0/3 (0,17) | graded: 1, runtime_error: 2 |
| `grower-desk` | 0/3 (0,00) | 2/3 (0,92) | graded: 3 |
| `habitat-survey` | 0/3 (0,00) | 0/3 (0,27) | graded: 2, runtime_error: 1 |
| `harris-matrix` | 0/3 (0,00) | 2/3 (0,67) | graded: 2, runtime_error: 1 |
| `life-table` | 0/3 (0,00) | 0/3 (0,00) | no_code: 3 |
| `means-test` | 0/3 (0,00) | 0/3 (0,00) | no_code: 1, runtime_error: 2 |
| `price-index` | 0/3 (0,00) | 0/3 (0,00) | no_code: 1, runtime_error: 2 |
| `psychometrics` | 0/3 (0,00) | 0/3 (0,00) | no_code: 3 |
| `sanitation-desk` | 0/3 (0,00) | 2/3 (0,67) | graded: 2, runtime_error: 1 |
| `seat-count` | 0/3 (0,00) | 0/3 (0,00) | runtime_error: 3 |
| `stand-inventory` | 0/3 (0,00) | 0/3 (0,00) | no_code: 1, runtime_error: 2 |
| `swedish-copy-briefs` | 0/3 (0,00) | 0/3 (0,00) | graded: 1, runtime_error: 2 |
| `swedish-proofreading` | 0/3 (0,00) | 0/3 (0,00) | no_code: 3 |
| `swedish-rewriting` | 0/3 (0,00) | 0/3 (0,00) | no_code: 3 |
| `textile-lab` | 0/3 (0,00) | 2/3 (0,67) | graded: 2, runtime_error: 1 |
| `ward-round` | 0/3 (0,00) | 0/3 (0,00) | no_code: 3 |
| `zoning-check` | 0/3 (0,00) | 0/3 (0,00) | runtime_error: 3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,9 GB en cuantizacion 4 bits MLX, por lo que la huella de pesos es inferior a 1 GB; con cache KV para 2.048-3.072 tokens el consumo total se mantiene en el rango de 1,5-3 GB.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4, M5) con memoria unificada; el autor entreno en un Apple M5 de 32 GB. No es un formato nativo para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada; en el ecosistema NVIDIA requeriria conversion a otro formato (por ejemplo GGUF o safetensors estandar) para su uso con llama.cpp, vLLM o TGI.
- Opciones de despliegue: `mlx-lm` es la via nativa; para otros entornos habria que convertir los pesos a safetensors estandar o GGUF. vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint concreto.
- Latencia y throughput estimados: durante el entrenamiento se registraron 450-520 tokens por segundo en un Apple M5; no se documentan cifras de inferencia especificas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Practice (eval, 66 tareas) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `RenaissanceLabsEU/practice-coder-1.5b-mlx` | 1,54B (4 bits MLX) | 32.768 (base); 3.072 en entrenamiento | Recompensa media 0,1523; 8/66 resueltas | Apache 2.0 | Hugging Face, formato MLX |
| `mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit` (base) | 1,54B (4 bits MLX) | 32.768 | Recompensa media 0,0000; 0/66 resueltas | Apache 2.0 | Hugging Face, formato MLX |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct` (original sin cuantizar) | 1,54B | 32.768 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, safetensors |

La comparativa se limita al modelo base y su version original, ya que no se han publicado resultados de otros modelos sobre el dataset Practice en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento bajo en terminos absolutos: solo resuelve exactamente 8 de 66 tareas retenidas (12,1 %) y la recompensa media es 0,1523; no es adecuado como solucionador autonomo de produccion.
- Alta tasa de fallos de generacion: 25 de 66 tareas terminan en `no_code` (el modelo no produce bloque de codigo parseable) y 28 en `runtime_error` (el script falla al ejecutarse).
- Truncacion de secuencias: el autor identifica explicitamente la truncacion en solucionadores multi-familia como cuello de botella; el limite de 2.048 tokens en evaluacion deja fuera tareas que requieren mas longitud.
- Cobertura linguistica limitada: solo ingles y sueco, y en los tres entornos suecos la recompensa media es 0,00.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen2.5-Coder hereda los sesgos del corpus de entrenamiento original, no evaluados aqui.
- Riesgo de alucinacion: el modelo puede generar codigo que parece valido pero referencia ficheros o estructuras inexistentes; el propio diseno del benchmark (verificador determinista oculto) mitiga este riesgo en evaluacion, pero no en uso libre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tiene su propia licencia Apache 2.0 que debe respetarse; el dataset Practice se describe como MIT en los entornos Harbor.
- Caveat para produccion: es una linea base de investigacion (SFT inicial), no un modelo pulido; el autor lo posiciona como punto de partida para v2 y RLVR, no como producto final.
- El formato MLX limita el despliegue a ecosistema Apple; para produccion en servidores NVIDIA se requiere conversion y validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/practice-coder-1.5b-mlx
- Dataset Practice: https://huggingface.co/datasets/RenaissanceLabsEU/practice
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Version cuantizada del base en MLX: https://huggingface.co/mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit
- Sitio de Renaissance Labs: https://renaissancelabs.eu
- Herramienta grader-audit: https://skills.renaissancelabs.eu/skill/grader-audit/
