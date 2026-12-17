# suleh/specsense-qwen3.5-4b-lr1e-5

## Resumen

SpecSense 4B, variante de ablation con tasa de aprendizaje 1e-5 (run B), es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B por el autor suleh. Su proposito es la extraccion de atributos y la comprension de consultas en el dominio del comercio electronico, entrenado sobre el conjunto de datos suleh/specsense-buyer-queries (4.893 filas). No es un modelo independiente, sino un adaptador PEFT que debe combinarse con el modelo base para su uso.

Este adaptador se creo como parte de un estudio de ablation para comparar el efecto de la tasa de aprendizaje en el entrenamiento: se entreno con el mismo conjunto de datos que el modelo principal SpecSense, pero con LR 1e-5 en lugar de 1e-4. El autor indica explicitamente que debe usarse el modelo principal salvo que se este comparando entre ambos. El adaptador alcanzo una tasa de victoria del 0,744 frente al modelo base en la primera iteracion de Adaption AutoScientist, pero la evaluacion exacta mostro que aprendio el contrato JSON aunque casi nunca utilizaba el nivel `near` y fallaba al interpretar el color en la consulta `6w red syska led bulb`, problemas que el modelo principal corrige con la tasa de aprendizaje mayor.

La relevancia de este adaptador es fundamentalmente metodologica: documenta el impacto de la tasa de aprendizaje en el ajuste fino de un modelo de 4.000 millones de parametros para una tarea estructurada de extraccion de atributos, y sirve como referencia de ablation para quien entrene adaptadores LoRA similares en dominios de comercio electronico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA ocupa 0,2 GB en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. La configuracion LoRA es r=32, alpha=64, dropout=0, aplicada sobre las proyecciones q, k, v, o, gate, up y down. El entrenamiento se realizo durante 4 epocas con programacion coseno, completando 84 pasos de optimizador sobre 4.893 filas del conjunto suleh/specsense-buyer-queries.

El ajuste se llevo a cabo con Adaption AutoScientist en modo instruction tuning. El bucle se detuvo en la primera iteracion al alcanzar una tasa de victoria de 0,744 frente al modelo base, por encima del objetivo de 0,70. La evaluacion exacta revelo que el adaptador aprendio el contrato JSON de salida pero casi nunca empleaba el nivel `near` y malinterpretaba el color en la consulta `6w red syska led bulb`; el modelo principal, entrenado con LR 1e-4, corrige ambos comportamientos. Este adaptador fue el primer upload al repositorio principal (commit `ceaafb8`).

## Capacidades

- Extraccion de atributos estructurados en consultas de compra de comercio electronico, con salida en formato JSON segun el contrato definido en el proyecto SpecSense.
- Comprension de consultas de comprador (query understanding) en el dominio de productos y especificaciones tecnicas.
- Generacion de texto y razonamiento heredados del modelo base Qwen/Qwen3.5-4B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: el adaptador esta especializado en una tarea concreta de extraccion de atributos; no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Extraccion de atributos de producto en fichas de catalogo: el adaptador convierte consultas de comprador en campos JSON estructurados (color, vatiaje, tipo de producto) que alimentan bases de datos de catalogo; es adecuado porque el contrato JSON fue el principal objetivo de entrenamiento.
- Normalizacion de consultas de busqueda en comercio electronico: permite mapear expresiones coloquiales como `6w red syska led bulb` a atributos canonicos para mejorar el recall del motor de busqueda.
- Comparacion metodologica de tasas de aprendizaje: sirve como referencia de ablation frente al modelo principal SpecSense (LR 1e-4) para validar el efecto del hiperparametro en la calidad del contrato JSON y en el uso del nivel `near`.
- Pipeline de enriquecimiento de datos para entrenamiento: el adaptador puede etiquetar automaticamente consultas de comprador con atributos estructurados para generar conjuntos de datos supervisados adicionales.
- Evaluacion de adaptadores LoRA en produccion: util para equipos que quieran medir el coste y el rendimiento de un adaptador de 0,2 GB frente a un ajuste completo del modelo base de 4B.
- Clasificacion de intencion y atributos en asistentes de compra: integrado en un asistente conversacional, el adaptador extrae los atributos relevantes de cada turno del usuario para alimentar la logica de recomendacion.
- Analisis de calidad de catalogo: detectar consultas cuyos atributos no se pueden resolver con el contrato JSON (por ejemplo, ausencia del nivel `near`) para marcar casos que requieren revision humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de victoria frente al modelo base (Adaption AutoScientist, primera iteracion) | 0,744 |
| Objetivo de tasa de victoria del bucle | 0,70 |
| Evaluacion exacta sobre contrato JSON | Aprendido, pero casi nunca usa el nivel `near` |
| Evaluacion exacta sobre consulta `6w red syska led bulb` | Falla al interpretar el color |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puntuaciones de las tres ejecuciones sobre los dos conjuntos de test se encuentran en la model card del modelo principal y en el repositorio del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,2 GB y se suma al modelo base Qwen/Qwen3.5-4B, que en precision completa requiere aproximadamente 8-10 GB de VRAM y en cuantizacion de 4 bits alrededor de 2,5-3 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, cabria en GPUs consumer como RTX 4090 (24 GB) en precision completa y en GPUs de menor VRAM con cuantizacion.
- Cabe en consumer GPU: si, en funcion de la cuantizacion aplicada al modelo base (no confirmado en la informacion proporcionada).
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga con la libreria `peft` sobre el modelo base; no se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecSense 4B, LR 1e-5 (este adaptador) | Base 4B + LoRA r32 | No disponible | Tasa de victoria 0,744 vs base; falla en nivel `near` y color | Apache-2.0 | Hugging Face (suleh/specsense-qwen3.5-4b-lr1e-5) |
| SpecSense 4B, modelo principal (LR 1e-4) | Base 4B + LoRA | No disponible | Corrige los fallos del nivel `near` y del color | Apache-2.0 | Hugging Face (suleh/specsense-qwen3.5-4b) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Referencia base del ajuste | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de datos de otros modelos comparables de extraccion de atributos en comercio electronico en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de ablation: el autor recomienda usar el modelo principal SpecSense salvo que se este comparando entre ambos.
- La evaluacion exacta mostro que casi nunca utiliza el nivel `near` del contrato JSON, lo que limita su utilidad en produccion para consultas que requieran ese nivel de coincidencia.
- Falla al interpretar el color en la consulta `6w red syska led bulb`, un error documentado por el autor.
- No es un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3.5-4B junto con el adaptador PEFT.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; al tratarse de una tarea de extraccion estructurada, el riesgo principal es la generacion de atributos inexistentes o mal etiquetados.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; permite uso comercial con las obligaciones de atribucion de la licencia.
- Caveat para produccion: el adaptador se entreno sobre 4.893 filas de un unico conjunto de datos; su generalizacion a otros dominios o formatos de consulta no esta documentada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/suleh/specsense-qwen3.5-4b-lr1e-5
- Modelo principal SpecSense: https://huggingface.co/suleh/specsense-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos: https://huggingface.co/datasets/suleh/specsense-buyer-queries
- Notebook de evaluacion en Kaggle: https://www.kaggle.com/code/paraslehana/specsense-eval-qwen3-5-4b-lora
