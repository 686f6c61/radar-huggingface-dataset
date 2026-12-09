# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1500.1592

## Resumen

scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1500.1592 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la resolución de tareas del entorno ScienceWorld, un benchmark de razonamiento científico interactivo basado en texto en el que un agente debe ejecutar acciones secuenciales para completar experimentos. El nombre del repositorio codifica toda la configuración del entrenamiento: benchmark, modelo base, brazo experimental, tamano de batch efectivo y el punto de control exacto dentro del calendario de entrenamiento.

Se trata de un modelo de 3.606.752.256 parámetros (un transformer decoder-only denso de la familia Llama 3.2) entrenado con SFT mediante LlamaFactory, con learning rate 1e-5, schedule coseno, precisión bf16 y AdamW paginado de 8 bits. El checkpoint publicado corresponde al paso 1.500 de un calendario de 1.592 pasos, es decir, aproximadamente 0,94 épocas sobre 50.937 filas de entrenamiento. Según la model card, alcanza un 74,5 % de éxito en las 200 partidas de test de ScienceWorld de AgentGym a 30 rondas y temperatura 0,4.

Su relevancia es acotada pero clara: es un ejemplo reproducible de ajuste fino orientado a agentes sobre un modelo pequeno, con una convención de nombres que documenta de forma exhaustiva cada etapa del entrenamiento. No es un modelo de propósito general ni un lanzamiento de laboratorio; es un artefacto de investigación centrado en el razonamiento agéntico dentro de un entorno concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin declarar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención causal estándar y 3.606 millones de parámetros. No se modifica la arquitectura del modelo base: el entrenamiento actualiza todos los pesos mediante SFT supervisado con LlamaFactory, learning rate 1e-5, schedule coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de la etapa publicada (ILSR) combinan dos fuentes: 38.119 trayectorias expertas liberadas, con una muestra por estado y las respuestas anteriores reducidas a la acción, más 12.818 filas de reflexión "SR-strong" generadas por Qwen3.8-27B, también con las respuestas previas reducidas a la acción. En total, 50.937 filas barajadas conjuntamente, lo que supone unas 0,94 épocas en 1.592 pasos con batch efectivo de 32 filas. El checkpoint corresponde al paso 1.500, por lo que los pesos son una instantánea a mitad de calendario y no el resultado final de la etapa. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento general heredados de Llama-3.2-3B-Instruct.
- Razonamiento agéntico multi-paso específicamente optimizado para entornos interactivos tipo ScienceWorld: interpretar observaciones, elegir acciones y encadenar pasos hacia un objetivo.
- Ejecución de acciones textuales dentro de un bucle de agente (formato de acción propio del entorno ScienceWorld).
- Capacidad de reflexión sobre trayectorias previas, inducida por las filas de reflexión del dataset de entrenamiento.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; se hereda lo que ofrezca el modelo base.
- Capacidades multilingües: no disponibles declaradas; dependen del modelo base.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en agentes para entornos científicos simulados: el modelo puede integrarse como política de un agente en ScienceWorld para reproducir o comparar resultados de éxito (74,5 % reportado) frente a otras políticas.
- Evaluación de técnicas de ajuste fino sobre modelos pequenos: sirve como referencia reproducible de SFT completo con hiperparámetros y dataset documentados al detalle en el nombre y la model card.
- Generación de trayectorias de demostración: puede utilizarse para producir secuencias de acciones en tareas de laboratorio simulado que luego sirvan como datos de entrenamiento o evaluación para otros agentes.
- Estudio de destilación de reflexión: al haberse entrenado con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B), es útil para analizar cómo un modelo de 3B absorbe razonamiento destilado.
- Prototipado de agentes con contexto limitado: con 4.096 tokens de ventana, encaja en escenarios donde las observaciones y el historial de acciones son cortos, como bucles de decisión paso a paso.
- Despliegue en hardware modesto para experimentación: al ser un modelo de 3B, puede ejecutarse en GPUs de consumo para pruebas de agentes sin infraestructura dedicada.
- Análisis de robustez y generalización: la model card menciona tanto las 200 partidas de test como 139 no vistas, lo que permite estudiar el comportamiento en juegos no vistos durante el entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test) | 30 rondas, temperatura 0,4, pesos en el update 1500/1592 | 74,5 de éxito |
| ScienceWorld (139 partidas no vistas) | no disponible el valor numerico | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7-8 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 7,2 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para bf16; A100, H100 o RTX 4090 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en bf16; en 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se respete la licencia llama3.2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1500.1592 | 3,6B | 4.096 | Agentes en ScienceWorld | llama3.2 | Hugging Face (37 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face |
| Qwen3.8-27B (generador de las filas de reflexión) | 27B (no confirmado) | no disponible | Reflexión y generación | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, más allá del resultado de ScienceWorld del modelo descrito.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de ScienceWorld o de tareas agénticas similares no está evaluado y probablemente sea inferior al del modelo base en tareas generales.
- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 1.592, por lo que no representan el final del calendario de entrenamiento; el autor reporta el resultado con esta instantánea concreta.
- Ventana de contexto de 4.096 tokens: insuficiente para conversaciones o documentos largos; limita el historial de acciones que el agente puede mantener.
- Idiomas no declarados: aunque el modelo base es multilingüe, no hay garantía de calidad en castellano ni en otros idiomas distintos del inglés para las tareas agénticas.
- Riesgo de alucinación: como todo modelo de 3B, puede generar acciones inválidas o inventar observaciones; en un bucle de agente conviene validar las acciones contra el entorno.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset de trayectorias.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de cualquier despliegue en producción.
- Procedencia de los datos: las filas de reflexión provienen de un modelo de terceros (Qwen3.8-27B), cuyas condiciones de uso deben verificarse por separado.
- Sin métricas de robustez, latencia ni throughput publicadas: la evaluación se limita al éxito en ScienceWorld.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1500.1592
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno de evaluación): https://github.com/allenai/scienceworld
- AgentGym (conjunto de benchmarks de agentes): https://github.com/WooooDyy/AgentGym
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
