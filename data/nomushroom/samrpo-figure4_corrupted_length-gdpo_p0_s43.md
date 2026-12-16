# noMushroom/samrpo-figure4_corrupted_length-gdpo_p0_s43

## Resumen

`noMushroom/samrpo-figure4_corrupted_length-gdpo_p0_s43` es un checkpoint de investigacion derivado de Qwen2.5-3B-Instruct, publicado por el usuario noMushroom como parte de los experimentos SA-MRPO (multi-reward reinforcement learning). El modelo se ha entrenado con GDPO (una variante de optimizacion de politica con multiples recompensas) sobre el conjunto DeepScaleR-Preview, combinando una recompensa de correccion con una recompensa cuadratica de longitud con limites (L_min, L_max) = (1000, 4000) tokens.

Se trata de un artefacto de reproducibilidad cientifica: corresponde a la ejecucion de referencia sin corrupcion de la Figura 4 de un articulo o release de codigo, con semilla 43. Su relevancia es metodologica mas que de producto: permite reproducir y auditar el efecto de recompensas de longitud en el razonamiento matematico de un modelo de 3.4B parametros.

El checkpoint final se distribuye en float32 (13.6 GB en el repositorio) y mantiene la arquitectura Qwen2 del modelo base, con licencia Qwen Research License heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 (3.4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso un limite de respuesta de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers/GGUF no verificada) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 decoder-only de Qwen2.5-3B-Instruct, con 3.397.103.616 parametros. No se introducen cambios arquitectonicos: el trabajo es exclusivamente de ajuste por refuerzo sobre el modelo base instruct.

El entrenamiento consistio en una epoca (149 pasos) de GDPO sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y un limite de 4096 tokens por respuesta. La funcion de recompensa combina correccion (respuesta matematica correcta) con una recompensa cuadratica de longitud acotada entre 1000 y 4000 tokens. La configuracion corresponde a `samrpo/configs/figure4_corrupted_length.yaml` en el release de codigo. El checkpoint publicado es la politica final en float32, con semilla 43, y se emplea como referencia no corrupta de la Figura 4.

## Capacidades

- Generacion de texto autoregresiva en el estilo instruct de Qwen2.5-3B-Instruct.
- Razonamiento matematico de multiples pasos, objetivo principal del ajuste con recompensa de correccion.
- Control de longitud de respuesta inducido por la recompensa cuadratica acotada a (1000, 4000) tokens.
- Generacion de codigo y matematicas heredada del modelo base.
- Soporte multilingue heredado de Qwen2.5 (idiomas concretos no disponibles en la model card).
- Tool calling y function calling: no disponible de forma explicita en la model card; se hereda lo que ofrezca el modelo base.
- Capacidades de agente y multi-step reasoning: no documentadas de forma especifica.
- Modo thinking: no disponible.

## Casos de uso

- Reproduccion de experimentos de RL con multiples recompensas: el checkpoint sirve como ejecucion de referencia de la Figura 4 para validar que la implementacion de GDPO con recompensa de longitud reproduce los resultados publicados.
- Evaluacion comparativa de recompensas de longitud: permite medir el efecto de una recompensa cuadratica acotada (1000, 4000) frente a checkpoints corruptos o a la politica base en tareas de matematicas.
- Investigacion en razonamiento matematico: se puede evaluar con `scripts/eval_math.py` sobre MathEval para analizar como el ajuste modifica la precision y la distribucion de longitudes de respuesta.
- Base para ablaciones de hiperparametros: al estar fijada la semilla (43) y la configuracion, sirve como punto de partida controlado para variar el numero de respuestas, el learning rate o el limite de tokens.
- Estudio de verbosidad y calidad: permite analizar la relacion entre longitud de la cadena de razonamiento y correccion en un modelo de 3.4B, util para disenar politicas de coste en inferencia.
- Punto de partida para fine-tuning posterior: al ser un modelo instruct de 3.4B en float32, puede servir como inicializacion para ajustes especificos en dominios matematicos con requisitos de licencia de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo se evalua con `scripts/eval_math.py`, que escribe los resultados en `matheval.csv`, sin incluir cifras concretas.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 13.6 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se necesitan del orden de 16-20 GB para inferencia con contexto largo.
- VRAM estimada en bfloat16: aproximadamente 6.8 GB de pesos; en torno a 8-10 GB con activaciones.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3.4 GB de pesos.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 1.7-2 GB de pesos.
- GPU recomendadas: A100 40GB, H100, L40S o similares para evaluacion con `--tp` (el script usa 4 GPUs por defecto). En consumer, una RTX 4090 (24 GB) puede cargar el modelo en float32 o bfloat16; una RTX 3090 (24 GB) tambien.
- Cabe en GPU consumer: si, en RTX 4090/3090 en bfloat16 o float32; en GPUs de 8-12 GB solo con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (metodo indicado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no verificados en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-gdpo_p0_s43 | 3.4B | no disponible (entrenado con 4096 tokens de respuesta) | RL multi-recompensa (GDPO) sobre Qwen2.5-3B-Instruct | qwen-research | Hugging Face, 45 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3.1B | 32.768 tokens (segun documentacion de Qwen2.5) | Instruct generalista | Qwen Research License | Hugging Face, muy popular |
| Qwen/Qwen2.5-Math-7B-Instruct | 7.6B | 4.096 tokens (segun documentacion de Qwen2.5-Math) | Especializado en matematicas | Qwen Research License | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 64K tokens (segun documentacion de DeepSeek) | Destilado de razonamiento | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria; los datos de contexto de los modelos alternativos provienen de su documentacion publica y no de la informacion proporcionada para este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo de producto: no hay evaluacion publicada de calidad ni de seguridad.
- La licencia qwen-research restringe el uso comercial; los pesos derivados estan sujetos a la Qwen Research License del modelo base.
- El ajuste con recompensa de longitud puede inducir sesgos hacia respuestas de una longitud concreta (1000-4000 tokens), con riesgo de verbosidad innecesaria o de truncamiento en respuestas que requieran mas tokens.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto fuera del ingles.
- Riesgo de alucinacion en matematicas no cuantificado; el entrenamiento con recompensa de correccion no garantiza consistencia en dominios fuera de DeepScaleR-Preview.
- El modelo se publica en float32, lo que incrementa el coste de almacenamiento y despliegue respecto a versiones bfloat16.
- No se han publicado datos de sesgos, toxicidad ni evaluaciones de seguridad.
- El contexto maximo efectivo no esta documentado en la model card; el limite de 4096 tokens corresponde al entrenamiento, no necesariamente a la ventana de inferencia.
- La semilla y configuracion concretas (s43, figura 4) implican que los resultados no son necesariamente representativos de la metodologia completa.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-gdpo_p0_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Configuracion de entrenamiento referenciada: `samrpo/configs/figure4_corrupted_length.yaml` (en el release de codigo del autor; URL no disponible)
- Script de evaluacion referenciado: `scripts/eval_math.py` (en el release de codigo del autor; URL no disponible)
