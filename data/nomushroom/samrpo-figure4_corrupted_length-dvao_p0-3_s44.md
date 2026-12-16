# noMushroom/samrpo-figure4_corrupted_length-dvao_p0.3_s44

## Resumen

samrpo-figure4_corrupted_length-dvao_p0.3_s44 es un checkpoint de investigacion derivado de Qwen/Qwen2.5-3B-Instruct, publicado por el usuario noMushroom como parte de los experimentos SA-MRPO (un marco de aprendizaje por refuerzo con multiples recompensas orientado a razonamiento matematico). El modelo aplica el metodo de entrenamiento DVAO sobre el modelo base, con semilla 44, y combina una recompensa de correccion con una recompensa cuadratica de longitud definida en el intervalo (L_min, L_max) = (1000, 4000) tokens, corrompida con probabilidad 0,3.

El entrenamiento consistio en una epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de respuesta de 4096 tokens. El repositorio contiene la politica final en float32, con 3.397.103.616 parametros y un tamano de 13,6 GB.

Su relevancia es fundamentalmente metodologica: se trata de un artefacto reproducible para estudiar como afecta el ruido en la senal de recompensa de longitud al comportamiento del modelo, no un modelo destinado a produccion. La licencia heredada del modelo base es la Qwen Research License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de respuesta en entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion posterior via transformers/bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del transformer decoder-only Qwen2.5-3B-Instruct, de 3,4 mil millones de parametros. Sobre esa base se aplico un ajuste por refuerzo con multiples recompensas (SA-MRPO) usando el metodo DVAO. La funcion de recompensa combina una senal de correccion de la respuesta con una recompensa cuadratica de longitud centrada en el rango de 1000 a 4000 tokens; en esta variante concreta, la recompensa de longitud se corrompe con probabilidad 0,3, lo que introduce ruido controlado en la senal de optimizacion.

El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de 4096 tokens por respuesta. El checkpoint corresponde a la Figura 4 del estudio (corrupted length reward) y la configuracion asociada en el codigo liberado es `samrpo/configs/figure4_corrupted_length.yaml`. Los pesos finales se publican en float32.

## Capacidades

- Generacion de texto y razonamiento matematico, heredados del modelo base Qwen2.5-3B-Instruct y reforzados mediante RL sobre datos de matematicas (DeepScaleR-Preview).
- Resolucion de problemas matematicos con cadenas de razonamiento, con respuestas limitadas a 4096 tokens durante el entrenamiento.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de conversacion multi-turno (el modelo base es Instruct).
- Capacidad de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en RL con recompensas ruidosas: el checkpoint sirve para reproducir el experimento de la Figura 4 y comparar el efecto de la corrupcion de la recompensa de longitud (p=0,3) frente a variantes sin ruido, usando el script `scripts/eval_math.py` del codigo liberado.
- Evaluacion de control de longitud en respuestas matematicas: permite medir como el modelo distribuye la longitud de sus soluciones cuando se le entrena con una recompensa cuadratica en el rango 1000-4000 tokens, util para disenar funciones de recompensa en pipelines propios.
- Linea base para ablaciones de metodos de RL: al ser un checkpoint DVAO con semilla 44, sirve como referencia para comparar con otros metodos (PPO, GRPO, DAPO) sobre el mismo modelo base y dataset.
- Estudio de robustez al ruido en la senal de recompensa: util para analizar si el modelo degrada su precision matematica o su calibracion de longitud cuando la recompensa de longitud es incorrecta en un 30 % de los casos.
- Generacion de soluciones matematicas en entornos de investigacion: puede usarse con transformers para generar cadenas de razonamiento sobre problemas de competicion, siempre que se acepte que no esta optimizado para produccion.
- Reproduccion de experimentos academicos: el repositorio incluye instrucciones para evaluar con `prepare_matheval.py` y `eval_math.py`, lo que facilita replicar resultados en un cluster con 4 GPUs por defecto (`--tp`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para inferencia comoda en float32.
- En cuantizacion de 8 bits: aproximadamente 3,4 GB de pesos; en 4 bits: aproximadamente 1,7-2 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala; RTX 4090 (24 GB) suficiente para inferencia en float32 o cuantizado; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs con 16 GB o mas en cuantizacion de 8/4 bits.
- Opciones de despliegue: transformers (metodo indicado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se menciona soporte explicito de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| samrpo-figure4_corrupted_length-dvao_p0.3_s44 | 3,4 B | no disponible | qwen-research | Checkpoint de investigacion RL (DVAO) sobre Qwen2.5-3B-Instruct |
| Qwen/Qwen2.5-3B-Instruct | 3,1 B | 32 768 tokens (segun documentacion publica de Qwen2.5) | qwen-research | Modelo base Instruct; referencia directa |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6 B | 4096 tokens (segun documentacion publica) | qwen-research | Alternativa orientada a matematicas, mayor tamano |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32 768 tokens (segun documentacion publica) | MIT | Alternativa pequena de razonamiento matematico |

La comparativa se limita a datos publicos de los modelos base y alternativas conocidas; no hay benchmarks publicados para este checkpoint concreto que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo afinado para produccion; su rendimiento puede ser inferior al del modelo base en tareas generales.
- La recompensa de longitud esta corrompida con probabilidad 0,3 durante el entrenamiento, lo que puede producir comportamientos de longitud inconsistentes.
- Riesgo de alucinacion en razonamiento matematico: no se han publicado evaluaciones que cuantifiquen la tasa de error.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- La licencia qwen-research restringe el uso comercial; es necesario revisar los terminos de la Qwen Research License antes de cualquier despliegue.
- El modelo se publica en float32 (13,6 GB), lo que incrementa los requisitos de almacenamiento y VRAM frente a versiones cuantizadas.
- No se especifica la longitud de contexto efectiva del checkpoint; el limite de 4096 tokens corresponde al entrenamiento, no necesariamente a la ventana de inferencia.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento explicito para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-dvao_p0.3_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- No se han encontrado enlaces adicionales (paper, blog, repositorio de codigo o demos) en la informacion proporcionada.
