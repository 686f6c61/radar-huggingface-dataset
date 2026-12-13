# scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt

## Resumen

Qwen4-35B-A3B-sparrow-Basalt es un empaquetado de pesos derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, editado mediante abliteration con la herramienta Heretic para eliminar los mecanismos de rechazo. El autor del empaquetado es scronkfinkle y el modelo resultante se distribuye en el formato propietario de Basalt, un motor de inferencia con soporte para cuantizacion NVFP4 y MXFP8 orientado a hardware Blackwell.

El paquete incluye el encoder de vision, la capa MTP (multi-token prediction) y el drafter DFlash 2 de RadixArk para decodificacion especulativa, lo que lo convierte en un artefacto multimodal image-text-to-text listo para servir con el binario `basalt serve`. Se ofrecen dos variantes: NVFP4 (32,0 GiB) como opcion rapida y compacta, y MXFP8 (57,6 GiB) como opcion de mayor fidelidad respecto a BF16.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de cuantizacion de un MoE multimodal grande sobre una unica GPU profesional Blackwell; por otro, advierte de que se trata de un modelo abliterado, es decir, con los rechazos eliminados, lo que traslada al usuario toda la responsabilidad sobre el uso. La licencia declarada es Apache 2.0, heredada del modelo base y del drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, con capa MTP y drafter DFlash 2 para decodificacion especulativa |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens configurados en el ejemplo de servicio (`--max-context 262144`); probado a 32K |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) + int8 denso + FP8 hyper-connections + IQ4_NL n-gram; MXFP8 (expertos) + Q8_0 denso + int8 head; tambien GGUF y checkpoint NVFP4 separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt); tambien GGUF y NVFP4 en repos separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa (dato inferido del comentario sobre el routing y el KLD), 35.000 millones de parametros totales y 3.000 millones activos por token. Incorpora un encoder de vision para entrada image-text-to-text y una capa MTP (multi-token prediction) que acelera la generacion. El paquete anade el drafter DFlash 2 de RadixArk (revision 162f0a55), un modelo de decodificacion especulativa que propone tokens candidatos validados por el modelo principal.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card (numero de tokens, composicion del dataset, fases de RLHF o DPO). Lo que si se documenta es el post-entrenamiento aplicado por el autor del paquete: una edicion de abliteration con Heretic que elimina los rechazos del modelo original, seguida de cuantizacion con ModelOpt (calibrada para NVFP4) y empaquetado con el conversor propio de Basalt. La variante MXFP8 se obtiene por redondeo directo desde BF16, sin calibracion. El resultado es un derivado modificado: los pesos no son identicos a los del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se puede desactivar por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.
- Entrada multimodal image-text-to-text: el encoder de vision lee formas geometricas y texto impreso en imagenes, segun las pruebas del autor.
- Razonamiento multi-paso y preguntas de razonamiento con thinking activado (verificado en la prueba del pack NVFP4).
- Decodificacion especulativa integrada mediante el drafter DFlash 2, con tasas de aceptacion de borradores del 60-94 % segun el tipo de tarea.
- Generacion estructurada: el benchmark reporta un rendimiento notablemente superior en modo structured (1.183 tokens/s en NVFP4) frente a prosa libre (416 tokens/s).
- Soporte de contexto largo configurable hasta 262.144 tokens (no probado por el autor mas alla de 32K).
- Capacidades multilingues: no disponible (no se documentan idiomas).
- Tool calling y function calling: no disponible (no se menciona en la model card).
- Capacidades de agente: no disponible (no se documenta explicitamente).

## Casos de uso

- Asistente multimodal de documentacion tecnica: el modelo puede recibir capturas de pantalla o diagramas junto con texto y responder preguntas sobre ellos, gracias al encoder de vision y a la ventana de contexto configurable hasta 262K tokens.
- Generacion de codigo estructurado en pipelines: el alto throughput en modo structured (1.183 tokens/s en NVFP4) y la salida JSON/DSL lo hacen adecuado para generar configuraciones, esquemas o parches en integracion continua.
- Razonamiento sobre repositorios grandes: con contexto de hasta 262K tokens puede ingerir varios ficheros de codigo y razonar sobre ellos en una sola pasada, aunque el autor no ha validado el contexto largo.
- Procesamiento por lotes de imagenes con texto: extraccion y descripcion de contenido en capturas, formularios o figuras, aprovechando el pipeline image-text-to-text.
- Despliegue en una unica GPU profesional: el pack NVFP4 (32 GiB) cabe en una RTX PRO 6000 Blackwell y permite servir un MoE de 35B con vision sin repartir entre tarjetas, lo que simplifica la infraestructura.
- Investigacion sobre abliteration y cuantizacion: sirve como caso de estudio reproducible de edicion de pesos con Heretic y de evaluacion KLD/top-1 frente a BF16 en un MoE de 256 expertos.
- Prototipado de agentes conversacionales sin restricciones de rechazo: util en entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin filtros, asumiendo la responsabilidad de uso.

## Benchmarks y rendimiento

Calidad (`basalt-bench --kld 100`, wikitext-2, 100 fragmentos de 512 tokens, frente a los logits del modelo sparrow en BF16, una RTX PRO 6000 Blackwell):

| Pack | KLD media | KLD mediana | KLD p99 | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|
| MXFP8 | 0,0322 | 0,0131 | 0,306 | 92,34 % | 7,526 |
| NVFP4 | 0,0719 | 0,0274 | 0,772 | 88,83 % | 7,525 |
| BF16 (referencia) | — | — | — | — | 7,494 |

Referencias adicionales aportadas por el autor: el BF16 evaluado contra si mismo con distinto tamano de lote da KLD 0,015 y top-1 95,2 %; el GGUF Q8_0 da KLD 0,027; el checkpoint NVFP4 de RadixArk empaquetado con los mismos pasos y evaluado contra el Qwen4-35B-A3B original da 0,0754 de KLD y 88,62 % de top-1.

Velocidad (`basalt-bench`, una RTX PRO 6000 Blackwell Workstation a 400 W, drafting DFlash 2, tokens/s, una ejecucion por caso):

| Pack | Prompt 16K | Chat | Structured | Prose | Borradores aceptados (chat / structured / prose) |
|---|---:|---:|---:|---:|---|
| NVFP4 | 25.538 | 583 | 1.183 | 416 | 69 / 93 / 60 % |
| MXFP8 | 18.591 | 521 | 911 | 388 | 71 / 94 / 61 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para NVFP4: 32,0 GiB de pesos mas KV cache; con `--kv int8` y contexto de 32K el autor lo ejecuta en una RTX PRO 6000 Blackwell (96 GB). El contexto a 262K exige mucho mas espacio de KV cache.
- VRAM para MXFP8: 57,6 GiB de pesos; Basalt rechaza repartir este pack entre varias tarjetas o usar peer cards, por lo que necesita una unica GPU con al menos 58 GiB libres mas contexto.
- GPU recomendadas: RTX PRO 6000 Blackwell (unica configuracion probada). No se ha validado en A100, H100, RTX 4090 ni otras tarjetas.
- Cabe en consumer GPU: el pack NVFP4 de 32 GiB no cabe en una RTX 4090 (24 GB); requeriria GPUs de 48 GB o mas. No hay datos de otras consumer.
- Opciones de despliegue: binario `basalt serve` (motor propio, version 0.7.2, commit 35f16a8a0); tambien existe variante GGUF para llama.cpp en repositorio separado.
- Latencia y throughput: ver tabla de velocidad; el prompt de 16K se procesa a 25.538 tokens/s en NVFP4 y 18.591 en MXFP8. El autor no ha probado peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow-Basalt NVFP4 | 35B totales / 3B activos | hasta 262K (probado 32K) | 0,0719 | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B-sparrow-Basalt MXFP8 | 35B totales / 3B activos | hasta 262K (probado 32K) | 0,0322 | Apache 2.0 | Hugging Face, formato Basalt |
| RadixArk Qwen4-35B-A3B NVFP4 | 35B totales / 3B activos | no disponible | 0,0754 | Apache 2.0 (segun base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16, base) | 35B totales / 3B activos | no disponible | referencia (PPL 7,494) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos competidores de otros fabricantes. El pack MXFP8 reduce el KLD a menos de la mitad respecto al NVFP4 y mejora el top-1 en 3,5 puntos, a costa de casi duplicar el espacio en disco y perder velocidad (521 frente a 583 tokens/s en chat).

## Limitaciones y advertencias

- Modelo abliterado: los rechazos han sido eliminados con Heretic, por lo que respondera a peticiones que el modelo original declina. El usuario es responsable del uso y de lo que construya sobre el.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos; el autor no aporta datos al respecto.
- Contexto largo no validado: aunque se configura hasta 262.144 tokens, el autor solo ha probado 32K. No hay garantias de calidad ni de estabilidad mas alla.
- Sin pruebas de concurrencia: no se ha validado el comportamiento con varias peticiones simultaneas, lo que impide estimar throughput agregado en produccion.
- Hardware muy restringido: solo se ha probado en una RTX PRO 6000 Blackwell; el pack MXFP8 no admite reparto entre GPUs ni peer cards.
- Idiomas no documentados: se desconoce el soporte multilingue real y su calidad.
- Tool calling y capacidades de agente no documentadas: no se puede asumir su funcionamiento sin validacion propia.
- Formato propietario: el formato `.basalt` ata el despliegue al motor Basalt; para otros motores hay que usar el GGUF o el checkpoint NVFP4 en repositorios separados.
- Fidelidad de cuantizacion: el NVFP4 presenta KLD p99 de 0,772, con colas de error apreciables; en tareas sensibles a la distribucion de probabilidad conviene el pack MXFP8 o BF16.
- Licencia Apache 2.0 heredada, pero al ser un derivado modificado conviene revisar las condiciones del modelo base y del drafter DFlash 2 antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Checkpoint NVFP4: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Drafter DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
