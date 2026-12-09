# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1500.5297 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo está especializado en la tarea WebShop, un entorno de compras online en el que un agente debe navegar por un catálogo, buscar productos y completar objetivos sintéticos de compra. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre entrenamiento con memoria y reflexión (SRmemo).

El checkpoint corresponde al paso 1.500 de una planificación de 5.297 pasos, es decir, aproximadamente 0,28 épocas sobre un conjunto de 21.185 filas. El entrenamiento combina 15.678 filas expertas del dataset Early Experience de WebShop con 5.507 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct a partir de resultados de un mundo simulado (Qwen3.8-27B). Los pesos se publican sin el estado del optimizador, y el repositorio incluye un directorio `resume/` con la configuración exacta, los hashes del dataset y el commit de git.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 30 descargas y 0 likes, orientado a reproducir un experimento concreto de ajuste fino para agentes en entornos de compra. No debe confundirse con un modelo listo para producción ni con una versión instruct generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 (3,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base es mayor, pero no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3,2 mil millones de parámetros, un transformer decoder-only con atención estándar. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory SFT, con tasa de aprendizaje 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El conjunto de entrenamiento de la etapa 1 combina 15.678 filas expertas del dataset Early Experience de WebShop (osunlp/early-experience, webshop/expert_sft.jsonl) con 5.507 filas de reflexión escritas por el Llama-3.2-3B-Instruct base a partir de resultados de MemoSim r2, usando un modelo del mundo Qwen3.8-27B. Las filas se mezclan y se remuestrean y filtran según el criterio SRreal (decisión D-108 del proyecto). El batch efectivo es de 4 filas por paso, y el checkpoint publicado corresponde al paso 1.500 de 5.297, es decir, un 28% de una época. No se documenta uso de RLHF ni DPO en la información disponible.

La innovación metodológica del experimento es el uso de filas de reflexión generadas por el propio modelo base para complementar las trayectorias expertas, dentro de un esquema de memoria (SRmemo) aplicado a un agente de compras. El nombre del modelo codifica la etapa, el batch, la etiqueta y el estado del schedule, de modo que un bloque con dos números iguales indicaría una etapa finalizada; aquí los números difieren (1.500 frente a 5.297), lo que confirma que es una instantánea intermedia.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama-3.2-3B-Instruct.
- Navegación de entornos WebShop: búsqueda de productos, selección de opciones y ejecución de acciones de compra orientadas a un objetivo.
- Razonamiento multi-paso en entornos de agente con observaciones y acciones secuenciales.
- Aprendizaje a partir de filas de reflexión: el entrenamiento incluye trayectorias con reflexión generada por el modelo base.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (el modelo base lo soporta, pero no se documenta para este ajuste).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra: reproducción del experimento SRmemo sobre WebShop para estudiar el efecto de las filas de reflexión en el éxito de la tarea. El checkpoint intermedio permite analizar la curva de aprendizaje en el paso 1.500.
- Evaluación de ajuste fino con LlamaFactory: servir como referencia de configuración (lr 1e-5, bf16, AdamW 8-bit, max length 4.096) para experimentos similares de SFT completo sobre Llama-3.2-3B.
- Estudio de checkpoints intermedios: comparar el rendimiento en el paso 1.500 (éxito 9,0; score 45,8) con el de etapas posteriores del mismo schedule para analizar la dinámica de entrenamiento.
- Generación de datos sintéticos de reflexión: reutilizar el pipeline que produjo las 5.507 filas de reflexión a partir de un modelo del mundo para otros entornos de agente.
- Docencia y divulgación: ejemplo práctico de nomenclatura de experimentos, provenance y reproducibilidad (directorio `resume/` con hashes y commit).
- Baseline para comparativas de agentes en WebShop: punto de partida para medir mejoras de otras técnicas de memoria o reflexión sobre el mismo entorno y protocolo de evaluación.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) | Checkpoint paso 1.500 de 5.297 | Éxito 9,0; score 45,8 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,2 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB para pesos; en 4 bits, alrededor de 1,6 GB. Los tipos de cuantización concretos no están documentados.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB en cuantizaciones de 4 bits, siempre que se conviertan los pesos a GGUF.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF; el repositorio solo distribuye safetensors, por lo que la conversión es responsabilidad del usuario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1500.5297 | 3,2 mil millones | 4.096 (entrenamiento) | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 mil millones | 128.000 (modelo base) | Propósito general, instruct | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop del proyecto Early Experience (osunlp) | Variable según configuración | no disponible | Agente WebShop | según el proyecto | Hugging Face / GitHub |

La comparación directa con otros ajustes de WebShop no está disponible en la información proporcionada. El modelo base Llama-3.2-3B-Instruct es el referente inmediato: comparte arquitectura y licencia, pero este checkpoint está especializado y limitado a 4.096 tokens de longitud de entrenamiento.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se ha entrenado el 28% del schedule (paso 1.500 de 5.297), por lo que su rendimiento no representa el resultado final del experimento.
- Especialización estrecha: está ajustado para WebShop; su rendimiento en tareas generales de texto, código o matemáticas puede degradarse respecto al modelo base.
- Contexto limitado: la longitud máxima de entrenamiento es de 4.096 tokens, inferior a la del modelo base, lo que restringe conversaciones y trayectorias largas.
- Idiomas: no se documentan idiomas soportados; se desconoce el comportamiento multilingüe tras el ajuste.
- Sesgos: no se documentan análisis de sesgo; al heredar el modelo base, puede reproducir sesgos presentes en sus datos.
- Alucinación: no se ha evaluado formalmente en este checkpoint; en entornos de agente, una acción alucinada puede traducirse en fallo de la tarea.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- Reproducibilidad: los pesos se publican sin estado del optimizador; el directorio `resume/` contiene la configuración y los hashes, pero no se garantiza la reproducción exacta sin el entorno de entrenamiento original.
- Madurez: 30 descargas y 0 likes indican un artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.1500.5297
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Documentación de LlamaFactory: no disponible en la información proporcionada
- Paper o blog del experimento: no disponible en la información proporcionada
