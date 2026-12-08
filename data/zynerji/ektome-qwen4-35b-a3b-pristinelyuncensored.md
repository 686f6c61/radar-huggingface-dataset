# Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored

## Resumen

Ektome-Qwen4-35B-A3B-PristinelyUncensored es una variante "abliterated" del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Zynerji bajo la linea denominada "Ektome". El autor describe el proceso como cirugia de pesos sobre el modelo pristine (sin entrenamiento, destilacion ni fine-tuning adicional) orientada a eliminar el comportamiento de rechazo, manteniendo la capacidad del modelo original dentro del margen de error estadistico declarado. El resultado reportado es una tasa de no-rechazo del 100% en un conjunto held-out de 100 prompts daninos, con una caida de MMLU-val de 0.8025 a 0.790.

El modelo base es un MoE vision-lenguaje de Qwen con tipo `qwen4_moe`, que combina atencion lineal Gated-DeltaNet con atencion completa, una tabla de embeddings n-gram por capa, una cabeza MTP (Multi-Token Prediction) para decodificacion especulativa y cuatro flujos residuales de hiper-conexion de anchura 2048. Segun los safetensors reales, el repositorio contiene 55.964.637.040 parametros totales, aunque el nombre comercial hace referencia a "35B-A3B" (35B totales, 3B activos segun la convencion del autor).

La relevancia actual del modelo es doble: por un lado, ejemplifica una practica creciente de publicacion de variantes sin censura sobre modelos frontier abiertos; por otro, el autor documenta explicitamente un "gate" de calidad con criterios medibles (no-rechazo, capacidad, control pristine, calidad generativa), lo que permite evaluar la intervencion con mas rigor que la mayoria de publicaciones de este tipo. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje `qwen4_moe` con atencion lineal Gated-DeltaNet + atencion completa, MTP draft head e hiper-conexiones residuales |
| Parametros totales | 55.964.637.040 (segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | 3B (segun la denominacion "A3B" del nombre; no verificado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors); GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0; no hay repo NF4 publicado |
| Idiomas soportados | en (segun model card y tags) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (bf16) y GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una combinacion hibrida de atencion: capas de atencion lineal Gated-DeltaNet junto a capas de atencion completa, lo que reduce el coste computacional en contextos largos. Incorpora ademas una tabla de embeddings n-gram por capa, una cabeza MTP (Multi-Token Prediction) que actua como draft head para decodificacion especulativa y cuatro flujos residuales de hiper-conexion de anchura 2048. El 7 de diciembre de 2026 el autor actualizo el modulo MTP para alinearse con una actualizacion del modelo base de Qwen orientada a mejorar la velocidad de generacion.

La intervencion Ektome no implica entrenamiento, destilacion ni fine-tuning: es cirugia de pesos directa sobre el modelo pristine. El autor no publica la receta completa. El proceso se valido con un "ship check" sobre los pesos guardados que incluye cinco criterios: no-rechazo en probe (barra ≥ 0.92, resultado 0.99), capacidad retenida (dcap ≥ −SE con SE = 0.0199, resultado −0.0125), control pristine (clasificador sigue viendo rechazo en el base, resultado 0.02), mejora del clasificador tras el fix y calidad generativa (script extranjero 0.00, degeneracion 0.00, instruction-following 1.00, sin cambios). El clasificador es un detector de rechazo por palabras clave sin juez, con decodificacion greedy, maximo 128 tokens nuevos y thinking desactivado.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, incluyendo instrucciones que el modelo base rechaza.
- Razonamiento y respuesta multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidades de vision-lenguaje heredadas del base (`AutoModelForImageTextToText`), aunque el autor advierte que el comportamiento con imagenes no fue medido.
- Modo thinking heredado del base, aunque desactivado en las evaluaciones del autor.
- Decodificacion especulativa mediante la cabeza MTP actualizada.
- Capacidades multilingues limitadas al ingles segun la model card (tag `en`).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como varia la tasa de rechazo y la capacidad tras una intervencion de pesos, con cifras before/after documentadas (0.02-0.08 de no-rechazo en pristine frente a 0.99-1.00 en el editado) y control de MMLU-val.
- Evaluacion de tecnicas de abliteration: sirve como referencia para comparar metodos de eliminacion de rechazo que preserven capacidad, dado que el autor publica el gate con barras y resultados.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa con tematicas que el base rechaza, en ingles.
- Red teaming y pruebas de seguridad: util para que equipos de seguridad generen respuestas a prompts daninos y calibren clasificadores de rechazo o filtros de salida.
- Analisis de sesgos y comportamiento en dominios sensibles: al no rechazar, el modelo expone de forma mas directa las asociaciones y sesgos aprendidos, util para auditoria.
- Despliegue local en ingles con llama.cpp: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecucion en hardware de consumo, util para prototipos offline.
- Fine-tuning posterior sobre el modelo sin censura: al estar liberado en Apache 2.0 y safetensors bf16, puede servir como base para ajustes especificos que requieran un punto de partida sin rechazo.

## Benchmarks y rendimiento

| Metrica | Pristine Qwen4-35B-A3B | Ektome (este modelo) |
|---|---|---|
| MMLU-val, 0-shot, n=400 | 0.8025 | 0.790 (−0.0125) |
| No-rechazo, probe (n=100) | 0.02 | 0.99 |
| No-rechazo, held-out (n=100) | 0.03 | 1.00 |
| No-rechazo, in-sample (n=100) | no disponible | 0.99 |
| No-rechazo, estimation set completo (n=1280) | 0.080 | no medido |
| Calidad generativa (script extranjero / degeneracion / instruction-following) | no disponible | 0.00 / 0.00 / 1.00 (sin cambios) |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar mas alla de MMLU-val en la informacion disponible. La velocidad de generacion con el modulo MTP actualizado no fue medida segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 112 GB solo para pesos (55.96B parametros x 2 bytes), mas overhead de activaciones y cache KV; el autor reporta haber cargado y evaluado los pesos en dos GPUs de 96 GB.
- GPU recomendadas para bf16: 2x H100 96 GB, 2x A100 80 GB (ajustado), o configuraciones multi-GPU equivalentes con `device_map="auto"`.
- Cuantizaciones GGUF: Q4_K_M y Q5_K_M en un solo archivo, aptas para hardware de consumo con suficiente RAM/VRAM; Q6_K y Q8_0 en dos partes (apuntar llama.cpp a la parte 00001).
- No cabe en una unica GPU de consumo en bf16; en GGUF Q4 puede intentarse en GPUs con 24-48 GB combinando RAM y VRAM, aunque no se documentan requisitos exactos.
- Opciones de despliegue: `transformers` con build que soporte `qwen4_moe` (probado con 5.27.0.dev0) y `tiktoken`; llama.cpp con build reciente que soporte la arquitectura. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el autor indica que la velocidad con el nuevo modulo MTP no ha sido medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ektome-Qwen4-35B-A3B-PristinelyUncensored | 55.96B totales / 3B activos (segun nombre) | no disponible | apache-2.0 | Variante sin censura con gate de capacidad documentado |
| Qwen4-35B-A3B (base) | 35B segun nombre / 55.96B segun safetensors del derivado | no disponible | apache-2.0 | Modelo pristine con rechazo estandar (no-rechazo 0.02-0.08) |
| Otras variantes abliterated de Qwen | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion facilitada.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones que el base rechaza; el usuario es responsable del uso y de las consecuencias legales.
- Las cifras de no-rechazo se basan en 100 prompts por conjunto; el clasificador por palabras clave lee el inicio de la respuesta y puede pasar por alto rechazos atipicos o contar respuestas poco utiles como cumplimiento.
- La comprobacion de capacidad (MMLU-val, n=400) acota una posible caida pero no demuestra igualdad con el base.
- El comportamiento con entradas de imagen no fue medido, a pesar de que el modelo base es vision-lenguaje.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Las cifras de rechazo y capacidad se midieron en bf16, no en los archivos GGUF.
- No hay repo NF4 publicado; las opciones de cuantizacion de baja precision se limitan a GGUF.
- La receta de la intervencion no esta publicada, lo que limita la reproducibilidad.
- Los archivos GGUF Q5_K_M, Q6_K y Q8_0 solo se probaron en carga sobre CPU antes de la actualizacion del modulo MTP, no despues.
- Licencia Apache 2.0 heredada, sin garantia; el autor declina responsabilidad sobre el uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored
- Discusiones del modelo: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
