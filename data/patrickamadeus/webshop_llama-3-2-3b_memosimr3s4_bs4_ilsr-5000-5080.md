# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5000.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5000.5080 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en WebShop, un entorno de compras online simulado donde un agente debe navegar por un catálogo, buscar productos y completar objetivos de compra expresados en lenguaje natural. No se trata de un modelo de propósito general, sino de un checkpoint de investigación orientado a agentes que operan en entornos interactivos.

El nombre del repositorio codifica toda la configuración del entrenamiento: benchmark (webshop), modelo base (Llama-3.2-3B), brazo experimental (MemoSimR3S4), batch efectivo (4 filas por paso) y etapa de entrenamiento (ILSR, paso 5.000 de un calendario de 5.080). Este checkpoint concreto es una instantánea tomada al 98% del entrenamiento, no el modelo final, y se distribuye únicamente con los pesos, sin estado del optimizador.

La relevancia del modelo es acotada: con 21 descargas y ningún like, es un artefacto de reproducibilidad de un proyecto de investigación sobre "experiencia imaginada" (imagined-experience) en agentes. Resulta útil para quien quiera replicar o auditar los experimentos de ese repositorio, pero no está pensado como modelo listo para producción. La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer denso con 3.212.749.824 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino completo del Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no confirmado en la información disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del base Llama 3.2, sin confirmar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Benchmark objetivo | WebShop |
| Paso del checkpoint | 5.000 de 5.080 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer denso decoder-only con 3.212.749.824 parámetros. Sobre esa base se aplica un ajuste fino completo (no LoRA) mediante LlamaFactory SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits y longitud máxima de 4.096 tokens. El entrenamiento se ejecutó con semilla 0 y un batch efectivo de 4 filas por paso, lo que da un total de 5.080 actualizaciones del optimizador.

Los datos de la etapa ILSR combinan dos fuentes mezcladas y barajadas: 15.678 filas expertas publicadas en el dataset Early Experience de osunlp (webshop/expert_sft.jsonl) y 4.641 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados del world model MemoSim r3, con reglas de dominio S4 y filtradas con el modelo base. En total son 20.319 filas, lo que equivale a 0,98 épocas sobre ese conjunto. El checkpoint publicado corresponde al paso 5.000 de 5.080, es decir, una instantánea a punto de finalizar el calendario. La innovación metodológica no está en la arquitectura (idéntica al base) sino en el pipeline de generación de datos de reflexión y en el uso de un world model para producir trayectorias de entrenamiento en el entorno WebShop.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en WebShop: interpretar objetivos de compra, generar acciones de búsqueda y navegación, y seleccionar productos.
- Razonamiento multi-paso dentro del entorno de compras (búsqueda, filtrado, comparación, selección).
- Formato de acciones compatible con el protocolo de WebShop (comandos de búsqueda y clic).
- Capacidad de reflexión entrenada mediante filas sintéticas, orientada a corregir trayectorias fallidas.
- Soporte de tool calling y function calling: no confirmado en la información disponible (el base lo soporta, pero el ajuste no lo garantiza).
- Capacidades multilingües: no confirmadas para este checkpoint.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra online: el modelo sirve como política entrenada para WebShop, permitiendo reproducir los resultados reportados (éxito 42,6 y score 62,3) en el mismo protocolo de evaluación de 256 episodios.
- Reproducibilidad de experimentos: al incluir en el repo la configuración exacta, hashes de dataset y commit de git, se puede auditar el entrenamiento y comparar contra otros brazos del proyecto imagined-experience.
- Baseline para ajustes posteriores: sirve como punto de partida para experimentos de SFT o RL sobre WebShop, dado que es un full fine-tune del Instruct con receta documentada.
- Estudio de datos sintéticos de reflexión: permite analizar el efecto de las 4.641 filas de reflexión generadas por Qwen3.8-27B-FP8 frente a entrenar solo con filas expertas.
- Evaluación de world models en entornos interactivos: útil para validar si el uso de MemoSim r3 como generador de trayectorias mejora la política final.
- Demostración de agentes en entornos simulados: se puede desplegar en un sandbox de WebShop para mostrar navegación y selección de productos con objetivos sintéticos, sin riesgo de compras reales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, 15 pasos, temperatura 0,4) | Success rate | 42,6 |
| WebShop (mismo protocolo) | Score | 62,3 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3,21B × 2 bytes), más overhead de activaciones y caché KV; en la práctica unos 8-10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, unos 2 GB, aunque no se distribuyen versiones GGUF oficiales.
- GPU recomendadas: A100 o H100 para evaluación a gran escala con batch alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16, y en 4-6 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF), y Transformers con carga estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3,21B | 4.096 (entrenamiento) | WebShop, agente de compras | llama3.2 | Hugging Face, 21 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (nativo) | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos WebShop de osunlp (Early Experience) | variable | no disponible | WebShop | no disponible | Hugging Face / GitHub |

La comparación con alternativas especializadas en WebShop no puede completarse con datos numéricos porque la información proporcionada no incluye resultados de otros modelos bajo el mismo protocolo de evaluación.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 5.000 de 5.080), no el modelo final del entrenamiento; puede rendir ligeramente por debajo del modelo terminado.
- Especializado exclusivamente en WebShop: su rendimiento fuera de ese entorno no está evaluado y probablemente degrade las capacidades generales del Instruct.
- No se distribuye estado del optimizador, por lo que no se puede reanudar el entrenamiento exactamente desde este punto solo con los pesos.
- Riesgo de alucinación en la generación de acciones o productos inexistentes dentro del catálogo simulado.
- Sesgos heredados del base Llama 3.2 y de los datos expertos y sintéticos utilizados; no se documenta análisis de sesgo.
- Idiomas soportados no confirmados para este ajuste; el entrenamiento se realizó sobre datos en inglés de WebShop.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue.
- Sin pipeline declarado, sin likes y con muy pocas descargas: no hay evidencia de uso en producción ni validación comunitaria.
- El protocolo de evaluación usa objetivos sintéticos y temperatura 0,4; los resultados pueden no transferir a tráfico real.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.5000.5080
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Documentación de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
