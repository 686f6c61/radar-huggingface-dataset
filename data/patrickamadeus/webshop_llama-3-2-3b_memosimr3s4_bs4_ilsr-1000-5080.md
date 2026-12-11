# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1000.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1000.5080 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus dentro del proyecto imagined-experience. El modelo está especializado en la tarea WebShop, un entorno de compra online simulado donde un agente debe navegar por un catálogo de productos y completar objetivos de compra expresados en lenguaje natural. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un entrenamiento orientado a agentes que interactúan con entornos web.

El checkpoint subido corresponde al paso 1.000 de un schedule de 5.080 pasos, lo que equivale a 0,20 épocas sobre un conjunto de 20.319 filas. El entrenamiento combina 15.678 filas expertas del dataset Early Experience de WebShop (osunlp) con 4.641 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados del mundo MemoSim. La nomenclatura del repositorio codifica el benchmark, el modelo base, el brazo experimental (MemoSimR3S4), el batch efectivo y el estado del checkpoint.

Su relevancia es acotada: se trata de un artefacto de investigación con 25 descargas y sin likes, pensado para reproducir un experimento concreto de aprendizaje por imitación y reflexión en entornos de agente. No está pensado para uso general ni para producción fuera del contexto WebShop. La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con 3.212.749.824 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128.000 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16, admite cuantizaciones estándar (GGUF, AWQ, GPTQ) por conversión externa |
| Idiomas soportados | no disponibles (heredados de Llama 3.2, oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE. El ajuste es un full fine-tune (no LoRA) realizado con LlamaFactory en SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso, y un paso equivale a una actualización del optimizador.

El dataset de la etapa ILSR combina 15.678 filas expertas del split Early Experience de WebShop (osunlp/early-experience, fichero webshop/expert_sft.jsonl) con 4.641 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados del mundo MemoSim (r2 más reglas de dominio S4, sin U2, D-126), filtradas con el modelo base (D-108, D-122). Las filas se mezclan y barajan. El checkpoint subido es un snapshot en el paso 1.000 de 5.080, es decir, 0,20 épocas sobre las 20.319 filas. El estado del optimizador no se incluye en el repositorio; solo los pesos.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de agente en entornos web simulados.
- Navegación e interacción en WebShop: búsqueda de productos, selección de atributos y finalización de compras según objetivos en lenguaje natural.
- Aprendizaje por imitación de trayectorias expertas combinado con datos de reflexión sintéticos.
- Hereda las capacidades generales de Llama 3.2 3B Instruct (generación, código básico, matemáticas simples, multilingüismo limitado), aunque el ajuste está fuertemente sesgado hacia la tarea WebShop.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base lo soporta parcialmente, pero el ajuste no lo especifica.
- Modo thinking o vision: no disponible.

## Casos de uso

- Investigación en agentes web: reproducir el experimento MemoSimR3S4 evaluando la política del agente en WebShop con 256 episodios y semillas 1000+, tal como describe la model card.
- Estudio de aprendizaje por imitación con datos de reflexión: comparar el efecto de mezclar filas expertas con reflexiones sintéticas de Qwen3.8-27B sobre el rendimiento en la tarea.
- Baseline para ajustes posteriores: servir como punto de partida para continuar el entrenamiento hasta los 5.080 pasos o para experimentar con otras mezclas de datos.
- Evaluación de checkpoints intermedios: analizar cómo evoluciona la política del agente entre el paso 1.000 y el final del schedule.
- Reproducibilidad de experimentos: el directorio resume/ contiene la configuración exacta, hashes de dataset y commit de git, lo que permite replicar el entrenamiento.
- Docencia o demostración de entornos de agente: ilustrar cómo un modelo de 3B parámetros puede especializarse en una tarea de interacción estructurada con recompensa medible.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temperatura 0.4) | Success rate | 7,4 |
| WebShop (256 episodios, 15 pasos, temperatura 0.4) | Score | 37,8 |

Los resultados corresponden a los pesos en la actualización 1.000 de 5.080. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 8-10 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantización 8 bits: unos 3,5-4 GB; en 4 bits: unos 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para evaluación a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), transformers con accelerate.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3,21 B | 4.096 (entrenamiento) | WebShop, agente | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| osunlp/early-experience (checkpoints WebShop) | variable | no disponible | WebShop, agente | no disponible | Hugging Face |

La comparación con otros ajustes específicos de WebShop no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se ha entrenado 0,20 épocas; el rendimiento está lejos del óptimo del schedule completo.
- Especialización estrecha: el ajuste está orientado a WebShop y puede degradar capacidades generales del modelo base fuera de esa tarea.
- Success rate de 7,4 sobre 100 es bajo en términos absolutos; el modelo no es fiable como agente de compra autónomo.
- Riesgo de alucinación: heredado del modelo base, especialmente en la generación de acciones o atributos de producto inexistentes.
- Idiomas: no documentados; el entrenamiento se realizó presumiblemente en inglés (WebShop), por lo que el rendimiento en castellano no está garantizado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de cualquier despliegue.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de resume/.
- Sin datos de sesgos, evaluación de seguridad ni pruebas de robustez publicadas.
- El nombre del modelo incluye referencias a componentes (Qwen3.8-27B-FP8, MemoSim) que no están documentados en detalle en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1000.5080
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de Llama 3.2: https://www.llama.com/
