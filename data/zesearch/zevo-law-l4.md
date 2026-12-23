# Zesearch/Zevo-Law-L4

## Resumen

Zevo-Law-L4 es un adaptador LoRA para el modelo Qwen/Qwen3-8B, especializado en tareas juridicas en ingles y desarrollado por Zesearch mediante un proceso de evolucion autonoma de modelos en nivel de autonomia L4. En ese nivel, el sistema Zevo selecciona de forma autonoma el modelo base, el metodo de entrenamiento, los datos y los detalles de ejecucion. El checkpoint liberado corresponde a la iteracion 15 de la ejecucion `33aa2626-ec50-4e1b-b6c3-271966861ae1`, seleccionada por validacion, y no necesariamente a la ultima iteracion entrenada.

El adaptador se entrena con GRPO (Group Relative Policy Optimization) sobre Qwen3-8B, un transformer denso de 8.000 millones de parametros con ventana de contexto nativa de 32.768 tokens y modo de razonamiento con etiquetas think. El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador, el tokenizador y los ficheros de configuracion; no incluye los pesos base, que deben cargarse por separado.

Su relevancia radica en dos aspectos: por un lado, es un ejemplo reproducible de entrenamiento autonomo de modelos (con journal publico de la ejecucion y paper asociado); por otro, ofrece un adaptador ligero y de licencia Apache 2.0 para evaluar razonamiento juridico en benchmarks como MMLU-Law, MMLU-Pro-Law y CaseHOLD sin necesidad de reentrenar el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA entrenado mediante GRPO |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un adaptador PEFT, la cuantizacion depende del despliegue del modelo base (por ejemplo, carga en 4 o 8 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (sujeta ademas a la licencia del modelo base Qwen3-8B) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar Qwen/Qwen3-8B en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros. El adaptador se entrena con GRPO, un algoritmo de optimizacion de politicas por grupo que refuerza respuestas correctas frente a incorrectas dentro de un mismo prompt, tipico de tareas con respuesta verificable como preguntas de opcion multiple. La iteracion seleccionada es la 15, elegida por validacion; los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint.

La ejecucion forma parte de un marco de evolucion autonoma de modelos (Zevo, nivel de autonomia L4) en el que el sistema decide el modelo base, el metodo de entrenamiento, los datos y los detalles de ejecucion. El journal publico de la ejecucion documenta el historial de entrenamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas del adaptador mas alla del propio proceso de evolucion y del uso de GRPO.

## Capacidades

- Generacion de texto y respuesta a preguntas juridicas de opcion multiple en ingles.
- Razonamiento juridico guiado: el prompt de ejemplo pide identificar la norma o doctrina aplicable y aplicarla a los hechos en un maximo de cuatro frases antes de emitir una respuesta final con el formato `Final Answer: X`.
- Modo de razonamiento del modelo base Qwen3-8B con etiquetas think, disponible al cargar el adaptador sobre el base.
- Conversacion multi-turno mediante plantilla de chat (rol system y user).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para el adaptador.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion academica de razonamiento juridico: el adaptador esta disenado para benchmarks de opcion multiple como MMLU-Law, MMLU-Pro-Law y CaseHOLD, por lo que encaja en pipelines de evaluacion comparativa de modelos juridicos.
- Asistente de estudio para estudiantes de Derecho: con el prompt de sistema del ejemplo, el modelo explica la norma aplicable y justifica la opcion correcta en un maximo de cuatro frases, util para repaso guiado en ingles.
- Investigacion sobre evolucion autonoma de modelos: el checkpoint permite reproducir y analizar la iteracion 15 de la ejecucion publica, comparando su rendimiento con la linea base inicial y la referencia humana del paper.
- Clasificacion de supuestos practicos: en tareas tipo CaseHOLD, el modelo puede seleccionar la opcion que mejor responde a un supuesto juridico, integrable en herramientas de formacion o evaluacion interna.
- Punto de partida para fine-tuning adicional: al ser un adaptador LoRA de 0,4 GB sobre Qwen3-8B, un equipo juridico puede continuar el ajuste con datos propios sin partir del modelo completo.
- Prototipado de asistentes juridicos en ingles: como base para demos de preguntas y respuestas sobre doctrina, siempre con revision humana y sin sustituir asesoramiento profesional.
- Analisis de sensibilidad a cuantizacion: al depender del modelo base, permite estudiar como afecta la carga en 4 u 8 bits al rendimiento en tareas juridicas.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; la media de suite pondera por igual cada benchmark dentro de cada split. Validacion y test usan conjuntos distintos y no son intercambiables.

| Metrica | Valor (%) |
|---|---:|
| Media de suite en validacion | 56,93 |
| Media de suite en test | 60,62 |
| Linea base inicial en test (comparacion del paper) | 53,86 |
| Referencia humana en test (comparacion del paper) | 48,63 |

Benchmarks de validacion:

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 54,71 |
| MMLU-Pro-Law | 39,89 |
| CaseHOLD | 76,20 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 66,56 |
| MMLU-Pro-Law | 39,82 |
| CaseHOLD | 75,48 |

La linea base y la referencia humana siguen las tablas del paper; las lineas base compartidas del modelo inicial se promedian entre sus evaluaciones de referencia y se excluye la linea base marcada de Medicine L2. La referencia humana denota un checkpoint de referencia entrenado por humanos, no precision humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- El adaptador pesa 0,4 GB, pero la inferencia requiere cargar Qwen3-8B completo: en BF16/FP16 son aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas para BF16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para el modelo completo en precision nativa.
- Cabe en GPU de consumo: RTX 4090 (24 GB) en BF16; RTX 3090/4080 (16-24 GB) con cuantizacion; GPUs de 8-12 GB solo con cuantizacion agresiva (4 bits) o descarga parcial a CPU.
- Opciones de despliegue: transformers + peft (ejemplo oficial de la model card con `PeftModel.from_pretrained`), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento juridico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Law-L4 | 8.000 M (base) + adaptador LoRA | 32.768 tokens | MMLU-Law test 66,56 %; CaseHOLD test 75,48 % | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-8B (base) | 8.000 M | 32.768 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Linea base inicial del paper (comparacion) | No disponible | No disponible | Media de suite test 53,86 % | No disponible | No disponible |
| Referencia humana del paper (comparacion) | No disponible | No disponible | Media de suite test 48,63 % | No disponible | No disponible |

No se dispone de datos de otros modelos juridicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se publica para investigacion sobre evolucion autonoma de modelos; las puntuaciones describen solo la suite evaluada y no garantizan fiabilidad en entradas arbitrarias.
- Las salidas pueden ser incorrectas o sesgadas; el modelo no sustituye el juicio legal profesional.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- La licencia Apache 2.0 del adaptador esta sujeta ademas a la licencia y terminos del modelo base Qwen3-8B.
- El repositorio contiene solo el adaptador: es obligatorio cargar exactamente Qwen/Qwen3-8B; usar otro base invalida los resultados.
- Las puntuaciones de validacion y test no son intercambiables; MMLU-Pro-Law ronda el 40 % en ambos splits, lo que indica margen claro de mejora en preguntas juridicas complejas.
- El checkpoint corresponde a la iteracion 15 seleccionada por validacion, no necesariamente a la ultima entrenada.
- No se publican datos sobre sesgos especificos, tasa de alucinacion ni latencia; en produccion se recomienda evaluacion propia y supervision humana.
- El prompt de ejemplo fija un formato de respuesta (`Final Answer: X`); fuera de ese protocolo el comportamiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Law-L4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper: https://arxiv.org/pdf/2612.22933
- Ejecucion publica: https://console.zevoai.dev/runs/33aa2626-ec50-4e1b-b6c3-271966861ae1?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
