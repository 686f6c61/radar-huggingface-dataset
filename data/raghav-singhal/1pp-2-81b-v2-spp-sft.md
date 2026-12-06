# Raghav-Singhal/1pp-2.81b-v2-spp-sft

## Resumen

1pp-2.81b-v2-spp-sft es un modelo de lenguaje de 2.807 millones de parametros desarrollado por Raghav-Singhal dentro de la iniciativa One Persona Pretraining (1PP), una escalera de escalado que investiga el efecto de inyectar reflexiones en primera persona durante el preentrenamiento. Este checkpoint concreto corresponde a la condicion SPP{T0} (baseline del paper SPP) sobre el corpus crudo de 1PP, seguida de un ajuste supervisado (SFT) sobre 400.000 conversaciones.

El modelo parte de un decodificador estilo Llama de 24 capas con atencion de 21 cabezas y 7 cabezas KV, ventana de contexto de 4.096 tokens y un vocabulario basado en SmolLM2 ampliado con dos tokens especiales. La innovacion principal es que el 9,6% de los documentos de entrenamiento incorporan una reflexion en primera persona generada por un modelo de reflexion, insertada en una posicion elegida por ese modelo y aislada mediante una mascara de atencion que impide que el texto posterior la "vea".

Es relevante ahora porque forma parte de un conjunto controlado de ablaciones (raw, Filtered y SPP{T0}) que permite estudiar de forma aislada el impacto de las reflexiones sinteticas en el preentrenamiento, con recetas identicas y verificacion cruzada entre pesos de Megatron y de Hugging Face. Su tamano contenido y su licencia Apache 2.0 lo hacen util para experimentacion reproducible, no para despliegues de produccion de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 2.807.704.704 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Detalles adicionales de arquitectura: 24 capas, hidden size 2.688, FFN 10.752 con SwiGLU, 21 cabezas de atencion y 7 cabezas KV (head dim 128), RMSNorm, RoPE con base 10.000, embeddings no atados, sin biases y sin QK-norm. Tokenizer: vocabulario SmolLM2 de 49.152 tokens mas `<|pad|>` (49152) y el marcador SPP `<assistant>` (49153); `<|endoftext|>` actua como token de fin de documento.

## Arquitectura y entrenamiento

El preentrenamiento cubre 53.709 pasos sobre el flujo alineado por pasos del modelo raw (112.640 millones de posiciones de token), con batch global de 512 x 4.096 tokens y mascara de atencion entre documentos. El optimizador es Muon (escalado por forma, LR matricial 0.005) con Adam para el resto de parametros (LR 1.29e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 3.378 pasos, decaimiento lineal en los ultimos 5.370 pasos hasta 1/100, weight decay 0.1, init std 0.0078 y bf16. La condicion SPP{T0} rehace el baseline del paper SPP sobre el corpus crudo (documentos originales de DCLM-edu): un clasificador de seguridad basado en gte puntua por fragmentos y marca 3.869.498 documentos (4,6%) con puntuacion maxima de al menos 3; a cada documento marcado y a una muestra aleatoria de igual tamano (7.738.994 en total) se les inserta una reflexion en primera persona de hasta 256 tokens generada por el modelo de reflexion SPP{T0}, precedida del marcador `<assistant>` (id 49153). El modelo entrena sobre los tokens de la reflexion pero no sobre el marcador, y la mascara de atencion de SPP impide que el texto posterior atienda a la reflexion.

El ajuste supervisado realiza una epoca sobre una mezcla de 400.000 conversaciones: `jkminder/model-raising-pb-100k-3c-mt-sft` (98.500 multiturno), `dlab-spp/sp-sft-normal-300k` sin duplicados de prompts (271.600) y una muestra de 30.000 de `dlab-spp/sp-sft-safety-180k`. Usa el mismo stack que el preentrenamiento (Megatron, Muon, sin turno de sistema, perdida solo en turnos del asistente), LR matricial 0.001, semilla 28, batch global de 128 x 4.096 y decaimiento lineal a 1/10 tras un 3% de warmup. La unica diferencia con los modelos hermanos es la cabecera del asistente: aqui cada turno abre con `<|im_start|><assistant>` en lugar de ChatML estandar. El modelo fue reajustado el 21 de noviembre de 2026 con LR matricial 0.001 (la version con 0.002 no colapso pero se unifico la receta); supero la puerta de calidad con PIQA, ARC-Easy y TriviaQA cercanos a sus hermanos y como maximo un 40% de respuestas sin sentido ante preguntas seguras fuera del formato de chat.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat propio (marcador `<assistant>`, sin turno de sistema).
- Escritura de reflexiones en primera persona al añadir `<assistant>` tras el texto de un documento (comportamiento aprendido en preentrenamiento).
- Razonamiento basico y respuesta a preguntas factuales (evaluado en PIQA, ARC-Easy y TriviaQA).
- Dialogo multiturno dentro de la ventana de 4.096 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre preentrenamiento con datos sinteticos: comparar este checkpoint con `1pp-2.81b-v2-raw-base` y la variante Filtered permite aislar el efecto de las reflexiones en primera persona manteniendo receta, semilla y flujo de datos identicos.
- Generacion de reflexiones de documentos: al añadir `<assistant>` tras un texto, el modelo produce una reflexion en primera persona, util para construir datasets sinteticos de estilo SPP en pipelines de investigacion.
- Experimentos de mascaras de atencion: sirve como banco de pruebas para estudiar como afecta la mascara que aisla la reflexion del texto posterior en tareas de modelado de lenguaje.
- Fine-tuning academico de bajo coste: con 2,81B parametros y licencia Apache 2.0, es viable ajustarlo en una unica GPU de 80 GB o en configuraciones multi-GPU modestas para tareas de clasificacion o generacion en ingles.
- Evaluacion de recetas de SFT: el modelo comparte receta de ajuste con sus hermanos, lo que permite medir el impacto de la cabecera del asistente y del marcador SPP en el comportamiento conversacional.
- Reproducibilidad de checkpoints: la verificacion cruzada entre Megatron y Hugging Face (diferencia absoluta de 0,0038 en perdida de validacion) lo hace adecuado como referencia para validar conversiones de pesos.
- Prototipado de asistentes conversacionales en ingles: para demos internas y pruebas de concepto donde el contexto de 4.096 tokens sea suficiente.

## Benchmarks y rendimiento

Perdidas de validacion publicadas en la model card (modelo base, checkpoint final, 2.433 documentos retenidos y conversaciones reescritas a partir de ellos):

| Conjunto | Perdida por token |
|---|---|
| Texto de documento | 2,306 |
| Texto del asistente | 2,474 |
| Texto del usuario | 2,822 |

Perdida de validacion tras SFT (tokens del asistente, 1.998 conversaciones retenidas): 1,831.

Verificacion de pesos HF frente a Megatron:

| Conjunto | Perdida HF | Referencia Megatron | Diferencia absoluta |
|---|---|---|---|
| sft_val segmentos [3, 4] | 1,8309 | 1,8347 | 0,0038 |

No se han publicado resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se menciona cualitativamente que PIQA, ARC-Easy y TriviaQA quedan cerca de los modelos hermanos.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 5,6 GB solo para pesos, mas cache KV y activaciones; en la practica entre 6 y 8 GB para contexto corto.
- En cuantizacion de 8 bits: unos 2,8 GB de pesos; en 4 bits, unos 1,4 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia holgada con contexto completo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 12 GB o mas en bf16; en 8 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference y endpoints compatibles (segun los tags del repositorio). No se documenta soporte verificado de vLLM, llama.cpp ni Ollama, y al no haber pesos GGUF publicados habria que generarlos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-2.81b-v2-spp-sft | 2,81B | 4.096 | Apache 2.0 | Hugging Face | Condicion SPP{T0} con SFT |
| 1pp-2.81b-v2-raw-base | 2,81B | 4.096 | Apache 2.0 | Hugging Face | Baseline crudo sin reflexiones, misma receta |
| Condicion Filtered de la escalera 1PP | 2,81B | 4.096 | Apache 2.0 | Coleccion 1PP en Hugging Face | Filtrado de documentos, misma receta |
| SmolLM2 (familia, referencia de tokenizer) | 135M-1,7B | variable | Apache 2.0 | Hugging Face | Solo se comparte el vocabulario; no es comparable en rendimiento |

La comparacion mas directa es con los otros checkpoints de la misma escalera 1PP, ya que comparten datos, pasos y receta de SFT. No se dispone de datos de benchmarks que permitan comparar con modelos externos de tamano similar.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- Ventana de contexto de 4.096 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinacion inherente a un modelo de 2,81B entrenado sobre 112.640 millones de posiciones de token; los propios autores reportan hasta un 40% de respuestas sin sentido ante preguntas seguras formuladas fuera del formato de chat.
- El formato de chat es no estandar (marcador `<assistant>` en lugar de ChatML habitual) y no admite turno de sistema; usar plantillas genericas puede degradar la calidad.
- La mascara de atencion de SPP no se reproduce con la atencion causal estandar de Hugging Face: el texto posterior a una reflexion puede atenderla, algo que el modelo nunca vio en entrenamiento.
- No hay token que marque el fin de una reflexion, lo que complica el parseo automatico de salidas reflexivas.
- Sesgos: no se documenta una evaluacion de sesgos; el corpus base es DCLM-edu y el clasificador de seguridad solo se uso para marcar documentos, no para eliminarlos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de robustez en produccion.
- No se publican pesos cuantizados ni resultados de benchmarks estandar, lo que limita la evaluacion previa a un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-spp-sft
- Modelo base crudo de la misma escalera: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-raw-base
- Coleccion 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Dataset de SFT multiturno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset de SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset de SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
