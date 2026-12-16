# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2000.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. No es un modelo de propósito general, sino un checkpoint experimental orientado a la tarea WebShop (compra online simulada), entrenado en dos etapas: primero como modelo del mundo (world model) sobre transiciones `(estado, acción) -> siguiente observación` y después con filas expertas de demostraciones de la tarea.

El modelo tiene 3.606.752.256 parámetros en pesos completos, un tamaño de repositorio de 7,2 GB y una ventana de entrenamiento de 4.096 tokens. El checkpoint publicado corresponde al paso 2.000 de un calendario de 5.248 pasos en la segunda etapa, por lo que se trata de una instantánea intermedia y no del modelo final del experimento.

Su relevancia es acotada: sirve como artefacto de investigación reproducible (incluye `resume/` con configuración, hashes de dataset y commit de git) para estudiar cómo el preentrenamiento con un modelo del mundo afecta al aprendizaje por imitación en agentes de entorno interactivo. Con 31 descargas y 0 likes, no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible (heredados de Llama 3.2, no declarados en la ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: transformer decoder-only con atención por grupos (GQA) y tokenizador de Llama 3. El ajuste es completo (no LoRA), realizado con LlamaFactory SFT, learning rate 1e-5, calendario coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas encadenadas. La etapa 1 (`WM.4728.4728`) entrena como modelo del mundo con 18.911 filas de transiciones `(estado, acción) -> siguiente observación`, compuestas por transiciones expertas con la observación real siguiente y por alternativas generadas por el propio Llama-3.2-3B-Instruct en el simulador sin memoria (`MEMOSIM_MEMORY=none`); corresponde a 1,00 épocas en 4.728 pasos. La etapa 2 (`IL.2000.5248`) parte de los pesos de la etapa 1 y entrena con 15.678 filas expertas del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`); el checkpoint publicado es el paso 2.000 de 5.248 (0,51 épocas). El lote efectivo es de 4 filas por paso y un paso equivale a una actualización del optimizador. No se documenta RLHF, DPO ni innovaciones de inferencia como decodificación especulativa.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de la tarea WebShop: selección de productos y acciones de compra en un entorno simulado, con objetivos sintéticos.
- Modelado de transiciones de entorno: predicción de la siguiente observación a partir de estado y acción (etapa de world model).
- Razonamiento multi-paso limitado al horizonte de la tarea (15 pasos en la evaluación publicada).
- Soporte de tool calling y function calling: no disponible de forma explícita en la ficha; heredado potencialmente del modelo base.
- Capacidades multilingües: no disponibles en la ficha; el entrenamiento específico es en inglés (WebShop).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint permite reproducir el experimento de ablación IWMnomem y comparar el efecto de la etapa de world model frente a entrenar solo con filas expertas.
- Evaluación de agentes en WebShop: sirve para medir éxito y puntuación en el entorno con los mismos ajustes del autor (256 episodios, 15 pasos, temperatura 0,4) y contrastar con otros checkpoints del mismo run.
- Estudio de la dinámica de entrenamiento: al ser una instantánea del paso 2.000 de 5.248, permite analizar curvas de aprendizaje intermedias y el efecto de la proporción de épocas (0,51) sobre el rendimiento.
- Generación de datos sintéticos de transiciones: el modelo puede proponer observaciones alternativas en el simulador para aumentar el conjunto de entrenamiento de un world model.
- Reproducibilidad de pipelines de ajuste fino: la carpeta `resume/` con configuración, hashes de dataset y commit de git facilita replicar el entrenamiento con LlamaFactory y paged AdamW 8-bit.
- Base para experimentos de planificación con modelo del mundo: el modelo puede usarse para simular rollouts antes de ejecutar acciones reales en el entorno, aunque con las limitaciones de un checkpoint intermedio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop (validación tipo verl-agent) | Tasa de éxito | 14,8 % | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop (validación tipo verl-agent) | Puntuación | 34,3 | Misma configuración |

Los resultados corresponden a los pesos del paso 2.000 de 5.248. No se publican comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, más memoria de activaciones y caché KV; en la práctica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (cuantizaciones no publicadas, requieren conversión manual).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16 con margen; RTX 3090/4080 con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y Transformers con safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6 B | 4.096 | WebShop: éxito 14,8 %, score 34,3 | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 (según ficha oficial) | No evaluado en WebShop en esta ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints del mismo run (etapas o pasos distintos) | 3,6 B | 4.096 | No disponible | llama3.2 | No disponible en la información proporcionada |

La comparación con alternativas de la misma categoría (agentes WebShop) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.248), no el modelo final del experimento; su rendimiento puede mejorar o degradarse en pasos posteriores.
- El entrenamiento se limita a WebShop en inglés; el comportamiento fuera de ese dominio no está evaluado y probablemente degrade las capacidades generales del modelo base.
- Riesgo de alucinación en la predicción de observaciones del entorno, especialmente en las transiciones generadas por el propio modelo sin memoria.
- La evaluación se realizó con 256 episodios y objetivos sintéticos; la varianza estadística de la tasa de éxito (14,8 %) es considerable.
- Licencia llama3.2: uso comercial sujeto a los términos de la licencia de Llama 3.2, incluida la política de uso aceptable de Meta y el requisito de atribución.
- No se publican cuantizaciones oficiales, datos de idiomas ni pipeline declarado en el Hub.
- El repositorio no incluye el estado del optimizador; solo los pesos y la carpeta `resume/` con la configuración.
- Sesgos conocidos: no documentados en la ficha; heredados potencialmente del modelo base y del dataset WebShop.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.2000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de convención de nombres: `HF_UPLOAD.md` en el repositorio del experimento
