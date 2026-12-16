# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3500.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno WebShop, publicado por el usuario patrickamadeus. El modelo forma parte de una ablación de investigación sobre "imagined experience" (experiencia imaginada) y combina dos etapas de entrenamiento: primero un modelo del mundo (world model) que predice la siguiente observación a partir de estado y acción, y después un ajuste por imitación sobre transiciones expertas reales del conjunto Early Experience de WebShop.

El resultado es un agente especializado en compras online simuladas, no un modelo de propósito general. Su relevancia es acotada: se trata de un artefacto de reproducibilidad científica (26 descargas, 0 likes, pesos únicamente, sin estado del optimizador) que documenta un punto concreto de una agenda de entrenamiento (paso 3.500 de 5.248). La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso), con 3.606.752.256 parámetros y contexto de entrenamiento de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | No disponibles (heredados de Llama 3.2, oficialmente 8 idiomas) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa 1 | WM.4728.4728 (world model, 4.728/4.728 pasos, 1,00 época sobre 18.911 filas) |
| Etapa 2 | IL.3500.5248 (imitación, 3.500/5.248 pasos, 0,89 épocas sobre 15.678 filas) |
| Batch efectivo | 4 filas por paso |

## Arquitectura y entrenamiento

Se parte de `meta-llama/Llama-3.2-3B-Instruct` y se aplica un ajuste fino completo con LlamaFactory SFT: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima 4.096 tokens y semilla 0. El entrenamiento se divide en dos etapas secuenciales.

La primera etapa (`WM.4728.4728`) entrena un modelo del mundo sobre 18.911 filas de pares (estado, acción) → siguiente observación. El conjunto mezcla transiciones expertas con la observación real siguiente y alternativas generadas por el propio Llama-3.2-3B-Instruct mediante MemoSim r2 (Qwen3.8-27B-FP8 con memoria completa). Esta etapa se completó (1,00 época). La segunda etapa (`IL.3500.5248`) ajusta por imitación sobre 15.678 filas expertas liberadas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`), inicializando desde la etapa anterior; el checkpoint publicado es una instantánea en el paso 3.500 de un schedule de 5.248 (0,89 épocas), por lo que no corresponde al modelo final de la etapa.

## Capacidades

- Generación de texto y razonamiento en el dominio de compras online simuladas (WebShop).
- Predicción de la siguiente observación dado un estado y una acción (etapa de world model).
- Ejecución de políticas de agente de múltiples pasos: hasta 15 pasos por episodio según la evaluación publicada.
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct.
- Capacidades multilingües: no documentadas para este checkpoint; las del modelo base (8 idiomas oficiales de Llama 3.2) probablemente degradadas tras el ajuste específico de dominio.
- Tool calling / function calling: no documentado para este checkpoint.
- Modo "thinking": no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en agentes web: reproducción y comparación de la ablación "imagined experience" sobre WebShop, usando el checkpoint como punto de referencia en el paso 3.500 frente al modelo final.
- Evaluación de world models: medir la calidad de la predicción de la siguiente observación en entornos de comercio electrónico simulado, aprovechando que la etapa WM está completa.
- Estudio de ajuste por imitación con datos expertos: analizar el efecto de 0,89 épocas de SFT sobre 15.678 transiciones expertas partiendo de un world model preentrenado.
- Benchmark de agentes de múltiples pasos: ejecutar los 256 episodios de validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos) con temperatura 0,4 y 15 pasos para obtener métricas comparables (éxito 31,6; puntuación 58,9).
- Análisis de currículum de entrenamiento en dos fases: comparar curvas de éxito entre la etapa WM y la etapa IL para decidir si el preentrenamiento como world model aporta ventaja frente a SFT directo.
- Reproducibilidad de pipelines: el directorio `resume/` del repo contiene la configuración exacta, hashes de dataset y commit de git, lo que permite reconstruir el entrenamiento en un entorno de investigación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop (validacion tipo verl-agent) | Tasa de exito | 31,6 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop (validacion tipo verl-agent) | Puntuacion | 58,9 | Misma configuracion; pesos en el paso 3.500 de 5.248 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 7,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos de 4.096 tokens.
- En cuantización de 8 bits: aproximadamente 3,6 GB de pesos; en 4 bits, alrededor de 1,8-2 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola tarjeta.
- Cabe en GPU de consumo: sí, en RTX 4090 (bf16 con margen), RTX 3090 y, con cuantización 4/8 bits, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (convirtiendo a GGUF) y transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWMmemosim) | 3,6 B | 4.096 | Exito 31,6 / puntuacion 58,9 | llama3.2 | Hugging Face (26 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | No disponible | llama3.2 | Hugging Face |
| Agentes WebShop basados en Qwen3.8-27B-FP8 (MemoSim r2) | ~27 B | No disponible | No disponible | No disponible | Uso interno en la ablación |
| Otros checkpoints de la ablación IWM | 3,6 B | 4.096 | No disponibles | llama3.2 | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.248): no representa el modelo final de la etapa de imitación y su rendimiento puede mejorar con el schedule completo.
- Solo se publican los pesos; el estado del optimizador permanece en la máquina de entrenamiento, lo que impide reanudar el entrenamiento tal cual.
- Especialización estrecha en WebShop: el ajuste fino completo sobre un dominio tan concreto degrada previsiblemente las capacidades generales del modelo base.
- Riesgo de alucinación en la predicción de observaciones del world model, especialmente cuando las acciones propuestas se alejan de las transiciones expertas.
- Idiomas soportados no documentados para este checkpoint; no se garantiza el multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; conviene revisar los términos antes de cualquier despliegue en producción.
- Contexto efectivo limitado a 4.096 tokens por el entrenamiento, muy por debajo de los 128.000 tokens del modelo base.
- Sin pipeline declarado ni ejemplos de uso en la model card; el autor no documenta el formato de prompt esperado para WebShop.
- Procedencia de los datos generados por MemoSim r2 (Qwen3.8-27B-FP8) no verificable de forma independiente; puede introducir sesgos del modelo generador en el world model.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencia experta: osunlp/early-experience (`webshop/expert_sft.jsonl`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Referencias internas del proyecto: `report/DESIGN.md` (Amendment 2026-11-30), `report/DECISIONS.md` (D-107, D-108), `HF_UPLOAD.md`
