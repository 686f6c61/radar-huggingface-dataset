# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4000.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4000.5080 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en WebShop, un entorno de compras online en el que un agente debe navegar por un catálogo de productos, buscar artículos y completar compras a partir de instrucciones en lenguaje natural. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre agentes y memoria (MemoSimR3S4).

El checkpoint corresponde al paso 4.000 de una planificación de 5.080 pasos de entrenamiento supervisado (SFT), lo que equivale a 0,79 épocas sobre 20.319 filas. El entrenamiento combina 15.678 filas expertas liberadas del dataset Early Experience de osunlp con 4.641 filas de reflexión generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base. El resultado es un modelo de 3.212.749.824 parámetros que hereda la arquitectura transformer de Llama 3.2 y la licencia Llama 3.2.

Su relevancia es acotada: se trata de un artefacto de investigación con 20 descargas y sin likes, cuyo interés principal reside en documentar el proceso de entrenamiento de agentes con datos de reflexión sintéticos en tareas de compra online. No está pensado como modelo de producción generalista, sino como evidencia reproducible de un experimento concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible (heredados del modelo base, principalmente ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | paso 4.000 de 5.080 |
| Batch efectivo | 4 filas por paso |
| Descargas | 20 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2-3B-Instruct, con 3.212.749.824 parámetros. El ajuste es completo (no LoRA ni adaptadores), realizado con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El estado del optimizador no se publica: solo se suben los pesos.

La etapa documentada, etiquetada ILSR.4000.5080, mezcla y baraja 15.678 filas expertas del dataset Early Experience de WebShop (osunlp/early-experience, expert_sft.jsonl) con 4.641 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r3, usando un modelo del mundo Qwen3.8-27B con reglas de dominio S4, sin U2 y con la decisión D-126, filtradas con el modelo base según D-108 y D-122. En total, 20.319 filas, de las que el paso 4.000 representa 0,79 épocas. El nombre del checkpoint sigue una convención que codifica benchmark, modelo, brazo experimental, batch y etapas de entrenamiento; un bloque con dos números iguales indica etapa terminada, y aquí los números difieren, por lo que es una instantánea a mitad de schedule.

## Capacidades

- Generación de texto y razonamiento en el dominio de compras online (WebShop).
- Navegación de catálogos de productos y selección de artículos a partir de instrucciones en lenguaje natural.
- Ejecución de acciones multi-paso dentro de un entorno de agente (búsqueda, selección, compra).
- Aprendizaje por imitación de trayectorias expertas más datos de reflexión sintéticos.
- Herencia de las capacidades generales del modelo base Llama-3.2-3B-Instruct (generación, instrucciones, razonamiento básico).
- Soporte de tool calling y function calling: no documentado específicamente para este checkpoint.
- Capacidades multilingües: no documentadas; se asumen las del modelo base, predominantemente en inglés.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en agentes de compra online: el modelo sirve como política de agente en entornos WebShop para estudiar cómo los datos de reflexión sintéticos afectan a la tasa de éxito en tareas de compra, con una métrica reportada de 41,8 de éxito y 59,3 de puntuación.
- Reproducción de experimentos: al incluir configuración, hashes de dataset y commit en `resume/`, permite replicar el entrenamiento y comparar brazos experimentales (MemoSimR3S4 frente a otras variantes).
- Evaluación de técnicas de memoria y reflexión: útil para medir el impacto de incorporar filas de reflexión generadas por un modelo del mundo (Qwen3.8-27B) en el aprendizaje por imitación de trayectorias expertas.
- Baseline para ajustes finos en dominios de agente: sirve como punto de partida para experimentos con otros entornos de decisión secuencial, dado que el pipeline de LlamaFactory SFT es reproducible.
- Estudio de checkpoints intermedios: al ser una instantánea al 79% del schedule, permite analizar la evolución del rendimiento a lo largo del entrenamiento y detectar cuándo se estabiliza la tasa de éxito.
- Docencia y divulgación: ejemplo concreto de full fine-tune de un modelo de 3B con datos sintéticos y métricas de evaluación en un benchmark de agentes.

## Benchmarks y rendimiento

Evaluación reportada por el autor en WebShop, con 256 episodios muestreados como validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos y temperatura 0,4:

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop | Success | 41,8 |
| WebShop | Score | 59,3 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 8-10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, unos 2 GB, aunque no se publican pesos GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para servir en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 en local.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en 6 GB o más con cuantización de 8 bits, siempre que se generen los pesos cuantizados a partir del safetensors original.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, requiriendo conversión previa a GGUF para las dos últimas; transformers con accelerate para uso directo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3,21B | 4.096 | Agente WebShop | llama3.2 | Hugging Face, 20 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 (modelo base) | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/Early-Experience (referencia de datos) | no disponible | no disponible | Dataset de trayectorias expertas | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (agentes WebShop ajustados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.080, por lo que no representan el modelo final del schedule y su rendimiento puede mejorar con los pasos restantes.
- Especialización estrecha: entrenado exclusivamente con datos de WebShop; su comportamiento fuera de ese dominio no está evaluado y probablemente degrade respecto al modelo base.
- Sesgos: no documentados; hereda los sesgos del modelo base y de los datasets expertos y sintéticos utilizados.
- Riesgo de alucinación: presente, especialmente en la generación de acciones o productos inexistentes dentro del entorno; los datos de reflexión sintéticos pueden introducir errores adicionales.
- Limitación de contexto: 4.096 tokens de longitud máxima de entrenamiento, muy por debajo de los 128.000 tokens del modelo base, lo que restringe conversaciones o trayectorias largas.
- Idiomas: no documentados; el entrenamiento se realizó presumiblemente en inglés, dado el dataset y el benchmark.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Reproducibilidad parcial: el estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- Métricas con varianza: la evaluación se realizó con 256 episodios y temperatura 0,4, lo que implica ruido estadístico considerable en las cifras de éxito y puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4000.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
