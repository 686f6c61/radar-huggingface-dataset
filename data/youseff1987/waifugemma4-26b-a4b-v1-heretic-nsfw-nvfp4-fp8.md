# Youseff1987/WaifuGemma4-26b-a4b-v1-heretic-NSFW-NVFP4-FP8

## Resumen

WaifuGemma4-26b-a4b-v1-heretic-NSFW-NVFP4-FP8 es una cuantizacion de precision mixta, lista para vLLM, del modelo de rol WaifuGemma4-26B-A4B v1, al que se le ha incorporado el ajuste "Heretic" de eliminacion de rechazos procedente de yukiworks/gemma-4-26B-A4B-it-heretic-NSFW. Lo publica el usuario Youseff1987 y deriva, en ultima instancia, de la familia Gemma 4 de Google. El problema que resuelve es practico: permitir servir un modelo de rol sin censura de gran tamano en hardware con memoria limitada, combinando FP8 y NVFP4 en un unico checkpoint de aproximadamente 17 GB.

La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) de la familia Gemma 4, con torre de vision, lo que habilita entrada image-text-to-text ademas de generacion de texto conversacional. El checkpoint real en safetensors declara 14.386.943.566 parametros, aunque el nombre comercial hace referencia a "26b-a4b" (26 mil millones totales con 4 mil millones activos en el modelo base sin cuantizar). La cuantizacion no altera el numero de parametros logicos del modelo base, pero el recuento efectivo del fichero difiere.

Es relevante ahora porque demuestra un patron de despliegue reproducible: cuantizacion mixta con compressed-tensors, decodificacion especulativa mediante un drafter MTP y soporte de vision en vLLM, con metricas de rendimiento concretas sobre una DGX Spark. Su orientacion a contenido para adultos y su caracter "uncensored" lo sitúan en un nicho muy especifico, no en el uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de la familia Gemma 4, con torre de vision (image-text-to-text) |
| Parametros totales | 14.386.943.566 (segun safetensors del checkpoint cuantizado); el nombre comercial referencia 26B-A4B del modelo base |
| Parametros activos | 4B (segun denominacion "a4b" del modelo base; no verificado en el checkpoint) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de servicio con `--max-model-len 65536`) |
| Tipos de cuantizacion | Precision mixta compressed-tensors: FP8 (E4M3, per-channel, activaciones dinamicas per-token) y NVFP4 (pack-quantized) para expertos MoE; embeddings, router, norms y torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 8-bit, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con componentes de atencion y MLP denso, mas una torre de vision heredada de Gemma 4. La cuantizacion se organiza en dos grupos: el grupo 0 aplica FP8 float-quantized a las proyecciones de atencion (q/k/v/o) y al MLP denso del modelo de lenguaje, con pesos per-channel E4M3 y activaciones dinamicas per-token (sin calibracion); el grupo 1 aplica NVFP4 nvfp4-pack-quantized a los expertos MoE, tomando `input_global_scale` de nvidia/Gemma-4-26B-A4B-NVFP4, que comparte base. Embeddings, router, normas y torre de vision permanecen en bf16.

El proceso de creacion consta de dos pasos documentados por el autor. Primero, un merge: se parte de hiwaifu-research/WaifuGemma4-26b-a4b-v1 en bf16 y se calcula la diferencia de pesos del ajuste Heretic (gemma-4-26B-A4B-it-heretic-NSFW menos el gemma-4-26B-A4B-it original), que solo afecta a los pesos `o_proj` de atencion, sumandola al modelo WaifuGemma. Segundo, la cuantizacion al esquema compressed-tensors descrito. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Como innovacion tecnica destacable, el despliegue admite decodificacion especulativa con el drafter google/gemma-4-26B-A4B-it-assistant (MTP) y parser de razonamiento `gemma4`.

## Capacidades

- Generacion de texto conversacional orientada a rol (roleplay), con contenido sin censura y posibilidad de material para adultos.
- Entrada de imagen y texto (image-text-to-text) mediante la torre de vision de Gemma 4; probado con una imagen de 512x512 que produjo 286 tokens de prompt y una descripcion correcta en unos 4 segundos.
- Razonamiento con parser dedicado (`--reasoning-parser gemma4`) en vLLM.
- Decodificacion especulativa mediante modelo drafter MTP, con aceptacion de borradores del 51-67 %.
- Soporte de contexto largo de hasta 65.536 tokens con KV cache en FP8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.

## Casos de uso

- Roleplay conversacional sin censura: el modelo esta afinado para mantener personajes y conversaciones multi-turno, con contexto de hasta 65.536 tokens que permite conservar historial extenso de rol.
- Servicio de personajes virtuales con memoria larga: gracias a la ventana de contexto y al KV cache en FP8, se puede mantener una sesion de rol prolongada sin truncar el historial.
- Despliegue en hardware de gama unica: el checkpoint de unos 17 GB permite servir el modelo en una DGX Spark (GB10) con decodificacion de 64-86 tok/s, adecuado para prototipos y entornos de investigacion.
- Generacion de descripciones de imagen en contextos creativos: la torre de vision permite responder a imagenes con texto narrativo, util en herramientas de escritura asistida o juegos de rol con soporte visual.
- Investigacion sobre alineacion y eliminacion de rechazos: el ajuste Heretic sobre `o_proj` sirve como caso de estudio reproducible de como un cambio localizado de pesos altera el comportamiento de rechazo.
- Evaluacion de cuantizacion mixta FP8/NVFP4: el modelo es un banco de pruebas para medir el impacto de combinar FP8 en atencion y NVFP4 en expertos MoE sobre calidad y throughput en vLLM.
- Pipelines de generacion creativa por lotes: con prefill de aproximadamente 6.400 tok/s, se pueden procesar lotes de prompts narrativos en entornos de investigacion o generacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de servicio sobre DGX Spark (GB10), single stream, con MTP n=2:

| Metrica | Valor |
|---|---|
| Decodificacion | 64-86 tok/s |
| Aceptacion de borradores (MTP) | 51-67 % |
| Prefill | ~6.400 tok/s |
| Peso cargado en vLLM | 17,3 GiB |
| Tamano del checkpoint | ~17 GB |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa unos 17 GB y vLLM carga 17,3 GiB de pesos; a ello hay que sumar la KV cache FP8 para el contexto configurado (hasta 65.536 tokens), por lo que se recomienda un margen adicional de memoria.
- GPU recomendadas: DGX Spark (GB10) es la plataforma probada por el autor; por tamano, tambien resultan adecuadas GPU con 24 GB o mas, como RTX 4090, L40S, A100 o H100, aunque no se han verificado en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB de VRAM (por ejemplo RTX 4090), segun el tamano del checkpoint, aunque no se documenta prueba directa.
- Opciones de despliegue: vLLM, probado con `nvcr.io/nvidia/vllm:26.11-py3` (vLLM 0.33 dev). Requiere `VLLM_USE_V2_MODEL_RUNNER=0` para entrada de imagen, ya que con el runner V2 por defecto la primera peticion con imagen provoca un fallo CUDA en el vision pooler de Gemma 4.
- Latencia y throughput: decodificacion de 64-86 tok/s, prefill de aproximadamente 6.400 tok/s y aceptacion de borradores del 51-67 % en DGX Spark, single stream, con MTP n=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaifuGemma4-26b-a4b-v1-heretic-NSFW-NVFP4-FP8 | 14,4B en checkpoint (base 26B-A4B) | 65.536 | FP8 + NVFP4 mixta | Apache-2.0 | Hugging Face, vLLM |
| hiwaifu-research/WaifuGemma4-26b-a4b-v1 | 26B-A4B (base) | no disponible | bf16 | Apache-2.0 | Hugging Face |
| yukiworks/gemma-4-26B-A4B-it-heretic-NSFW | 26B-A4B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| nvidia/Gemma-4-26B-A4B-NVFP4 | 26B-A4B (base) | no disponible | NVFP4 | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos de los que deriva, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: es un modelo de rol sin censura cuyas salidas pueden incluir material adulto; no es apto para todas las audiencias y requiere controles de acceso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo de rol, prioriza coherencia narrativa sobre veracidad factual.
- Sesgos conocidos: no documentados en la informacion disponible, pero el ajuste Heretic elimina mecanismos de rechazo, lo que puede incrementar respuestas inapropiadas o daninas.
- Limitaciones de idioma: no se especifican los idiomas soportados; el modelo base Gemma 4 es multilingue, pero no hay confirmacion para esta variante.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado y su idoneidad legal recaen sobre el desplegador.
- Caveat de produccion: con el runner V2 por defecto de vLLM, la entrada de imagen provoca un fallo CUDA en el vision pooler; es obligatorio usar `VLLM_USE_V2_MODEL_RUNNER=0`.
- Compatibilidad: requiere vLLM con soporte de compressed-tensors y NVFP4 (probado en vLLM 0.33 dev); no se garantiza funcionamiento en otras versiones o backends.
- El recuento de parametros del checkpoint (14,4B) difiere de la denominacion comercial (26B-A4B), lo que puede confundir en el calculo de requisitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youseff1987/WaifuGemma4-26b-a4b-v1-heretic-NSFW-NVFP4-FP8
- Modelo base WaifuGemma4: https://huggingface.co/hiwaifu-research/WaifuGemma4-26b-a4b-v1
- Ajuste Heretic NSFW: https://huggingface.co/yukiworks/gemma-4-26B-A4B-it-heretic-NSFW
- Escalas NVFP4 de referencia: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Drafter para decodificacion especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
