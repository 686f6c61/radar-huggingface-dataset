# WarlaxZ/Qwen3.8-27B-NVFP4-QAD-NInfer-V100

## Resumen

Qwen3.8-27B-NVFP4-QAD-NInfer-V100 es un artefacto de inferencia publicado por el usuario WarlaxZ que empaqueta el checkpoint cuantizado de NVIDIA Qwen3.8-27B-NVFP4-QAD en el contenedor nativo `.ninfer` del motor NInfer (repositorio ashalliants/ninfer-3090). No es un checkpoint de Transformers ni una distribucion en safetensors o GGUF: requiere los ejecutables de ese proyecto, compilados desde master con fecha posterior al 26 de noviembre de 2026, para poder cargarse. El modelo subyacente es Qwen3.8-27B, un transformer multimodal de 27.000 millones de parametros con torre de vision y contexto de 262.144 tokens, cuantizado por NVIDIA mediante destilacion con conciencia de cuantizacion (QAD) contra el modelo BF16 de referencia.

El interes practico del artefacto es que permite ejecutar pesos NVFP4 y FP8 en una Tesla V100, GPU sin hardware FP4 ni FP8, porque NInfer ensancha esos formatos por software y los enruta por sus mismas rutas de streaming y tensor cores. Ademas integra en un unico fichero de 20,4 GB la torre de vision, la cabeza especulativa MTP y el drafter DFlash2, de modo que un solo despliegue sirve decodificacion especulativa, entrada de imagen y texto conversacional a traves de endpoints compatibles con OpenAI y con la API de Messages de Anthropic.

La relevancia es doble: por un lado demuestra que la cuantizacion NVFP4 de NVIDIA puede aprovecharse en hardware Ampere/Volta mediante traduccion de formato en el motor; por otro, ofrece una variante de mayor fidelidad que la conversion Q4/Q5 propia del proyecto, a costa de velocidad de decodificacion (99 frente a 110 tok/s en codigo, 64 frente a 77 tok/s en prosa, sobre V100 con MTP3 servido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision, proyecciones GDN y cabeza especulativa MTP (detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 27.000 millones (27B nominal, segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (dos carriles compartiendo el contexto completo en la configuracion servida) |
| Tipos de cuantizacion | NVFP4 (MLP, `lm_head` y la mayoria de proyecciones GDN), FP8 (attention y resto de GDN), Q8 en el embedding de tokens, INT8 en la cache KV |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (NVIDIA Open Model Agreement) |
| Formato de pesos | `.ninfer` (contenedor nativo de NInfer; no safetensors ni GGUF) |

Otros datos del artefacto: fichero unico `qwen3_8_27b_nvfp4_qad.ninfer` de 20.386.365.952 bytes (18,99 GiB), SHA-256 `7c62491a31ce950f8ad2053861f03843dd1c75064028ab2e072607b6a8dadcb1`. La revision inicial (sin DFlash2) pesaba 18.159.548.164 bytes. Tamano del repositorio en Hugging Face: 38,5 GB. Modelo base: `nvidia/Qwen3.8-27B-NVFP4-QAD` (revision `cd46ab575a5a687f0bc3e54251016fc2cc1a6aef`) y `Qwen/Qwen3.8-27B`.

## Arquitectura y entrenamiento

El checkpoint original lo produjo NVIDIA con Model Optimizer aplicando destilacion con conciencia de cuantizacion: el Qwen3.8-27B en BF16 actua como profesor y genera objetivos a nivel de token, y los pesos cuantizados se entrenan para que sus valores NVFP4 reproduzcan esa distribucion. La arquitectura subyacente es un transformer multimodal con torre de vision, proyecciones GDN (atención lineal de tipo gated delta) y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

La conversion a NInfer sigue la receta `qwen3_8_27b_nvfp4_qad`. Los pesos NVFP4 (MLP, `lm_head` y la mayoria de GDN) se copian palabra por palabra, codigos y escalas. Los pesos FP8 (attention y el resto de GDN) tambien copian los codigos, redondeando la escala por matriz a BF16 por fila, con una desviacion acotada a 2^-8. El embedding de tokens se genera en Q8 a partir del BF16 del checkpoint. La vision procede del checkpoint original. La cabeza MTP se completa con el ultimo shard de `Qwen/Qwen3.8-27B`, porque la exportacion de NVIDIA solo conserva 11 de sus 15 tensores. El drafter DFlash2, anadido el 27 de noviembre de 2026, se copia byte a byte desde `WarlaxZ/Qwen3.8-27B-NInfer-3090` con `tools/artifact/add_component.py`; al haberse entrenado contra el modelo BF16 y no contra este checkpoint, acepta menos borradores aqui que en la build Q4/Q5.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Entrada de imagen y texto (`image-text-to-text`): la torre de vision se sirve en residencia overlay.
- Razonamiento y resolucion de problemas: los benchmarks publicados por NVIDIA incluyen GPQA Diamond, AA-LCR y Terminal-Bench 2.1.
- Generacion de codigo y tareas de terminal: SciCode y Terminal-Bench 2.1 aparecen en la evaluacion de NVIDIA.
- Seguimiento de instrucciones: IFBench figura entre las metricas reportadas.
- Decodificacion especulativa integrada en el mismo fichero: cabeza MTP (por defecto, MTP3) y drafter DFlash2 (K=7 con copias n-gram).
- Tool calling y function calling: no se detalla explicitamente en la informacion proporcionada, aunque el endpoint es compatible con OpenAI y con la API de Messages de Anthropic.
- Capacidades de agente y razonamiento multi-paso: no se detallan en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue de un modelo multimodal de 27B en parque de Tesla V100: NInfer ensancha por software los pesos NVFP4 y FP8 para ejecutarlos en tensor cores de Volta, lo que permite reutilizar GPUs sin soporte nativo de FP4/FP8 en lugar de migrar a H100 o B200.
- Servicio conversacional con contexto largo: los 262.144 tokens de ventana, repartidos en dos carriles, permiten mantener sesiones con historiales extensos, documentos completos o bases de codigo adjuntas sin truncar.
- Asistencia sobre documentos con imagenes: la torre de vision incluida en el mismo fichero permite responder preguntas sobre capturas, diagramas o paginas escaneadas junto al texto, sin un segundo modelo.
- Generacion de codigo en produccion: con MTP3 servido alcanza 99 tok/s en codigo sobre V100; el modo `NINFER_SPEC=dflash2` es mas rapido en codigo y JSON, lo que lo hace adecuado para autocompletado y pipelines de CI/CD que necesiten baja latencia.
- Sustitucion de API propietaria: al exponer un endpoint compatible con OpenAI y con la API de Messages de Anthropic, se puede apuntar clientes existentes al servidor local sin reescribir la capa de integracion.
- Evaluacion de cuantizacion en produccion: al mantener la fidelidad de NVIDIA frente al BF16 (perplejidad inferior a la build Q4/Q5 en todos los dominios medidos), sirve para validar si NVFP4 es suficiente para una tarea antes de invertir en hardware Blackwell.
- Extraccion de datos estructurados: el drafter DFlash2, mas rapido en JSON, favorece tareas de generacion de esquemas y parseo de documentos.

## Benchmarks y rendimiento

Evaluacion de NVIDIA (BF16 frente a NVFP4 QAD, sobre vLLM/SGLang, no sobre NInfer):

| Benchmark | BF16 | NVFP4 QAD |
|---|---:|---:|
| GPQA Diamond | 88,19 | 87,94 |
| IFBench | 79,25 | 79,04 |
| MMMU Pro | 75,78 | 75,61 |
| SciCode | 48,34 | 48,82 |
| Terminal-Bench 2.1 | 77,25 | 76,69 |
| AA-LCR | 78,63 | 79,13 |

Rendimiento de decodificacion en Tesla V100 (MTP3, servido), segun la model card:

| Variante | Codigo (tok/s) | Prosa (tok/s) | Tamano |
|---|---:|---:|---:|
| `qwen38-27b` (Q4/Q5 del proyecto) | 110 | 77 | 17,68 GiB |
| `qwen38-27b-qad` (esta) | 99 | 64 | 18,99 GiB |

## Requisitos de hardware

- GPU objetivo: Tesla V100, sin hardware FP4 ni FP8; NInfer ensancha los pesos por software y los ejecuta en sus rutas de streaming y tensor cores.
- VRAM estimada: no disponible de forma explicita; el fichero de pesos ocupa 18,99 GiB y la cache KV es INT8, por lo que el requisito real depende de la longitud de contexto y del numero de carriles.
- GPU recomendadas: Tesla V100 (soporte documentado). No se confirma soporte en A100, H100, RTX 4090 ni otras; la model card menciona una seccion "On an RTX 3090" que no aparece completa en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Despliegue: exclusivamente mediante NInfer, compilado desde fuente en Linux con `scripts/v100_build.sh ninfer-serve`, descarga con `scripts/download-model.sh qwen38-27b-qad` y arranque con `scripts/run-v100.sh qwen38-27b-qad`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 99 tok/s en codigo y 64 tok/s en prosa con MTP3 sobre V100; el modo DFlash2 K=7 es mas rapido en codigo y JSON y mas lento en prosa (cifras concretas no disponibles).
- Configuracion servida: MTP3 con cabeza de borrador, KV INT8, dos carriles compartiendo los 262.144 tokens de contexto, vision en residencia overlay, puerto 8080, `NINFER_API_KEY` como secreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (`qwen38-27b-qad`) | 27B | 262.144 | `.ninfer` | nvidia-open-model-license | Mayor fidelidad, 99/64 tok/s en V100 |
| `WarlaxZ/Qwen3.8-27B-NInfer-3090` (`qwen38-27b`) | 27B | 262.144 | `.ninfer` | segun model card, no disponible | Conversion Q4/Q5 propia, 110/77 tok/s en V100, 17,68 GiB |
| `nvidia/Qwen3.8-27B-NVFP4-QAD` | 27B | no disponible | checkpoint NVIDIA | nvidia-open-model-license | Origen de los pesos; requiere vLLM/SGLang y hardware con soporte FP4 |
| `Qwen/Qwen3.8-27B` | 27B | no disponible | safetensors (presumiblemente) | no disponible | Modelo BF16 de referencia y profesor de la destilacion |

## Limitaciones y advertencias

- No es un checkpoint estandar: no funciona con Transformers, vLLM, llama.cpp, Ollama ni TGI. Requiere una build de NInfer posterior al 26 de noviembre de 2026 y compilada para V100.
- La licencia `nvidia-open-model-license` condiciona el uso comercial; conviene revisar el NVIDIA Open Model Agreement antes de desplegar en produccion.
- El drafter DFlash2 se entreno contra el modelo BF16, no contra este checkpoint, por lo que acepta menos borradores y su ganancia de velocidad es menor que en la build Q4/Q5.
- La exportacion de NVIDIA solo incluye 11 de los 15 tensores de la cabeza MTP; el resto se toma de `Qwen/Qwen3.8-27B`, lo que introduce una mezcla de fuentes en ese componente.
- La evaluacion de calidad publicada (GPQA, IFBench, MMMU Pro, SciCode, Terminal-Bench, AA-LCR) se realizo sobre vLLM/SGLang, no sobre NInfer; el rendimiento en este motor no esta verificado con esas metricas.
- El ensanchado por software de NVFP4 y FP8 en V100 puede introducir diferencias numericas frente a la ejecucion nativa en Blackwell; la model card solo acota la desviacion de las escalas FP8 a 2^-8.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada.
- Idiomas soportados: no disponibles, lo que impide confirmar cobertura multilingue.
- La model card esta truncada en la seccion sobre RTX 3090, de modo que no se puede confirmar el comportamiento en GPUs consumer.
- El repositorio tiene 244 descargas y 1 like, con lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Qwen3.8-27B-NVFP4-QAD-NInfer-V100
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante Q4/Q5 para V100: https://huggingface.co/WarlaxZ/Qwen3.8-27B-NInfer-3090
- Repositorio del motor NInfer: https://github.com/ashalliants/ninfer-3090
- Releases de NInfer: https://github.com/ashalliants/ninfer-3090/releases/latest
- Documentacion de conversion de pesos: https://github.com/ashalliants/ninfer-3090/blob/master/docs/weight-conversion.md
- Guia para Tesla V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md
- Licencia del motor: https://github.com/ashalliants/ninfer-3090/blob/master/LICENSE
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
