# patrickamadeus/Llama-3.2-3B-imagine-alf-wm0.11ep-r1bmwm

## Resumen

Llama-3.2-3B-imagine-alf-wm0.11ep-r1bmwm es un checkpoint intermedio de un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus. El modelo forma parte de un experimento de investigación sobre modelado implícito del mundo (implicit world modeling, IWM) aplicado al entorno ALFWorld, un benchmark de tareas domésticas descritas en texto derivado de TextWorld. El objetivo del entrenamiento es que el modelo aprenda a predecir las consecuencias reales de acciones alternativas antes de pasar a una fase posterior de imitación.

Este checkpoint concreto corresponde únicamente a la primera etapa del pipeline: la fase de world model, en la que el modelo se entrena con pares (estado, acción) para predecir la observación siguiente. El nombre indica que se han completado 1.334 pasos de un total de 1.334 programados, lo que equivale a 0,11 épocas sobre 192.008 filas de datos de world model. No es, por tanto, un modelo final ni evaluado, sino una instantánea intermedia de un brazo experimental. La relevancia es acotada: sirve como material reproducible para investigadores que estudien el efecto del modelado del mundo en el aprendizaje por imitación de agentes.

Arquitectónicamente hereda la estructura transformer decoder-only de Llama 3.2 3B Instruct, con 3.212.749.824 parámetros totales y un contexto máximo de entrenamiento de 4.096 tokens. El repositorio ocupa 12,9 GB en formato safetensors y acumula 30 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct; la model card no los detalla) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa de entrenamiento | World model, 1.334/1.334 pasos (0,11 épocas) |
| Batch efectivo | 16 filas por paso |
| Datos de entrenamiento | osunlp/early-experience (alfworld/), 192.008 filas de world model |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212.749.824 parámetros con atención causal estándar. Sobre esa base se realiza un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con un 3% de warmup, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento de esta etapa se centra en el modelado implícito del mundo: el modelo aprende a predecir el resultado real de acciones alternativas, datos recogidos mediante la técnica de rewind, sobre el conjunto osunlp/early-experience en su partición alfworld. La tarea concreta es mapear (estado, acción) a la observación siguiente. Se trata de una etapa intermedia dentro de un pipeline de dos fases: world model primero, imitación después. El checkpoint final del brazo se denomina alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334, que no es este repositorio.

## Capacidades

- Predicción de transiciones de entorno: dado un estado y una acción en formato textual de ALFWorld, el modelo genera la observación siguiente.
- Modelado del mundo para agentes: capacidad entrenada específicamente para anticipar consecuencias de acciones alternativas.
- Generación de texto en inglés heredada del modelo base Llama-3.2-3B-Instruct.
- Razonamiento de instrucciones básico, procedente del ajuste instructivo original.
- Soporte de tool calling: no disponible de forma explícita en esta etapa; el ajuste no lo menciona.
- Soporte de agentes multi-paso: no evaluado en este checkpoint; la fase de imitación que lo habilitaría es posterior.
- Capacidades multilingües: no documentadas en la model card; se asumen las del modelo base.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación con modelado del mundo: el checkpoint sirve como punto de partida reproducible para estudiar cómo la predicción de transiciones afecta a la fase posterior de imitación en ALFWorld.
- Reproducción de experimentos de early experience: permite replicar la primera etapa del pipeline IWM con los mismos hiperparámetros (lr 1e-5, batch 16, 1.334 pasos) y comparar resultados.
- Simulador de transiciones para planificación de agentes: dado un estado textual y una acción candidata, el modelo puede generar la observación esperada y usarse como simulador barato dentro de un bucle de búsqueda o planificación.
- Análisis de dinámicas de entorno en TextWorld: útil para estudiar qué tipos de transiciones domésticas aprende el modelo y cuáles no.
- Baseline en estudios de world models para agentes: comparar este checkpoint intermedio con el modelo final del brazo para medir la contribución de la fase de imitación.
- Generación de datos sintéticos de transiciones: el modelo puede proponer observaciones siguientes para aumentar datasets de entrenamiento de agentes, con validación posterior.
- Fine-tuning posterior sobre otras tareas de agente: al ser un full fine-tune de Llama 3.2 3B, puede reutilizarse como inicialización para dominios similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no ha sido evaluado por tratarse de una etapa intermedia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3,21 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con contexto completo de 4.096 tokens; RTX 3090, 4090 o A6000 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en bf16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI o transformers con safetensors; al ser un full fine-tune de Llama 3.2 3B, es compatible con las herramientas estándar para esa arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-alf-wm0.11ep-r1bmwm | 3,21 B | 4.096 | World model intermedio para ALFWorld | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 (modelo base) | Instrucciones generales | llama3.2 | Hugging Face |
| alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334 | 3,21 B | 4.096 | Modelo final del mismo brazo (world model + imitación) | llama3.2 | Hugging Face (referenciado en la model card) |

La comparación con el modelo base es pertinente porque comparten arquitectura y tamaño, pero difieren en propósito: el modelo base está orientado a instrucciones generales y conserva su ventana de 128.000 tokens, mientras que este checkpoint ha sido ajustado para una tarea concreta con contexto de entrenamiento de 4.096 tokens. No se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- Checkpoint intermedio no evaluado: la model card indica explícitamente que no se han realizado evaluaciones; no debe usarse como modelo final.
- Dominio muy restringido: entrenado solo sobre transiciones de ALFWorld; el rendimiento fuera de ese entorno es incierto.
- Contexto limitado a 4.096 tokens durante el entrenamiento, muy por debajo de la ventana nativa de Llama 3.2 3B.
- Riesgo de alucinación alto en la predicción de observaciones: el modelo puede generar transiciones plausibles pero incorrectas.
- Idiomas no documentados: la model card no especifica cobertura lingüística; probablemente esté sesgado hacia el inglés de los datos de ALFWorld.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- Sin garantías de reproducibilidad más allá de los hiperparámetros declarados (semilla 0, LlamaFactory SFT); no se detallan versiones de librerías.
- Trazabilidad limitada: 30 descargas y 0 likes; no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-alf-wm0.11ep-r1bmwm
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Modelo final del brazo (referenciado en la model card): alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334 (búsqueda en Hugging Face bajo el mismo autor)
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://alfworld.github.io/
