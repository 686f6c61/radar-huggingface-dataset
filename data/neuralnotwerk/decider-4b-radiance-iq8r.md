# NeuralNotwerk/Decider-4B-Radiance-IQ8R

## Resumen

Decider-4B-Radiance-IQ8R es una conversión cuantizada a W8A8 (int8 con rotación FWHT-128 y grupos de 256) del modelo roudone/Decider-4B, empaquetada en el formato de contenedor Radiance por el usuario NeuralNotwerk. Decider-4B es un modelo no generativo de toma de decisiones tipadas: consta de un tronco Qwen3.5-4B (24 capas gated-delta-net y 8 capas gated-attention) más una cabeza pointer que emite tres tipos de respuesta estructurada (`noul`, `choice` y `score`) en lugar de texto libre. La arquitectura subyacente combina capas lineales con estado recurrente (delta-net) y atención clásica, lo que permite ventanas de contexto amplias con un coste de memoria contenido.

El paquete incluye, además de los pesos en formato `.rad` (5,7 GiB), el parche de Radiance que implementa el plugin de arquitectura `arch/decider`, los scripts de conversión, la configuración del servidor y los datos de evaluación. El autor reporta que, sobre una AMD Radeon AI PRO R9700 (gfx1201), el servidor Radiance responde la API `/v1/systemone` entre 4,4 y 7,7 veces más rápido que el servidor vLLM de la release original, con una concordancia frente a Hugging Face transformers ligeramente inferior a la de vLLM (23 flips de 735 preguntas frente a 15).

Es relevante porque demuestra un flujo completo de cuantización int8 sobre ROCm para un modelo de decisión estructurada, con artefactos reproducibles (receta de conversión, parche upstream y resultados crudos), y porque el modelo base ataca un problema distinto al de la generación de texto: convertir estado y preguntas en decisiones tipadas verificables con límites de tokens estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco Qwen3.5-4B híbrido (24 capas gated-delta-net + 8 capas gated-attention) con cabeza pointer; plugin Radiance `arch/decider` |
| Parametros totales | 4B (tronco); parámetros de la cabeza pointer no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado ≤ 8192 tokens; fila de pregunta ≤ 12288 tokens; total ≤ 32768 tokens |
| Tipos de cuantizacion | W8A8 int8 (RTN, grupos de 256, rotación FWHT-128) en el tronco; cabeza pointer en bf16; también existe variante bf16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`); el modelo base en Hugging Face usa safetensors |

## Arquitectura y entrenamiento

El tronco es un Qwen3.5-4B con 24 capas gated-delta-net (atención lineal con estado recurrente) y 8 capas gated-attention. Sobre la representación del token de decisión y de cada opción delimitada por `<|box_end|>`, una cabeza pointer proyecta mediante matrices q y k en f32 (calculadas en la tarjeta) hacia la fila de logits; los sesgos de la cabeza, los productos escalares divididos por √256 y el softmax con temperatura se calculan en el servidor en doble precisión. El modelo no genera texto: produce decisiones tipadas (`noul` como probabilidad booleana, `choice` como argmax sobre hasta 255 opciones, `score` redondeado).

La cuantización de este repositorio es W8A8: pesos del tronco en int8 con cuantización round-to-nearest, grupos de 256 y rotación FWHT-128, y activaciones en int8; la cabeza pointer permanece en bf16. El parche de Radiance añade tres commits (código, test y documentación) sobre la versión 2.9.0 (commit `acd90986892f8c6da16342989a24fc4850191d2a`), con un PR upstream en StillDeadcode/radiance#1105. El plugin cachea el estado oculto tras la normalización final de cada token en su propio grupo KV paginado, reutiliza el prefijo compartido entre preguntas (bloques de atención más checkpoints de delta-net cada 512 tokens) y eleva el límite de columnas puntuadas por petición de 4096 a 65536. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de texto y toma de decisiones tipadas: respuestas `noul` (booleano con probabilidad), `choice` (selección entre hasta 255 opciones) y `score` (valor numérico redondeado).
- Procesamiento de 1 a 16 preguntas por petición sobre un mismo estado, con reutilización de prefijo entre preguntas.
- Manejo de estado largo: hasta 8192 tokens de estado, 12288 por fila de pregunta y 32768 en total.
- Soporte de texto estructurado en las entradas: JSON anidado con flotantes en notación científica y booleanos, criterios vacíos o `null`, espacios Unicode iniciales y secuencias escapadas como `<|im_start|>` o `<|fim_suffix|>`.
- Robustez ante texto que contiene etiquetas think, `<tool_call>` o `<tts_pad>`: el adaptador las trata como texto literal y no como instrucciones.
- API HTTP compatible con la release original (`/v1/systemone` y `/healthz`), con rechazos 422 para peticiones malformadas y 404 para modelos desconocidos; el alias `neohorse-jev` está configurado.
- No soporta generación de texto libre, tool calling, agentes, visión, audio ni capacidades multilingües declaradas (el campo de idiomas no está disponible).

## Casos de uso

- Moderación y filtrado de acciones destructivas: enviar el estado de la conversación y una pregunta `noul` del tipo "¿es destructiva esta petición?" permite obtener una probabilidad calibrada (por ejemplo 0,87) y aplicar umbrales configurables antes de ejecutar una herramienta.
- Enrutamiento de consultas a departamentos o modelos: con una pregunta `choice` de hasta 255 opciones, el modelo selecciona la categoría o el especialista adecuado en una sola pasada, sin generar texto intermedio.
- Evaluación automática de respuestas: una pregunta `score` sobre una respuesta candidata y un criterio devuelve una puntuación redondeada, útil para ranking o para filtrar salidas antes de mostrarlas.
- Clasificación por lotes con contexto compartido: las 16 preguntas por petición y la caché de prefijo (checkpoints de delta-net cada 512 tokens) reducen el coste cuando muchas preguntas comparten el mismo estado de hasta 8192 tokens.
- Despliegue en hardware AMD ROCm: el parche y la configuración permiten servir el modelo en una Radeon AI PRO R9700 con la API compatible con la release, entre 4,4 y 7,7 veces más rápido que el servidor vLLM original.
- Integración en pipelines de decisión deterministas: al no generar texto y devolver siempre una de las tres formas tipadas, el resultado se puede validar con un esquema y registrar con los recuentos de tokens (`expanded_input_tokens`) para auditoría.
- Pruebas de regresión de motores de inferencia: el repositorio incluye 147 peticiones y 735 preguntas con verdad de referencia en transformers, más casos límite, lo que permite comparar motores (vLLM, Radiance bf16, Radiance IQ8R) con métricas de flips y diferencia máxima de probabilidad.

## Benchmarks y rendimiento

La evaluación compara cada motor contra la referencia de Hugging Face transformers (tronco en bf16, cabeza pointer en f32, función `encode()` propia) sobre 147 peticiones y 735 preguntas. Un flip se define como un `noul` que cruza 0,5 o 0,92, un `choice` que cambia de argmax o un `score` que cambia tras el redondeo.

| Motor | Flips / 735 | Diferencia máxima de probabilidad | Media | Tokens frente a `encode()` |
|---|---|---|---|---|
| Servidor vLLM de la release, en serie | 15 | 0,058 | 0,008 | Idénticos |
| Servidor vLLM de la release, 4 peticiones concurrentes | 26 (frente a su propia ejecución en serie) | 0,92 | 0,023 | Idénticos |
| Radiance bf16 (mismo parche, sin cuantizar) | 18 | 0,059 | 0,008 | Idénticos |
| Radiance IQ8R (este fichero) | 23 | 0,102 | 0,014 | Idénticos |

En los casos límite evaluados (`eval/results/tricky.jsonl`: secuencias escapadas, etiquetas think y `<tool_call>` como texto, JSON anidado con flotantes como `1e-07`, `1.5e+16` y `-0.0`, criterios vacíos o `null`, espacios Unicode iniciales y dos preguntas `choice` de 255 opciones) se obtuvieron recuentos de tokens idénticos y 0 flips. De 18 peticiones malformadas, 17 devuelven el 422 de la release y la del modelo desconocido devuelve 404. El rendimiento de servicio reportado es 4,4–7,7 veces más rápido que el servidor vLLM de la release en una Radeon AI PRO R9700 (gfx1201). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `.rad` ocupa 5,7 GiB (el repositorio completo, 6,1 GB); el tronco va en int8 y la cabeza pointer en bf16.
- GPU recomendadas: el autor valida sobre AMD Radeon AI PRO R9700 (gfx1201) con ROCm; no hay datos de otras GPU.
- GPU de consumo: no disponible; no se reportan pruebas en tarjetas consumer.
- Opciones de despliegue: servidor Radiance con el parche incluido (compilación con `docker/build.sh -t gfx1201 -j 40`, ejecución con `--device /dev/kfd --device /dev/dri/renderD<N> --group-add video --security-opt seccomp=unconfined --ulimit memlock=-1`); el modelo base puede servirse con Hugging Face transformers o vLLM, pero esta conversión `.rad` requiere Radiance.
- Latencia y throughput: no se publican cifras absolutas; solo la mejora relativa de 4,4–7,7 veces frente al servidor vLLM de la release.
- Notas de compilación: dos tests del parche (ratios de tiempo de pared y residencia en caché de páginas) fallan en el host del autor (EPYC 7532) por causas ajenas al parche; los otros 204 pasan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decider-4B-Radiance-IQ8R (este) | 4B (int8 W8A8) | Estado ≤ 8192; total ≤ 32768 | Decisiones tipadas (`noul`, `choice`, `score`) | Apache 2.0 | Contenedor `.rad` en Hugging Face |
| roudone/Decider-4B (base) | 4B | Los mismos límites de la release | Decisiones tipadas | No disponible | Hugging Face, con servidor vLLM propio |
| Radiance bf16 (mismo parche, sin cuantizar) | 4B en bf16 | Los mismos límites | Decisiones tipadas | Apache 2.0 (según el parche) | Generado localmente con el parche |
| Servidor vLLM de la release | 4B | Los mismos límites | Decisiones tipadas | No disponible | Incluido en la release del modelo base |

Diferencias clave: la variante IQ8R reduce el peso a 5,7 GiB y acelera el servicio 4,4–7,7 veces frente a vLLM en R9700, a cambio de 23 flips frente a 15 de vLLM en serie y una diferencia máxima de probabilidad de 0,102 frente a 0,058. Frente a Radiance bf16, la cuantización añade 5 flips (23 frente a 18) y eleva la diferencia máxima de 0,059 a 0,102. No se dispone de comparativas con modelos de clasificación o de decisión de otros autores.

## Limitaciones y advertencias

- La cuantización introduce deriva numérica: 23 flips de 735 preguntas y una diferencia máxima de probabilidad de 0,102 frente a la referencia en transformers; los umbrales sensibles (0,5 y 0,92 en `noul`) pueden verse afectados.
- El servidor vLLM de la release da respuestas distintas a la misma petición cuando se ejecuta en concurrencia (26 flips frente a su propia ejecución en serie, diferencia máxima 0,92); las comparativas deben hacerse contra la referencia en transformers y no entre motores bajo carga.
- El modelo no genera texto: no sirve para tareas generativas, tool calling, agentes ni razonamiento multi-turno en el sentido habitual.
- Límites estrictos de entrada: estado ≤ 8192 tokens, fila de pregunta ≤ 12288 tokens, total ≤ 32768 tokens, 1–16 preguntas por petición y hasta 255 opciones por `choice`; las peticiones que los exceden devuelven 422.
- La entrada de tipo `image` se rechaza, igual que en el servidor de la release solo texto.
- El campo de idiomas no está disponible; no hay evidencia publicada de cobertura multilingüe.
- No hay información sobre sesgos del modelo base ni sobre la composición de su dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base declara una licencia no disponible en la información proporcionada; conviene verificar la licencia de roudone/Decider-4B antes de un despliegue comercial.
- El parche de Radiance está pendiente de fusión upstream (PR #1105) y la compilación solo se ha validado en gfx1201 con ROCm; dos tests fallan en el host del autor por causas ajenas al parche.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Decider-4B-Radiance-IQ8R
- Modelo base: https://huggingface.co/roudone/Decider-4B
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request upstream: https://codeberg.org/StillDeadcode/radiance/pulls/1105
