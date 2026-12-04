# patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.50.176

## Resumen

textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.50.176 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo generalista nuevo, sino de un checkpoint intermedio de un experimento de investigación sobre el benchmark TextCraft, un entorno de texto donde un agente debe fabricar objetos combinando recursos mediante pasos encadenados. El modelo se entrena para resolver tareas de planificación multi-paso en ese dominio concreto.

El checkpoint corresponde al paso 50 de un schedule de 176 pasos de la primera etapa de entrenamiento (denominada ILSR), con un batch efectivo de 32 filas por actualización. La etapa combina 2.992 trayectorias expertas liberadas del dataset osunlp/early-experience (textcraft/expert_sft.jsonl) con 2.631 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base, cuyos resultados fueron predichos por un componente llamado MemoSim y filtrados con el modelo base. Al ser un snapshot intermedio, los pesos no representan un modelo terminado sino un punto de control del proceso de entrenamiento.

La relevancia es fundamentalmente investigadora: el modelo forma parte del repositorio imagined-experience (rama repro/srreal) y sirve para estudiar técnicas de aprendizaje a partir de experiencia simulada y reflexión en entornos agénticos de texto. Con 3.606.752.256 parámetros reales y un tamaño de repositorio de 7,2 GB, hereda la arquitectura y licencia de Llama 3.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada de meta-llama/Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base no se detalla en la información disponible) |
| Tipos de cuantización | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only de 3,6 mil millones de parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, schedule cosine con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. No se aplicaron etapas de RLHF ni DPO según la información disponible; el proceso es supervisado sobre datos de trayectorias y reflexión.

La etapa 1 (ILSR) mezcla y baraja dos fuentes de datos: 2.992 trayectorias expertas del dataset osunlp/early-experience (textcraft/expert_sft.jsonl) y 2.631 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de alternativas generadas por el propio modelo base. Los resultados de esas alternativas fueron predichos por MemoSim a partir de memoria, sin rewind, y filtrados con el modelo base. El total son 5.623 filas, lo que equivale a 0,28 épocas en el paso 50 de 176. El checkpoint publicado es un snapshot intermedio: el estado del optimizador permanece en la máquina de entrenamiento y el directorio `resume/` del repo contiene la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento encadenado en el dominio del benchmark TextCraft (planificación de pasos para fabricar objetos a partir de recursos).
- Resolución de tareas agénticas de múltiples pasos con un horizonte de hasta 20 rondas por episodio, según la configuración de evaluación.
- Aprendizaje de experiencia simulada: el entrenamiento incorpora reflexiones con resultados predichos por MemoSim, orientado a mejorar la toma de decisiones sin recompensa real.
- No hay evidencia en la información disponible de soporte específico de tool calling o function calling más allá de lo que herede del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking mode, visión, audio) en este checkpoint.

## Casos de uso

- Investigación en aprendizaje agéntico: el modelo sirve como punto de control para reproducir y analizar el efecto de la experiencia simulada (MemoSim) en tareas de planificación de texto, integrándose en el repositorio imagined-experience.
- Evaluación de checkpoints intermedios: permite comparar el rendimiento en el paso 50 frente a otros pasos del schedule de 176, útil para estudiar dinámicas de entrenamiento y curvas de éxito.
- Benchmarking de entornos TextCraft: se puede usar para medir la tasa de éxito en los 170 objetivos sin trayectoria liberada, con 20 rondas y temperatura 0,4, replicando la configuración D-86.
- Generación de datos sintéticos de reflexión: dado que el pipeline usó reflexiones generadas por otro modelo, este checkpoint puede emplearse para estudiar la calidad de esas filas y su filtrado.
- Estudio de ajuste fino completo en modelos pequeños: con 3,6 mil millones de parámetros y bf16, es un caso práctico para analizar el coste y los resultados del full fine-tune frente a LoRA en tareas de razonamiento.
- Docencia y experimentación en entornos controlados: su tamaño moderado permite desplegarlo en infraestructura de laboratorio para prácticas sobre agentes de texto y planificación.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria liberada) | 1 episodio por objetivo, 20 rondas, temperatura 0,4 (D-86), pesos en la actualización 50 de 176 | 36,5 de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2 GB, aunque no se publican variantes cuantizadas en el repo.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o GPUs con 16-24 GB para inferencia cómoda en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 para contextos cortos, y en 4-6 GB si se cuantiza (requiere convertir los pesos, no publicados en GGUF).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; al ser safetensors de Llama, es compatible con el ecosistema estándar de Hugging Face Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.50.176 | 3,6 B | 4.096 (entrenamiento) | 36,5 de éxito en TextCraft (170 objetivos) | llama3.2 | Hugging Face, 23 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | no disponible en esta ficha | no disponible | llama3.2 | Hugging Face, modelo base |
| Qwen3.8-27B-FP8 (usado para generar reflexiones) | 27 B (aproximado por el nombre) | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas del mismo benchmark no está disponible; el único dato de rendimiento publicado es el 36,5 de éxito en TextCraft para este checkpoint.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 50 de 176): no es un modelo terminado y su rendimiento puede no reflejar el del schedule completo.
- El estado del optimizador no está incluido; reanudar el entrenamiento requiere el directorio `resume/` del repo de GitHub.
- El entrenamiento se limita al dominio TextCraft; el rendimiento en tareas generales de lenguaje no está documentado y puede degradarse respecto al modelo base.
- No se han publicado evaluaciones de sesgos, alucinación o robustez para este checkpoint.
- Idiomas soportados no documentados; se desconoce el impacto del ajuste fino en capacidades multilingües.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de cualquier despliegue en producción.
- El uso previsto es la investigación; no hay evidencia de validación para aplicaciones en producción.
- La información sobre cuantizaciones y formatos alternativos no está disponible; habría que generarlos a partir de los safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.50.176
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal; archivos report/DESIGN.md, report/DECISIONS.md, HF_UPLOAD.md)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: osunlp/early-experience (textcraft/expert_sft.jsonl), referenciado en la model card; no se proporciona URL directa en la información disponible.
