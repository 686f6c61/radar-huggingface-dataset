# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs4_IL.5334.5334

## Resumen

`alfworld_Llama-3.2-3B_IL_bs4_IL.5334.5334` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` especializado en ALFWorld, un entorno de tareas domésticas basado en TextWorld en el que el modelo debe emitir acciones textuales (moverse, coger, abrir, calentar, limpiar objetos) para completar instrucciones de alto nivel. Lo publica el usuario `patrickamadeus` y se distribuye bajo la licencia Llama 3.2. No es un modelo de propósito general: es un artefacto de investigación en aprendizaje por imitación (imitation learning) sobre trayectorias expertas.

El modelo parte de la arquitectura Llama 3.2 de 3.212.749.824 parámetros (3,2 mil millones) y se entrena con supervisión completa (SFT) sobre 21.335 filas de experto del tipo estado → acción, durante una única época, con un batch efectivo de 4 filas por paso y una longitud máxima de 4.096 tokens. El nombre codifica el pipeline: benchmark `alfworld`, modelo `Llama-3.2-3B`, método `IL`, batch `bs4` y un bloque `IL.5334.5334` que indica que el entrenamiento se completó (paso 5.334 de 5.334).

Su relevancia es acotada pero concreta: proporciona un punto de referencia reproducible para agentes textuales en ALFWorld con un modelo de 3B, alcanzando una tasa de éxito del 71,0 % en `valid_seen` y del 61,7 % en `valid_unseen`. Resulta útil para quienes investigan imitación, evaluación de agentes y despliegue de políticas ligeras en entornos simulados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (límite de la familia Llama 3.2: 131.072 tokens, no verificado en este ajuste) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (heredados del modelo base; la tarea es en inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención causal estándar. No se introducen modificaciones arquitectónicas: se reutiliza la pila del modelo base y se especializa mediante SFT con LlamaFactory. La configuración declarada es learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son 21.335 filas de experto del benchmark ALFWorld en formato estado → acción, consumidas en una época (5.334 pasos con batch efectivo de 4). No se menciona RLHF, DPO ni ninguna fase de alineación adicional; el objetivo es puramente imitativo. Tampoco se documenta composición del dataset más allá del recuento de filas ni se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones textuales para el entorno ALFWorld: navegación entre habitaciones, manipulación de objetos (coger, dejar, abrir, cerrar), transformaciones (calentar, enfriar, limpiar, cortar) y consulta de inventario.
- Seguimiento de instrucciones de alto nivel en lenguaje natural dentro de tareas domésticas simuladas.
- Razonamiento multi-paso encadenado: la política debe mantener un estado interno de la tarea a lo largo de decenas de turnos.
- Formato de salida restringido al vocabulario de acciones de ALFWorld (no es un chatbot general).
- Capacidades multilingües: no disponible; la evaluación y el entrenamiento se hacen en inglés.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión, audio: no soportado.

## Casos de uso

- Evaluación de agentes en ALFWorld: usar el modelo como política de referencia para comparar nuevos métodos de imitación o RL sobre el mismo benchmark con las mismas condiciones (temperatura 0,4, top_p 0,9, 512 tokens de respuesta).
- Baseline para investigación en imitation learning: al ser un fine-tune completo con hiperparámetros documentados, sirve como punto de partida reproducible para estudiar el efecto del batch, la época o la inicialización.
- Destilación y arranque en frío de agentes: las trayectorias generadas por esta política pueden emplearse como datos sintéticos para inicializar modelos mayores o para RL posterior.
- Pruebas de robustez a la distribución: el desglose `valid_seen` (71,0 %) frente a `valid_unseen` (61,7 %) permite medir generalización a habitaciones y objetos no vistos.
- Despliegue ligero en laboratorio: con 3,2B parámetros cabe en una única GPU de consumo, lo que facilita barridos de hiperparámetros y evaluaciones a gran escala sin clúster.
- Estudio de alucinación en agentes textuales: analizar cuántas acciones inválidas o no ejecutables emite la política y cómo se correlaciona con el éxito de la tarea.
- Prototipado de entornos TextWorld personalizados: reutilizar el formato de acciones aprendido para tareas domésticas nuevas con ajuste mínimo.

## Benchmarks y rendimiento

Tasa de éxito (%) en ALFWorld, 3 episodios por partida, temperatura 0,4, top_p 0,9, máximo 512 tokens de respuesta:

| Split | Media de 3 muestras | Rango |
|---|---|---|
| valid_seen (140 partidas) | 71,0 | 64,8 – 77,1 |
| valid_unseen (134 partidas) | 61,7 | 55,0 – 68,2 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,5 GB en bf16/fp16 (3,2B × 2 bytes); ~3,5 GB en cuantización de 8 bits; ~2 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes a gran escala; RTX 4090, RTX 3090, RTX A6000 y similares para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits incluso en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en vLLM con batching, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL (este) | 3,2B | 4.096 (entrenamiento) | ALFWorld, imitación | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 | Propósito general | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Propósito general | Apache 2.0 | Hugging Face |
| Otros fine-tunes de ALFWorld sobre Llama-3.2-3B | 3,2B | variable | ALFWorld | llama3.2 | no disponible |

La comparación directa con modelos de propósito general no es significativa: este ajuste no conserva necesariamente las capacidades conversacionales del base y su evaluación solo cubre ALFWorld.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para emitir acciones de ALFWorld; fuera de ese vocabulario y formato su comportamiento no está caracterizado.
- Riesgo de alucinación de acciones: puede generar acciones no válidas o no ejecutables en el entorno, especialmente en `valid_unseen` (61,7 % de éxito frente a 71,0 % en `valid_seen`).
- Ventana de contexto efectiva de 4.096 tokens: tareas con historiales muy largos pueden truncarse, aunque el modelo base soporte más.
- Sesgos: no documentados por el autor; hereda los del modelo base Llama 3.2, no evaluados en esta ficha.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribución, política de uso aceptable, límite de 700 millones de usuarios mensuales para el licenciatario); conviene revisar el texto completo antes de producción.
- Reproducibilidad: la evaluación usa 3 episodios por partida con temperatura 0,4, lo que introduce varianza (rangos de ±6 puntos); los resultados no son deterministas.
- Documentación escasa: sin información sobre composición del dataset, idiomas, cuantizaciones publicadas ni pipeline de inferencia.
- Uso previsto: investigación y evaluación en entornos simulados; no se recomienda como asistente conversacional ni en aplicaciones de cara al usuario.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs4_IL.5334.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (benchmark): https://alfworld.github.io/
- TextWorld: https://github.com/microsoft/TextWorld
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
