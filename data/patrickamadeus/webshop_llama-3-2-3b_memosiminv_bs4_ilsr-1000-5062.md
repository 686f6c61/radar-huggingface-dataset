# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1000.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el contexto del repositorio github.com/patrickamadeus/imagined-experience. El modelo está especializado en la tarea WebShop (compra online simulada) y forma parte de un experimento de investigación sobre aprendizaje por experiencia imaginada y simulación de memoria. No es un modelo de propósito general: es un checkpoint intermedio de un entrenamiento supervisado orientado a agentes que operan en entornos de compra.

El checkpoint publicado corresponde al paso 1.000 de un schedule de 5.062 pasos, es decir, aproximadamente 0,20 épocas sobre un conjunto de 20.246 filas. El modelo parte de la arquitectura Llama 3.2 de 3.212.749.824 parámetros (3B) y conserva la ventana de contexto de 4.096 tokens usada durante el entrenamiento. Su relevancia es acotada y experimental: sirve como artefacto reproducible de una investigación concreta, no como un modelo listo para producción general.

La model card es explícita sobre el carácter parcial del checkpoint: los pesos son una instantánea a mitad de schedule y el estado del optimizador no se incluye. Los resultados reportados (12,9 de éxito y 37,1 de score en WebShop sobre 256 episodios) deben interpretarse como una medición de un modelo a medio entrenar, no como el resultado final del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct. El ajuste fino es completo (no LoRA), realizado con LlamaFactory SFT en bf16, con optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento de la etapa 1 (ILSR) combinan 15.678 filas de experto del dataset osunlp/early-experience (webshop/expert_sft.jsonl) con 4.568 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, actuando este último como modelo de mundo. Las alternativas inválidas se representan como la página sin cambios (MEMOSIM_INVALID=unchanged, decisión D-125) y se filtraron con el modelo base (D-108, D-122). El total son 20.246 filas, con batch efectivo de 4 filas por paso de optimizador, lo que da 5.062 pasos por época. El checkpoint publicado es el paso 1.000 (0,20 épocas). No se documenta RLHF ni DPO en la información disponible.

La innovación metodológica del experimento es el uso de experiencia imaginada y memoria simulada (arm MemoSimInv) para generar datos de reflexión, pero el checkpoint en sí no incorpora mecanismos arquitectónicos nuevos: es un Llama 3.2 estándar con pesos ajustados.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: selección de productos, navegación y compra simulada.
- Formato de interacción de agente multi-paso (observación-acción) según el esquema de WebShop.
- Capacidad de seguir instrucciones conversacionales del modelo base, potencialmente degradada por el ajuste específico.
- Soporte de tool calling: no disponible de forma explícita en la model card.
- Capacidades multilingües: no documentadas; se asumen las del modelo base, sin verificación.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como línea base reproducible para comparar variantes del arm MemoSimInv en WebShop, cargando los pesos y ejecutando los 256 episodios de validación con las semillas documentadas.
- Reproducción de experimentos: al incluir `resume/` con la configuración exacta, hashes del dataset y commit de git, permite replicar el entrenamiento y verificar los resultados reportados.
- Estudio de aprendizaje por experiencia imaginada: útil para analizar cómo influyen las filas de reflexión generadas por un modelo de mundo (Qwen3.8-27B-FP8) en el comportamiento del agente.
- Evaluación de checkpoints intermedios: al ser una instantánea a 0,20 épocas, permite estudiar la curva de aprendizaje y el efecto del entrenamiento parcial frente al schedule completo.
- Análisis de filtrado de datos: el pipeline de filtrado con el modelo base (D-108, D-122) puede evaluarse comparando este checkpoint con variantes sin filtro.
- Docencia y experimentación con Llama 3.2: su tamaño de 3B permite ejecutarlo en hardware modesto para demostrar flujos de ajuste fino supervisado en tareas de agente.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| WebShop | Tasa de éxito | 12,9 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4, pesos en update 1000 de 5062 |
| WebShop | Score | 37,1 | Mismas condiciones |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los datos anteriores corresponden a un checkpoint intermedio, no al modelo final del schedule.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3,2B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB. No se han publicado cuantizaciones oficiales del checkpoint.
- GPU recomendadas: A100, H100 o L40S para evaluación a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en bf16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors, por lo que requiere conversión para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1000.5062 | 3,21B | 4.096 | WebShop (agente de compra) | llama3.2 | Hugging Face (25 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Propósito general, instrucciones | Apache 2.0 | Hugging Face (oficial) |
| osunlp/early-experience (datos) | no aplica | no aplica | Dataset de experiencia para agentes | no disponible | Hugging Face |

La comparación relevante es frente al modelo base: este checkpoint sacrifica generalidad y ventana de contexto (4.096 frente a 128.000 del Llama 3.2 original) a cambio de especialización en WebShop. Frente a alternativas de propósito general como Qwen2.5-3B-Instruct, no es directamente comparable porque su dominio es distinto y su entrenamiento está incompleto. No se dispone de benchmarks comunes para establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 5.062, es decir, 0,20 épocas; el rendimiento no representa el del modelo final del experimento.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este repositorio sin el estado guardado en la máquina de entrenamiento.
- Especialización estrecha: el ajuste está orientado a WebShop; el rendimiento en tareas generales de lenguaje puede haberse degradado respecto al modelo base.
- Ventana de contexto reducida a 4.096 tokens durante el entrenamiento, muy inferior a los 128.000 del Llama 3.2 original.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones o descripciones de productos inexistentes; en WebShop el entorno limita parte de este riesgo, pero no lo elimina.
- Sesgos: no documentados en la model card; se heredan los del modelo base y los del dataset de experto y de reflexión.
- Idiomas: no documentados; el entrenamiento se realizó sobre datos en inglés de WebShop, por lo que el rendimiento multilingüe es incierto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); debe revisarse antes de cualquier despliegue productivo.
- Trazabilidad limitada: solo 25 descargas y 0 likes; no hay pipeline declarado ni cuantizaciones publicadas, lo que dificulta su uso fuera del contexto de investigación.
- Fecha de creación anómala (2026-12-06) en los metadatos de Hugging Face; conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1000.5062
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de Llama 3.2: no disponible en la información proporcionada
- Paper o blog del experimento: no disponible en la información proporcionada
