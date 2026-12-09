# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.796.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.796.2287 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno ScienceWorld, un benchmark de tareas científicas interactivas en el que un agente debe ejecutar acciones textuales para completar experimentos. El entrenamiento se ha realizado mediante aprendizaje por imitación (imitation learning) sobre trayectorias de experto, no mediante preferencias ni RLHF.

El nombre del repositorio codifica la receta de entrenamiento: benchmark scienceworld, modelo Llama-3.2-3B, ARM de tipo IL (imitation learning), batch efectivo de 32 filas y un bloque de etapa IL.796.2287 que indica que los pesos publicados son una instantánea del paso 796 de un schedule de 2.287 pasos, es decir, aproximadamente 0,67 épocas sobre 38.119 filas de experto. Se trata, por tanto, de un checkpoint intermedio, no del modelo al final del entrenamiento.

La relevancia de esta ficha es acotada: no es un modelo de propósito general ni un lanzamiento de laboratorio, sino un artefacto de investigación reproducible dentro de una línea de experimentos sobre agentes en entornos científicos. Su interés principal reside en el resultado reportado (65,0 de éxito en las 200 partidas de test de AgentGym) y en la trazabilidad de la receta de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length); la ventana nativa del modelo base es mayor, pero no se especifica en la informacion disponible |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors, probablemente bf16); cuantizaciones GGUF/AWQ no publicadas por el autor |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluación específica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3,6 mil millones de parámetros, heredado de Llama-3.2-3B-Instruct. El ajuste se realizó con LlamaFactory en modalidad SFT con fine-tune completo (no LoRA), learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son 38.119 trayectorias de experto del entorno ScienceWorld, con una muestra por estado y las respuestas anteriores reducidas a la acción (formato estado → acción). El checkpoint publicado corresponde al paso 796 de un schedule de 2.287 pasos, lo que equivale a 0,67 épocas sobre ese conjunto. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna innovación de decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones textuales para el entorno ScienceWorld: el modelo recibe el estado del juego y emite la acción siguiente.
- Razonamiento de sentido común aplicado a experimentos científicos elementales (medir, mezclar, calentar, observar).
- Seguimiento de instrucciones heredado del modelo base Instruct de Llama 3.2.
- Capacidad de operar como agente de un solo paso dentro de un bucle de interacción con el entorno.
- Soporte de tool calling: no documentado en la información disponible.
- Capacidades multilingües: no evaluadas en esta ficha; el entrenamiento se realizó sobre un entorno en inglés.
- Modo de razonamiento explícito (thinking): no disponible.
- Visión y audio: no soportados.

## Casos de uso

- Evaluación de agentes en entornos científicos: el modelo sirve como política de referencia para comparar estrategias de imitation learning en ScienceWorld, usando su tasa de éxito del 65,0 % como línea base.
- Investigación en aprendizaje por imitación: permite reproducir y extender la receta (batch 32, lr 1e-5, schedule coseno) sobre el mismo conjunto de 38.119 trayectorias.
- Generación de datos sintéticos de acciones: dado un estado del entorno, el modelo puede proponer acciones plausibles para aumentar el conjunto de trayectorias de experto.
- Estudio de checkpoints intermedios: al ser una instantánea del paso 796 de 2.287, es útil para analizar la evolución del rendimiento a lo largo del entrenamiento frente al checkpoint final.
- Agente de un solo paso en pipelines de evaluación tipo AgentGym: se integra como política que consume observaciones textuales y devuelve acciones, con temperatura 0,4 y 30 rondas por partida.
- Docencia y experimentación con fine-tuning completo: al ser un modelo de 3,6 mil millones de parámetros, permite demostrar el flujo completo de SFT con LlamaFactory en hardware de una sola GPU de gama alta.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | 30 rondas, temperatura 0,4, pesos del paso 796 de 2.287 | 65,0 de éxito |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras pruebas de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; cómodo en GPUs con 16 GB o más.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090 y 4080 con bf16, y en GPUs de 12 GB con cuantización de 8 bits.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp tras conversión a GGUF; Ollama requeriría generar el manifiesto a partir de un GGUF propio, ya que el autor no lo publica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6 B | 4.096 en entrenamiento | Agente en ScienceWorld (IL) | llama3.2 | Hugging Face, 38 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | no disponible en esta ficha | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente en ScienceWorld de referencia (p. ej., políticas entrenadas con RL en AgentGym) | variable | variable | Agente en ScienceWorld | variable | no disponible en detalle |

La comparación con alternativas de la misma categoría (políticas para ScienceWorld) no puede completarse con datos verificables en la información disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 796 de 2.287, por lo que no representan el modelo al final del schedule y su rendimiento puede diferir del checkpoint final.
- Especialización estrecha: el modelo está entrenado para emitir acciones en ScienceWorld; su uso fuera de ese entorno degradará con toda probabilidad la calidad de las respuestas.
- Riesgo de alucinación: al ser un fine-tune de un modelo de 3,6 B sobre un dominio cerrado, puede generar acciones no válidas o inventar objetos y comandos del entorno.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base Llama 3.2, sin evaluación específica.
- Idiomas: el entrenamiento se realizó sobre un entorno en inglés y no se han evaluado capacidades multilingües.
- Licencia: la Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de cualquier despliegue en producción.
- Trazabilidad limitada: el autor no publica datos de evaluación más allá del resultado de ScienceWorld ni versiones cuantizadas.
- Uso en producción: no recomendado como modelo generalista; su valor es experimental y de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.796.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- LlamaFactory (framework de entrenamiento citado): https://github.com/hiyouga/LLaMA-Factory
- ScienceWorld (entorno de benchmark): https://github.com/allenai/scienceworld
- AgentGym (suite de evaluación citada): https://github.com/WooooDyy/AgentGym
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
