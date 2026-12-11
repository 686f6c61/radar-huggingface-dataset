# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.500.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.500.5080 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo está especializado en la tarea WebShop (compra online simulada) y forma parte de una línea de experimentos sobre aprendizaje por experiencia imaginada (imagined experience) documentada en el repositorio github.com/patrickamadeus/imagined-experience. El checkpoint publicado corresponde al paso 500 de un total de 5.080 pasos programados, es decir, aproximadamente el 10 % de una época sobre 20.319 filas de entrenamiento.

El interés de esta ficha es acotado y experimental: no se trata de un modelo de propósito general, sino de una instantánea intermedia de un pipeline de investigación sobre agentes que operan en entornos de compra. La model card es explícita al señalar que solo se publican pesos, no el estado del optimizador, y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. Cualquier evaluación debe hacerse con esa condición en mente.

Arquitectónicamente hereda la estructura transformer decoder-only de Llama 3.2 3B Instruct, con 3.212.749.824 parámetros reales según los safetensors y una ventana de contexto de entrenamiento de 4.096 tokens. El modelo base subyacente soporta 128.000 tokens de contexto, pero el ajuste se realizó con longitud máxima de 4.096, por lo que el comportamiento más allá de esa longitud no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; ventana nativa del modelo base 128.000 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se han subido GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso del checkpoint | 500 de 5.080 (0,10 epocas) |
| Tamano de batch efectivo | 4 filas por paso |
| Dataset de entrenamiento | 15.678 filas expertas (osunlp/early-experience webshop/expert_sft.jsonl) + 4.641 filas de reflexion generadas por Qwen3.8-27B-FP8, total 20.319 filas |
| Descargas | 32 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA, no QLoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only con atención causal estándar. El entrenamiento se realizó con LlamaFactory SFT, learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 4 filas por actualización del optimizador.

El dataset combina 15.678 filas expertas liberadas del benchmark WebShop (early experience) con 4.641 filas de reflexión escritas por un modelo Qwen3.8-27B-FP8 que actúa como world model (MemoSim r3, con reglas de dominio S4 y sin U2, decisión D-126), filtradas con el modelo base según las decisiones D-108 y D-122 del proyecto. La etapa 1 mezcla filas expertas y de reflexión de forma aleatoria. La nomenclatura del checkpoint indica que la etapa está inacabada: los números `500.5080` son distintos, por lo que los pesos son una instantánea a mitad de calendario y no un modelo convergido.

La innovación metodológica no está en la arquitectura (que es la de Llama 3.2 sin modificaciones) sino en el pipeline de datos: el uso de un world model de mayor tamaño para generar filas de reflexión sobre resultados de un modelo simulado, combinado con reglas de dominio y filtrado por el modelo base. No se menciona decodificación especulativa, atención lineal ni otras modificaciones arquitectónicas.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste está orientado a la tarea WebShop.
- Ejecución de episodios de compra online simulada: selección de productos, navegación por categorías y finalización de compra dentro del entorno WebShop.
- Aprendizaje por imitación de trayectorias expertas y de filas de reflexión generadas por un world model.
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card; se hereda potencialmente del modelo base, pero no está validado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: sí, en el contexto acotado de WebShop (15 pasos por episodio en la evaluación reportada).
- Capacidades multilingües: no declaradas; el modelo base es multilingüe, pero el ajuste se hizo sobre datos en inglés de WebShop.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como política para el entorno WebShop en experimentos de aprendizaje por experiencia, comparando distintas variantes del pipeline (MemoSimR3S4 frente a otras ramas del repositorio).
- Reproducción de experimentos del proyecto imagined-experience: cargar el checkpoint en el paso 500 permite reproducir la métrica reportada (success 9,4, score 25,5) y contrastarla con checkpoints posteriores o de otras ramas.
- Estudio de la contribución de las filas de reflexión: al ser un ajuste con mezcla de filas expertas y reflexivas, permite ablaciones sobre la proporción y el origen de los datos sintéticos.
- Evaluación de world models como generadores de datos: el modelo es un artefacto para medir si las reflexiones de Qwen3.8-27B-FP8 transferidas a un modelo de 3B mejoran la política en WebShop.
- Baseline para ajustes finos de Llama 3.2 3B en tareas de agente: útil como referencia de partida frente a otros ajustes sobre el mismo modelo base.
- Docencia y divulgación sobre pipelines de SFT con datos sintéticos: el repositorio documenta decisiones, hashes y configuración, lo que facilita explicar el flujo completo de un experimento reproducible.
- No se recomienda su uso en atención al cliente real, generación de código en producción ni otras aplicaciones de propósito general: el ajuste está sesgado hacia un entorno sintético y el checkpoint está inacabado.

## Benchmarks y rendimiento

Evaluación reportada por el autor en WebShop, con 256 episodios extraídos como validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos por episodio y temperatura 0,4:

| Benchmark | Metrica | Valor |
|---|---|---|
| WebShop | Success rate | 9,4 |
| WebShop | Score | 25,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se han publicado comparaciones con otros checkpoints del mismo proyecto en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB. No se han publicado cuantizaciones oficiales, por lo que habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto corto; RTX 4070 o superiores para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en bf16; en 4 bits, en GPUs de 6-8 GB con margen.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque requieren convertir los pesos a GGUF para llama.cpp/Ollama. Al no haber cuantizaciones publicadas, hay que generarlas localmente.
- Latencia y throughput: no disponibles. El autor no reporta mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3,21 B | 4.096 en entrenamiento | WebShop, checkpoint paso 500/5.080 | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/Early-Experience (modelos WebShop) | variable | no disponible | WebShop, aprendizaje por experiencia | no disponible | Hugging Face |
| Qwen3.8-27B-FP8 (world model del pipeline) | 27 B (aproximado) | no disponible | Generación de reflexiones | no disponible | Uso interno en el proyecto |

La comparación más directa es con el modelo base sin ajustar: este checkpoint sacrifica generalidad por especialización en WebShop, y su estado intermedio (10 % de la época) implica que no ha convergido. Frente a otros modelos WebShop del ecosistema, la diferencia está en el pipeline de datos sintéticos, no en el tamaño. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint inacabado: los pesos corresponden al paso 500 de 5.080, es decir, el 10 % de una época. No es un modelo convergido ni validado para uso final.
- Especialización estrecha: el ajuste está orientado a WebShop; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Idiomas: el ajuste se hizo sobre datos en inglés de WebShop; no hay evaluación multilingüe.
- Contexto efectivo limitado a 4.096 tokens durante el entrenamiento, aunque el modelo base soporte 128.000.
- Dataset sintético: 4.641 filas de reflexión generadas por un world model (Qwen3.8-27B-FP8) pueden introducir sesgos y errores del generador; el filtrado por el modelo base mitiga pero no elimina este riesgo.
- Riesgo de alucinación: no evaluado en la model card; en un modelo de 3B ajustado con datos sintéticos, el riesgo en tareas fuera de distribución es alto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); conviene revisar los términos completos antes de cualquier despliegue.
- Solo se publican pesos: el estado del optimizador, la configuración exacta y los hashes están en el repositorio de GitHub, no en Hugging Face; la reproducibilidad depende de ese repositorio.
- Sin cuantizaciones oficiales ni pipeline declarado en Hugging Face, lo que complica el despliegue inmediato.
- Sin datos de latencia, throughput ni consumo de memoria publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.500.5080
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Convención de nombres y campos de subida: `HF_UPLOAD.md` en el repositorio anterior
- Documentación de diseño: `report/DESIGN.md` (Amendment 2026-11-30)
- Decisiones del proyecto: `report/DECISIONS.md` (D-107, D-108, D-122, D-126)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto WebShop: osunlp/early-experience (webshop/expert_sft.jsonl)
- Entorno de evaluación: verl-agent (validación WebShop)
