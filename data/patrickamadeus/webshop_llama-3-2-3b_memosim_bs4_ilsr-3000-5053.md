# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3000.5053 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea WebShop, un entorno de compra online simulado en el que un agente debe navegar por un catálogo de productos y ejecutar acciones para completar objetivos de compra. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre agentes y experiencia imaginada (MemoSim).

El nombre del repositorio codifica la configuración del entrenamiento: benchmark webshop, modelo base Llama-3.2-3B, brazo experimental MemoSim, batch efectivo de 4 filas y una etapa de entrenamiento ILSR que abarca 5.053 pasos, de los cuales este checkpoint corresponde al paso 3.000 (aproximadamente el 59% del total). El modelo se distribuye únicamente con los pesos, sin estado del optimizador, y el repositorio incluye una carpeta resume/ con la configuración exacta, los hashes del dataset y el commit de git.

Con 3.212.749.824 parámetros reales (según los safetensors) y un tamaño de repositorio de 12,9 GB, es un modelo compacto pensado para experimentación en entornos de agente con contexto de hasta 4.096 tokens. Su relevancia es acotada: sirve como artefacto reproducible de un estudio concreto sobre entrenamiento de agentes, no como un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros en su variante Instruct, un transformer decoder-only con atención estándar. El ajuste es completo (no LoRA ni adaptadores), realizado con LlamaFactory SFT en precisión bf16, con optimizador paged AdamW de 8 bits, learning rate de 1e-5, schedule coseno con un 3% de warmup por etapa, semilla 0 y longitud máxima de 4.096 tokens.

El dataset de la etapa ILSR combina 15.678 filas de experto publicadas en osunlp/early-experience (webshop/expert_sft.jsonl) con 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, usando Qwen3.8-27B como modelo del mundo y filtrando con el modelo base (referencias D-108 y D-122 del proyecto). En total son 20.212 filas, lo que equivale a 0,59 épocas sobre el schedule de 5.053 pasos con batch efectivo de 4. El checkpoint publicado corresponde al paso 3.000, por lo que es una instantánea intermedia y no el modelo final del entrenamiento.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: navegación por catálogo, selección de productos y acciones de compra.
- Formato de interacción orientado a episodios multi-paso (hasta 15 pasos por episodio en la evaluación reportada).
- Seguimiento de instrucciones en inglés para objetivos de compra sintéticos.
- No se documentan capacidades de tool calling genérico, visión, audio ni modo de razonamiento extendido más allá de lo que aporta el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve para reproducir y comparar resultados en WebShop con las semillas y configuración documentadas (256 episodios, 1.000 productos, temperatura 0,4).
- Reproducibilidad de experimentos: al incluir resume/ con configuración, hashes de dataset y commit, permite replicar el entrenamiento y auditar la procedencia de los pesos.
- Estudio de métodos de experiencia imaginada: útil para analizar el efecto del brazo MemoSim y de las filas de reflexión sintéticas frente a entrenamiento solo con datos de experto.
- Baseline para ajuste fino de agentes en dominios de comercio electrónico: punto de partida para comparar otras estrategias de SFT o de RL sobre Llama-3.2-3B.
- Evaluación de checkpoints intermedios: al ser una instantánea en el paso 3.000 de 5.053, permite estudiar la curva de aprendizaje y el efecto del número de pasos en el éxito de la tarea.
- Docencia y prototipado en entornos de agente con recursos limitados: un modelo de 3B parámetros se puede ejecutar en una sola GPU consumer para pruebas de pipeline de agente.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Metrica | Resultado |
|---|---|---|---|
| WebShop | 256 episodios, seeds 1000+, 1.000 productos, 15 pasos, temperatura 0,4 | Success | 18,8 |
| WebShop | misma configuración | Score | 34,1 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.096 tokens conviene reservar 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB para pesos; en 4 bits, en torno a 2 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 6 GB o más en cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama si se generan pesos GGUF a partir de los safetensors; el repositorio solo distribuye safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3000.5053 | 3,21B | 4.096 | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (modelo base original) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| osunlp/Early-Experience (datos y modelos de referencia) | no disponible | no disponible | Agentes con experiencia temprana en WebShop | no disponible | Hugging Face |

La comparación directa con el modelo base es la más informativa: este checkpoint reduce el contexto efectivo a 4.096 tokens y especializa el comportamiento en WebShop a costa de capacidades generales. No se dispone de datos de benchmarks comparables con otros modelos especializados en WebShop en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.053), no el modelo final del entrenamiento; su rendimiento puede mejorar con los pesos del paso final.
- El éxito en WebShop es del 18,8%, lo que implica que la mayoría de episodios no se completan correctamente; no es adecuado para uso en producción real de comercio electrónico.
- Entrenado con batch efectivo de 4 y 0,59 épocas, lo que limita la robustez y puede favorecer sobreajuste a la distribución de objetivos sintéticos.
- Longitud de contexto efectiva de 4.096 tokens, muy inferior a la del modelo base original.
- Idiomas soportados no documentados; el entrenamiento se realizó en inglés.
- Riesgo de alucinación inherente a un modelo de 3B parámetros, agravado por la especialización estrecha en una tarea de agente.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- El repositorio no incluye estado del optimizador ni pesos en formatos cuantizados; la conversión a GGUF u otros formatos corre a cargo del usuario.
- Sesgos conocidos: no documentados en la información proporcionada, pero heredados del corpus de Llama 3.2 y de los datos de experto de WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de Llama 3.2: https://www.llama.com/
