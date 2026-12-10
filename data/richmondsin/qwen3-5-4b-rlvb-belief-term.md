# richmondsin/Qwen3.5-4B-RLVB-Belief-Term

## Resumen

Qwen3.5-4B-RLVB-Belief-Term es un ajuste fino del modelo multimodal Qwen/Qwen3.5-4B, publicado por Richmond Sin Jing Xuan en el marco del paper "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884). El modelo se distribuye como un merge completo de un adaptador LoRA entrenado con GRPO sobre el modelo base, por lo que hereda la arquitectura y el tokenizador de Qwen3.5-4B sin modificaciones en los ficheros de configuracion.

El objetivo del entrenamiento es corregir el comportamiento de "agente perezoso": agentes que, disponiendo de informacion en su contexto o memoria, responden en contra de sus propias creencias. El ajuste emplea aprendizaje por refuerzo con recompensas verificables (RLVB) sobre historiales de creencias posteriores, con un tope de razonamiento de 8.192 tokens. El resultado es un modelo conversacional de 4.660 millones de parametros que acepta entradas de imagen y texto.

Por su tamano y su pipeline image-text-to-text, el modelo resulta relevante para quienes investigan alineamiento de agentes, razonamiento multi-paso y coherencia entre creencia y accion en modelos pequenos desplegables en una sola GPU. No obstante, se trata de un artefacto de investigacion con 68 descargas, sin licencia declarada ni idiomas especificados, lo que limita su uso en produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), pesos fusionados con adaptador LoRA |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tope de razonamiento de 8.192 tokens durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. Sobre el se entreno un adaptador LoRA con rango 16 y alpha 32, aplicado a 200 modulos, que posteriormente se fusiono en los pesos base con la regla `W <- W + (lora_alpha / r) * B @ A` (escala 2,0), calculada en fp32 y almacenada en bf16. El resto de tensores (538) permanecen byte a byte identicos al modelo base, y los ficheros de configuracion, tokenizador, plantilla de chat y configuracion de generacion son los originales de Qwen3.5-4B.

El entrenamiento emplea GRPO en su variante "GRPO-posterior", con `grpo_clip` 20, `grpo_eps` 0,2 y `grpo_norm` 1, sobre historiales de creencias (PL histories) y una suite de 8 juegos. La configuracion incluye `line_wide`, `line_target` 0,1 y `score_presence` 1, con tasa de aprendizaje 1e-5, temperatura 1,0 y penalizacion de presencia 1,5, usando atencion FlashAttention 3. El tope de razonamiento se fijo en 8.192 tokens. El autor publica un MERGE-REPORT.json con las comprobaciones de fusion: tres modulos aleatorios verificados dentro del redondeo bf16 y el resto de tensores identicos al base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3.5-4B.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento acotado a 8.192 tokens.
- Razonamiento multi-paso orientado a agentes, con enfasis en actuar conforme a las creencias derivadas del contexto.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion en alineamiento de agentes: sirve como punto de comparacion frente al Qwen3.5-4B base para medir si el RL con recompensas verificables reduce la discrepancia entre creencia y accion en tareas de varios pasos.
- Evaluacion de coherencia en razonamiento multi-paso: util para reproducir los experimentos del paper sobre historiales de creencias y comprobar el efecto del tope de 8.192 tokens en la calidad de la respuesta.
- Prototipado de asistentes conversacionales multimodales: al aceptar imagen y texto, permite construir demos de dialogo con contexto visual en una sola GPU de 24 GB en bf16.
- Analisis de fusion de LoRA: el MERGE-REPORT.json y la regla de fusion documentada permiten estudiar la reproducibilidad del merge y la deriva numerica en bf16 respecto a base + adaptador en tiempo de ejecucion.
- Experimentos de RL con recompensas verificables: la configuracion de GRPO publicada (clip, epsilon, normalizacion, suite de 8 juegos) sirve de referencia para replicar el pipeline en otros modelos de 4B.
- Docencia y formacion: modelo pequeno y ligero para ilustrar tecnicas de post-entrenamiento con LoRA y GRPO en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4,66 mil millones de parametros ocupan aproximadamente 9,3 GB de pesos; con cache KV y overhead de ejecucion conviene reservar entre 12 y 16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16; el entrenamiento del adaptador se realizo en GPUs de servidor (GPUs 3-6 del nodo Server11).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion, que el autor no publica.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags; vLLM, TGI, llama.cpp u Ollama no estan confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RLVB-Belief-Term | 4,66 mil millones | no disponible | imagen-texto | no disponible | Hugging Face (68 descargas) |
| Qwen/Qwen3.5-4B (base) | 4,66 mil millones | no disponible | imagen-texto | la del modelo base | Hugging Face |
| Alternativas de ~4B de otros laboratorios | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros modelos de la misma categoria no puede completarse con la informacion proporcionada; los datos de rendimiento del ajuste frente al base no se han publicado en la ficha.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si permite uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no hay garantia de calidad fuera de los idiomas cubiertos por el modelo base.
- Artefacto de investigacion: 68 descargas y 2 likes indican poca validacion externa; no se han publicado benchmarks del ajuste.
- Riesgo de alucinacion: inherente a los modelos generativos; el entrenamiento con RLVB no elimina este comportamiento, solo lo modula en las tareas de la suite.
- Deriva numerica del merge: al fusionar en bf16, las salidas pueden diferir ligeramente de base + adaptador en tiempo de ejecucion, lo que afecta a la reproducibilidad exacta de los experimentos.
- Contexto no documentado: aunque el entrenamiento limita el razonamiento a 8.192 tokens, no se indica la ventana de contexto efectiva del modelo base, lo que impide planificar cargas de contexto largo.
- Sin variantes cuantizadas publicadas: no hay GGUF ni pesos de 4/8 bits, lo que restringe el despliegue en hardware de menos de 16 GB.
- Caveat para produccion: el autor no documenta evaluaciones de seguridad, sesgos ni robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-RLVB-Belief-Term
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
