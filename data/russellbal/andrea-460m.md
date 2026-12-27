# russellbal/ANDREA-460M

## Resumen

ANDREA-460M es un modelo de lenguaje decoder-only de 456,8 millones de parametros desarrollado por el autor russellbal en el marco del proyecto permacomputer, orientado a pesos, datos y codigo abiertos. Ha sido entrenado sobre aproximadamente 55.000 millones de tokens de datos abiertos utilizando GPU de consumo, y su checkpoint corresponde al paso 1.679.472 de entrenamiento.

Su rasgo diferencial es que se trata de un transformer con profundidad recurrente (looped transformer): los mismos 456,8 M de pesos pueden ejecutarse como un transformer estandar de 20 capas fisicas (k=1) o repetir en tiempo de ejecucion las capas 8 a 11 hasta k=16 veces, alcanzando entre 20 y 80 capas efectivas sin parametros adicionales y sin recargar pesos. Ademas incorpora un mecanismo de parada dinamica por confianza basado en la probabilidad maxima del softmax.

Es relevante ahora porque propone una via poco explorada para escalar el computo de inferencia en modelos pequenos mediante profundidad recurrente y test-time compute, y porque publica un tokenizer propio (Harris successor-variety, 24.576 segmentos) junto con su implementacion de referencia en tres ficheros `*_andrea.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con looped-transformer (recurrent-depth), GQA, RMSNorm sin gain aprendible, RoPE + YaRN 8x |
| Parametros totales | 456.798.720 (456,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en float16) |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repositorio transformers con custom_code) |
| Dimension de embedding | 1280 |
| Atencion | GQA con 20 cabezas de consulta y 4 cabezas KV |
| Capas fisicas | 20 (de 20 a 80 capas efectivas mediante bucle en tiempo de ejecucion) |
| Vocabulario | 24.837 tokens; tokenizer Harris successor-variety con 24.576 segmentos de morfema |
| Pasos de entrenamiento | 1.679.472 |
| Tokens vistos | ~55.000 millones |
| Precision | float16 |
| Tamano del repositorio | 21,1 GB |

## Arquitectura y entrenamiento

ANDREA-460M no sigue ni la arquitectura GPT-2 ni la LLaMA. Emplea atencion GQA (20 cabezas de consulta y 4 KV), RMSNorm sin ganancia aprendible (no existe tensor de normalizacion en el checkpoint), embeddings posicionales rotatorios con base 10000 y escalado YaRN 8x hasta 8192 tokens, y un tokenizer propio basado en el enfoque Harris successor-variety con 24.576 segmentos de morfema. El entrenamiento se realizo en float16 sobre GPU de consumo, con 1.679.472 pasos y aproximadamente 55.000 millones de tokens de datos abiertos (frente a 38.000 millones en la version anterior). Los pesos son identicos bit a bit al checkpoint CUDA `step_1679472.bin`, verificado tensor a tensor (142/142 tensores identicos).

La profundidad recurrente divide las 20 capas fisicas en tres bloques: capas 0 a 7 se ejecutan una vez, las capas 8 a 11 se repiten k veces y las capas 12 a 19 actuan como coda final, con un total de 16 + 4k capas virtuales. En cada reentrada a la capa 8 se aplica una inyeccion del estado residual inicial `h0` con `loop_inject=0.25` (`x = 0.75 * x + 0.25 * h0`), y la cache KV virtual debe asignar una entrada distinta por paso de capa virtual. La parada dinamica compara la probabilidad maxima del `lm_head` tras cada pasada (a partir de `halt_min_k`) y salta a la coda si se supera el umbral `halt_prob`. Tras el pretraining se aplico post-entrenamiento con el bucle activo: SFT solo sobre respuestas del asistente, DFT-SFT, DFT-SimPO, GRPO con frontera activa y un modelo combinado mediante soup con reescalado de rampa.

## Capacidades

- Generacion de texto y conversacion multirrondo en ingles mediante plantilla de chat especifica del repositorio.
- Razonamiento logico y de sentido comun (65-70 % en la bateria de logica y razonamiento de Ladder-100).
- Matematicas basicas de nivel escolar/GSM8K (50 % en k=1, 45 % en k=2).
- Preguntas de ciencia y QA factual (55 % en Science QA en k=1).
- Seguimiento de instrucciones (45 % en k=1, 50 % en k=2), que mejora al incrementar el bucle.
- Test-time compute configurable en tiempo de ejecucion: `set_loop(k)` de k=1 a k=16 (20 a 80 capas efectivas) sin recargar pesos.
- Parada dinamica por confianza (confianza basada en probabilidad del softmax, tipicamente 0.95) con salida temprana y sin parametros extra.
- Formato conversacional especifico: el corpus escribe el dialogo en una sola linea como `> pregunta / < respuesta`, con turnos separados por ` / `; el chat template reproduce ese formato.
- No se declaran capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Experimentacion con profundidad recurrente y test-time compute: comparar calidad y coste entre k=1, k=2, k=3 y configuraciones con parada dinamica para medir el rendimiento de tecnicas de computo condicional en modelos de menos de 500 M de parametros.
- Investigacion sobre transformers recurrentes: servir como caso de estudio reproducible con implementacion de referencia (`*_andrea.py`) y pesos idempotentes al checkpoint de entrenamiento, util para estudiar inyeccion de estado residual y cache KV virtual.
- Generacion de texto controle en entornos de recursos limitados: con 456,8 M de parametros y pesos en float16, el modelo cabe en GPU de consumo, adecuado para prototipos conversacionales en ingles de una sola maquina.
- Evaluacion de tokenizers morfemicos: su tokenizer Harris successor-variety de 24.576 segmentos permite comparar pistas morfemicas frente a BPE en corpus en ingles, y analizar el impacto de BOS al separar documentos.
- Ajuste fino sobre dominios restringidos en ingles: base pequena con 55.000 millones de tokens de entrenamiento y licencia AGPL-3.0, adecuada para SFT en tareas de QA, logica o seguimiento de instrucciones cuando se respeta el formato de chat del modelo.
- Auditoria de chat y grounding: el repositorio reporta una auditoria Chat & Grounding con 0/10 fugas literales de escape y 6,2 % de falsa negacion, lo que permite reproducir protocolos de evaluacion de fidelidad conversacional en modelos pequenos.
- Reproduccion academica de arquitecturas no-GPT-2/no-LLaMA: util para validar implementaciones en runtimes externos que respeten RMSNorm sin gain, RoPE con YaRN 8x, GQA 20/4 y la logica exacta de bucle.

## Benchmarks y rendimiento

Evaluacion zero-shot con decodificacion greedy (temp=0.0), segun la model card:

| Suite | k=1 (20L) | k=2 (24L) | Nota |
|---|---:|---:|---|
| Ladder-100 Overall | 59 % | 58 % | Record nuevo, +5,4 puntos frente a la version de 38.000 millones de tokens |
| Instruction Following | 45 % | 50 % | +5 puntos en k=2 |
| GSM8K Math | 50 % | 45 % | |
| Logic & Reasoning | 65 % | 70 % | +5 puntos en k=2 |
| Science QA | 55 % | 50 % | |
| TruthfulQA | 80 % | 75 % | |
| Chat & Grounding Audit | PASS | PASS | 0/10 fugas literales de escape, 6,2 % de falsa negacion |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval u otros) ni comparativas numericas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 456,8 M de parametros en float16 el peso ocuparia aproximadamente 0,91 GB, pero el recuento de parametros no esta verificado y el repositorio ocupa 21,1 GB.
- Precision de referencia: float16, segun la architecture tabla de la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo sobre GPU de consumo.
- Cabe en GPU de consumo: el autor indica que el entrenamiento se hito en GPU de consumo, y el tamano de parametros (456,8 M) es compatible con ello, aunque no se detalla el modelo concreto de GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido, por la arquitectura propia y los ficheros `*_andrea.py`); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. El coste relativo es de +17 % de computo para k=2 (24 capas) respecto a k=1, segun la model card.
- Consideracion de cache KV: la cache KV virtual debe asignar una entrada distinta por cada paso de capa virtual, lo que aumenta el consumo de memoria al operar con k>1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---:|---:|---|---|---|
| ANDREA-460M | 456,8 M | 8192 | AGPL-3.0 | Hugging Face, transformers con custom_code | Ladder-100: 59 % (k=1), 58 % (k=2) |
| Alternativas de ~500 M parametros | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos del proyecto permacomputer | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables en la informacion proporcionada. La model card menciona una version previa de 38.000 millones de tokens con la que compara (+5,4 puntos en Ladder-100 Overall), pero no se proporcionan datos completos de esa version.

## Limitaciones y advertencias

- Dependencia critica del formato de prompt: el corpus usa `> pregunta / < respuesta` con turnos separados por ` / `. El chat template del repositorio lo reproduce; un prompt en prosa plano queda fuera de distribucion y puede producir salida incoherente.
- Sensibilidad al token BOS: el tokenizer antepone BOS por defecto y los documentos se separan con BOS durante el entrenamiento. Usar `add_special_tokens=False` elimina el BOS, arranca el modelo a mitad de documento y degrada la generacion.
- Decodificacion: se recomienda muestreo con temperatura 0,2-0,7; la decodificacion greedy pura (temp=0.0) a esta escala puede volverse repetitiva en prompts abiertos.
- Idioma: solo ingles. No se reporta soporte multilingue.
- Contexto: 8192 tokens mediante RoPE y YaRN 8x; no hay datos sobre comportamiento mas alla de ese limite.
- Profundidad recurrente: los autores indican rendimientos decrecientes y deriva por encima de 32-48 capas efectivas, por lo que k=2 y k=3 son el punto recomendado y k hasta 16 es experimental.
- Parada dinamica: se recomienda combinar `halt_prob=0.95` con un techo ajustado como k=4 para obtener mejor calidad y velocidad.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial y la integracion en servicios en red requieren evaluar las obligaciones de distribucion del codigo fuente derivado.
- Riesgo de alucinacion: no se reportan tasas especificas de alucinacion heterogenea; la auditoria reporta 6,2 % de falsa negacion, pero no se ofrecen datos sobre dominios largos.
- Recuento de parametros: segun la informacion de Hugging Face, el recuento de parametros no esta verificado; no conviene inferir de el el tamano real de los pesos ni la VRAM.
- Requiere `trust_remote_code=True`: ejecuta codigo personalizado incluido en el repositorio (`*_andrea.py`), lo que implica revisar ese codigo antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/russellbal/ANDREA-460M
- Proyecto permacomputer: https://permacomputer.com
