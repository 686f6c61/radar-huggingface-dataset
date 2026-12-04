# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32_ILSRallturns.1160.1160

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32_ILSRallturns.1160.1160 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el entorno de evaluación ScienceWorld, un benchmark de tareas científicas interactivas basado en texto. El modelo forma parte de una línea de experimentación sobre "experiencia temprana" (early experience) e "experiencia imaginada" (imagined experience), en la que se entrena al modelo con trayectorias de experto y reflexiones generadas para mejorar su comportamiento como agente en entornos multi-turno.

El modelo resuelve el problema de adaptar un LLM generalista de 3.200 millones de parámetros a tareas de razonamiento científico paso a paso dentro de ScienceWorld, donde el agente debe ejecutar acciones sobre objetos y recibir observaciones del entorno. Según la model card, alcanza un 75,0 de éxito en el conjunto de test estándar y un 69,1 en partidas no vistas, con una métrica IL de 74,0.

Es relevante ahora porque documenta una receta reproducible de ajuste fino para agentes en entornos científicos, con convenciones de nombrado que codifican cada etapa de entrenamiento, y porque demuestra que un modelo de 3B puede obtener resultados competitivos en ScienceWorld mediante SFT sobre datos de early-experience. La arquitectura subyacente es la de Llama 3.2 (transformer decoder-only), con un contexto de 4.096 tokens usado durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212.749.824 parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 5e-6, schedule coseno con un 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 32 filas por paso, y cada paso corresponde a una actualización del optimizador.

La etapa documentada, ILSRallturns.1160.1160, combina 2.038 trayectorias de experto liberadas con 35.065 filas de reflexión también liberadas, sin modificaciones, lo que suma 37.103 filas y equivale a 1,00 épocas con 1.160 pasos de 1.160. El modelo se inicializó desde Llama-3.2-3B-Instruct. La pérdida se calcula en cada turno del asistente (comportamiento por defecto de LlamaFactory, según la inferencia de los autores a partir de las decisiones D-95, D-97 y D-101). Los datos provienen del dataset osunlp/early-experience. La etiqueta SR indica self-reflection (Early Experience), con filas de experto más filas de reflexión liberadas.

## Capacidades

- Generación de texto y razonamiento paso a paso en entornos interactivos de texto.
- Ejecución de acciones sobre objetos en ScienceWorld: el agente recibe observaciones y emite comandos del entorno.
- Razonamiento multi-turno con memoria del estado del entorno a lo largo de la partida.
- Aprendizaje por imitación de trayectorias de experto (behavior cloning) y de reflexiones generadas.
- Capacidades base heredadas de Llama-3.2-3B-Instruct: generación de texto, respuesta a instrucciones y conocimiento general.
- Soporte de tool calling / function calling: no disponible de forma específica en la información proporcionada (el modelo base lo soporta parcialmente, pero no se documenta aquí).
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en agentes para entornos científicos: el modelo sirve como baseline reproducible para comparar recetas de SFT sobre ScienceWorld, ya que la convención de nombrado codifica batch, etapa y pasos, y la model card referencia el repositorio github.com/patrickamadeus/imagined-experience con RESULTS.md y DECISIONS.md.
- Evaluación de "early experience" e "imagined experience": permite reproducir el brazo SR (self-reflection) con 2.038 trayectorias de experto y 35.065 filas de reflexión, útil para estudiar cómo afecta la composición del dataset al éxito en tareas no vistas (69,1 en partidas no vistas frente a 75,0 en test estándar).
- Agente de resolución de tareas paso a paso: el modelo puede descomponer un objetivo científico en acciones sobre objetos del entorno y reaccionar a las observaciones, adecuado para pipelines de evaluación tipo ScienceWorld.
- Generación de trayectorias sintéticas: al estar entrenado sobre trayectorias de experto y reflexiones, puede emplearse para producir datos de imitación adicionales en entornos de texto similares.
- Estudio de ajuste fino completo en modelos pequeños: con 3.212.749.824 parámetros y full fine-tune, es un caso práctico para analizar el coste y el rendimiento de SFT con LlamaFactory en GPUs de gama alta.
- Base para experimentos de self-reflection: la etiqueta SR y la mezcla ILSRallturns permiten aislar el efecto de las filas de reflexión frente a las de experto en el rendimiento del agente.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScienceWorld (test estándar) | Tasa de éxito | 75,0 |
| ScienceWorld (partidas no vistas) | Tasa de éxito | 69,1 |
| ScienceWorld | IL | 74,0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3.212.749.824 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB para pesos; en 4 bits, alrededor de 1,6 GB (no se publican GGUF oficiales, por lo que habría que convertir los safetensors).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia de producción; RTX 4090 (24 GB) para inferencia cómoda y fine-tuning con técnicas de ahorro de memoria.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y, con cuantización, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4060 Ti.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (requieren conversión a GGUF), así como transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceWorld (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32_ILSRallturns.1160.1160 | 3.212.749.824 | 4.096 tokens (entrenamiento) | 75,0 éxito; 69,1 no vistas; IL 74,0 | llama3.2 | Hugging Face (19 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens (modelo base) | no disponible | llama3.2 | Hugging Face |
| Llama-3.2-1B-Instruct | 1.235 millones aprox. | 128.000 tokens | no disponible | llama3.2 | Hugging Face |

No se dispone de resultados de ScienceWorld para los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento en esa tarea queda como no disponible.

## Limitaciones y advertencias

- El modelo está especializado en ScienceWorld; su rendimiento fuera de ese entorno no está documentado y probablemente sea inferior al del modelo base en tareas generales.
- La longitud de contexto usada en entrenamiento es de 4.096 tokens, muy inferior a los 128.000 tokens del Llama-3.2-3B-Instruct original; las tareas que requieran contexto largo pueden degradarse.
- Riesgo de alucinación: al ser un ajuste fino sobre trayectorias de un entorno concreto, puede generar acciones no válidas o inventar objetos y comandos fuera de la gramática de ScienceWorld.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del modelo base y de los datos osunlp/early-experience.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la política de uso aceptable de Meta) y requisitos de atribución; conviene revisar los términos antes de un uso comercial.
- El modelo tiene 19 descargas y 0 likes, sin pipeline declarado ni idiomas documentados; es un artefacto de investigación, no un modelo listo para producción.
- La model card indica que la pérdida se calcula en cada turno del asistente por inferencia de los autores (D-95, D-97, D-101), no por confirmación directa, lo que introduce incertidumbre sobre la receta exacta.
- El checkpoint está completo (1.160 de 1.160 pasos), pero el nombre incluye la etapa ILSRallturns sin etapas adicionales; no se documentan variantes posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32_ILSRallturns.1160.1160
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio: https://github.com/patrickamadeus/imagined-experience (ramas repro/baseline, report/RESULTS.md, report/DECISIONS.md, HF_UPLOAD.md)
