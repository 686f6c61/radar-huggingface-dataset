# pomazanbohdan/Tess-4.5-26B-A3B-Prime-v1.1-Basalt

## Resumen

Tess-4.5-26B-A3B-Prime-v1.1-Basalt es un empaquetado cuantizado en un unico archivo `.basalt` del modelo Tess-4.5-26B-A3B, un modelo MoE multimodal (image-text-to-text) desarrollado originalmente por migtissera. Sobre el checkpoint base se ha fusionado a nivel de pesos completos el adaptador LoRA anti-bucle Prime v1.1 (`lora-v3.1`) de nokeepai, entrenado originalmente sobre Inkling-2-Mini, y se ha cuantizado el resultado con el conversor de Basalt 0.10.0.

El pack es autocontenido: incluye tronco en Q8, expertos enrutados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), proyector de vision, tokenizador con plantilla de chat, el drafter especulativo DSpark de Tess y metadatos de generacion. Su relevancia practica reside en que comprime un modelo de 26B parametros totales (A3B activos) en 18,26 GiB, con contexto verificado de hasta 262.144 tokens usando KV en FP8, y lo ejecuta en una GPU consumer de 24 GB (RTX 5090 Laptop) con decodificacion especulativa integrada.

El modelo esta orientado a tareas de razonamiento y generacion de texto con entrada de imagen, en ingles, y se distribuye bajo licencia Apache-2.0 tanto el base como el adaptador y el pack resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con proyector de vision y drafter especulativo DSpark; protocolo de chat Tess / Inkling-2 |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (maximo probado con KV en fp8) |
| Tipos de cuantizacion | Tronco Q8; expertos enrutados NVFP4 (capas 0-19) y MXFP8 (capas 20-23); KV cache FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack unico autocontenido de 10 secciones, 19.606.374.286 B / 18,260 GiB) |

## Arquitectura y entrenamiento

El modelo base Tess-4.5-26B-A3B es un transformer de arquitectura Mixture of Experts con 26B parametros totales y 3B activos por token, equipado con un proyector de vision que lo habilita como modelo image-text-to-text. Incluye un drafter especulativo DSpark (archivo `mtp.safetensors` de 635.801.416 B, ventana de verificacion 16) que acelera la decodificacion mediante decodificacion especulativa. El checkpoint base de migtissera pesa 19.526.019.168 B en safetensors.

El pack que nos ocupa se construye en dos fases documentadas por el autor. Primero se fusiona el adaptador LoRA Prime v1.1 de nokeepai (rank 32, alpha 32, escala 1.0, 1.458.496.465 B) sobre el checkpoint completo con `merge_adapter.py --parts attn_experts --rounding stochastic --seed 0 --device cpu`, proceso de 2.352 s que modifica 144 tensores de atencion y 48 de expertos (240 tensores reescritos verificados, 1.004 intactos, supervivencia del delta proyectado del 0,9564). Despues se convierte con Basalt 0.10.0 (`--trunk q8`, 16 workers, 443,1 s) a un unico pack de 10 secciones. El adaptador se entreno originalmente sobre Inkling-2-Mini y su aplicacion a Tess-4.5-26B-A3B es experimental.

## Capacidades

- Generacion de texto y razonamiento en ingles, con control de esfuerzo de razonamiento (`reasoning-effort: xhigh` en la configuracion probada).
- Entrada de imagen (pipeline image-text-to-text) mediante proyector de vision en modo `dynamic` (0,598 GiB).
- Decodificacion especulativa integrada mediante el drafter DSpark.
- Modo de razonamiento extendido con presupuesto de tokens de respuesta (`answer-room: 8192`).
- El adaptador Prime v1.1 esta orientado a mitigar bucles de generacion (anti-loop).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto en una ventana de hasta 262.144 tokens, lo que permite gestionar conversaciones multi-turno con historial largo y capturas o documentos adjuntos sin truncar el contexto.
- Analisis de documentos con vision: extraccion y resumen de informacion de capturas, diagramas o paginas escaneadas, combinando el proyector de vision con el razonamiento extendido del modelo.
- Razonamiento de largo alcance en un solo paso: tareas que requieren cadenas de razonamiento extensas (la configuracion probada usa `reasoning-effort: xhigh` y hasta 8.192 tokens de respuesta), como analisis de codigo o resolucion de problemas tecnicos.
- Despliegue en estaciones de trabajo con GPU consumer: el pack de 18,26 GiB cabe en una GPU de 24 GB (probado en RTX 5090 Laptop) con KV en FP8, lo que permite inferencia local de un MoE de 26B sin infraestructura de datacenter.
- Servicio de inferencia de baja latencia: con decodificacion especulativa DSpark y cuantizacion NVFP4/MXFP8 se midieron 140,5 t/s de decodificacion y 1,53-1,60 s de TTFT en el hardware de prueba, adecuado para aplicaciones interactivas.
- Evaluacion comparativa interna de calidad y velocidad: el autor uso el pack para pruebas propias (hardbench A+B) de deteccion de bugs y medicion de rendimiento, un uso valido para equipos que necesitan validar cuantizaciones y merges de LoRA antes de produccion.
- Generacion asistida con mitigacion de bucles: el adaptador anti-loop Prime v1.1 reduce el consumo de tokens de razonamiento (4.838 frente a 18.325 en la tarea A respecto a la version v1.0), util en pipelines donde los bucles de generacion degradan coste y latencia.

## Benchmarks y rendimiento

Los unicos datos disponibles son pruebas internas del autor (hardbench A+B, 2026-12-20), no verificadas por terceros y con una sola muestra por tarea; se incluyen solo como referencia relativa.

| Tarea | Puntuacion | Tiempo total | TTFT | Decodificacion | Prefill | Completion / Reasoning | Fallos |
|---|---:|---:|---:|---:|---:|---|---|
| A | 59/61 | 71 s | 1,53 s | 141,7 t/s | 4.892 t/s | 9.861 / 4.838 | #20, #39 |
| B | 78/80 | 93 s | 1,60 s | 139,3 t/s | 5.006 t/s | 12.745 / 7.142 | #56, #79 |
| Total | 137/141 | 164 s | — | 140,5 t/s media | — | — | — |

La version predecesora Prime v1.0 obtuvo la misma puntuacion (137/141) en 242 s, por lo que v1.1 reduce el tiempo total un 32 % con igual calidad. Pruebas realizadas con `temp=1.0` en una NVIDIA RTX 5090 Laptop de 24 GB con 63,4 GB de RAM.

## Requisitos de hardware

- VRAM para inferencia: el pack ocupa 18,26 GiB en disco; con KV en FP8 y contexto de 262.144 tokens se probo en una GPU de 24 GB (RTX 5090 Laptop), por lo que 24 GB es el minimo practico documentado.
- GPU recomendadas: NVIDIA RTX 5090 Laptop 24 GB (hardware de prueba del autor). No hay datos de rendimiento en A100, H100 ni otras GPU en la informacion disponible.
- GPU consumer: si cabe en una RTX 5090 de 24 GB; no se documenta si cabe en GPU de 16 GB o menos.
- Opciones de despliegue: servidor Basalt 0.10.0 (`basalt serve --config basalt_config.json`), la unica opcion documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: TTFT de 1,53-1,60 s, decodificacion de ~140 t/s y prefill de ~4.900-5.000 t/s en el hardware de prueba.
- Requisitos adicionales: 63,4 GB de RAM en el sistema probado (Windows).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-v1.1-Basalt | 26B totales / 3B activos | 262.144 (probado) | Apache-2.0 | Pack `.basalt` en Hugging Face, runtime Basalt 0.10.0 |
| Tess-4.5-26B-A3B (base) | 26B totales / 3B activos | no disponible | Apache-2.0 | Checkpoint safetensors en Hugging Face (migtissera) |
| Inkling-2-Mini (origen del adaptador) | no disponible | no disponible | Apache-2.0 (adaptador) | Hugging Face (nokeepai) |

No se dispone de datos de benchmarks independientes que permitan comparar el rendimiento frente a alternativas de la misma categoria; la unica comparacion documentada es con la version Prime v1.0 del mismo pack (misma puntuacion, 32 % menos de tiempo).

## Limitaciones y advertencias

- El merge del adaptador Prime v1.1 sobre Tess-4.5-26B-A3B es experimental: el adaptador se entreno sobre Inkling-2-Mini, no sobre Tess, y la model card lo califica explicitamente como merge experimental.
- Los benchmarks incluidos son pruebas internas del autor con una sola muestra, orientadas a deteccion de bugs y velocidad, no evaluaciones independientes; no deben usarse como garantia de calidad.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no hay datos especificos en la informacion disponible, pero el modelo esta orientado a razonamiento generativo y no se documentan mecanismos de grounding.
- La cuantizacion NVFP4/MXFP8 de los expertos y Q8 del tronco introduce perdida de precision respecto al checkpoint base; el autor mide una supervivencia del delta del 0,9564 tras el merge, pero no hay evaluacion de degradacion por cuantizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes heredados (base de migtissera y adaptador de nokeepai, ambos Apache-2.0 segun la model card).
- Dependencia de runtime: el pack solo es utilizable con el servidor Basalt 0.10.0; no hay conversion documentada a GGUF ni a otros formatos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- La configuracion probada limita `max-running: 1`, por lo que no hay datos de concurrencia ni de throughput en batching.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/pomazanbohdan/Tess-4.5-26B-A3B-Prime-v1.1-Basalt
- Modelo base Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Adaptador Prime v1.1 (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Adaptador Prime LoRA: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA
