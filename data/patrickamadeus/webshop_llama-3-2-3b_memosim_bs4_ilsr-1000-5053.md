# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1000.5053 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la resolución de tareas de compra online en el entorno WebShop, un benchmark de agentes que simula una tienda con 1.000 productos y objetivos sintéticos de compra. Forma parte de un proyecto de investigación más amplio (github.com/patrickamadeus/imagined-experience) que estudia el uso de "experiencia imaginada" y simulación de memoria (arm MemoSim) para mejorar el comportamiento de agentes.

El checkpoint publicado corresponde al paso 1.000 de un schedule de 5.053 pasos, es decir, aproximadamente 0,20 épocas sobre un conjunto de 20.212 filas que combina 15.678 filas expertas del dataset Early Experience de osunlp (webshop/expert_sft.jsonl) con 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2. Es, por tanto, un snapshot intermedio de entrenamiento, no un modelo final convergido.

Se trata de un modelo de nicho, orientado a investigación en agentes y no a uso general. Su relevancia radica en documentar una receta concreta de SFT para WebShop con datos mixtos de experto y reflexión, y en publicar los pesos intermedios junto con la configuración de entrenamiento para reproducibilidad. No es un modelo conversacional de propósito general ni compite con los Llama-3.2-3B-Instruct originales en tareas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 (3,21 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento); contexto nativo de Llama 3.2 3B: 128K tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct, no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 12,9 GB |
| Checkpoint | paso 1.000 de 5.053 (0,20 epocas sobre 20.212 filas) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 3B (transformer decoder-only con atención por grupos, RoPE y tokenizador de Llama 3), sobre la que se aplica un ajuste fino completo con LlamaFactory en precisión bf16. La configuración de entrenamiento es: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento usa un batch efectivo de 4 filas por paso, lo que da un total de 5.053 pasos para cubrir el conjunto de 20.212 filas.

El dataset de la etapa 1 (ILSR) mezcla y baraja dos fuentes: 15.678 filas expertas del split webshop/expert_sft.jsonl del dataset Early Experience de osunlp, y 4.534 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, usando Qwen3.8-27B como world model. Las filas de reflexión se filtran con el modelo base (decisiones D-108 y D-122 del proyecto). El nombre del checkpoint indica que es un snapshot intermedio: los dos números del bloque `ILSR.1000.5053` no coinciden, por lo que los pesos no corresponden a un schedule terminado. El estado del optimizador no se publica; solo los pesos y, en `resume/`, la configuración exacta, hashes de dataset y commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste fino está orientado a una tarea concreta.
- Ejecución de tareas de compra online en el entorno WebShop: búsqueda de productos, selección de artículos y finalización de la compra según un objetivo.
- Razonamiento multi-paso dentro de una sesión de agente (hasta 15 pasos por episodio según la evaluación).
- Generación de acciones en formato de agente para entornos tipo WebShop (texto estructurado de acciones).
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card; el modelo base lo soporta, pero el ajuste fino no lo declara.
- Capacidades multilingües: no disponibles; la model card no declara idiomas y el entrenamiento es en inglés (WebShop).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de compra online: el modelo sirve como política de referencia para experimentos en WebShop, permitiendo comparar la receta MemoSim con otras estrategias de entrenamiento sobre el mismo entorno y los mismos datos expertos.
- Reproducción de experimentos de SFT: al publicarse los pesos junto con la configuración exacta, hashes de dataset y commit de git en `resume/`, se puede reproducir el entrenamiento y verificar la curva de aprendizaje en el paso 1.000.
- Estudio de datos de reflexión sintética: las 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8 permiten analizar el efecto de mezclar datos expertos con reflexiones filtradas en el rendimiento del agente.
- Evaluación de checkpoints intermedios: el snapshot en el paso 1.000 de 5.053 facilita estudiar cómo evoluciona la tasa de éxito y la puntuación a lo largo del entrenamiento, no solo en el checkpoint final.
- Baseline para comparativas de agentes en WebShop: con 256 episodios y semillas 1000+, el protocolo de evaluación es reproducible y sirve como punto de comparación para métodos alternativos.
- Docencia y divulgación sobre agentes LLM: el modelo y su model card detallada (convención de nombres, provenance, decisiones) son un ejemplo didáctico de cómo documentar un ajuste fino experimental.

## Benchmarks y rendimiento

Evaluación declarada en la model card sobre WebShop, con 256 episodios extraídos de la validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos por episodio y temperatura 0,4:

| Metrica | Valor |
|---|---|
| Tasa de exito (success) | 2,7 |
| Puntuacion (score) | 7,3 |
| Checkpoint evaluado | paso 1.000 de 5.053 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y KV cache; con contexto de 4.096 tokens y batch pequeño, el consumo práctico ronda 8-10 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, en torno a 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con vLLM o TGI; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia en bf16 en local.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada en el repo), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1000.5053 | 3,21 B | 4.096 (entrenamiento) | Agente WebShop (snapshot intermedio) | llama3.2 | Hugging Face (29 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K | Propósito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Modelos de agente WebShop de osunlp (Early Experience) | variable | no disponible | Agente WebShop | según modelo base | Hugging Face / GitHub |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, salvo la evaluación del propio modelo (success 2,7; score 7,3) que no puede contrastarse con cifras de los alternativos.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.053, 0,20 épocas), no un modelo final; su rendimiento no representa el del entrenamiento completo.
- El modelo está especializado en WebShop y no debe usarse como asistente conversacional general; su comportamiento fuera de esa tarea no está evaluado.
- Entrenado únicamente con datos en inglés de WebShop; el soporte multilingüe no está declarado ni verificado.
- Riesgo de alucinación y de acciones inválidas en el entorno: la tasa de éxito reportada (2,7) es baja en términos absolutos, lo que sugiere que el agente falla con frecuencia en completar compras.
- La evaluación se realizó con solo 256 episodios y temperatura 0,4; la varianza de la métrica puede ser alta y no se reportan intervalos de confianza.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, que incluye restricciones (por ejemplo, la cláusula de 700 millones de usuarios mensuales y obligaciones de atribución "Built with Llama").
- Solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones listas para usar, lo que obliga a convertir el modelo para despliegue en llama.cpp u Ollama.
- El estado del optimizador no se publica, por lo que reanudar el entrenamiento exactamente desde este checkpoint requiere reconstruirlo.
- No se declaran sesgos específicos, pero al derivar de Llama-3.2-3B-Instruct hereda los sesgos del modelo base y de los datos de WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience (referenciado en la model card como webshop/expert_sft.jsonl)
- Convención de nombres y campos: HF_UPLOAD.md en https://github.com/patrickamadeus/imagined-experience
- Documentación del proyecto: report/DESIGN.md y report/DECISIONS.md (D-107, D-108, D-122) en el repositorio anterior
