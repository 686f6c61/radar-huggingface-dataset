# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3500.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de compra online en el entorno WebShop. Lo publica el usuario `patrickamadeus` como parte del proyecto `imagined-experience`, un experimento de investigación sobre modelos del mundo (world models) e imitación de expertos en agentes web. El modelo no es un lanzamiento generalista, sino una instantánea de entrenamiento con fines de reproducibilidad científica.

La nomenclatura del repositorio codifica el pipeline de entrenamiento: dos etapas secuenciales, primero un world model con 24.860 filas de transiciones `(estado, acción) -> siguiente observación` (6.215 pasos completados) y después una etapa de imitación de experto con 15.678 filas del dataset `osunlp/early-experience` (3.500 pasos de una agenda de 5.248, es decir, 0,89 épocas). Los pesos corresponden a ese punto intermedio del segundo stage.

Su relevancia es metodológica: documenta de forma explícita configuración, hashes de dataset y commit de git, y reporta métricas en WebShop (33,6 de éxito y 56,6 de score sobre 256 episodios). Para desarrolladores, sirve como referencia de cómo se entrena un agente de decisión secuencial sobre un LLM de 3B en un entorno de comercio electrónico simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (aproximadamente 3,6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluación específica publicada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,6B parámetros con 4.096 tokens de contexto máximo. El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, batch efectivo de 4 filas por paso y semilla 0.

El pipeline consta de dos stages. El primero (world model, 6.215/6.215 pasos, 1,00 época) entrena sobre 24.860 filas de transiciones que mapean estado más acción a la observación real siguiente, combinando transiciones del experto con alternativas propuestas por el propio Llama-3.2-3B-Instruct y sus resultados reales. El segundo stage (imitación de experto, 3.500/5.248 pasos, 0,89 épocas) parte de los pesos del primero y entrena sobre 15.678 filas expertas del dataset `osunlp/early-experience` (webshop/expert_sft.jsonl). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento en el dominio de decisiones secuenciales de compra online (WebShop).
- Modelado de transiciones: predicción de la siguiente observación a partir de estado y acción (capacidad entrenada explícitamente en el stage 1).
- Imitación de comportamiento experto en el entorno WebShop (stage 2).
- Capacidad de instrucción heredada del modelo base `Llama-3.2-3B-Instruct` (chat multi-turno, seguimiento de instrucciones).
- No se documenta soporte explícito de tool calling, function calling, agentes genéricos, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no evaluadas en la información disponible.

## Casos de uso

- Evaluación de agentes de compra online en entornos simulados: el modelo se usa como política de decisión en WebShop, eligiendo acciones (búsqueda, clic, compra) a partir de observaciones textuales del estado del entorno, con un horizonte de 15 pasos.
- Investigación en world models para agentes web: el stage 1 permite predecir consecuencias de acciones, útil para planificación basada en simulación interna y para estudiar cómo el modelado de transiciones mejora la política final.
- Reproducción de experimentos de imitación de expertos: los metadatos (`resume/` con config, hashes de dataset y commit) permiten reproducir el pipeline completo en un entorno de investigación.
- Punto de partida para ajuste fino adicional en dominios de comercio electrónico: al ser un checkpoint intermedio de un modelo base bien conocido, se puede continuar el entrenamiento con datos propios de una tienda o catálogo específico.
- Baseline para comparar estrategias de entrenamiento (world model frente a SFT puro) en tareas de decisión secuencial con LLMs pequeños, dado que el autor documenta la abstención de métricas y la nomenclatura de stages.
- Prototipado de asistentes de compra con contexto de 4.096 tokens: suficiente para mantener el historial de navegación y el estado de la sesión en episodios de hasta 15 pasos.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| WebShop (validación, 256 episodios, seeds 1000+, 1.000 productos, metas sintéticas, 15 pasos, temperatura 0,4) | Pesos en el update 3.500 de 5.248 | Success 33,6; Score 56,6 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos (el repo ocupa 7,2 GB), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB de VRAM en bf16.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) mediante cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para serving de alto throughput; llama.cpp y Ollama para inferencia local tras conversión a GGUF; transformers con safetensors para carga directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6B | 4.096 | Ajuste fino para WebShop (world model + IL) | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128.000 | Modelo base de instrucciones general | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8.192 | Instrucciones generales | Gemma Terms | Hugging Face |

La comparación directa en WebShop no está disponible para los modelos alternativos en la información proporcionada. Frente al modelo base, este checkpoint sacrifica capacidades generales para especializarse en decisiones de compra online, con un contexto reducido a 4.096 tokens por la configuración de entrenamiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.248 en el stage 2), no una versión final; el rendimiento puede mejorar al completar la agenda.
- Especialización muy estrecha: entrenado exclusivamente en WebShop y en transiciones de ese entorno; el rendimiento fuera de ese dominio no está evaluado y probablemente degrade capacidades generales del modelo base.
- Riesgo de alucinación en las observaciones predichas por el world model, especialmente en estados no vistos durante el entrenamiento.
- Contexto limitado a 4.096 tokens, muy inferior a los 128.000 del modelo base, lo que restringe conversaciones largas o documentos extensos.
- Sesgos heredados de `Llama-3.2-3B-Instruct` y de los datos de WebShop; no se documenta ningún análisis de sesgo.
- Licencia `llama3.2`: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, con umbrales de usuarios mensuales y requisitos de atribución.
- Solo se publican pesos, no el estado del optimizador; la reproducibilidad exacta requiere recuperar la configuración de `resume/` y el commit del repositorio `imagined-experience`.
- No se han publicado cuantizaciones oficiales ni datos de latencia/throughput, por lo que el despliegue en producción requiere validación propia.
- El número de descargas (31) y likes (0) indica un uso muy limitado; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto (Early Experience WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Referencia de evaluación (verl-agent): https://github.com/volcengine/verl
