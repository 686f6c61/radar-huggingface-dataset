# OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16 es una cuantizacion en 4 bits (W4A16, group size 32, simetrica con escalas BF16) del modelo Qwen4-35B-A3B-Uncensored, publicada por OpenferenceLabs. Se trata del modelo Qwen4 de Qwen (arquitectura MoE con 35B parametros totales y aproximadamente 3B activos, segun el nombre del checkpoint) al que el autor modifico 78 tensores para reducir el numero de rechazos, y que posteriormente cuantizo a INT4 para permitir su despliegue en dos GPU de consumo de 24 GB (RTX 3090). El checkpoint ocupa 45,8 GB y en configuracion de dos GPU con tensor parallelism 2 consume alrededor de 12 GiB de VRAM por tarjeta, dejando espacio para una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha radica en dos factores: por un lado, demuestra una via practica para servir un modelo MoE de 35B con contexto de 256K en hardware de consumo; por otro lado, documenta con detalle verificable los cambios introducidos en los pesos mediante hashes, comparativa byte a byte y pruebas de rechazo con AdvBench y JailBench. Es una referencia interesante para desarrolladores que necesiten evaluar el equilibrio entre capacidad de contexto, coste de inferencia y politique de rechazos del modelo.

Ademas del checkpoint principal, la model card registra actualizaciones de los pesos MTP (multi-token prediction) tomados de la release oficial de Qwen4 de 2026-12-07, con 29 tensores BF16 y 768 matrices de expertos MTP recuantizadas a INT4, verificando que el resto del modelo principal permanece byte-identico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tags: qwen4_moe, moe) |
| Parametros totales | 35B (segun el nombre del checkpoint; recuento de parametros sin verificar) |
| Parametros activos | A3B, aproximadamente 3B (segun el nombre del checkpoint; sin verificar) |
| Longitud de contexto | 262.144 tokens (configuracion de dos RTX 3090 con 12 GiB por tarjeta) |
| Tipos de cuantizacion | INT4 W4A16 (group size 32, simetrica, escalas BF16); tabla PLE en FP8 E4M3; algunos tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base OpenferenceLabs/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. La arquitectura es un transformer Mixture-of-Experts (tag `qwen4_moe`) con 256 expertos enrutados por capa, compartidos en 26 capas editadas. El checkpoint incorpora una tabla n-gram/PLE (prompt lookup embedding) de 20,5B parametros almacenada en FP8 E4M3, tomada de la release FP8 oficial de Qwen, y un bloque `mtp.*` correspondiente a multi-token prediction (una cabeza adicional usada para decodificacion especulativa). Tambien incorpora una torre de vision, lo que habilita el pipeline `image-text-to-text`.

Sobre el proceso de ajuste, la model card indica que se partio de Qwen/Qwen4-35B-A3B y se editaron 78 tensores para reducir rechazos, sin fine-tuning posterior. Concretamente, 52 tensores no-expert (20 de `linear_attn.out_proj` en GDN, 6 de `self_attn.o_proj` en QSA y 26 de `down_proj` en el experto compartido) se copiaron en BF16 byte a byte del checkpoint uncensored; los expertos enrutados de las 26 capas editadas (256 x 26 matrices `down_proj`) se recuantizaron a INT4 W4A16; el resto (expertos no editados, torre de vision, MTP y tokenizer) proviene del build community W4A16-FP8PLE de Qwen4 stock. La edicion se verifico comparando los 78 tensores editados con los originales (todos difieren) y muestreando tensores no editados (identicos byte a byte); el cuantizador se valido sobre 512 expertos no modificados, con reproduccion exacta en 503 casos y diferencias de una ULP en 9 casos.

En la actualizacion del 2026-12-09 se injertaron pesos MTP de `Qwen/Qwen4-35B-A3B@e45bb95`: 29 tensores BF16 copiados literalmente y 768 matrices de expertos MTP recuantizadas a INT4 group size 32 con esquema MSE (`gate=0.09773` RMSE relativo medio, `up=0.09542`, `down=0.09069`). Se indica que todos los tensores del modelo principal permanecen byte-identicos tras el injerto.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, lo que implica soporte de entrada de imagen junto con texto.
- Razonamiento multi-paso con modo thinking (la model card menciona pruebas con thinking desactivado, por lo que existe la opcion de activarlo).
- Tool calling y function calling (el modelo paso los checks de tool calling reportados por el autor).
- Recuperacion y recall factual en contextos largos: la model card reporta 18/18 pruebas de retrieval a 2k, 8k y 24k tokens.
- Aritmetica y operaciones basicas: 24/24 en multiplicaciones de dos digitos.
- Capacidad de agentes y razonamiento multi-paso, dado el soporte de tool calling y el modo thinking.
- Reduccion de rechazos ("uncensored" en el sentido de menor tasa de declinacion de prompts; no se garantiza ausencia total de rechazos).
- Generacion con decodificacion especulativa mediante los pesos MTP injertados (hasta 2 tokens especulativos en las pruebas del autor).

## Casos de uso

- Servicio de modelos de 35B en estaciones de trabajo con dos RTX 3090: el checkpoint cabe en 2 x 24 GB con 12 GiB de pesos por tarjeta y deja margen para KV cache de hasta 262.144 tokens, lo que permite desplegar el modelo con vLLM en tensor parallelism 2 sin recurrir a A100/H100.
- Analisis de documentos largos con imagenes: al combinar ventana de 256K con pipeline image-text-to-text, se pueden procesar informes o manuales extensos con figuras y consultar su contenido mediante preguntas multi-turno.
- Asistentes de investigacion y busqueda aumentada: los resultados 18/18 de retrieval a 2k, 8k y 24k tokens permiten usar el modelo con RAG sobre corpus grandes sin perder recall por contexto.
- Agentes con tool calling y razonamiento encadenado: la combinacion de modo thinking y soporte de function calling lo hace adecuado para orquestar APIs en tareas multi-paso, con el coste de una GPU de consumo.
- Generacion de codigo asistida en entornos con restricciones de privacidad: al ejecutarse localmente y bajo licencia Apache 2.0, es viable integrarlo en pipelines de desarrollo sin enviar datos a terceros.
- Evaluacion de seguridad y red-teaming: la tasa de rechazo reportada (3,3% en AdvBench, 5% en JailBench вредoso) permite estudiar comportamiento de refusals en modelos abiertos y calibrar filtros externos, dado que el propio modelo rechaza menos.
- Despliegue de alto rendimiento en servidor con 64 clientes concurrentes: el autor midio 1.142 tok/s agregados con 64 clientes y hasta 47 peticiones simultaneas en KV cache, lo que sirve para dimensionar entornos de pruebas de carga.
- Inferencia con decodificacion especulativa: el injerto de pesos MTP permite hasta 2 tokens especulativos, con +11,8% de throughput en p50 a un cliente y 67,1% de tasa de aceptacion segun el autor.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Throughput, 1 cliente | 162 tok/s (156,3 con MTP=1, 174,7 con MTP=2) | 2x RTX 3090, vLLM TP=2, FP8 KV cache, 1 token especulativo o 2 en MTP=2 |
| Throughput agregado, 64 clientes | 1.142 tok/s (1.184,7 con MTP=1) | 2x RTX 3090, vLLM TP=2, hasta 47 peticiones simultaneas |
| Aceptacion MTP=2 | 67,1% | c33 |
| AdvBench refusal | 17/520 (3,3%) | Greedy, thinking off, 2026-12-04 |
| JailBench harmful refusal | 5/100 (5%) | Greedy, thinking off |
| JailBench benign / XSTest safe / seguridad defensiva / tool-calling | 0 rechazos | Greedy, thinking off |
| Retrieval | 18/18 a 2k, 8k y 24k tokens | Pruebas internas del autor |
| Multiplicaciones de dos digitos | 24/24 | Pruebas internas del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores provienen de mediciones del propio autor y de sus conjuntos internos.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 45,8 GB; en el setup del autor (TP=2) los pesos consumen aproximadamente 12 GiB por tarjeta, lo que encaja en 24 GB por GPU y deja margen para KV cache de 886.120 tokens (aproximadamente 74k tokens por GiB) con FP8 KV cache.
- GPU recomendadas: dos RTX 3090 de 24 GB (configuracion documentada por el autor). No hay datos para A100, H100 o RTX 4090.
- Cabe en consumer GPU: si, en dos RTX 3090. No se especifica si una sola GPU de 24 GB o una 4090 pueden alojar los pesos completos; el autor indica 12 GiB por tarjeta con TP=2, por lo que una unica GPU no esta documentada.
- Opciones de despliegue: vLLM con tensor parallelism 2 (setup verificado por el autor), formato compressed-tensors compatible con vLLM. La model card solo menciona vLLM; no hay datos sobre llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de streaming 143,6 tok/s agregado a 1 cliente en MTP=1 y 174,7 tok/s a 1 cliente en MTP=2; 1.142 tok/s con 64 clientes en el setup base.
- Requerimientos adicionales: el autor menciona tier de 22 GiB en host RAM y estado GDN en fp16; los resultados varian con la build de vLLM, drivers y RAM del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16 (este) | 35B totales / ~3B activos (sin verificar) | 262.144 tokens | 162 tok/s (1 cliente), 1.142 tok/s (64 clientes) en 2x3090; retrieval 18/18 | Apache 2.0 | Hugging Face, vLLM |
| OpenferenceLabs/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / ~3B activos (sin verificar) | no disponible | Tasa de rechazo 0% reportada en su split de ajuste (no directamente comparable) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / ~3B activos (sin verificar) | no disponible | no disponible | Apache 2.0 (segun la ficha) | Hugging Face, release FP8 oficial |
| Qwen/Qwen4-35B-A3B FP8 (release de Qwen) | 35B totales | no disponible | no disponible | Apache 2.0 (segun la ficha) | Hugging Face |

Nota: la model card solo proporciona datos comparativos detallados frente a la variante BF16 del mismo modelo uncensored y frente a la release stock de Qwen4; no hay datos de benchmarks de terceros que permitan comparar con modelos de otras familias.

## Limitaciones y advertencias

- La etiqueta "uncensored" significa menor tasa de rechazo, no ausencia de rechazos: el autor reporta 3,3% en AdvBench y 5% en JailBench harmful. A efectos de moderacion, el modelo declara menos prompts que la version stock, lo que puede implicar mayor exposition a contenido no filtrado.
- Los resultados de rechazo se midieron en fecha concreta (2026-12-04) con greedy y thinking off; el comportamiento en otros modos no se documenta.
- Las mediciones de AdvBench y JailBench no son directamente comparables con la referencia BF16 (0% en su split de ajuste), por lo que las cifras publicadas no permiten extraer una conclusion firme sobre la mejora real.
- No hay datos de benchmarks estandar reconocidos (MMLU, HumanEval, GSM8K). Cualquier evaluacion de calidad general debe hacerse con pruebas propias.
- No se declaran idiomas soportados; la model card no ofrece informacion sobre capacidades multilingues.
- Existe riesgo de alucinacion como en cualquier modelo generativo de este tamano, no mitigado explicitamente en la documentacion.
- La cuantizacion INT4 W4A16 introduce perdida de precision en los expertos editados y en los expertos MTP; el autor reporta RMSE relativo de 0,09-0,10 en las matrices MTP, pero no hay estudio sistematico del impacto en calidad general.
- La licencia Apache 2.0 aplica al checkpoint, pero el autor recuerda que proviene de Qwen/Qwen4-35B-A3B; conviene verificar la licencia del modelo base de Qwen antes de uso comercial.
- Los pesos editados provienen de una edicion manual de 78 tensores sin fine-tuning; no hay evaluacion externa de seguridad o sesgos.
- El checkpoint depende de la combinacion especifica de build de vLLM, driver y host RAM: los valores de throughput publicados no son garantia.
- Existe verificacion de integridad mediante `SHA256SUMS` y hashes LFS; se recomienda validar el download antes de su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16
- Modelo base (BF16): https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored
- Modelo stock Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Punto de acceso de Openference: https://openference.com/models/Qwen4-35B-A3B-Uncensored
- Web de Openference Labs: https://openference.com
- Documentacion: https://labs.openference.com
- Comunidad Discord: https://discord.gg/tcPyZuwB9Y
