# Zesearch/Zevo-Law-L4

## Resumen

Zevo-Law-L4 es un adaptador LoRA sobre Qwen3-8B especializado en tareas juridicas, publicado por Zesearch como parte de su linea de experimentos de "evolucion autonoma de modelos". En este caso, el sistema Zevo selecciono de forma automatica el modelo base (Qwen3-8B), el metodo de entrenamiento (GRPO, Group Relative Policy Optimization), los datos y los hiperparametros, alcanzando el nivel de autonomia L4. El checkpoint publicado corresponde a la iteracion 15 y fue elegido por validacion, no por ser el ultimo entrenado.

El modelo resuelve preguntas de opcion multiple sobre derecho (estilo MMLU-Law, MMLU-Pro-Law y CaseHOLD), con un formato de respuesta guiado por prompt que fuerza un razonamiento breve de hasta cuatro frases y una linea final `Final Answer: X`. Su relevancia es doble: por un lado, demuestra un flujo de entrenamiento juridico reproducible y documentado publicamente; por otro, sirve como banco de pruebas para estudiar la calidad de modelos generados de forma autonoma frente a referencias humanas.

Al ser un adaptador y no un modelo completo, hereda la arquitectura, el contexto y las capacidades de Qwen3-8B, y requiere cargar el modelo base exacto para funcionar. La licencia declarada es Apache 2.0, sujeta en ultima instancia a los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) + adaptador LoRA |
| Parametros totales | Aproximadamente 8 000 millones en el modelo base; tamano del adaptador no disponible (repo de 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de aproximadamente 8 000 millones de parametros. El entrenamiento se realizo mediante GRPO, un algoritmo de optimizacion por politica con recompensas relativas a un grupo de muestras, habitualmente usado para reforzar el razonamiento y el cumplimiento de formato. La model card indica que la iteracion seleccionada es la 15 y que el checkpoint retenido fue elegido por validacion, mientras que los resultados de test se evaluaron de forma independiente y no se usaron para la seleccion.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset juridico ni si hubo etapas previas de SFT o DPO. El run publico enlazado por el autor contiene el diario del experimento y el historial de entrenamiento, pero sus contenidos no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuesta a preguntas de opcion multiple sobre derecho.
- Razonamiento juridico guiado: identificacion de la regla o doctrina aplicable y aplicacion a los hechos, limitado a cuatro frases segun el prompt de sistema.
- Cumplimiento estricto de formato de salida (`Final Answer: X`), reforzado mediante GRPO.
- Capacidades generales heredadas de Qwen3-8B (generacion, razonamiento y codigo), aunque el adaptador esta orientado a derecho.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Evaluacion de modelos juridicos en benchmarks estandar: el adaptador puede cargarse con PEFT y evaluarse sobre MMLU-Law, MMLU-Pro-Law y CaseHOLD para reproducir o comparar los resultados publicados.
- Investigacion sobre evolucion autonoma de modelos: sirve para estudiar como las decisiones automaticas de Zevo (base, datos, GRPO) afectan al rendimiento frente a checkpoints de referencia humana.
- Clasificacion de preguntas de opcion multiple en dominios legales: util en pipelines de evaluacion interna donde se requiere una respuesta unica y trazable con formato fijo.
- Prototipado de asistentes juridicos de bajo coste: al ser un adaptador sobre un modelo de 8B, permite experimentar con cuantizacion y despliegue en hardware modesto antes de invertir en modelos mayores.
- Generacion de explicaciones breves de doctrina juridica: el prompt de sistema fuerza un razonamiento conciso, adecuado para resumenes de reglas aplicables a hechos concretos.
- Banco de pruebas de robustez y sesgos: permite medir la fiabilidad de un modelo entrenado de forma autonoma en preguntas legales sensibles antes de cualquier uso real.

## Benchmarks y rendimiento

| Metrica | Puntuacion (%) |
|---|---:|
| Media del suite de validacion | 56,93 |
| Media del suite de test | 60,62 |
| Baseline inicial en test (comparacion del paper) | 53,86 |
| Referencia humana en test (comparacion del paper) | 48,63 |
| MMLU-Law (validacion) | 54,71 |
| MMLU-Pro-Law (validacion) | 39,89 |
| CaseHOLD (validacion) | 76,20 |
| MMLU-Law (test) | 66,56 |
| MMLU-Pro-Law (test) | 39,82 |
| CaseHOLD (test) | 75,48 |

Las comparaciones con baseline y referencia humana siguen las tablas del paper citado por el autor; pueden implicar modelos base distintos y no deben interpretarse como equivalencia directa.

## Requisitos de hardware

- VRAM estimada: alrededor de 16 GB en FP16 para el modelo base de 8B, mas el pequeno adaptador LoRA; en cuantizacion de 8 bits, aproximadamente 8-9 GB; en 4 bits, aproximadamente 5-6 GB.
- GPU recomendadas: A100 o H100 para evaluacion a precision completa y throughput alto; RTX 4090 (24 GB) para FP16; RTX 3090 o RTX 4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers + peft (flujo oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Law-L4 | ~8B (base) + LoRA | No disponible | Derecho, GRPO, opcion multiple | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-8B (base) | ~8B | No disponible en esta ficha | Proposito general | Apache 2.0 | Hugging Face |
| Modelos juridicos especializados de 7-8B | ~7-8B | Variable | Derecho | Variable | Hugging Face |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los unicos datos comparativos son el baseline inicial (53,86 %) y la referencia humana (48,63 %) del propio paper.

## Limitaciones y advertencias

- No es un sustituto del juicio legal profesional; la propia model card lo advierte explicitamente.
- Las puntuaciones describen unicamente el suite de evaluacion reportado y no garantizan fiabilidad en entradas arbitrarias.
- Riesgo de alucinacion y de sesgos en las respuestas, heredado del modelo base y de los datos de entrenamiento.
- Idioma limitado al ingles; no se declara soporte para castellano.
- El adaptador debe cargarse sobre Qwen/Qwen3-8B exacto; usar otro base puede romper el comportamiento.
- La seleccion del checkpoint se hizo por validacion; los resultados de test no se usaron para elegir el modelo, pero siguen siendo una evaluacion acotada.
- Uso comercial permitido por Apache 2.0, sujeto a la licencia y terminos del modelo base.
- El repositorio contiene solo pesos de inferencia, tokenizer y metadatos de evaluacion; no incluye estado del optimizador ni logs internos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Law-L4
- Run publico: https://console.zevoai.dev/runs/33aa2626-ec50-4e1b-b6c3-271966861ae1?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
