# sai-org/Kirb-LH-Mini-GSM8K

## Resumen

Kirb-LH-Mini-GSM8K es un ajuste fino (fine-tuning) del checkpoint base Kirb-LH-Mini, desarrollado por sai-org, orientado especificamente a razonamiento aritmetico y resolucion de problemas matematicos del tipo GSM8K. Se trata de un modelo de lenguaje causal de la familia Llama, con 162,83 millones de parametros en float32, 30 capas, dimension oculta de 576 y 9 cabezas de atencion (3 cabezas KV mediante GQA). Su ventana de contexto configurada es de 8.192 tokens y su vocabulario de 49.152 entradas.

El modelo resuelve un problema concreto: partir de un checkpoint base de proposito general y especializarlo mediante un pase de entrenamiento centrado en matematicas, usando el split de entrenamiento de GSM8K, aritmetica sintetica verificada por maquina y datos de destilacion de razonamiento. Es relevante ahora porque documenta de forma transparente un experimento controlado de ajuste fino con presupuesto de tiempo limitado (el entrenamiento se trunco al 63% de los pasos planificados) y porque publica mediciones emparejadas sobre el split de test completo de GSM8K, con protocolo declarado como no oficial.

La principal advertencia es que el modelo es muy pequeno y sus resultados absolutos en GSM8K son bajos (5,84% en el protocolo 0-shot que coincide con el formato de entrenamiento). Su valor es mas de investigacion y experimentacion controlada que de uso en produccion. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, familia Llama (GQA) |
| Parametros totales | 162.826.560 (162,83 M), float32 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (configurada) |
| Tipos de cuantizacion | No disponible (el repo publica pesos safetensors en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico, 651 MB) |
| Capas / hidden / cabezas | 30 / 576 / 9 (3 cabezas KV, GQA) |
| Vocabulario | 49.152 |
| Checkpoint base | sai-org/Kirb-LH-Mini |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Llama, con 30 capas, dimension oculta de 576, 9 cabezas de atencion y 3 cabezas KV mediante Grouped-Query Attention (GQA), lo que reduce el coste de memoria del KV cache durante la inferencia. El vocabulario es de 49.152 tokens y la ventana de contexto configurada es de 8.192 tokens.

El entrenamiento se realizo sobre tres fuentes: el split de entrenamiento de GSM8K (7.473 problemas unicos presentados en formato `User:/Assistant:`, que generan 13.946 pares), 39.500 problemas de aritmetica sintetica verificados por maquina y 90.000 filas muestreadas del corpus Kirb Heavy Reasoning Distillation Data. Tras aplicar un filtro de longitud de 1.024 tokens, se usaron 113.722 pares de entrenamiento. La configuracion fue de 2e-05 de learning rate con schedule lineal y 10% de warmup, batch efectivo de 16 (8 por dispositivo en 2 GPUs), precision fp16 con gradient checkpointing. El run estaba planificado para 14.216 pasos pero se trunco a 9.001 pasos (1,27 de 2 epocas, 144.016 muestras vistas) por presupuesto de tiempo, con una perdida final de entrenamiento de 0,1852 y 32.423 segundos de reloj en 2x Tesla T4. El split de test de GSM8K nunca se uso en entrenamiento. No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares de instruccion-respuesta.

## Capacidades

- Generacion de texto causal en ingles con formato de prompt `User:/Assistant:`.
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, especialmente cuando se usa el formato de prompt visto en entrenamiento (0-shot `User:/Assistant:`).
- Generacion de cadenas de razonamiento paso a paso para problemas de palabras con operaciones aritmeticas basicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma documentada.
- Capacidades multilingues: limitadas al ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre formatos de prompt: el modelo permite estudiar como el formato de instruccion (`User:/Assistant:` frente a `Question:/Answer:`) afecta al rendimiento en tareas de razonamiento, dado que el autor publica mediciones emparejadas en ambos protocolos.
- Experimentacion controlada con ajuste fino: sirve como caso de estudio de un fine-tuning truncado por presupuesto de tiempo, util para investigar el impacto de la truncacion en el rendimiento final.
- Prototipado de asistentes aritmeticos: se puede integrar en demos que resuelvan problemas de palabras sencillos, siempre con revision humana de las salidas.
- Evaluacion de gates de calidad: util para construir y probar harness de evaluacion (por ejemplo, exact-match sobre el numero final) en pipelines de CI de modelos.
- Destilacion y generacion de datos sinteticos de razonamiento: el modelo puede usarse para generar cadenas de razonamiento en ingles que luego se filtren y verifiquen.
- Educacion y divulgacion: adecuado para demostrar en entornos docentes el comportamiento de un modelo pequeno especializado en matematicas y sus limitaciones.
- Pruebas de despliegue en hardware modesto: con 162,83 M de parametros y pesos de 651 MB, permite validar pipelines de inferencia en GPUs de gama baja o incluso CPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Mediciones locales emparejadas sobre el split de test completo de GSM8K (1.319 items, decodificacion greedy, exact-match sobre el numero final). El autor declara explicitamente `official_protocol=false`; no son puntuaciones oficiales de leaderboard.

| Protocolo | Base Kirb-LH-Mini | Este checkpoint | Delta | Significacion |
|---|---:|---:|---:|---|
| 5-shot `Question:/Answer:` (estandar) | 19/1319 = 1,4405% | 12/1319 = 0,9098% | -7 (-0,53 pp) | z = -1,27, no significativo |
| 0-shot `User:/Assistant:` | 16/1319 = 1,2130% | 77/1319 = 5,8378% | +61 (+4,62 pp) | z = +6,49 |

Perdida de validacion en el split mixto del run (split de datos, no benchmark): 2,6310 antes y 0,0964 despues. Otras familias de benchmarks (ARC, HellaSwag, PIQA, WinoGrande) no se volvieron a medir para este checkpoint y el autor no emite ninguna afirmacion sobre su comportamiento tras el pase de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 651 MB; en fp16 unos 326 MB. Con contexto de 8.192 tokens, el KV cache con GQA (3 cabezas KV) es moderado, por lo que la inferencia completa cabe comodamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090). El entrenamiento documentado se realizo en 2x Tesla T4, lo que indica que el modelo es viable en GPUs de gama de entrada de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien es viable en CPU para prototipado.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan variantes GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos en la informacion proporcionada, por lo que la comparativa de rendimiento se indica como no disponible. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar de la familia Llama.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Kirb-LH-Mini-GSM8K | 162,83 M | 8.192 | Apache 2.0 | en | Hugging Face |
| SmolLM-135M | 135 M | no disponible en esta ficha | Apache 2.0 | en | Hugging Face |
| Qwen2.5-0.5B | 494 M | no disponible en esta ficha | Apache 2.0 | multilingue | Hugging Face |

Los datos de SmolLM-135M y Qwen2.5-0.5B se incluyen solo como referencia estructural de categoria; no se han medido sus resultados en GSM8K en la informacion disponible, por lo que no se afirma superioridad ni inferioridad de rendimiento.

## Limitaciones y advertencias

- Rendimiento absoluto bajo en GSM8K: 5,84% en el mejor protocolo (0-shot), lejos de ser util para resolucion fiable de problemas matematicos sin supervision.
- El protocolo 5-shot estandar no mejoro; el delta medido (-0,53 pp) esta dentro del ruido y el autor lo reporta como ausencia de ganancia.
- Entrenamiento truncado: solo se completaron 9.001 de 14.216 pasos planificados (1,27 de 2 epocas), por lo que el modelo no alcanzo el regimen de entrenamiento previsto.
- Las metricas publicadas son mediciones locales emparejadas, no puntuaciones oficiales de leaderboard; no deben presentarse como tales.
- Riesgo de alucinacion: al ser un modelo pequeno especializado en un formato concreto, es probable que genere cadenas de razonamiento plausibles pero incorrectas fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse con GSM8K y datos sinteticos, hereda los sesgos y limitaciones de esas fuentes.
- Limitacion de idioma: solo se declara ingles; no hay garantia de comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor excluye explicitamente el uso no supervisado en decisiones de alto riesgo (medico, legal, financiero o de seguridad critica).
- No se han medido benchmarks de sentido comun o conocimiento general (ARC, HellaSwag, PIQA, WinoGrande) tras el ajuste, por lo que se desconoce si el pase de matematicas degrada otras capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sai-org/Kirb-LH-Mini-GSM8K
- Checkpoint base Kirb-LH-Mini: https://huggingface.co/sai-org/Kirb-LH-Mini
- Dataset Kirb Heavy Reasoning Distillation Data: https://huggingface.co/datasets/sai-org/Kirb-Heavy-Reasoning-Distill-Data
- Salida de evaluacion: `evals/report.json` (en el repositorio del modelo)
- Metricas del modelo base: `evals/base_metrics.json` (en el repositorio del modelo)
