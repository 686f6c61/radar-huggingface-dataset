# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.500.5053 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado en el que un agente debe navegar por un catálogo de productos, interpretar objetivos sintéticos y ejecutar acciones de búsqueda y selección hasta completar una compra. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre agentes y aprendizaje por experiencia imaginada.

El checkpoint corresponde al paso 500 de un calendario de 5.053 pasos, es decir, aproximadamente el 10 % de una época sobre 20.212 filas de entrenamiento. El nombre codifica el benchmark (webshop), el modelo base (Llama-3.2-3B), el brazo experimental (MemoSim), el tamaño de batch efectivo (4) y las etapas de entrenamiento (ILSR). Los pesos se distribuyen únicamente en formato safetensors, con 3.212.749.824 parámetros reales, y el repositorio ocupa 12,9 GB.

La relevancia de esta ficha es limitada para producción: se trata de un artefacto de investigación con 28 descargas, sin pipeline declarado y sin datos de benchmarks comparativos más allá de una única evaluación en WebShop. Resulta útil para quien quiera reproducir o auditar el experimento MemoSim, pero no como modelo listo para despliegue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2-3B: no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212 millones de parámetros, y se somete a un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT. La configuración de entrenamiento es: learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. No se menciona RLHF ni DPO en la información disponible.

Los datos de la etapa ILSR combinan 15.678 filas de experto liberadas por el dataset early-experience (osunlp/early-experience, webshop/expert_sft.jsonl) con 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados del brazo MemoSim r2, usando Qwen3.8-27B como modelo del mundo y filtrando con el modelo base según las decisiones D-108 y D-122 del proyecto. En total, 20.212 filas barajadas conjuntamente, con un batch efectivo de 4 filas por paso de optimizador. El checkpoint publicado es una instantánea intermedia: 500 pasos de 5.053, es decir, 0,10 épocas. El estado del optimizador no se publica; solo los pesos. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git.

La innovación metodológica no está en la arquitectura (que es la estándar de Llama 3.2) sino en el procedimiento: el uso de un modelo del mundo (Qwen3.8-27B) para generar filas de reflexión a partir de resultados de interacción, que luego se mezclan con datos de experto para el ajuste fino del agente. Este enfoque se enmarca en el proyecto imagined-experience del autor, con documentación de diseño y decisiones en el repositorio de GitHub.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste fino está orientado a una tarea concreta.
- Ejecución de acciones de agente en el entorno WebShop: búsqueda de productos, navegación por resultados y selección de artículos.
- Interpretación de objetivos sintéticos de compra en lenguaje natural.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos de interacción (configuración de evaluación).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- Capacidades multilingües: no disponibles; el ajuste fino se realiza sobre datos en inglés del benchmark WebShop.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en agentes de compras: el modelo sirve como referencia reproducible para estudiar cómo el ajuste fino con datos de experto más reflexiones sintéticas afecta al comportamiento de un agente en WebShop. Es adecuado porque el checkpoint, la configuración y los hashes están documentados en `resume/`.
- Reproducción de experimentos MemoSim: permite reanudar o auditar el brazo MemoSim del proyecto imagined-experience comparando el paso 500 con checkpoints posteriores del mismo calendario.
- Evaluación de metodologías de datos sintéticos: al mezclar filas de reflexión generadas por un modelo del mundo con filas de experto, el modelo es útil para medir el impacto de esa mezcla en la tasa de éxito de la tarea.
- Baseline para comparativas de agentes: con un resultado conocido (éxito 13,7 y score 28,2 en 256 episodios), sirve como punto de referencia frente a otros brazos experimentales.
- Estudio de generalización limitada: útil para analizar cómo un ajuste fino de solo 0,10 épocas afecta al rendimiento frente al modelo base sin ajustar.
- Docencia y divulgación sobre agentes LLM: el tamaño de 3B y la licencia Llama 3.2 facilitan su uso en entornos académicos para ilustrar pipelines de SFT con datos mixtos.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Metrica | Resultado |
|---|---|---|---|
| WebShop | 256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 | Tasa de éxito | 13,7 |
| WebShop | misma configuración | Score | 28,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se ofrecen resultados del modelo base sin ajustar en la misma configuración, por lo que no es posible calcular la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB de pesos; en 4 bits, alrededor de 1,6 GB. Estas cuantizaciones no se publican en el repositorio, por lo que habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo incluye safetensors, así que la conversión es responsabilidad del usuario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.500.5053 | 3,21B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en esta ficha | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (usado como modelo del mundo en el pipeline) | no disponible | no disponible | Generación de reflexiones | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (agentes especializados en WebShop) no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es la especialización en la tarea y la documentación del experimento, no un salto de capacidad general.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 500 de 5.053 pasos (0,10 épocas), por lo que el rendimiento está lejos del que podría alcanzar el calendario completo.
- Tasa de éxito baja: 13,7 sobre 100 en WebShop indica que el agente falla en la mayoría de episodios; no es adecuado para uso en producción real de compras.
- Especialización estrecha: el ajuste fino se limita al entorno WebShop con objetivos sintéticos y catálogo de 1.000 productos; la transferencia a otros dominios no está documentada.
- Riesgo de alucinación: como todo modelo de la familia Llama, puede generar acciones o referencias a productos inexistentes; en un agente de compras esto se traduce en fallos de episodio.
- Sesgos: no se documentan análisis de sesgo en la información disponible; los datos de experto y las reflexiones sintéticas pueden heredar sesgos de sus generadores.
- Idiomas: no se declaran idiomas soportados; los datos de entrenamiento están en inglés.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración y el estado guardados en la máquina de entrenamiento.
- Sin pipeline declarado ni datos de cuantización: el usuario debe convertir y validar los pesos antes de usarlos con llama.cpp, Ollama o vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience (archivo webshop/expert_sft.jsonl)
- Documentación de diseño y decisiones: report/DESIGN.md, report/DECISIONS.md (D-107, D-108, D-122) y HF_UPLOAD.md dentro del repositorio del proyecto.
