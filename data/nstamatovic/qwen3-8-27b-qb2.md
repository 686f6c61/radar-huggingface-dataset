# nstamatovic/qwen3.8-27b-qb2

## Resumen

`qwen3.8-27b-qb2` es un paquete de despliegue publicado por el usuario `nstamatovic` que sirve el modelo `Qwen/Qwen3.8-27B` del equipo Qwen sobre hardware Tenstorrent p300x2 (QuietBox 2). El paquete no contiene pesos en sentido estricto: incluye el código de servidor y los manifiestos necesarios para descargar dos checkpoints externos, el modelo principal (`Qwen/Qwen3.8-27B`) y un modelo borrador (`incoai/Qwen3.8-27B-DFlash2`) empleado para decodificación especulativa. En el arranque, los pesos se convierten al formato BFP4 del chip, con tráfico BFP8 entre chips.

El modelo base es un transformer híbrido de 64 capas que combina capas Gated DeltaNet con capas de atención completa. La propuesta del paquete es ofrecer chat y asistencia de código en una sola QuietBox 2 con un rendimiento declarado de 274 tok/s para un usuario único, decodificación voraz y una decodificación especulativa que el autor describe como sin pérdida, verificando cada token propuesto por el modelo principal.

Es relevante ahora porque muestra el estado del soporte de modelos de 27B en aceleradores Tenstorrent mediante el stack `tt-model-manager` y `tt-cli`, con perfiles de servicio que escalan de un usuario con 65.536 tokens de contexto a ocho usuarios concurrentes con 8.192 tokens cada uno. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó el 23 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 64 capas: Gated DeltaNet más capas de atención completa |
| Parámetros totales | 27B (según el nombre del modelo base; no se detalla en la model card) |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | 65.536 tokens en el perfil `1-user`; 8.192 tokens por usuario en los perfiles `4-users` y `8-users` |
| Tipos de cuantización | BFP4 para los pesos, BFP8 para el tráfico entre chips |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Conversión a BFP4 en el arranque desde los checkpoints de `Qwen/Qwen3.8-27B` y `incoai/Qwen3.8-27B-DFlash2` |
| Hardware objetivo | Tenstorrent p300x2 (QuietBox 2, 2x p300c) |
| Modelo borrador | `incoai/Qwen3.8-27B-DFlash2` (decodificación especulativa) |
| Repositorio | 1,0 GB |
| Stack de servicio | `tt-model-manager` 0.1.0, esquema de manifiesto 5.1; `tt-metal` en el commit `d23220d645f1d1212736656a2f44566673b09abd` |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.8-27B` es un transformer híbrido de 64 capas que alterna capas Gated DeltaNet, un mecanismo de atención lineal con estado recurrente, con capas de atención completa. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la capacidad de recuperación de la atención completa. La model card del paquete no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se han incluido en la información disponible.

La innovación técnica del paquete es la decodificación especulativa con un modelo borrador independiente, `incoai/Qwen3.8-27B-DFlash2`. Cada token propuesto por el borrador se verifica con el modelo completo, de modo que la salida coincide token a token con la decodificación voraz sin especulación. El paquete ejecuta el modelo sobre el motor TTNN de Tenstorrent, convierte los pesos a BFP4 en cada arranque y compila los kernels la primera vez, un proceso que tarda varios minutos.

## Capacidades

- Generación de texto para chat y asistencia de código, con decodificación voraz.
- Modo de razonamiento activado por defecto; se puede desactivar por petición con `"chat_template_kwargs": {"enable_thinking": false}`.
- API HTTP con formato OpenAI: `POST /v1/chat/completions` con streaming y sin streaming, `GET /v1/models` y `GET /health`.
- Los parámetros `temperature` y `top_p` se ignoran; la decodificación es siempre voraz.
- `max_tokens` tiene un valor por defecto de 1.024.
- Las herramientas se pasan a la plantilla de chat, pero las llamadas a herramientas no se parsean a respuestas estructuradas.
- Solo texto: no admite entrada de imagen ni vídeo.
- No se dispone de información sobre capacidades multilingües en la documentación del paquete.

## Casos de uso

- Asistencia de código en un único puesto de trabajo: el perfil `1-user` ofrece hasta 65.536 tokens de contexto y 274 tok/s de decodificación, adecuado para iteraciones interactivas sobre repositorios medianos.
- Chat interactivo de baja latencia: con 138 ms de TTFT y 1,24 s de tiempo extremo a extremo en el perfil `1-user` (prompt de 1.024 tokens, salida de 256), el modelo responde en tiempos compatibles con conversación en tiempo real.
- Servicio interno para equipos pequeños: los perfiles `4-users` y `8-users` permiten atender a 4 u 8 usuarios simultáneos con 8.192 tokens de contexto cada uno, lo que encaja en herramientas internas de consulta sobre documentación o código.
- Evaluación de modelos sobre Tenstorrent: el paquete fija las versiones de `tt-metal`, del código y de los checkpoints, lo que facilita reproducir resultados de GSM8K y HumanEval en hardware p300x2.
- Bananco de pruebas de decodificación especulativa: la verificación token a token con el modelo completo permite medir el impacto de un modelo borrador sin alterar la salida final.
- Integración con clientes OpenAI: al exponer `/v1/chat/completions`, el servidor deja conectarse con clientes compatibles con la API de OpenAI, con la restricción de que la decodificación es voraz.
- Razonamiento de varios pasos: el modo thinking está activado por defecto, lo que es útil en tareas que requieren cadenas de razonamiento, siempre que se adicional el presupuesto de tokens.

## Benchmarks y rendimiento

| Evaluación | Thinking activado | Thinking desactivado | Prompts |
|---|---|---|---|
| GSM8K | 96,7 % | 97,2 % | 1.319 |
| HumanEval | 95,7 % | 95,1 % | 164 |

Estas evaluaciones usaron decodificación voraz, con hasta 15.360 tokens con thinking activado y 4.096 con thinking desactivado.

Rendimiento del servidor medido en una QuietBox 2 (2x p300c) con prompts reales de chat, código y JSON, decodificación voraz y media sobre las peticiones:

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | Prefill tok/s/usuario | Decode tok/s/usuario | E2EL (s) |
|---|---|---|---|---|---|---|---|---|
| 1-user | 1.024 | 256 | 1 | 6 | 138 | 7.438 | 274 | 1,24 |
| 4-users | 1.024 | 128 | 4 | 4 | 333 | 3.076 | 99 | 1,42 |
| 4-users | 35-61 | 128 | 4 | 4 | 181 | 252 | 136 | 1,08 |
| 8-users | 1.024 | 128 | 8 | 8 | 593 | 1.726 | 59 | 2,30 |
| 8-users | 35-61 | 128 | 8 | 8 | 322 | 138 | 99 | 1,53 |

Para los perfiles de 4 y 8 usuarios, el E2EL corresponde al tiempo hasta que termina la última respuesta. No se han publicado comparativas con el modelo base sin especulación en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 (QuietBox 2 con 2x p300c). No se documenta soporte para GPU convencionales.
- No se proporcionan requisitos de VRAM por ser hardware no GPU; el modelo se ejecuta con pesos en BFP4 y tráfico BFP8 entre chips.
- Despliegue mediante Docker y el CLI de Tenstorrent: `tt serve nstamatovic/qwen3.8-27b-qb2` o, sin `tt-cli`, `tt-model serve nstamatovic/qwen3.8-27b-qb2`.
- El primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `[SERVER READY]`.
- Cada arranque posterior convierte los pesos al formato del chip y tarda entre 1,5 y 3 minutos además de la compilación.
- El servidor escucha en el puerto 20000, o en el siguiente puerto libre si está ocupado.
- Los dos checkpoints (modelo principal y borrador) se descargan en la caché de Hugging Face y no van incluidos en la imagen.
- Rendimiento declarado: 274 tok/s de decodificación para un usuario y 2,30 s de E2EL con 8 usuarios concurrentes, según la tabla anterior.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de alternativas ni comparativas con el mismo modelo en otros aceleradores o con otros modelos de tamaño similar.

## Limitaciones y advertencias

- Solo texto: no se admite entrada de imagen ni vídeo.
- El contexto es de 8.192 tokens por usuario en los perfiles `4-users` y `8-users`; solo `1-user` llega a 65.536 tokens.
- Decodificación voraz exclusivamente: `temperature` y `top_p` se ignoran, lo que impide diversidad controlada en la generación.
- Las herramientas se pasan a la plantilla de chat, pero las llamadas a herramientas no se convierten en respuestas estructuradas.
- Con el modo thinking activado, el razonamiento puede superar el límite de tokens: ocurrió en 2 de los 164 problemas de HumanEval con un límite de 15.360 tokens.
- Validado únicamente en una QuietBox 2; no hay información sobre otras configuraciones de hardware.
- El arranque exige 1,5 a 3 minutos adicionales de conversión de pesos después de la primera compilación de kernels.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la model card.
- Restricciones de licencia: todo el paquete es Apache-2.0, incluidos Qwen3.8-27B, el modelo borrador DFlash2, `tt-metal` y el código de servicio; no se indican restricciones adicionales para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte depende del autor a través de las discusiones de Hugging Face.

## Enlaces

- Repositorio del paquete: https://huggingface.co/nstamatovic/qwen3.8-27b-qb2
- Discusiones del paquete: https://huggingface.co/nstamatovic/qwen3.8-27b-qb2/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo borrador: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent y requisitos previos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- `tt-metal` (commit de referencia): https://github.com/tenstorrent/tt-metal/commit/d23220d645f1d1212736656a2f44566673b09abd
- Contacto de soporte del producto: support@tenstorrent.com
