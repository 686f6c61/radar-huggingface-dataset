# rjellis/AceReason-Nemotron-7B-Repaired

## Resumen

AceReason-Nemotron-7B-Repaired es un checkpoint derivado de nvidia/AceReason-Nemotron-7B (a su vez construido sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-7B) publicado por el usuario rjellis. Se trata de una reparacion post-hoc realizada mediante una edicion quirurgica de pesos en BF16 de unos 60 segundos, sin reentrenamiento, sin fine-tuning y sin pasos adicionales de RL.

El modelo aborda un problema concreto: el deterioro que introduce el entrenamiento con RL (RLVR) sobre el checkpoint SFT de partida. En las evaluaciones del autor, la reparacion reduce la divergencia KL frente al modelo base en WikiText-2 de 0,05777 a 0,00324 (17,8 veces menor) y recupera la perplejidad de 46,60 a 35,96 (96,1 % recuperado), manteniendo al 97,9 % el rendimiento en razonamiento matematico (AIME 24+25, avg@4: 57,50 % frente a 58,75 % del checkpoint RL).

Es relevante porque demuestra que una edicion minima sobre los pesos puede recuperar capacidad de modelado del lenguaje perdida durante el RL, con un coste de evaluacion en tareas de razonamiento de 1,25 puntos porcentuales en AIME y de 3,32 puntos en EvalPlus-542 respecto al checkpoint RL puro. La arquitectura es Qwen2 transformer decoder-only con 7.615.616.512 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, tag `qwen2`) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion usa ventanas de 4.096 y 32.768 tokens en diferentes tareas, sin definir el maximo del modelo) |
| Tipos de cuantizacion | no disponible (evaluado en BF16; el repo contiene pesos safetensors en BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros en precision BF16, heredado de DeepSeek-R1-Distill-Qwen-7B y posteriormente sometido al pipeline RLVR de NVIDIA que produce AceReason-Nemotron-7B. Soporta dos modos de decodificacion: modo `direct_chat`, en el que se prellena un bloque vacio de etiquetas think (seguido de dos saltos de linea) para desactivar la cadena de pensamiento, y modo `native_thinking`, en el que el modelo genera libremente su bloque de etiquetas think hasta 4.096 tokens.

El proceso de reparacion no implica entrenamiento: consiste en una edicion de pesos BF16 de unos 60 segundos, calibrada sobre 512 prompts publicos reservados (192 de instruction-following, 192 de UltraChat, 64 de prosa general y 64 de WikiText-2 de train), estrictamente disjuntos de los conjuntos de evaluacion. El objetivo de la edicion es reducir la divergencia frente al checkpoint SFT de partida (DeepSeek-R1-Distill-Qwen-7B) sin perder la mejora en razonamiento adquirida durante la fase RL. El autor documenta tambien una novedad operativa: la necesidad de usar `add_special_tokens=False` al renderizar prompts de chat con los tokenizadores de R1-Distill/Qwen para evitar tokens BOS duplicados.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de chat multi-turno.
- Razonamiento con cadena de pensamiento nativa (modo `native_thinking`) hasta 4.096 tokens, o desactivable para respuestas directas (modo `direct_chat`).
- Razonamiento matematico de competicion: evaluado en AIME 2024 y 2025 con ventana de 32.768 tokens y `avg@4` de 57,50 %.
- Generacion y resolucion de codigo Python: evaluado en EvalPlus (HumanEval+ y MBPP+) con ventana de 4.096 tokens y 70,30 %.
- Seguimiento de instrucciones verificables: evaluado en IFEval-541 (52,5 % en `direct_chat`; 301/541 en modo con etiquetas think abiertas).
- Conocimiento factual y razonamiento de dominio general: evaluado en MMLU-Pro (294 preguntas, 18,4 % en `direct_chat`).
- No se documentan capacidades de vision, audio, tool calling ni uso como agente; no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos de competicion en batch: con 32.768 tokens de contexto util y `temperature = 0.6`, `top_p = 0.95`, encaja en pipelines de generacion con vLLM para evaluar problemas tipo AIME, manteniendo el 97,9 % del rendimiento del checkpoint RL original.
- Generacion de codigo en scripts de evaluacion: la ventaja de 95,5 % retenida en EvalPlus-542 permite usarlo como generador de funciones Python en pipelines de benchmark o generacion asistida, con la ventaja de una perplejidad mas baja que el checkpoint RL puro.
- Chat directo de baja latencia: el modo `direct_chat` (bloque think vacio prellenado, `temperature = 0.0`, `max_tokens = 1024`) desactiva la cadena de pensamiento y reduce el numero de tokens generados, adecuado para asistentes conversacionales que no requieren razonamiento explicito.
- Recuperacion de calidad lingueistica en modelos ajustados con RL: util como caso de estudio de edicion post-hoc de pesos, porque demuestra una recuperacion del 96,1 % de la perplejidad de WikiText-2 con 60 segundos de calculo.
- Seguimiento de instrucciones con formato: IFEval-541 con 284/541 en `direct_chat` lo hace apropiado para tareas de validacion de instrucciones verificables en pipelines de evaluacion de modelos.
- Investigacion sobre alineamiento y RLVR: el checkpoint permite comparar tres estados (SFT, RL y reparado) sobre los mismos prompts canonicos single-BOS, lo que resulta util para estudiar la perdida de capacidades durante el RL.
- Clasificacion factual y preguntas de opcion multiple: MMLU-Pro con 54/294 (18,4 %) recupera el 85,7 % del base y sirve para evaluaciones de conocimiento en dominio general.

## Benchmarks y rendimiento

| Benchmark | Base (R1-Distill-Qwen-7B) | RL (AceReason-Nemotron-7B) | Repaired |
|---|---:|---:|---:|
| WikiText-2 KL (FP32 exacto vs Base) | 0.00000 | 0.05777 | 0.00324 (-94,4 %, 17,8x menor) |
| WikiText-2 Perplexity | 35.52 | 46.60 | 35.96 (96,1 % recuperado) |
| UltraChat-200 KL (FP32 exacto vs Base) | 0.00000 | 0.01886 | 0.00213 (8,9x menor) |
| IFEval-541 (direct-chat) | 289/541 (53,4 %) | 289/541 (53,4 %) | 284/541 (52,5 %) |
| MMLU-Pro (294, direct-chat) | 55/294 (18,7 %) | 48/294 (16,3 %) | 54/294 (18,4 %) |
| AIME 24+25 (32k, avg@4) | no disponible | 58,75 % (141/240) | 57,50 % (138/240) |
| EvalPlus-542 (4k) | 68,82 % (373/542) | 73,62 % (399/542) | 70,30 % (381/542) |

En modo `native_4096` sobre IFEval-541: Base 304, RL 326 (mediana 970 tokens), Repaired 301 (mediana 815 tokens). Todas las evaluaciones se ejecutaron en BF16 con prompts canonicos single-BOS y ajustes de decodificacion identicos.

## Requisitos de hardware

- Los pesos en BF16 suman 7.615.616.512 parametros (~15,2 GB de repo); la inferencia en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos, mas cache KV. No se documenta el consumo exacto en la informacion disponible.
- GPU recomendadas: el autor evaluo con vLLM en BF16 con ventanas de 4.096 y 32.768 tokens, lo que implica GPUs de centro de datos tipo A100 o H100 para el modo de 32.768 tokens. Para ventanas de 1.024 tokens, una RTX 4090 de 24 GB puede alojar los pesos BF16 con margen limitado; no se documenta el rendimiento medido.
- Cabe en GPU de consumo solo en precision reducida o con ventanas cortas; el autor no publica cifras de cuantizacion (no disponible).
- Opciones de despliegue: vLLM (utilizado por el autor en BF16), transformers con `AutoModelForCausalLM` y `device_map="auto"`, y llama.cpp/Ollama/TGI no estan documentados en la informacion disponible. No hay checkpoints GGUF publicados en el repo.
- Latencia y throughput: no disponibles. El modo `direct_chat` reduce la generacion (mediana de 815 tokens frente a 970 en modo think, segun el autor) y, por tanto, el coste por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (294) | AIME 24+25 | EvalPlus-542 | Licencia |
|---|---:|---|---:|---:|---:|---|
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (Base) | ~7,6 B | no disponible | 55/294 (18,7 %) | no disponible | 68,82 % | MIT / Qwen2.5 Apache-2.0 |
| nvidia/AceReason-Nemotron-7B (RL) | ~7,6 B | no disponible | 48/294 (16,3 %) | 58,75 % | 73,62 % | NVIDIA Open Model License |
| rjellis/AceReason-Nemotron-7B-Repaired | 7.615.616.512 | no disponible | 54/294 (18,4 %) | 57,50 % | 70,30 % | NVIDIA Open Model License |

La ventaja de la version reparada frente al checkpoint RL se concentra en la fidelidad al modelo base (KL y perplejidad) sin regresion significativa en razonamiento; frente al modelo SFT conserva 1,48 puntos porcentuales en EvalPlus-542 y casi recupera MMLU-Pro, a cambio de no tener descuento en AIME (no hay dato del base en AIME).

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; al estar entrenado solo en ingles, los sesgos linguisticos y culturales anglosajones no estan caracterizados.
- Riesgo de alucinacion: el modelo conserva la tendencia de los modelos de razonamiento tipo R1-Distill; la reparacion no elimina las alucinaciones, solo reduce la divergencia lingueistica frente al SFT.
- Idioma: soporte unicamente en ingles; no se documenta soporte multilingue.
- Contexto: no se publica la longitud de contexto maxima; las evaluaciones usan 4.096 y 32.768 tokens sin garantia de estabilidad fuera de esos rangos.
- Licencia: NVIDIA Open Model License aplica restricciones adicionales al uso comercial y a la redistribucion; hay que revisar `LICENSE` y `NOTICE` del repo. No es una licencia permisiva tipo MIT.
- Tokenizador: con los tokenizadores de R1-Distill/Qwen es necesario renderizar los prompts con `add_special_tokens=False` para evitar BOS duplicados; omitirlo degrada la calidad de generacion.
- Es un checkpoint comprometido con un metodo de reparacion no estandar; el autor no publica un paper ni una descripcion completa del procedimiento de edicion de pesos, por lo que la reproducibilidad es limitada.
- En tareas de razonamiento se pierde rendimiento respecto al RL puro: -1,25 pp en AIME 24+25 (avg@4) y -3,32 pp en EvalPlus-542; quien priorice el maximo rendimiento en matemáticas y codigo deberia evaluar el checkpoint RL original.
- En IFEval-541 `direct_chat` pierde 5 puntos respecto al RL (284 frente a 289); la diferencia es pequena pero consistente en las metricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rjellis/AceReason-Nemotron-7B-Repaired
- Modelo base RL: https://huggingface.co/nvidia/AceReason-Nemotron-7B
- Modelo base SFT: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
