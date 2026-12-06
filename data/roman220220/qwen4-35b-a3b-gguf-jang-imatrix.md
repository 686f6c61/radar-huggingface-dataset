# roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 55.518 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta ficha concreta es una cuantizacion GGUF publicada por el usuario roman220220 bajo el identificador `roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix`, orientada a inferencia local con llama.cpp. El repositorio incluye dos builds de texto, un proyector de vision (mmproj), una cabeza MTP para decodificacion especulativa y la matriz de importancia empleada en la cuantizacion.

La relevancia de esta publicacion es practica: reduce un modelo que en bf16 ocuparia unos 111 GB a ficheros de 34,3 GB (build "jang") y 30,1 GB (build "small"), manteniendo una perplejidad muy cercana a la de un Q8_0 de referencia (desviacion del 0 % en texto y del +2,5 % en codigo para el build jang). Incorpora vision, modo de razonamiento configurable por peticion y decodificacion especulativa mediante la cabeza MTP, lo que la convierte en una opcion realista para equipos con 32-48 GB de memoria.

La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text. Los idiomas soportados no estan declarados en la informacion disponible, aunque el modelo base de Qwen suele ser multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal + dispersa), hyper-connections, embedding n-grama por capa, encoder de vision y capa MTP |
| Parametros totales | 55.518.065.792 (55,5 B) |
| Parametros activos | Aproximadamente 3 B por token (256 expertos enrutados, 8 activos) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de lanzamiento con `-c 131072`) |
| Tipos de cuantizacion | GGUF: Q4_K, Q5_K, IQ3_S, Q6_K, Q8_0, IQ4_NL, BF16 y F32 segun componente; builds "jang" y "small" |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros separados para vision (mmproj) y MTP |

## Arquitectura y entrenamiento

El modelo base es un MoE de 256 expertos enrutados con 8 activos por token, lo que explica la diferencia entre los 55,5 B de parametros totales y los aproximadamente 3 B activos. La arquitectura combina atencion completa en 10 de las 40 capas con proyecciones de atencion lineal en las 30 restantes, e incorpora hyper-connections, puertas con regla delta, un indexador QSA y un embedding n-grama por capa (`per_layer_token_embd`). Dispone ademas de un encoder de vision y de una capa MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa.

Sobre el entrenamiento del modelo base no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: se calculo una matriz de importancia con `llama-imatrix` sobre 400 fragmentos de 512 tokens de `calibration_datav3` de bartowski mas codigo fuente de librerias Python (excluyendo la biblioteca estandar, reservada como conjunto de test), partiendo de un Q8_0 del modelo. La receta asigna tipos por componente: Q4_K/IQ3_S en las puertas y proyecciones up de los expertos, Q5_K/Q4_K en las down, Q8_0 en atencion completa y proyecciones de entrada de atencion lineal, Q6_K en la salida de atencion lineal y el experto compartido, Q8_0 en embeddings y cabeza de salida, IQ4_NL en la tabla n-grama y BF16/F32 en los componentes sensibles (mixers de hyper-connection, puertas delta, router y normas).

Un detalle relevante para el despliegue: 11,5 GB de cada fichero de texto corresponden a la tabla de embedding n-grama (41 GB en bf16), que llama.cpp lee de forma perezosa desde disco. Por tanto, ocupa espacio en disco pero no memoria residente: unos 23 GB en el build jang y unos 19 GB en el small.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" controlable por peticion mediante `reasoning_effort` (valores `off`, `low` hasta `high`; por defecto `high`).
- Generacion de codigo, verificado de extremo a extremo con los ficheros publicados.
- Vision: el repositorio incluye `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (0,61 GB); se valido con una imagen de prueba (rectangulo amarillo y circulo rojo sobre azul) descrita correctamente.
- Tool calling estilo OpenAI, comprobado en la validacion del autor.
- Decodificacion especulativa mediante la cabeza MTP (`mtp-Qwen4-35B-A3B-Q8_0.gguf`, 2,0 GB), con una tasa de aceptacion de borradores de aproximadamente el 63 %.
- Conversacion multi-turno con plantilla de chat aplicada via `--jinja`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local: el build jang mantiene la perplejidad en codigo Python a solo un +2,5 % respecto a Q8_0, por lo que es adecuado para autocompletado y generacion en un servidor llama.cpp con API compatible con OpenAI, sin enviar codigo fuera de la maquina.
- Agentes de programacion con tool calling: la plantilla de chat y el soporte de function calling estilo OpenAI permiten conectarlo a agentes que ejecutan comandos, consultan APIs o editan ficheros en un pipeline de CI/CD local.
- Analisis de documentos con imagenes: gracias al proyector de vision y a los 131.072 tokens de contexto, puede procesar capturas de pantalla, diagramas o paginas escaneadas junto con texto largo en una sola peticion.
- Razonamiento multi-paso con coste controlado: el parametro `reasoning_effort` permite desactivar el modo thinking en tareas simples (menor latencia) y activarlo en tareas complejas, ajustando el coste computacional por peticion.
- Despliegue en estaciones de trabajo de 32-48 GB: el build small (30,1 GB en disco, unos 19 GB residentes) cabe en equipos con GPU consumer de gama alta o en configuraciones con memoria unificada, sirviendo un endpoint OpenAI local para herramientas internas.
- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener historiales de conversacion largos y documentacion de producto en contexto, con la ventaja de que los datos no salen del equipo.
- Generacion de cuantizaciones propias: el repositorio publica la matriz de importancia (`imatrix-Qwen4-35B-A3B.gguf`, 0,39 GB) para que otros puedan producir sus propios GGUF con la misma receta.

## Benchmarks y rendimiento

El autor no re-ejecuto los benchmarks del modelo base sobre estas cuantizaciones. Los datos publicados son de perplejidad y velocidad:

| Metrica | Q8_0 | jang | small |
|---|---|---|---|
| Tamano | 59,1 GB | 34,3 GB | 30,1 GB |
| Perplejidad texto (wikitext-2) | 6,446 | 6,439 (±0 %) | 6,693 (+3,8 %) |
| Perplejidad codigo (stdlib Python) | 2,367 | 2,425 (+2,5 %) | 2,481 (+4,8 %) |
| Velocidad (DGX Spark GB10, MTP) | no disponible | 77 tok/s | 79 tok/s |

Mediciones de perplejidad con `llama-perplexity` sobre 40 fragmentos de 512 tokens. La velocidad se midio con llama.cpp compilado para `sm_121`; la imagen CUDA precompilada rindio solo 14 tok/s en la misma maquina, lo que subraya la importancia de compilar para la GPU concreta.

## Requisitos de hardware

- Memoria residente: aproximadamente 23 GB (build jang) y 19 GB (build small); el resto del fichero (tabla n-grama) se lee de disco de forma perezosa.
- Espacio en disco: 34,3 GB (jang) o 30,1 GB (small), mas 0,61 GB de mmproj y 2,0 GB de MTP si se usan vision y decodificacion especulativa.
- GPU recomendadas: el autor valido en una NVIDIA DGX Spark (GB10). Por tamano, encaja en GPUs con 24-48 GB de VRAM, como RTX 4090 (24 GB, justo para el build small), A6000 (48 GB), L40S (48 GB), A100 (40/80 GB) o H100.
- GPU consumer: el build small puede caber en una RTX 4090 de 24 GB si se ajusta el offload; el build jang requiere 48 GB o memoria unificada.
- Opciones de despliegue: llama.cpp con soporte `qwen4_moe` (build b13016 o posterior), `llama-server` con flags `--jinja`, `-fa on`, `-ngl 999` y `--spec-type draft-mtp`; LLMTray para Windows y macOS; el hermano MLX para Mac.
- Throughput medido: 77 tok/s (jang) y 79 tok/s (small) en DGX Spark con MTP y ~63 % de aceptacion de borradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bf16, base) | 55,5 B totales / ~3 B activos | 131.072 | Apache 2.0 | safetensors | Referencia de calidad; ~111 GB en bf16 |
| Esta cuantizacion (jang / small) | 55,5 B totales / ~3 B activos | 131.072 | Apache 2.0 | GGUF | Perdida de 0-4,8 % en perplejidad; 30-34 GB |
| Qwen4-35B-A3B-gptq-mlx-jang | 55,5 B totales / ~3 B activos | 131.072 | Apache 2.0 | MLX | Variante para Mac, mismo autor |

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Las benchmarks del modelo base no se han re-ejecutado sobre estas cuantizaciones; los numeros de perplejidad no garantizan el mismo rendimiento en tareas downstream.
- El build small pierde hasta un 4,8 % de perplejidad en codigo respecto a Q8_0; para tareas sensibles a precision conviene el build jang o el Q8_0.
- El modelo base puede alucinar y arrastrar sesgos; las limitaciones del modelo base aplican sin cambios segun el autor.
- Los idiomas soportados no estan declarados; no se puede confirmar el rendimiento en castellano sin evaluacion propia.
- La decodificacion especulativa con MTP requiere llama.cpp b13016 o posterior y compilacion especifica para la GPU; la imagen CUDA generica rindio 14 tok/s frente a 77 tok/s compilada.
- El modo thinking esta activado por defecto (`high`), lo que incrementa latencia y consumo de tokens si no se ajusta `reasoning_effort`.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B por si imponen condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX para Mac: https://huggingface.co/roman220220/Qwen4-35B-A3B-gptq-mlx-jang
- Pipeline y mediciones: https://github.com/rromenskyi/quant-ternary
- LLMTray para Windows: https://github.com/ipsupport-llc/llmtray-windows
- LLMTray para macOS: https://www.ipsupport.us/llmtray/
- LLMTray en Microsoft Store: https://apps.microsoft.com/detail/9NPT1456KS29
