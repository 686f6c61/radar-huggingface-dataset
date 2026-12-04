# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un ajuste fino por supervisión (SFT) del modelo Qwen3-1.7B, desarrollado por reaperdoesntknow bajo la división de investigación de Convergent Intelligence LLC. El modelo destila trazas de razonamiento de Claude Opus 4.6 en un modelo compacto de aproximadamente 2.030 millones de parametros, con el objetivo de transferir patrones de deliberacion extendida, autocorreccion y navegacion de incertidumbre a un tamano desplegable en hardware de consumo.

La propuesta central es la metodologia DualMind: en lugar de entrenar con datasets sinteticos de logica, se utilizan cadenas de razonamiento reales de un modelo frontera (el dataset Opus-4.6-Reasoning-3000x-filtered, con rechazos eliminados), de modo que el estudiante absorbe la "forma" del proceso deliberativo (explorar, examinar, responder) mediante SFT estandar. El modelo parte de Disctil-Qwen3-1.7B, ya refinado dentro de una cadena de destilacion previa, lo que le proporciona una base estructural antes de aplicar la senal de razonamiento.

Arquitectonicamente es un transformer causal denso de la familia Qwen3, con 28 capas, atencion GQA (16 cabezas de consulta, 8 de clave/valor), ventana de contexto de 40.960 tokens y vocabulario de 151.936 entradas. Su relevancia actual reside en la posibilidad de obtener comportamiento de razonamiento multi-fase en un modelo de 1,7B parametros efectivos, apto para despliegue en el borde (edge) y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (posicion maxima); entrenado con longitud maxima de 4.096 |
| Tipos de cuantizacion | BF16 en el repo original; no se documentan otras cuantizaciones oficiales (GGUF/AWQ/GPTQ no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano oculto | 2.048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension de cabeza | 128 |
| Intermedio (FFN) | 6.144 |
| Vocabulario | 151.936 |
| Precision de entrenamiento | BF16 |
| Funcion de activacion | SiLU |
| Modelo base | reaperdoesntknow/DualMinded-Qwen3-1.7B (linaje: Qwen3-1.7B → DiStil-Qwen3-1.7B-uncensored → Disctil-Qwen3-1.7B) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de Qwen3 con 28 capas, atencion con query/key-value agrupadas (GQA) y FFN con activacion SiLU. No emplea mezcla de expertos ni arquitecturas hibridas SSM: toda la capacidad reside en los ~2,03B parametros, de los cuales 1,7B se consideran efectivos. El contexto maximo soportado por la arquitectura es de 40.960 tokens, aunque el entrenamiento se realizo con secuencias de hasta 4.096 tokens.

El entrenamiento consistio en SFT con TRL SFTTrainer sobre el dataset Opus-4.6-Reasoning-3000x-filtered (aproximadamente 2,5 millones de tokens adicionales) mas el dataset zai-org/LongWriter-6k. Se ejecutaron 512 pasos durante aproximadamente 7,4 epocas en una NVIDIA H100 en BF16. La perdida de entrenamiento descendio de 1,744 a 1,455, con una perdida de evaluacion final de 1,406 (por debajo de la de entrenamiento, lo que sugiere ausencia de sobreajuste), y la precision por token paso del 61,0% al 67,8%. No se documenta RLHF ni DPO; la innovacion tecnica es la propia metodologia DualMind de destilacion de trazas deliberativas, que induce un bucle cognitivo multi-fase mediante la senal de entrenamiento en lugar de mediante cambios arquitectonicos.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat (apply_chat_template).
- Razonamiento extendido multi-fase: el modelo tiende a explorar, reconsiderar y concluir de forma natural, imitando la estructura deliberativa de las trazas de Opus 4.6.
- Autocorreccion y retroceso (backtracking) durante cadenas de razonamiento largas.
- Navegacion de incertidumbre: hedging y sintesis entre enfoques alternativos.
- Generacion de cadenas de razonamiento largas (ventana de generacion recomendada de 1.024 a 2.048 tokens).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el comportamiento deliberativo podria aprovecharse, pero no hay garantias declaradas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo thinking inducido por entrenamiento (no requiere etiquetas think explicitas en el prompt, aunque el modelo puede emitir razonamiento estructurado); sin vision ni audio.

## Casos de uso

- Razonamiento asistido en el borde: desplegar el modelo en dispositivos con recursos limitados (portatiles, mini-PC con GPU consumer) para tareas de analisis y explicacion paso a paso, aprovechando su tamano de ~2B y su capacidad de deliberacion.
- Tutoria y explicaciones pedagogicas: el modelo puede desglosar problemas complejos mostrando su proceso de razonamiento (por ejemplo, paradojas fisicas o problemas logicos), util en plataformas educativas que quieran mostrar el "como" y no solo la respuesta.
- Prototipado rapido de asistentes conversacionales: gracias a su plantilla de chat y a la integracion con transformers y text-generation-inference, sirve para validar flujos conversacionales multi-turno antes de escalar a modelos mayores.
- Generacion de borradores con autocorreccion: en tareas de redaccion tecnica donde interesa que el modelo revise y matice sus propias afirmaciones, su tendencia natural al backtracking reduce la necesidad de post-procesado manual.
- Investigacion sobre destilacion de razonamiento: como artefacto de estudio para analizar como se transfieren patrones deliberativos de un modelo frontera a uno pequeno mediante SFT, util en laboratorios que investiguen convergent intelligence o distillation.
- Filtrado y clasificacion con justificacion: usar el modelo para etiquetar contenido generando primero una cadena de razonamiento y luego una conclusion, en pipelines donde la trazabilidad del razonamiento sea un requisito.
- Base para ajustes finos posteriores: al estar bajo Apache 2.0 y con pesos safetensors, puede servir como punto de partida para SFT o LoRA especificos de dominio en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Inicio | Fin |
|---|---|---|
| Perdida de entrenamiento | 1,744 | 1,455 |
| Perdida de evaluacion | — | 1,406 |
| Precision por token | 61,0% | 67,8% |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos (2,03B × 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: ~2,1 GB de pesos; en 4 bits: ~1,1 GB (cuantizaciones no publicadas oficialmente, requeririan conversion manual).
- GPU recomendadas: NVIDIA H100 fue la usada en entrenamiento; para inferencia basta una RTX 3060 12 GB, RTX 4060 Ti 16 GB o superior. Cabe holgadamente en RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas en BF16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta tgi y endpoints_compatible), y previsiblemente llama.cpp/Ollama tras conversion a GGUF (no publicada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | ~2,03B | 40.960 | Apache 2.0 | SFT sobre trazas de Opus 4.6; solo ingles |
| Qwen3-1.7B (base original) | ~2,03B | 32.768-40.960 (segun variante) | Apache 2.0 | Modelo base sin destilacion de razonamiento; multilingue |
| DualMind (LogicInference) | ~2,03B | no disponible | Apache 2.0 | Misma metodologia, senal de deduccion logica estructurada |
| TopologicalQwen | ~2,03B | no disponible | Apache 2.0 | Misma familia, destilacion TKD orientada a fisica |

La comparativa con modelos de otros desarrolladores (por ejemplo, variantes pequenas de Llama o Gemma) no esta disponible en la informacion proporcionada; los unicos puntos de comparacion documentados son los miembros de la propia familia DualMind y el Qwen3-1.7B base.

## Limitaciones y advertencias

- Idioma: entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo de 1,7B, puede generar afirmaciones plausibles pero falsas; la destilacion de trazas deliberativas no elimina este riesgo y puede dar una falsa apariencia de rigor.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el dataset de origen (trazas de un modelo frontera con rechazos eliminados) puede heredar sesgos del profesor y de la filtracion aplicada.
- Contenido sin censura: el linaje incluye una fase "uncensored SFT" (DiStil-Qwen3-1.7B-uncensored), por lo que el modelo puede producir contenido que otros modelos rechazarian; requiere moderacion en produccion.
- Longitud de contexto: aunque la arquitectura soporta 40.960 tokens, el entrenamiento se limito a 4.096; el rendimiento mas alla de esa longitud puede degradarse.
- Razonamiento verboso: la tendencia natural a cadenas largas de deliberacion incrementa el coste computacional y la latencia en produccion; se recomienda limitar max_new_tokens.
- Repeticion: la model card advierte de riesgo de bucles en cadenas largas, mitigable con repetition_penalty de 1,1-1,2.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad sobre el contenido generado recae en el desplegador.
- Madurez: modelo con pocas descargas (1.732) y un solo "like" en el momento de la consulta; no hay validacion independiente de sus capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Modelo base inmediato: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Modelo Disctil-Qwen3-1.7B (linaje): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo DualMind (variante LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- Modelo TopologicalQwen (familia DualMind): https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset adicional: https://huggingface.co/datasets/zai-org/LongWriter-6k
