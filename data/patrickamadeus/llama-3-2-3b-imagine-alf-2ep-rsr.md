# patrickamadeus/Llama-3.2-3B-imagine-alf-2ep-rsr

## Resumen

Llama-3.2-3B-imagine-alf-2ep-rsr es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de benchmark basado en TextWorld que consiste en tareas domésticas de manipulación de objetos descritas en lenguaje natural, donde el agente debe planificar y ejecutar secuencias de acciones textuales para alcanzar un objetivo. No es un modelo de propósito general, sino un artefacto de investigación orientado a evaluar técnicas de entrenamiento con auto-reflexión (self-reflection) sobre trayectorias de experto.

El entrenamiento sigue el paradigma denominado "Early Experience": se combinan filas de experto con filas de reflexión liberadas, mezcladas y barajadas, durante 2 épocas completas sobre 42.666 filas (21.335 de experto y 21.331 de reflexión). El ajuste se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup, precisión bf16, AdamW paginado de 8 bits y longitud máxima de 4.096 tokens. El checkpoint liberado corresponde al paso 5.334 de 5.334, es decir, un entrenamiento terminado.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 3.212 millones de parámetros con licencia Llama 3.2 y pesos en safetensors (12,9 GB de repositorio); por otro, sirve como referencia de un flujo de ajuste reproducible sobre ALFWorld con métricas de tasa de éxito reportadas y comparables con la Tabla 4 del paper de Early Experience. El modelo tiene un uso muy acotado: agentes textuales en entornos tipo ALFWorld, no chat general ni generación de código en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); la ventana nativa de Llama 3.2 3B es 128K según el modelo base, no verificada en este ajuste |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible (el modelo base soporta multilingüe, pero el ajuste está orientado a instrucciones en inglés de ALFWorld) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atención causal estándar y RoPE, y se ajusta de forma completa (todos los pesos, sin LoRA) mediante LlamaFactory en modo SFT. La configuración reportada es: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

Los datos provienen del dataset osunlp/early-experience (subconjunto alfworld/), usado sin modificaciones. La etapa única ILSR combina 21.335 filas de experto con 21.331 filas de reflexión, barajadas conjuntamente, y se entrena durante 2 épocas (paso 5.334 de 5.334 sobre 42.666 filas). La nomenclatura del nombre del modelo codifica el benchmark (alfworld), el modelo base (Llama-3.2-3B), el brazo de entrenamiento (SR, self-reflection), el batch (16) y los pasos por etapa. No se reporta uso de RLHF, DPO ni decodificación especulativa; la innovación metodológica es la mezcla de trayectorias de experto y de auto-reflexión en una sola etapa de SFT.

## Capacidades

- Generación de texto y razonamiento paso a paso en entornos textuales de planificación doméstica (ALFWorld).
- Ejecución de acciones textuales siguiendo el formato de comandos de TextWorld/ALFWorld (por ejemplo, ir a una ubicación, tomar un objeto, examinarlo, colocarlo).
- Auto-reflexión sobre trayectorias previas: el ajuste incorpora filas de reflexión, por lo que el modelo está entrenado para producir razonamientos sobre sus propios intentos.
- Planificación multi-paso con horizonte de hasta 50 pasos por episodio en la evaluación reportada.
- Soporte de tool calling / function calling: no disponible de forma explícita; el modelo base lo soporta, pero este ajuste no lo documenta ni lo preserva necesariamente.
- Capacidades multilingües: no disponibles; el ajuste se realizó sobre instrucciones en inglés de ALFWorld.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no documentado; la model card no menciona etiquetas think.

## Casos de uso

- Investigación en agentes textuales: evaluar técnicas de self-reflection sobre ALFWorld comparando la tasa de éxito de este checkpoint con la línea base de imitación (78,1) y con el modelo de world modeling implícito (83,6) reportados en el paper. Es el uso principal y para el que fue entrenado.
- Reproducción de experimentos de Early Experience: el nombre del modelo codifica todos los hiperparámetros (batch, pasos, épocas, brazo SR), lo que permite reproducir exactamente la configuración descrita en la model card con LlamaFactory.
- Baseline para ajustes finos posteriores: al ser un full fine-tune de Llama-3.2-3B-Instruct, sirve como punto de partida para experimentos con DPO, RLHF o nuevas mezclas de datos sobre ALFWorld.
- Evaluación de robustez en generalización: el modelo reporta métricas separadas en valid_seen (140 juegos) y valid_unseen (134 juegos), útil para estudiar la brecha de generalización a entornos no vistos.
- Generación de trayectorias sintéticas: puede emplearse para producir rollouts de agente en ALFWorld que alimenten pipelines de destilación o de filtrado de datos para otros modelos.
- Estudio de sensibilidad a la temperatura y top_p: la model card reporta resultados con temperatura 0,4 y top_p 1,0, lo que permite analizar la estabilidad de las políticas de agente ante cambios de muestreo.
- Docencia y divulgación: ejemplo compacto (3B parámetros) de un flujo completo de SFT con LlamaFactory, dataset público y métricas con intervalos de confianza al 95 %.

## Benchmarks y rendimiento

Tasa de éxito (%) en ALFWorld, 3 episodios por juego, temperatura 0,4, top_p 1,0, 50 pasos, media sobre juegos con IC del 95 %:

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 juegos) | 83,3 (78,1-88,1) | 83,6 (77,1-89,3) |
| valid_unseen (134 juegos) | 74,9 (69,7-79,9) | 76,1 (68,7-82,8) |

Referencia del paper Early Experience (Tabla 4, Llama-3.2-3B, ALFWorld): imitación 78,1; world modeling implícito 83,6; self-reflection 85,9. Este checkpoint (brazo SR) queda en 83,3 en valid_seen, por debajo del 85,9 del paper, aunque dentro del intervalo de confianza reportado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3.212 M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB de pesos, con un total práctico de 5-6 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,6 GB de pesos, con un total práctico de 3-4 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para serving de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran para inferencia en bf16 de una sola instancia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM y TGI para serving con batching continuo; llama.cpp y Ollama para cuantizaciones GGUF en local; transformers con accelerate para scripts de evaluación de agente.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de 3B, se espera un throughput alto en A100/H100, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-alf-2ep-rsr (este) | 3.212 M | 4.096 en entrenamiento | Agente ALFWorld con self-reflection | llama3.2 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128K nativo | Chat general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelo del paper Early Experience (Llama-3.2-3B, brazo SR) | 3.212 M | 4.096 | Agente ALFWorld con self-reflection | no disponible | No disponible como checkpoint público identificado |
| Modelo de imitación del paper (Llama-3.2-3B) | 3.212 M | 4.096 | Agente ALFWorld por imitación | no disponible | No disponible como checkpoint público identificado |

La comparación directa más útil es contra el modelo base sin ajustar: este checkpoint gana en la tarea específica de ALFWorld (83,3 en valid_seen) pero pierde capacidades de chat general y multilingües que el base conserva. Frente a los modelos del paper, el resultado de este checkpoint (83,3) es inferior al 85,9 del brazo SR del paper, lo que sugiere diferencias en la configuración de entrenamiento o en la evaluación.

## Limitaciones y advertencias

- Modelo de nicho: está ajustado exclusivamente para ALFWorld; su rendimiento en chat general, código o matemáticas no está documentado y probablemente se degrade respecto al base.
- Riesgo de alucinación: en tareas de agente textual, puede generar acciones no válidas o referirse a objetos y ubicaciones inexistentes en el entorno; la model card no reporta tasas de acciones inválidas.
- Idiomas: el ajuste se realizó sobre instrucciones en inglés; no hay evidencia de que preserve capacidades multilingües del base.
- Contexto: el entrenamiento usó 4.096 tokens como máximo; no se ha verificado el comportamiento con la ventana nativa de 128K del base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Procedencia de datos: el dataset osunlp/early-experience se usó sin modificaciones; conviene verificar su licencia y composición antes de reutilizarlo.
- Métricas con incertidumbre: los intervalos de confianza al 95 % son amplios (por ejemplo, 78,1-88,1 en valid_seen), lo que limita las conclusiones sobre diferencias pequeñas entre configuraciones.
- Baja adopción: 42 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados reportados.
- Fecha de creación en el repositorio (2026-11-27) posterior a la fecha de la consulta; conviene tratar las marcas temporales con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-alf-2ep-rsr
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Paper Early Experience (referenciado en la model card, Tabla 4): no disponible como enlace directo en la información proporcionada
- Repositorio LlamaFactory: no disponible como enlace directo en la información proporcionada
- Benchmark ALFWorld: no disponible como enlace directo en la información proporcionada
