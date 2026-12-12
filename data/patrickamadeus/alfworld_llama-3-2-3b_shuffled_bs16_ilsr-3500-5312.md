# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3500.5312

## Resumen

`alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3500.5312` es un fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en ALFWorld, un benchmark de tareas domésticas en entornos TextWorld donde un agente debe completar objetivos mediante comandos en lenguaje natural. No es un modelo de propósito general: es un checkpoint experimental de investigación orientado a agentes que operan en entornos simulados.

El nombre codifica toda la configuración del entrenamiento: benchmark (`alfworld`), modelo base (`Llama-3.2-3B`), variante de datos (`Shuffled`), batch efectivo (`bs16`) y la etapa de entrenamiento (`ILSR.3500.5312`), que indica que los pesos corresponden al paso 3.500 de un schedule de 5.312 pasos, es decir, un snapshot tomado a mitad del entrenamiento. La etapa ILSR combina filas de experiencia experta con filas de reflexión generadas por un modelo Qwen, mezcladas y filtradas.

Su relevancia es acotada pero concreta: demuestra una receta de SFT sobre Llama 3.2 3B que alcanza un 83,6% de éxito en 128 episodios del split *seen* de ALFWorld, un resultado notable para un modelo de 3.600 millones de parámetros. Es útil para quienes investigan agentes basados en LLM, aprendizaje por imitación con datos de reflexión y evaluación en entornos TextWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Descargas | 24 |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.600 millones de parámetros con atención causal estándar. El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con un 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa documentada (`ILSR`) combina 21.335 filas de experiencia experta del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) con 21.147 filas de reflexión generadas por un modelo Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y resultados reales, mezcladas entre estados y filtradas con el modelo base según las referencias D-108, D-128 y D-148 de la model card. En total son 42.482 filas, lo que equivale a 1,32 épocas sobre el schedule de 5.312 pasos. El checkpoint publicado corresponde al paso 3.500, por lo que es un snapshot intermedio y no el modelo final del entrenamiento.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Ejecución de comandos de agente en entornos simulados: navegación, manipulación de objetos, transformación de estados (por ejemplo, calentar, limpiar, cortar).
- Razonamiento multi-paso orientado a objetivos dentro de episodios de hasta 50 pasos.
- Capacidad de reflexión aprendida de las filas de entrenamiento (generación de alternativas y evaluación de resultados).
- Herencia de las capacidades generales de Llama-3.2-3B-Instruct: generación de texto, código básico y matemáticas elementales, aunque no se documentan evaluaciones específicas tras el fine-tune.
- Soporte de tool calling: no disponible de forma explícita en la model card.
- Capacidades multilingües: no disponible; el modelo base soporta varios idiomas, pero el fine-tune se centra en inglés de ALFWorld.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes LLM: el modelo sirve como política de agente para experimentos en ALFWorld, permitiendo reproducir o comparar recetas de SFT con datos de reflexión frente a entrenamientos solo con datos expertos.
- Evaluación de aprendizaje por imitación: útil para estudiar cómo afecta la mezcla de filas expertas y de reflexión al éxito en tareas de manipulación de objetos en TextWorld.
- Baseline para ablaciones: al ser un snapshot intermedio (paso 3.500 de 5.312), permite comparar el efecto de checkpoints tempranos frente al modelo final en métricas de éxito.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones para aumentar datasets de entrenamiento de otros agentes en dominios domésticos simulados.
- Estudio de robustez ante instrucciones ambiguas: ALFWorld exige interpretar objetivos en lenguaje natural y el modelo puede usarse para analizar errores de planificación en entornos con estado parcialmente observable.
- Docencia y demostraciones: por su tamaño (3,6B) y su licencia Llama 3.2, es adecuado para laboratorios y cursos donde se quiere desplegar un agente especializado sin infraestructura grande.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4 | 83,6% de éxito (pesos en el update 3500 de 5312) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 9-10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos, unos 6 GB en total.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB de pesos, unos 4 GB en total.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues concurrentes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para una instancia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16 ajustado y en GPUs de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`. No se publican pesos GGUF en el repo, por lo que habría que convertirlos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3500.5312 | 3,6B | 4.096 | ALFWorld (agente doméstico) | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K | Propósito general, razonamiento | MIT | Hugging Face |

La comparación directa con estos modelos no es del todo justa: el fine-tune de patrickamadeus está especializado en ALFWorld y no se han publicado métricas de propósito general, mientras que los alternativos son modelos de instrucciones generalistas. La ventaja del modelo especializado es su tasa de éxito del 83,6% en ALFWorld *seen*; su desventaja es la falta de evaluación fuera de ese dominio y su condición de snapshot intermedio.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.312), no el modelo final del entrenamiento; el rendimiento puede no representar el mejor resultado del schedule.
- El fine-tune está orientado exclusivamente a ALFWorld; fuera de ese dominio su comportamiento no está evaluado y puede degradarse respecto al modelo base.
- No se han publicado evaluaciones de sesgos, alucinación ni robustez.
- Los idiomas soportados no están documentados; el entrenamiento usa datos en inglés de ALFWorld.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la Llama 3.2 Community License antes de desplegarlo en producción.
- El modelo se distribuye solo con pesos en safetensors; no hay GGUF ni cuantizaciones publicadas, lo que añade trabajo de conversión para despliegues en llama.cpp u Ollama.
- Al ser un modelo de 3,6B parámetros, su capacidad de razonamiento general y de código es limitada en comparación con modelos de mayor tamaño.
- El uso de datos de reflexión generados por otro modelo (Qwen3.8-27B-FP8) introduce dependencia de la calidad y los sesgos de ese generador.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3500.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencia experta: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (benchmark): no disponible en la información proporcionada
- Repositorio verl-agent (evaluación): no disponible en la información proporcionada
