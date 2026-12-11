# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1500.5080

## Resumen

El modelo `webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1500.5080` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. No es un modelo de propósito general, sino un checkpoint intermedio de un experimento de investigación centrado en el benchmark WebShop (compra online simulada), dentro de un proyecto de "experiencia imaginada" (imagined-experience) que combina datos de experto con datos de reflexión generados por un modelo profesor (Qwen3.8-27B-FP8).

El modelo resuelve una tarea muy concreta: el entrenamiento de un agente de lenguaje para navegar entornos de compra online. Con 3.212.749.824 parámetros y una arquitectura transformer decoder-only heredada de Llama 3.2, se trata de un snapshot en el paso 1.500 de un schedule de 5.080 pasos (aproximadamente 0,30 épocas sobre 20.319 filas). Los pesos corresponden solo al estado del modelo; el estado del optimizador se conserva en la máquina de entrenamiento y no se ha subido al repositorio.

Su relevancia es acotada pero clara para la comunidad investigadora: documenta de forma reproducible (con convención de nombres, hashes de dataset y commit de git) un pipeline de SFT con LlamaFactory sobre datos mixtos de experto y reflexión, y publica resultados parciales en WebShop (éxito 11,3, score 38,7). No está pensado para uso comercial ni para despliegue generalista, sino como artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.212.749.824 parámetros. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso (una actualización del optimizador por paso).

Los datos de entrenamiento de la etapa 1 (etiqueta `ILSR`) combinan 15.678 filas de experto publicadas en `osunlp/early-experience` (webshop/expert_sft.jsonl) con 4.641 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r3, usando un modelo del mundo Qwen3.8-27B con reglas de dominio S4 (sin U2, D-126) y filtradas con el modelo base (D-108, D-122). En total, 20.319 filas mezcladas y barajadas. El checkpoint publicado corresponde al paso 1.500 de un schedule de 5.080 pasos, es decir, 0,30 épocas. El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes de dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama 3.2 3B Instruct.
- Navegación de entornos de compra online (WebShop): selección de productos, seguimiento de instrucciones de búsqueda y ejecución de acciones en el entorno simulado.
- Razonamiento multi-paso orientado a tareas de agente, derivado del entrenamiento con filas de reflexión.
- Seguimiento de instrucciones conversacionales (capacidad heredada del Instruct base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en agentes de compra online: el modelo sirve como referencia reproducible para estudiar cómo los datos de reflexión sintética (generados por un modelo profesor) afectan al rendimiento en WebShop, comparando con el modelo base y con otras variantes del mismo proyecto.
- Reproducción de experimentos de SFT: gracias a la convención de nombres y a los metadatos de `resume/`, un investigador puede reconstruir el pipeline exacto de LlamaFactory y verificar los resultados publicados.
- Estudio de checkpoints intermedios: al ser un snapshot en el paso 1.500 de 5.080, permite analizar la evolución del aprendizaje a mitad de schedule y comparar con el checkpoint final.
- Evaluación de metodologías de "experiencia imaginada": el modelo es un artefacto del brazo MemoSimR3S4 y sirve para contrastar hipótesis sobre el uso de datos de reflexión filtrados.
- Baseline para experimentos de dominio específico: puede utilizarse como punto de partida para ajustes posteriores en tareas de agente con entornos simulados similares.
- Docencia y formación: ejemplo práctico y documentado de full fine-tune de un modelo de 3B con LlamaFactory, útil en cursos de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

Resultados publicados en la model card para WebShop (256 episodios, validación de verl-agent con semillas 1000+, 1.000 productos y objetivos sintéticos, 15 pasos, temperatura 0,4):

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop | Success rate | 11,3 |
| WebShop | Score | 38,7 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se dispone de comparaciones numéricas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 3,2B parámetros en bf16, se requieren aproximadamente 6,5 GB solo para los pesos, más memoria para el contexto y el runtime; en cuantización de 8 bits, alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB. Estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100 y H100 para despliegues de mayor throughput.
- Despliegue: no se especifican opciones en la model card. Por formato safetensors y arquitectura Llama, es compatible con vLLM, TGI y llama.cpp (previa conversión a GGUF), así como con Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3,21B | no disponible | llama3.2 | Hugging Face (23 descargas) | Checkpoint intermedio de investigación; WebShop success 11,3, score 38,7 |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en esta ficha | llama3.2 | Hugging Face (ampliamente disponible) | Modelo base sin ajuste en WebShop; referencia de partida |
| Qwen3.8-27B-FP8 | 27B (aprox.) | no disponible | no disponible | Uso interno en el pipeline del autor | Modelo profesor que genera las filas de reflexión; no es un comparable directo de inferencia |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.080), no un modelo final entrenado; su rendimiento puede ser inferior al del checkpoint completo del mismo experimento.
- El rendimiento en WebShop es modesto (success 11,3 sobre 256 episodios), lo que sugiere capacidad limitada para tareas de agente complejas.
- El modelo está especializado en un dominio muy concreto (compra online simulada); su uso fuera de ese dominio no está validado.
- Riesgo de alucinación inherente a los modelos de lenguaje de 3B, especialmente en tareas de razonamiento multi-paso.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de seguridad en la información disponible.
- La licencia llama3.2 impone restricciones de uso comercial; es necesario revisar los términos de la licencia de Llama 3.2 antes de cualquier uso en producción.
- El estado del optimizador no está incluido en el repositorio, por lo que la reanudación exacta del entrenamiento requiere acceso a la máquina original o a los artefactos de `resume/`.
- No se especifican opciones de cuantización ni formatos GGUF publicados; la conversión a otros formatos corre a cargo del usuario.
- El modelo tiene muy poca tracción (23 descargas, 0 likes) y no ha pasado por una revisión comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1500.5080
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
