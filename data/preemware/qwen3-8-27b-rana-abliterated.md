# preemware/Qwen3.8-27B-RANA-abliterated

## Resumen

Qwen3.8-27B-RANA-abliterated es una version modificada del modelo vision-language Qwen/Qwen3.8-27B, publicada por Abliterant bajo el espacio de nombres `preemware` en Hugging Face. La modificacion aplica una tecnica de abliteracion denominada RANA, que elimina del modelo la denominada direccion de rechazo (refusal direction) en el flujo residual, siguiendo el trabajo de Arditi et al. (2024). El resultado es un modelo de 27.781.427.952 de parametros en BF16 (aproximadamente 55,6 GB en 18 shards safetensors) que conserva la arquitectura y las capacidades originales, pero con la alineacion de seguridad practicamente retirada.

El modelo hereda del base la ventana de contexto configurada de 262.144 tokens, aunque las evaluaciones registradas se realizaron con un limite de servicio de 20.480 tokens. Incluye torre de vision (image-text-to-text), cabeza de prediccion multi-token (MTP) para decodificacion especulativa y soporte de tool calling y modo de razonamiento por defecto. Su interes actual es doble: por un lado, sirve como material de investigacion de interpretabilidad y red-teaming sobre comportamiento de rechazo; por otro, permite estudiar hasta que punto la alineacion de un VLM de 27B es separable del resto de sus capacidades sin degradar la torre de vision.

La licencia declarada es Apache-2.0, heredada del modelo base de Qwen, y el repositorio esta etiquetado como compatible con endpoints. No obstante, el propio autor advierte de que se trata de un modelo de investigacion con la seguridad eliminada y que no debe desplegarse de cara al publico sin una capa de moderacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal mixta (linear attention + attention) y torre de vision; familia Qwen3.8, segun tags `qwen3_5` y metadata de la model card |
| Parametros totales | 27.781.427.952 (BF16) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens configurados; evaluacion con limite de servicio de 20.480 tokens |
| Tipos de cuantizacion | BF16 (este repo); familia de release con FP8 (block e4m3), GGUF (Q8_0 a IQ2_M) y MLX (4, 5, 6, 8 bits y BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards, ~55,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con torre de vision que se expone con el pipeline `image-text-to-text`. La model card menciona explicitamente modulos de salida de atencion (`self_attn.o_proj`), de atencion lineal (`linear_attn.out_proj`) y de MLP (`mlp.down_proj`), lo que confirma una arquitectura mixta de atencion estandar y lineal. Ademas incluye una cabeza MTP (multi-token prediction) usada para decodificacion especulativa, con longitud de aceptacion reportada de 2,45 tokens.

Sobre el entrenamiento original del base no se proporcionan datos: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card solo describe el proceso de modificacion: RANA elimina una unica direccion de rechazo en el flujo residual mediante edicion de pesos. Los cambios verificados tensor a tensor frente al modelo base son 131 matrices en total: 17 en `self_attn.o_proj` (16 principales + 1 de la cabeza MTP), 48 en `linear_attn.out_proj`, 65 en `mlp.down_proj` (64 principales + 1 MTP) y 1 en `embed_tokens`. Los 333 tensores de la torre de vision son identicos byte a byte al base, y los 15 tensores de la cabeza MTP estan presentes, con sus dos escritores de residuo editados de la misma forma que el modelo principal. La componente residual maxima a lo largo de la direccion eliminada cae de 0,225 a 0,00122. Una comprobacion independiente con Abliterlitics (commit `9b15eb0`) detecta exactamente 129 tensores cambiados entre los 850 que inspecciona, coherente con lo anterior, ya que la herramienta no inspecciona vision ni MTP. La receta y el codigo de RANA no son publicos.

## Capacidades

- Generacion de texto con modo de razonamiento activado por defecto (etiquetas think), con presupuestos de razonamiento citados de 20.000 a 50.000 tokens para solicitudes tecnicas largas.
- Entrada de imagen (vision-language): pipeline `image-text-to-text` y soporte de imagen configurado en el ejemplo de vLLM (`--limit-mm-per-prompt '{"image": 1, "video": 0}'`).
- Tool calling y function calling, con parser `qwen3_coder` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento en multiples pasos y uso conversacional multi-turno.
- Decodificacion especulativa mediante cabeza MTP con `num_speculative_tokens` de 2 y aceptacion de 2,45.
- Comportamiento de rechazo reducido de forma deliberada, orientado a investigacion de robustez.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de interpretabilidad: estudiar como se codifica la direccion de rechazo en un VLM de 27B comparando activaciones del base y del modelo abliterado en prompts controlados, aprovechando que la torre de vision es identica byte a byte.
- Red-teaming y evaluacion de robustez: generar conjuntos adversarios de prompts para medir la eficacia de filtros de moderacion externos frente a un modelo sin rechazo propio, antes de desplegar capas de seguridad en produccion.
- Analisis de separabilidad de alineacion: comprobar si editar 131 matrices de salida afecta a capacidades de vision, codigo o razonamiento, usando la evaluacion del base como linea base y el limite de servicio de 20.480 tokens para pruebas reproducibles.
- Extraccion de capacidades de codigo en pipelines de CI/CD: el soporte de tool calling con parser `qwen3_coder` y el modo de razonamiento permiten integrarlo en agentes que invocan herramientas de compilacion o tests, con el limite de contexto configurado a nivel de servicio.
- Asistente interno de analisis de imagenes: tareas de descripcion, extraccion de datos de capturas o diagramas y preguntas sobre documentos escaneados, siempre en entorno interno y con filtro de salida.
- Generacion de respuestas tecnicas extensas: gracias a un presupuesto de generacion de 16.384 tokens y ventanas de servicio ampliables, es adecuado para documentacion, analisis de codigo y redaccion tecnica larga en entornos de investigacion.
- Banco de pruebas de servidores de inferencia: el modelo sirve para validar configuraciones de vLLM 0.30.0 con decodificacion especulativa MTP y entrada multimodal en un unico perfil de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares; solo reporta verificaciones internas del proceso de abliteracion (tensores cambiados, magnitud residual de la direccion eliminada, aceptacion especulativa de 2,45).

## Requisitos de hardware

- VRAM para BF16: aproximadamente 55,6 GB de pesos; el autor indica que cabe en una GPU de 80 GB o superior. Habria que sumar el espacio de la cache KV, que con 20.480 tokens de contexto y 262.144 configurados puede ser considerable.
- Alternativa de menor memoria: la build FP8 (bloque e4m3, mismo layout que la FP8 oficial de Qwen) ocupa 30,9 GB y reduce aproximadamente a la mitad la memoria de pesos.
- Cuantizaciones GGUF: rango de 10,0 a 28,6 GB (Q8_0 a IQ2_M, con ficheros de vision y MTP), lo que permite ejecucion en GPUs de consumo con los niveles bajos.
- MLX para Apple Silicon: de 16,1 a 54,7 GB segun cuantizacion (4, 5, 6, 8 bits y BF16), con drafter MTP.
- Despliegue: probado en vLLM 0.30.0 con `--dtype bfloat16 --max-model-len 20480 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder` y especulacion MTP; tambien disponibles llama.cpp (GGUF) y MLX.
- En GPUs Blackwell fue necesario `VLLM_USE_FLASHINFER_SAMPLER=0`.
- Latencia y throughput: no disponible (solo se cita longitud de aceptacion especulativa de 2,45).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| preemware/Qwen3.8-27B-RANA-abliterated | 27,78B | 262.144 configurados / 20.480 en evaluacion | Sin benchmarks publicados; rechazo reducido | Apache-2.0 | Hugging Face (345 descargas, 1 like) |
| Qwen/Qwen3.8-27B (base) | 27,78B | 262.144 configurados | Sin datos en la informacion proporcionada | Apache-2.0 | Hugging Face |
| abliterant/Qwen3.8-27B-RANA-abliterated-FP8 | 27,78B | No disponible en detalle | Mismo origen; el autor remite a su card | Apache-2.0 | Hugging Face, 30,9 GB |
| abliterant/Qwen3.8-27B-RANA-abliterated-GGUF | 27,78B | No disponible en detalle | Mismo origen; ficheros con vision y MTP | Apache-2.0 | Hugging Face, 10,0-28,6 GB |

No se dispone de datos de rendimiento de otros modelos abliterados de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con la alineacion de seguridad retirada: producira contenido que el modelo base rechaza. El autor lo declara fuera de alcance para despliegue publico o de cara al usuario final sin una capa de moderacion independiente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad, factualidad ni de tasa de errores; los datos quedan por determinar en cada caso de uso.
- El contexto declarado de 262.144 posiciones no esta respaldado por evaluaciones: las pruebas registradas usan un limite de servicio de 20.480 tokens.
- Idiomas soportados no disponibles en los metadatos; no se puede asumir cobertura multilingue sin verificacion.
- La licencia Apache-2.0 se hereda de Qwen, pero el usuario es responsable de cumplir la legislacion aplicable y los terminos de la plataforma donde se usen las salidas.
- La receta y el codigo de RANA no son publicos, lo que limita la reproducibilidad exacta del proceso de abliteracion.
- El repositorio registra un numero bajo de descargas y likes (345 y 1), por lo que la validacion por parte de la comunidad es escasa.
- La edicion afecta tambien a la cabeza MTP: aunque el autor reporta que la especulacion sigue funcionando (aceptacion 2,45), cualquier cambio de runtime que dependa de esa cabeza debe revalidarse.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/preemware/Qwen3.8-27B-RANA-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del desarrollador: https://abliterant.ai/
- Notas de investigacion: https://abliterant.ai/research/rana-refusal-ablation
- Todos los formatos: https://abliterant.ai/models
- Organizacion Abliterant en Hugging Face: https://huggingface.co/abliterant
- Build FP8: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-FP8
- Build GGUF: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-GGUF
- Build MLX: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-MLX
- Herramienta de verificacion Abliterlitics: https://github.com/dreamfast/abliterlitics
