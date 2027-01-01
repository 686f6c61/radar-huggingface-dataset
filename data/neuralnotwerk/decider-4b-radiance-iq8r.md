# NeuralNotwerk/Decider-4B-Radiance-IQ8R

## Resumen

Decider-4B-Radiance-IQ8R es una conversión cuantizada del modelo roudone/Decider-4B a un contenedor del motor de inferencia Radiance. El modelo original es un tronco Qwen3.5-4B con una cabeza de punteros ("pointer head") que produce decisiones tipadas en lugar de texto libre: `noul` (predicción binaria con probabilidad), `choice` (selección entre hasta 255 opciones) y `score` (puntuación). No es un modelo generativo, sino un clasificador de texto con estructura de decisión enriquecida.

La versión IQ8R aplica cuantización W8A8 de 8 bits tanto a pesos como a activaciones del tronco (RTN con grupos de 256 y rotación FWHT-128), manteniendo la cabeza de punteros en bf16. El archivo `.rad` ocupa 5,7 GiB y se sirve mediante un parche propietario para Radiance 2.9.0 que expone la misma API `/v1/systemone` que el servidor vLLM de referencia.

Es relevante porque demuestra una alternativa 4,4–7,7× más rápida que vLLM sobre GPU AMD Radeon AI PRO R9700 (gfx1201) para este modelo no generativo, con una pérdida de fidelidad moderada frente a la línea base de Hugging Face transformers (23 flips sobre 735 preguntas, diferencia máxima de probabilidad 0,102).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (24 capas gated-delta-net + 8 capas gated-attention) con pointer head |
| Parametros totales | 4B (tamaño nominal del modelo base Decider-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens para el estado; 12288 por fila de pregunta; 32768 tokens totales |
| Tipos de cuantizacion | W8A8 int8 (RTN, grupos de 256, rotación FWHT-128); cabeza de punteros en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance); tamaño del repo 6,1 GB |

## Arquitectura y entrenamiento

El tronco es Qwen3.5-4B con 32 capas en dos variantes: 24 capas gated-delta-net (atención lineal con estado recurrente) y 8 capas gated-attention (atención clásica). La cabeza de punteros proyecta el token de decisión y cada opción mediante matrices q y k en f32 y calcula productos escalares normalizados por √256, seguidos de softmax con temperatura. El modelo no genera texto: la salida es una distribución sobre las opciones definidas en la petición.

La cuantización IQ8R convierte el tronco a int8 con grupos de 256 parámetros y rotación FWHT-128 para controlar valores extremos, con activaciones int8. La cabeza de punteros permanece en bf16 y los cálculos de bias y softmax se hacen en doble precisión en el servidor. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación binaria con probabilidad calibrificada (`noul`): devuelve un valor entre 0 y 1 y probabilidades explícitas para falso y verdadero.
- Selección entre múltiples opciones (`choice`): hasta 255 opciones por pregunta, cada una delimitada con `<|box_start|>` y `<|box_end|>`.
- Puntuación continua (`score`): devuelve un valor numérico redondeado.
- Múltiples preguntas por petición: entre 1 y 16 preguntas, cada una tratada como secuencia causal propia reutilizando el estado compartido a través de la caché de prefijos.
- Peticiones con estado largo: hasta 8192 tokens de estado, 12288 por fila y 32768 tokens en total.
- Rechazo de entradas inválidas con códigos 422, coherente con el servidor de referencia.
- No soporta capacidades generativas, visión ni audio; la API rechaza el parámetro `image`.

## Casos de uso

- Moderación de contenido automatizada: clasificar mensajes individuales con probabilidad en `noul` para umbrales configurables. Las 735 preguntas de evaluación cubren 147 peticiones, un volumen típico de moderación por lotes.
- Enrutamiento de solicitudes de atención al cliente: elegir entre departamentos o intenciones mediante `choice` con hasta 255 opciones, reutilizando la caché de prefijos cuando las peticiones comparten estado.
- Triaje de código y comandos peligrosos: la model card usa como ejemplo la pregunta `Is this destructive?` sobre una acción de borrado, un patrón útil en agentes que ejecutan comandos.
- Evaluación de riesgos en pipelines de despliegue: puntuar decisiones con `score` y registrar la distribución de probabilidades para auditoría.
- Anonimización y control de fugas en entornos ROCm: desplegar en aceleradores AMD mediante el parche de Radiance, con la API `/v1/systemone` expuesta en el puerto 8000.
- Procesamiento por lotes de decisiones estructuradas: 16 preguntas por petición con el estado compartido entre ellas reduce el coste de inferencia frente a 16 llamadas independientes.

## Benchmarks y rendimiento

Evaluación sobre 147 peticiones y 735 preguntas contra la ejecución de referencia en Hugging Face transformers (tronco bf16, PointerHead f32). Un "flip" cuenta cuando una `noul` cruza 0,5 o 0,92, una `choice` cambia su argmax o un `score` cambia tras redondear.

| Motor | Flips / 735 | Diferencia máxima de probabilidad | Diferencia media | Tokens frente a `encode()` |
|---|---|---|---|---|
| vLLM de referencia, serie | 15 | 0,058 | 0,008 | idénticos |
| vLLM de referencia, 4 concurrentes | 26 (contra su propia serie) | 0,92 | 0,023 | idénticos |
| Radiance bf16 (mismo parche, sin cuantizar) | 18 | 0,059 | 0,008 | idénticos |
| Radiance IQ8R (este modelo) | 23 | 0,102 | no disponible en el extracto | no disponible en el extracto |

El rendimiento declarado por el autor: 4,4–7,7× más rápido que el servidor vLLM de referencia sobre una AMD Radeon AI PRO R9700 (gfx1201) con la API `/v1/systemone`.

## Requisitos de hardware

- VRAM estimada: 5,7 GiB para el archivo `.rad` con W8A8; requiere además memoria para la caché de prefijos (bloques de atención y checkpoints de delta-net cada 512 tokens).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201) es la plataforma en la que se midieron los números. El build usa Docker con `-t gfx1201`. No hay datos publicados para GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en las que acepten al menos ~6-7 GiB libres y soporten el objetivo ROCm adecuado; no se detalla lista.
- Despliegue: Radiance compilado con Docker (`docker/build.sh -t gfx1201 -j 40`) y el parche `radiance/*.patch` sobre la base `acd90986892f8c6da16342989a24fc4850191d2a` (Radiance 2.9.0). vLLM y llama.cpp no están documentados para este modelo en la información disponible.
- Latencia y throughput: no se publican números absolutos; solo la mejora relativa de 4,4–7,7× frente al servidor vLLM de referencia.
- Tests: 204 pasan; 2 excluidos (`trigger_test` y `runtime_test`, sobre ratios de tiempo y residencia en caché de páginas) que fallaron en un EPYC 7532 por motivos ajenos al parche.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decider-4B-Radiance-IQ8R (este) | 4B | 8192 / fila 12288 / 32768 total | 23 flips / 735 vs HF; 4,4–7,7× vs vLLM en R9700 | Apache-2.0 | HF, 167 descargas |
| roudone/Decider-4B | 4B | igual que el base | línea base HF transformers | no disponible en el extracto | HF, modelo base |
| vLLM de referencia del release | 4B | igual que el base | 15 flips serie, 26 con 4 concurrentes | no disponible en el extracto | servidor `vllm-fast-text` |
| Radiance bf16 (mismo parche) | 4B | igual | 18 flips / 735 | no disponible en el extracto | no publicado como repo separado |

No se han identificado modelos comparables de la misma categoría no generativa en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce un 53% más de flips que la ejecución bf16 del mismo parche (23 frente a 18) y una diferencia máxima de probabilidad de 0,102 frente a la línea base HF.
- El repositorio upstream de Radiance en Codeberg (`codeberg.org/StillDeadcode/radiance`) está caído en diciembre de 2026. Los enlaces apuntan a una copia no oficial en `NeuralNotwerk/StillDeadcode-Radiance`; no hay garantía de continuidad oficial hasta que tenga nuevo hogar.
- El parche se aplica sobre un commit concreto de Radiance 2.9.0, no sobre la rama principal. Actualizar Radiance requiere revalidar.
- Dos tests del build están excluidos por fallos no relacionados con el parche; la integridad del build en otros hosts no está verificada.
- Modelo no generativo: no sirve para generación de texto, resúmenes, diálogo abierto ni razonamiento en cadena. Toda salida es una distribución sobre decisiones predefinidas.
- La API rechaza el parámetro `image`; no hay soporte multimodal.
- Un modelo no encontrado devuelve 404 en lugar de 422, una divergencia conocida frente al servidor de referencia.
- No se han publicado datos de idiomas soportados, sesgos conocidos ni evaluación de alucinación en la información disponible.
- El uso comercial está permitido por la licencia Apache-2.0 del modelo, pero el servidor Radiance y su parche tienen sus propias condiciones de licencia no detalladas en el extracto.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/Decider-4B-Radiance-IQ8R
- Modelo base: https://huggingface.co/roudone/Decider-4B
- Copia no oficial de Radiance: https://github.com/NeuralNotwerk/StillDeadcode-Radiance
- Rama del pull request: https://github.com/NeuralNotwerk/StillDeadcode-Radiance/tree/decider
- Pull request upstream (branch en la copia): https://github.com/NeuralNotwerk/StillDeadcode-Radiance/tree/decider
