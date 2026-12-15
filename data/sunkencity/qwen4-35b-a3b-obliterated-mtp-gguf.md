# sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-MTP-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario sunkencity y su rasgo diferencial es que restaura la cabeza de prediccion multi-token (MTP / NextN) que la version abliterada original habia eliminado, lo que permite usar decodificacion especulativa nativa en llama.cpp.

El modelo parte de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una version abliterada (sin comportamientos de rechazo) del Qwen4-35B-A3B oficial, y le injerta los tensores MTP extraidos de la release oficial Qwen/Qwen4-35B-A3B-FP8. Segun el autor, es el unico GGUF abliterado de Qwen4-35B-A3B en el Hub que incluye los tensores MTP, lo que habilita la decodificacion especulativa en llama.cpp y acelera la generacion sin alterar la distribucion de salida del tronco abliterado.

Se distribuye en dos cuantizaciones (Q8_0 y Q4_K_M) mas un proyector de vision separado (`mmproj`), con licencia Apache 2.0 y soporte de entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP / NextN; torre de vision CLIP en fichero `mmproj` separado |
| Parametros totales | ~35B (35.000 millones) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Q8_0 (~56 GB) y Q4_K_M (~34 GB); proyector de vision en Q8_0 (~0,6 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 96,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 35B parametros totales con unos 3B activos por token, lo que le confiere una velocidad de decodificacion propia de un modelo de 3B pese a su tamano total. Incluye una torre de vision (arquitectura CLIP, ~0,4B parametros) que en GGUF vive en un fichero `mmproj` separado y que, segun el autor, es byte-identica a la del Qwen4-35B-A3B oficial (los 333 tensores `model.visual.*` coinciden en SHA-256 con los del modelo base sin abliterar).

El proceso de construccion consistio en de-cuantizar la cabeza MTP (1.565 tensores `mtp.*`, una capa MoE completa con 256 expertos) desde la release oficial Qwen/Qwen4-35B-A3B-FP8 (block-FP8 a BF16, bloques de 128x128), injertarla en el tronco BF16 abliterado, fusionar el indice safetensors y convertir con `convert_hf_to_gguf.py` de llama.cpp (con exportacion nativa de tensores MTP/NextN para Qwen4-MoE). Despues se cuantizo a Q8_0 y Q4_K_M con `llama-quantize`. No hubo finetuning ni edicion de pesos mas alla del injerto.

La justificacion tecnica del injerto es que la decodificacion especulativa es "draft-then-verify": la cabeza MTP solo propone tokens y el tronco abliterado los verifica y rechaza lo que no habria generado, de modo que la distribucion de salida es matematicamente identica a la del tronco solo. El autor reporta validacion en el build hermano en vLLM (sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP): una bateria de 12 tareas y una prueba de rechazos pasaron igual con y sin la cabeza injertada, mientras la velocidad de decodificacion paso de 174 a 242,7 tok/s.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Capacidad multimodal de imagen a texto (image-text-to-text): descripcion de imagenes y capturas de pantalla, localizacion de elementos de interfaz.
- Decodificacion especulativa mediante la cabeza MTP / NextN en llama.cpp (opcional; los builds sin soporte MTP ignoran los tensores).
- Modelo abliterado: sin comportamientos de rechazo, responde a peticiones que los modelos alineados rechazan.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento extendido ni audio.

## Casos de uso

- **Asistente multimodal en local**: describir capturas de pantalla, diagramas o imagenes y responder preguntas sobre ellas usando el proyector `mmproj` junto con el GGUF cuantizado; adecuado para Macs con memoria unificada grande o GPUs de 48 GB o mas.
- **Automatizacion de pruebas de interfaz**: localizar elementos de interfaz en capturas (capacidad reportada como probada en LM Studio sobre Apple Silicon con el fichero Q8_0) para construir flujos de automatizacion visual.
- **Despliegue en llama.cpp con decodificacion especulativa**: usar `llama-server` con `--spec-type mtp` para obtener mayor throughput (el autor reporta 242,7 tok/s en el build FP8 hermano) manteniendo la misma distribucion de salida del tronco.
- **Inferencia en Apple Silicon**: el Q8_0 (~56 GB) cabe en Macs de 128 GB de memoria unificada dejando margen para contexto; el Q4_K_M (~34 GB) esta pensado para maquinas de 48 GB.
- **Generacion de texto sin filtros en entornos de investigacion**: evaluar comportamientos de modelos abliterados o generar contenido que modelos alineados rechazan, bajo responsabilidad del usuario.
- **Integracion en LM Studio**: cargar el GGUF y el `mmproj` en la misma carpeta para obtener un asistente local multimodal; si la version de LM Studio no expone MTP, el modelo funciona igualmente como MoE rapido de 3B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la velocidad de decodificacion del build hermano en vLLM (sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP): 174 tok/s sin la cabeza MTP y 242,7 tok/s con ella, con paridad respecto a la release FP8 oficial censurada.

## Requisitos de hardware

- VRAM / memoria estimada: Q8_0 ~56 GB de pesos; Q4_K_M ~34 GB; proyector de vision ~0,6 GB adicional.
- GPUs recomendadas: GPUs de 64 GB o mas para Q8_0; GPUs de 48 GB para Q4_K_M.
- Apple Silicon: Q8_0 en Mac de 128 GB de memoria unificada es el punto optimo segun el autor; Q4_K_M para maquinas de 48 GB.
- No cabe en GPUs de consumo de 24 GB o menos en estas cuantizaciones (no se ofrecen cuantizaciones menores en el repo).
- Despliegue: llama.cpp (`llama-server` con `--spec-type mtp -ngl 99 -c 32768` y `--mmproj` para vision), LM Studio; el autor menciona un build hermano en vLLM en FP8.
- Latencia y throughput: ~3B parametros activos por token, decodificacion rapida incluso sin especulacion; con MTP, el autor reporta 242,7 tok/s en el build FP8 hermano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF | 35B totales / ~3B activos | no disponible | Si (mmproj) | Apache 2.0 | GGUF en HF |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B / ~3B activos | no disponible | Si | Apache 2.0 | BF16 en HF, sin tensores MTP |
| Qwen/Qwen4-35B-A3B | 35B / ~3B activos | no disponible | Si | Apache 2.0 | Release oficial (BF16/FP8) |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B / ~3B activos | no disponible | Si | Apache 2.0 | GGUF oficial (fuente del mmproj) |

La diferencia clave frente al resto es la combinacion de abliteracion y cabeza MTP restaurada, que ningun otro GGUF abliterado de esta familia incluye segun el autor.

## Limitaciones y advertencias

- Modelo abliterado: sus comportamientos de rechazo han sido eliminados y cumplira peticiones que los modelos alineados rechazan; el usuario es responsable de su uso.
- Solo soporta ingles segun la etiqueta de idioma del repo.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay benchmarks publicados.
- El Q4_K_M no ha sido probado con imagenes segun el autor; solo el Q8_0 se valido con entrada visual.
- La decodificacion especulativa MTP depende de que la version de llama.cpp o LM Studio la exponga; en caso contrario los tensores MTP se ignoran y el modelo funciona como MoE normal.
- La longitud de contexto no esta documentada; el ejemplo de uso emplea 32.768 tokens.
- La insignia automatica de Hugging Face muestra "0.4B params / clip" porque detecta el fichero `mmproj` en lugar del modelo principal; no debe interpretarse como el tamano real.
- El repo ocupa 96,7 GB, por lo que la descarga y el almacenamiento requieren planificacion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada la responsabilidad legal y etica al desplegador.

## Enlaces

- Repo Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8 (donante de la cabeza MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF oficial (fuente del proyector de vision): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Build hermano en vLLM (FP8 con MTP): https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP
