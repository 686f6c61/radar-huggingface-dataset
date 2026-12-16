# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` sobre el benchmark ALFWorld (tareas de hogar en TextWorld), publicado por el usuario `patrickamadeus` como parte del proyecto `imagined-experience`. El modelo combina dos etapas de entrenamiento supervisado con LlamaFactory: primero una etapa de "world model" (59.495 filas de transiciones estado+acción → siguiente observación) y después una etapa de imitación de experto (21.335 filas del conjunto `expert_sft.jsonl` de `osunlp/early-experience`). Los pesos publicados corresponden al paso 3.500 de un calendario de 5.234 pasos en la segunda etapa, es decir, un snapshot a mitad de entrenamiento y no un modelo final.

La relevancia es acotada y de investigación: no es un modelo de propósito general, sino un artefacto reproducible de un experimento de agentes sobre entornos textuales. La model card documenta con precisión la convención de nombres, las semillas, el optimizador y el resultado medido (75,0 % de éxito en 128 episodios del split *seen* de ALFWorld con 50 pasos y temperatura 0,4). Con 3.606.752.256 parámetros, licencia Llama 3.2 y 23 descargas, su interés principal es la trazabilidad experimental, no el rendimiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 (3,61 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length declarado); el modelo base Llama 3.2 3B soporta hasta 128K en la arquitectura original, pero la model card solo documenta 4.096 en el ajuste |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles en la model card (heredados del modelo base, no documentados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Pipeline | No disponible |
| Fecha de creacion | 2026-12-13 |
| Descargas / likes | 23 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de `Llama-3.2-3B-Instruct`, una arquitectura transformer decoder-only con RoPE, RMSNorm y atención agrupada por consultas, en su variante de 3.606.752.256 parámetros. El entrenamiento se realizó con LlamaFactory en SFT, con tasa de aprendizaje 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, semilla 0 y longitud máxima de 4.096 tokens.

El proceso consta de dos etapas secuenciales. La primera, etiquetada `WM.3719.3719`, cubre 59.495 filas de "world model": pares (estado, acción) → siguiente observación, compuestos por transiciones expertas con la observación real siguiente y por alternativas generadas por el propio Llama-3.2-3B-Instruct con MemoSim r2 (descrito en la model card como Qwen3.8-27B-FP8 con memoria completa). Esta etapa se completó en 3.719 pasos, equivalentes a 1,00 época con batch efectivo de 16 filas. La segunda etapa, `IL.3500.5234`, usa 21.335 filas expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y se detuvo en el paso 3.500 de 5.234 (2,62 épocas). El checkpoint publicado es, por tanto, un snapshot intermedio de la etapa de imitación, inicializado desde los pesos de la primera etapa. La model card indica que el estado del optimizador no se publica y que `resume/` contiene la configuración exacta, los hashes del conjunto de datos y el commit de git.

## Capacidades

- Generación de texto en inglés para instrucciones y diálogo, heredada de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos textuales de tipo ALFWorld (instrucciones en lenguaje natural que requieren una secuencia de acciones sobre objetos y ubicaciones).
- Razonamiento multi-paso de horizonte corto: la evaluación declarada usa 50 pasos por episodio.
- Modelado de transiciones: la primera etapa entrena explícitamente la predicción de la siguiente observación a partir de estado y acción, lo que habilita uso como "world model" textual en búsqueda o planificación.
- Seguimiento de instrucciones y formato de chat del modelo base (etiquetas de rol de Llama 3).
- Soporte de tool calling / function calling: no documentado específicamente para este checkpoint; el modelo base Llama 3.2 3B Instruct lo soporta, pero el ajuste sobre ALFWorld puede haber desplazado esa capacidad.
- Capacidades multilingües: no documentadas.
- Modo "thinking", visión, audio: no disponibles en este checkpoint.

## Casos de uso

- Evaluación de agentes en ALFWorld: el checkpoint sirve como política de referencia para reproducir el resultado declarado (75,0 % de éxito en 128 episodios del split *seen*, 50 pasos, temperatura 0,4) y comparar ablaciones del brazo IWM frente a otros brazos del proyecto.
- Investigación sobre "world models" textuales: al haber sido entrenado con pares (estado, acción) → siguiente observación, puede emplearse para predecir la consecuencia de una acción antes de ejecutarla, por ejemplo en búsqueda en árbol sobre entornos TextWorld.
- Aprendizaje por imitación de experto: las 21.335 filas expertas de `osunlp/early-experience` permiten estudiar cómo se comporta una política SFT de 3B parámetros frente a políticas más grandes en tareas de manipulación de objetos domésticos.
- Reproducibilidad experimental: el repositorio incluye la configuración y los hashes en `resume/`, lo que lo hace útil como artefacto de referencia para replicar el pipeline de entrenamiento en dos etapas con LlamaFactory.
- Ajuste adicional sobre tareas de agente: al ser un full fine-tune con licencia Llama 3.2, puede servir como punto de partida para nuevos ajustes supervisados en entornos textuales distintos.
- Prototipado en hardware de consumo: con 3,61 mil millones de parámetros y pesos safetensors de 7,2 GB, es viable en una única GPU de gama alta de consumo para experimentación con cuantización de 8 o 4 bits.
- Análisis de desviaciones de política: al ser un snapshot intermedio (paso 3.500 de 5.234), permite estudiar la evolución de la tasa de éxito durante el entrenamiento comparando checkpoints.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split *seen*) | Tasa de exito | 75,0 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 3.500 de 5.234 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint. Tampoco se ofrecen comparaciones numéricas con otras políticas de ALFWorld en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más caché KV y activaciones; en la práctica, entre 9 y 11 GB con contexto de 4.096 tokens y batch pequeño.
- VRAM estimada con cuantización de 8 bits: alrededor de 4 a 5 GB; con 4 bits, alrededor de 2,5 a 3,5 GB (estimaciones a partir del número de parámetros; el autor no publica cuantizaciones).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para inferencia con batch alto; RTX 4090, RTX 3090 o RTX 4080 para uso individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 sin cuantizar con contexto moderado; en GPUs de 8 GB solo con cuantización de 4 bits.
- Opciones de despliegue: al estar en safetensors y ser un Llama 3.2 estándar, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y Transformers. El autor no publica artefactos GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMmemosim`) | 3,61 B | 4.096 en entrenamiento | Agente ALFWorld, snapshot intermedio | llama3.2 | Hugging Face, 23 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21 B | Hasta 128K en la arquitectura | Instrucciones generales | llama3.2 | Hugging Face, ampliamente disponible |
| Políticas de ALFWorld de `osunlp/early-experience` | No disponible | No disponible | SFT de experto en ALFWorld | No disponible | Hugging Face / GitHub |
| `Qwen3.8-27B-FP8` (mencionado como generador de alternativas MemoSim r2) | 27 B (aprox.) | No disponible | Modelo generalista usado como generador de datos | No disponible | No disponible en la información |

La comparación directa con políticas de ALFWorld de otros tamaños no es posible con los datos proporcionados: la model card solo reporta el 75,0 % de éxito de este checkpoint y no incluye cifras de referencia de los modelos comparados.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.500 de un calendario de 5.234 en la segunda etapa, por lo que no representan el modelo final del experimento.
- Dominio muy restringido: el ajuste se hizo sobre tareas de ALFWorld en inglés; el rendimiento fuera de ese dominio no está medido y probablemente degrade las capacidades generales del modelo base.
- Riesgo de alucinación de observaciones: la etapa de world model se entrenó en parte con observaciones alternativas generadas por otro modelo (MemoSim r2), lo que puede introducir transiciones plausibles pero incorrectas.
- Idiomas: no se documenta soporte multilingüe; se asume inglés por el conjunto de datos.
- Licencia: Llama 3.2 Community License, con las restricciones habituales de la licencia de Llama (incluida la política de uso aceptable y el requisito de atribución "Built with Llama"); conviene revisar los términos antes de uso comercial.
- Ausencia de cuantizaciones oficiales y de mediciones de latencia o throughput.
- Trazabilidad: la model card remite a `resume/` y al repositorio `github.com/patrickamadeus/imagined-experience` para la configuración exacta; sin esos artefactos, la reproducibilidad depende de que el repositorio siga disponible.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo ni de seguridad para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Conjunto de datos de experto citado: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), disponible en Hugging Face
