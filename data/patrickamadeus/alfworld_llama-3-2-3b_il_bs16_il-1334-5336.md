# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.1334.5336

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.1334.5336 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el benchmark ALFWorld (TextWorld, tareas domésticas basadas en texto). El modelo se entrena mediante aprendizaje por imitación (imitation learning, IL) sobre filas de experto que mapean estado a acción, extraídas del dataset osunlp/early-experience. No es un modelo de propósito general, sino un artefacto de investigación orientado a evaluar agentes que resuelven tareas secuenciales en entornos textuales.

La relevancia de esta ficha es doble: por un lado, documenta un punto de referencia reproducible en ALFWorld con Llama-3.2-3B; por otro, sirve como comparación frente a las variantes del paper asociado (implicit world modeling y self-reflection), que alcanzan tasas de éxito superiores. El checkpoint publicado corresponde al paso 1.334 de un schedule de 5.336 pasos, es decir, una instantánea a mitad de entrenamiento tras aproximadamente una época sobre 21.335 filas de experto.

El modelo conserva la arquitectura y el tokenizador del Llama-3.2-3B-Instruct original, con 3.212.749.824 parámetros y licencia llama3.2. Su utilidad práctica está acotada a entornos de evaluación tipo ALFWorld y a la experimentación con agentes textuales, no al despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base soporta más) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponibles (heredados del Llama-3.2-3B-Instruct, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/License-3.2-3B-Instruct |
| Dataset de entrenamiento | osunlp/early-experience (alfworld/), 21.335 filas de experto |
| Tamaño del repo | 12,9 GB |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only denso de 3.212 millones de parámetros, idéntico en arquitectura al Llama-3.2-3B-Instruct de Meta. El ajuste es completo (no LoRA ni adaptadores), con learning rate 1e-5, schedule coseno con 3 % de warmup, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se realizó con LlamaFactory en modo SFT (supervised fine-tuning).

La etapa documentada es aprendizaje por imitación sobre pares estado-acción de experto, con batch efectivo de 16 filas por paso de optimizador. El checkpoint publicado corresponde al paso 1.334 de un schedule de 5.336 pasos, lo que equivale a una época completa sobre las 21.335 filas de experto; los pesos son por tanto una instantánea intermedia, no el resultado de un entrenamiento terminado. No se documentan etapas de RLHF, DPO ni decodificación especulativa. La nomenclatura del repositorio codifica benchmark, modelo, algoritmo (IL), batch y estado del schedule, lo que facilita la trazabilidad entre checkpoints de la misma familia.

## Capacidades

- Generación de texto y razonamiento secuencial en entornos textuales tipo ALFWorld.
- Selección de acciones a partir de observaciones de estado (imitación de política de experto).
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos.
- Comprensión de instrucciones en inglés (idioma del benchmark ALFWorld).
- Soporte de tool calling / function calling: no documentado para este ajuste; el modelo base lo soporta, pero el ajuste fino puede degradarlo.
- Capacidades de agente: sí, orientadas específicamente a la resolución de tareas domésticas en ALFWorld.
- Capacidades multilingües: no evaluadas; heredadas del modelo base sin verificación.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación de agentes textuales en ALFWorld: usar el checkpoint como línea base de imitación para comparar con variantes de world modeling implícito o self-reflection. Es adecuado porque el modelo se entrenó exactamente sobre el formato estado-acción de ALFWorld.
- Investigación en aprendizaje por imitación: servir de referencia reproducible para estudiar el efecto del número de pasos y de épocas sobre la tasa de éxito en valid_seen y valid_unseen.
- Reproducción de resultados del paper Early Experience: el modelo permite replicar la fila de imitación (78,1 % reportado en el paper) y contrastar con la tasa obtenida en este checkpoint (67,1 % en valid_seen).
- Generación de trayectorias sintéticas: usar el modelo para producir secuencias de acciones que alimenten pipelines de data augmentation para otros agentes.
- Estudio de robustez a la distribución: comparar el rendimiento en valid_seen (67,1 %) frente a valid_unseen (55,5 %) para analizar generalización en tareas no vistas.
- Prototipado de entornos de simulación doméstica: integrar el modelo en un bucle de agente que reciba observaciones textuales y emita acciones, con límite de 50 pasos.
- Análisis de calibración y temperatura: el checkpoint se evaluó con temperatura 0,4 y top_p 1,0, lo que permite estudiar el efecto de estos hiperparámetros en la varianza de la tasa de éxito.

## Benchmarks y rendimiento

Tasa de éxito (%) en ALFWorld, 3 episodios por partida, temperatura 0,4, top_p 1,0, 50 pasos, media con intervalo de confianza al 95 %:

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 partidas) | 67,1 (60,2-73,8) | 64,3 (56,4-72,1) |
| valid_unseen (134 partidas) | 55,5 (48,0-62,7) | 52,2 (44,0-60,4) |

Referencia del paper Early Experience (tabla 4, Llama-3.2-3B, ALFWorld):

| Variante | Tasa de éxito (%) |
|---|---|
| Imitation learning | 78,1 |
| Implicit world modeling | 83,6 |
| Self-reflection | 85,9 |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5-7 GB de pesos más overhead de activaciones y KV cache; en la práctica, 8-12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegues con batch alto; RTX 4090, RTX 3090, RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con accelerate.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALFWorld (valid_seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL (este) | 3,21 B | 4.096 (entrenamiento) | 67,1 % (media de 3 muestras) | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,21 B | 128 K (según model card de Meta) | no evaluado como agente ALFWorld en esta información | llama3.2 | Hugging Face |
| Variante implicit world modeling (paper) | 3,21 B | 4.096 | 83,6 % | llama3.2 | no disponible como checkpoint público en esta información |
| Variante self-reflection (paper) | 3,21 B | 4.096 | 85,9 % | llama3.2 | no disponible como checkpoint público en esta información |

## Limitaciones y advertencias

- El checkpoint es una instantánea del paso 1.334 de un schedule de 5.336 pasos; no es un modelo terminado y su rendimiento podría mejorar con el entrenamiento completo.
- La tasa de éxito en valid_seen (67,1 %) está por debajo de la reportada en el paper para la misma variante de imitación (78,1 %), probablemente por la diferencia de pasos y de configuración de evaluación.
- El modelo está especializado en ALFWorld; su uso fuera de ese entorno degradará gravemente su calidad como asistente general.
- Riesgo de alucinación de acciones no válidas en el entorno, especialmente en estados no vistos durante el entrenamiento.
- Sesgos heredados del Llama-3.2-3B-Instruct y del dataset de experto; no se documenta ningún proceso de mitigación.
- Idiomas: el entrenamiento se realizó en inglés (ALFWorld); no hay evaluación multilingüe.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- El ajuste fino completo puede haber degradado capacidades del modelo base (tool calling, instrucciones generales) no evaluadas en esta ficha.
- No se han publicado métricas de latencia, throughput ni consumo energético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.1334.5336
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Benchmark ALFWorld: https://alfworld.github.io/
- Paper Early Experience (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Repositorio LlamaFactory: no disponible como enlace directo en la información proporcionada
