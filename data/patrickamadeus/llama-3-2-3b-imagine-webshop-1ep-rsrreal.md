# patrickamadeus/Llama-3.2-3B-imagine-webshop-1ep-rsrreal

## Resumen

El modelo `Llama-3.2-3B-imagine-webshop-1ep-rsrreal` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario de Hugging Face `patrickamadeus`. No se trata de un modelo de propósito general, sino de un checkpoint experimental especializado en la tarea WebShop (compra online simulada), entrenado con una única época sobre datos expertos y filas de auto-reflexión generadas por el propio Llama-3.2-3B. El objetivo es estudiar si el auto-refinamiento con reflexiones sintéticas mejora la capacidad de un agente pequeño para completar objetivos de compra en un entorno web.

La relevancia de este checkpoint es acotada: es material de investigación reproducible (semilla 0, hiperparámetros documentados, nombre codificado con el esquema de entrenamiento) más que un modelo listo para producción. Con 3.212.749.824 parámetros y una ventana de entrenamiento de 4.096 tokens, hereda la arquitectura transformer decoder-only de Llama 3.2 y la licencia `llama3.2`. El autor reporta una tasa de éxito del 34,2 % en el conjunto estándar de WebShop y del 30,8 % en un conjunto limpio sin solapamiento con las tareas de entrenamiento.

La ficha se basa únicamente en la información pública disponible en Hugging Face y en la model card del autor; los datos no documentados se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct; la model card no los detalla) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.212.749.824 parámetros con atención causal estándar. El ajuste se realizó con LlamaFactory en modalidad SFT de ajuste completo, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 4 filas por paso de optimizador.

La etapa documentada es `ILSR.5474.5474`: 5.474 pasos, equivalentes a 1,00 época sobre 21.894 filas, mezclando filas expertas liberadas de WebShop con filas de reflexión escritas por el propio Llama-3.2-3B (prompt B.1 del paper de referencia). La variante `SRreal` indica self-reflection con reflexiones generadas por el propio modelo, frente a alternativas con reflexiones de un modelo mayor o sintéticas. No se documentan etapas de RLHF o DPO posteriores, ni detalles sobre la composición exacta del dataset más allá de esa mezcla.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas WebShop (interpretar instrucciones de compra y seleccionar acciones sobre un catálogo simulado).
- Ejecución de políticas de agente de varios pasos (búsqueda, selección de producto, elección de opciones) dentro del entorno WebShop.
- Auto-reflexión: el modelo fue entrenado con filas de reflexión generadas por sí mismo, orientadas a revisar y corregir decisiones previas.
- Capacidades heredadas de Llama-3.2-3B-Instruct (instrucciones generales, código y multilingüismo básico), aunque el ajuste fino puede haberlas degradado por especialización.
- Soporte de tool calling / function calling: no documentado explícitamente; se hereda del modelo base sin garantía tras el fine-tune.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes web: reproducir el experimento de auto-reflexión sobre WebShop con semilla 0 e hiperparámetros documentados, comparando contra las líneas base del paper (imitación 41,8 %, modelado implícito del mundo 60,2 %, self-reflection 52,7 %).
- Evaluación de generalización: usar el conjunto limpio de 500 objetivos sin solapamiento con el entrenamiento para medir sobreajuste y capacidad de generalización del ajuste fino.
- Estudio de currículos de entrenamiento: analizar el efecto de una sola época sobre 21.894 filas mezclando datos expertos y reflexiones propias.
- Prototipado de asistentes de compra en entornos simulados: el modelo puede integrarse en un bucle de agente que consulte un catálogo estructurado y emita acciones de selección.
- Baseline para comparativas de métodos de auto-mejora: sirve como referencia `SRreal` frente a variantes con reflexiones de modelos mayores.
- Docencia y divulgación: ejemplo didáctico de fine-tune completo con LlamaFactory, nombre de checkpoint codificado y métricas con intervalos de confianza.

## Benchmarks y rendimiento

Resultados reportados por el autor en WebShop (tasa de éxito en %, temperatura 0,4, 15 pasos, intervalo de confianza del 95 %):

| Conjunto de prueba | Tasa de éxito | IC 95 % |
|---|---|---|
| Objetivos estándar 0-499 | 34,2 | 30,0-38,4 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 30,8 | 26,8-35,0 |

Referencia del paper (Early Experience, Table 1, Llama-3.2-3B, WebShop): imitación 41,8, modelado implícito del mundo 60,2, self-reflection 52,7. El checkpoint aquí descrito queda por debajo de esas cifras, lo que el autor no interpreta explícitamente en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 6,5-7 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 3,5-4 GB; en 4 bits, unos 2-2,5 GB (estimaciones a partir del número de parámetros; el autor no publica cifras).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala con vLLM o TGI; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con margen.
- GPU de consumo: cabe en GPUs de 8 GB en cuantización de 4 u 8 bits, y en 12-16 GB en bf16 con contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers; al ser un fine-tune de Llama 3.2, es compatible con las herramientas habituales de la familia.
- Latencia y throughput: no disponibles; dependen del backend, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop (éxito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`SRreal`, 1 época) | 3,21 B | 4.096 | 34,2 % estándar / 30,8 % limpio | llama3.2 | Hugging Face, 44 descargas |
| Llama-3.2-3B-Instruct (base) | 3,21 B | 128 K (según model card de Meta) | No evaluado en la model card | llama3.2 | Hugging Face, ampliamente disponible |
| Referencia del paper: Llama-3.2-3B self-reflection | 3,21 B | no disponible | 52,7 % | llama3.2 | No disponible como checkpoint público en la información consultada |
| Referencia del paper: Llama-3.2-3B modelado implícito del mundo | 3,21 B | no disponible | 60,2 % | llama3.2 | No disponible como checkpoint público en la información consultada |

## Limitaciones y advertencias

- Modelo altamente especializado en WebShop; su rendimiento en tareas generales de conversación, código o matemáticas puede haberse degradado respecto al modelo base.
- Tasa de éxito inferior a las referencias del paper (34,2 % frente a 52,7 % y 60,2 %), por lo que no debe presentarse como una mejora del estado del arte.
- Riesgo de alucinación en la selección de productos y opciones dentro del entorno simulado, especialmente fuera de la distribución de entrenamiento.
- Evaluación limitada a 500 objetivos por conjunto, con intervalos de confianza amplios (por ejemplo, 26,8-35,0 en el conjunto limpio).
- No se documentan sesgos, idiomas soportados ni evaluación de seguridad; el ajuste fino puede haber alterado el comportamiento del modelo base en estos aspectos.
- Licencia `llama3.2`: el uso comercial está sujeto a la Llama 3.2 Community License, que incluye restricciones (por ejemplo, umbral de usuarios activos mensuales y obligaciones de atribución); conviene revisarla antes de cualquier despliegue en producción.
- Solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales, por lo que la conversión corre a cargo del usuario.
- El nombre del checkpoint codifica el esquema de entrenamiento; interpretarlo mal puede llevar a confundir la etapa `ILSR.5474.5474` (completada) con una instantánea intermedia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-webshop-1ep-rsrreal
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- WebShop (entorno y benchmark): https://webshop-pnlp.github.io/
- Paper de referencia citado en la model card ("Early Experience", Table 1): no disponible en la información proporcionada.
