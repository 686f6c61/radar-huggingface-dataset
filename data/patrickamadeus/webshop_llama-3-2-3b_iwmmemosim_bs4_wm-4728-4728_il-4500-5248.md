# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4500.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus, orientado a la tarea de compra online simulada WebShop. El modelo forma parte de un experimento de investigación sobre "imagined experience" (experiencia imaginada) en el que se entrena primero un modelo del mundo (world model) que predice la siguiente observación a partir de un estado y una acción, y después se ajusta con filas de experto para la política de interacción.

El checkpoint subido corresponde al paso 4.500 de un calendario de 5.248 pasos de la segunda etapa (IL, imitation learning), inicializado desde la etapa 1 (WM, world model, 4.728 pasos sobre 18.911 filas). El modelo tiene 3.606.752.256 parámetros en pesos y se distribuye en formato safetensors con licencia llama3.2. Su relevancia es acotada: es un artefacto de investigación con 26 descargas y 0 likes, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, ajuste fino completo de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el autor no publica cuantizaciones) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Benchmark de entrenamiento | WebShop (online shopping), datos Early Experience |
| Etapas de entrenamiento | WM.4728.4728 (world model) + IL.4500.5248 (expert imitation, snapshot en paso 4.500/5.248) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 3.606.752.256 parámetros, ajustado completamente (full fine-tune) mediante LlamaFactory SFT con learning rate 1e-5, calendario coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se estructura en dos etapas secuenciales.

La primera etapa (`WM.4728.4728`) entrena un modelo del mundo con 18.911 filas que mapean (estado, acción) a la siguiente observación, combinando transiciones de experto con la observación real y alternativas propuestas por Llama-3.2-3B-Instruct mediante MemoSim r2 (descrito como Qwen3.8-27B-FP8 con memoria completa). Se ejecuta 1,00 época sobre esas filas en 4.728 pasos con batch efectivo de 4. La segunda etapa (`IL.4500.5248`) parte del checkpoint anterior y entrena con 15.678 filas de experto del conjunto `osunlp/early-experience webshop/expert_sft.jsonl`, alcanzando 1,15 épocas en un calendario de 5.248 pasos; el checkpoint publicado es una instantánea en el paso 4.500, no el final del calendario. El estado del optimizador no se sube al Hub; el directorio `resume/` contiene la configuración exacta, hashes de datasets y commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio específico de WebShop (compra online simulada).
- Política de interacción multi-paso: el modelo está entrenado para producir acciones dentro de un entorno de compra a lo largo de 15 pasos por episodio.
- Predicción de la siguiente observación como modelo del mundo (capacidad adquirida en la etapa WM, aunque el checkpoint publicado es el de la etapa IL).
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación de texto general, código, matemáticas básicas), aunque el ajuste fino puede haber degradado su rendimiento fuera del dominio.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card; heredado del base pero no verificado tras el fine-tune.
- Capacidades multilingües: no disponibles (no declaradas).
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como política entrenada para WebShop, un entorno de referencia para evaluar agentes que navegan catálogos, comparan productos y ejecutan acciones de compra. Es adecuado porque el ajuste se hizo específicamente sobre ese entorno con datos de experto.
- Reproducción de experimentos de "imagined experience": el repositorio y el directorio `resume/` permiten reproducir el entrenamiento en dos etapas (world model + imitation learning) y comparar con la ablación IWM.
- Estudio de modelos del mundo en agentes: la etapa WM entrena la predicción de la siguiente observación, útil para investigar cómo la simulación interna mejora la política downstream.
- Evaluación de técnicas de ajuste fino completo en modelos de 3B: el checkpoint documenta hiperparámetros concretos (lr 1e-5, AdamW 8-bit paginado, bf16, batch efectivo 4) que sirven como referencia reproducible.
- Baseline para comparativas de agentes en WebShop: con éxito 45,7 y score 67,8 en 256 episodios, puede usarse como punto de partida en estudios comparativos dentro del mismo protocolo de evaluación.
- Análisis de degradación por fine-tuning de dominio: útil para medir cuánto pierde un Llama-3.2-3B-Instruct de propósito general tras un ajuste intensivo en una tarea estrecha.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| WebShop | Success rate | 45,7 | 256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 67,8 | Mismo protocolo; pesos en update 4500 de 5248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 8-9 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estándar).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bf16; RTX 3090/4090 o GPUs consumer de 12-24 GB para cuantizaciones de 8/4 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superiores con cuantización; en bf16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (el formato safetensors es compatible con todos ellos; para llama.cpp/Ollama sería necesario convertir a GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6B | 4.096 | Success 45,7 / Score 67,8 | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | no disponible (no entrenado en WebShop) | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de osunlp (p. ej. fine-tunes sobre expert_sft) | variable (no disponible) | no disponible | no disponible en la información | no disponible | Hugging Face / GitHub |

La comparativa con alternativas concretas de la misma categoría (agentes WebShop de 3B) no está disponible en la información proporcionada. Frente al base Llama-3.2-3B-Instruct, este modelo reduce la ventana de contexto efectiva de 128.000 a 4.096 tokens y especializa el comportamiento en el dominio WebShop.

## Limitaciones y advertencias

- Es un artefacto de investigación con 26 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- El checkpoint es una instantánea en el paso 4.500 de un calendario de 5.248 pasos (1,15 épocas sobre las filas de experto), no el modelo final del entrenamiento.
- El ajuste fino completo sobre un dominio estrecho (WebShop) puede degradar las capacidades generales heredadas de Llama-3.2-3B-Instruct; no se han publicado evaluaciones fuera de dominio.
- La ventana de contexto efectiva es de 4.096 tokens, muy inferior a los 128.000 del modelo base.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos ni de alucinación.
- Riesgo de alucinación: no evaluado en la model card; en tareas de agente puede producir acciones inválidas o descripciones de productos inexistentes.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la política de uso aceptable de Llama y requisitos de atribución "Built with Llama"); es necesario revisar los términos antes de cualquier uso comercial.
- Idiomas soportados: no declarados; el entrenamiento se realizó sobre datos en inglés de WebShop.
- El estado del optimizador no está en el Hub; solo se conserva en la máquina de entrenamiento, lo que limita la reanudación exacta del entrenamiento desde este repositorio.
- No se publican cuantizaciones ni resultados de latencia/throughput; el despliegue en producción requeriría validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado: osunlp/early-experience (webshop/expert_sft.jsonl)
