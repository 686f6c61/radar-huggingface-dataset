# synaptex/Qwen3.6-35B-A3B-AWQ-GPTQ-W4A8-FP8

## Resumen

Qwen3.6-35B-A3B-AWQ-GPTQ-W4A8-FP8 es una cuantizacion de 4 bits de la mezcla de expertos Qwen/Qwen3.6-35B-A3B, publicada por el usuario synaptex bajo licencia Apache 2.0. El modelo base declara 35.000 millones de parametros con unos 3.000 millones activos por token (256 expertos, 8 activos por token), y esta pensado para inferencia en vLLM con pesos int4 y entrada fp8 a traves del kernel Marlin W4A8-FP8. La ficha del repositorio lo etiqueta como image-text-to-text, lo que implica que conserva la torre de vision del modelo original.

La relevancia de esta publicacion es practica: reduce el peso del modelo a un repositorio de 41,3 GB (frente a los aproximadamente 70 GB en bf16) y permite servirlo en una sola GPU de 48 GB con cache KV en fp8 y decodificacion especulativa MTP. El autor reporta 445 tokens/s con un flujo y 2.194 tokens/s con 16 flujos, cifras entre un 30 y un 40 por ciento superiores a la version FP8 oficial en su propio banco de pruebas.

El proceso de cuantizacion es inusual por su cuidado: combina suavizado AWQ y GPTQ con calibracion especifica por experto, cuantiza la cabeza en int8 con busqueda de recorte de canal y mantiene en bf16 los enrutadores y la torre de vision. La model card documenta ademas una revision del 26.11.2026 que recuantizo la cabeza tras detectar errores de redondeo en el empaquetador de compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con atencion, capas GDN y torre de vision; derivada de Qwen3.6-35B-A3B |
| Parametros totales | 19.143.149.424 segun safetensors del repositorio (el autor declara 35.000 millones en el modelo base) |
| Parametros activos | Aproximadamente 3.000 millones por token (8 de 256 expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A8-FP8: cuerpo int4 simetrico grupo 128 con entrada fp8; cabeza int8 por canal; expertos y enrutador del borrador MTP en bf16; enrutadores del cuerpo y torre de vision en bf16 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 256 expertos y 8 activos por token, que combina capas de atencion con capas GDN (probablemente una variante de atencion lineal o de estado recurrente, aunque la model card no lo detalla) y una torre de vision que habilita la modalidad image-text-to-text. Incluye un borrador MTP (multi-token prediction) que se usa como mecanismo de decodificacion especulativa en vLLM.

El entrenamiento del modelo original no se documenta en la informacion disponible. Lo que si se detalla es el proceso de cuantizacion: llm-compressor 0.15 aplica primero suavizado AWQ con enrutamiento normal (8 de 256 expertos) y despues GPTQ, donde cada experto ve todos los tokens pero su matriz de Hessian se construye con sus propios tokens ponderados por el cuadrado del peso del enrutador mas un 0,3 de la matriz global. El autor afirma que este esquema reduce el error de salida de los expertos entre un 12 y un 21 por ciento frente a la calibracion estandar de llm-compressor. El amortiguamiento GPTQ es 0,05 y el orden de columnas sigue el peso. La calibracion usa 392 secuencias de 2.048 tokens (802.816 tokens) con textos predominantemente rusos, web en ingles, imagenes de documentos con prompt OCR, llamadas a herramientas y respuestas segun esquema JSON. Los calculos de precision (multiplicadores de normalizacion, perdida de rejilla AWQ y niveles de empaquetado) se hacen en float32 en lugar de bf16. Un script de auditoria, verify_moe.py, comprueba que todos los tensores del modelo original estan presentes y correctamente empaquetados.

## Capacidades

- Generacion de texto y conversacion multi-turno en ruso e ingles.
- Razonamiento y respuesta a preguntas de conocimiento (evaluado con ruMMLU y ARC).
- Matematicas y resolucion de problemas numericos (GSM8K y mgsm_ru en el banco del autor).
- Comprension de imagenes y documentos: el pipeline es image-text-to-text y la calibracion incluye OCR de documentos.
- Llamada a herramientas y funciones (tool calling), con calibracion especifica sobre llamadas a habilidades.
- Generacion de salidas estructuradas segun esquema JSON.
- Razonamiento agentico multi-paso: el autor evalua cadenas de llamadas a herramientas en ruso.
- Decodificacion especulativa mediante borrador MTP integrado (3 tokens especulativos en la configuracion recomendada).
- Capacidades multilingues limitadas a ruso e ingles segun los metadatos declarados.

## Casos de uso

- Atencion al cliente en ruso: el modelo puede mantener conversaciones multi-turno con llamadas a herramientas para consultar pedidos o estados, y su calibracion incluye explicitamente textos rusos y respuestas JSON, lo que reduce el riesgo de formatos invalidos en produccion.
- Procesamiento de documentos escaneados: al conservar la torre de vision y haberse calibrado con imagenes de documentos y prompt OCR, sirve para extraer campos estructurados de facturas o formularios en un pipeline image-text-to-text.
- Agentes de automatizacion con function calling: las pruebas agenticas del autor (102 de 156 y 210 de 312 en datos nuevos) lo sitúan como opcion viable para cadenas de llamadas a herramientas en ruso, con la ventaja de que el borrador MTP acelera la generacion de secuencias largas de llamadas.
- Asistente de codigo y matematicas en ingles: con 474 de 500 en GSM8K y 476 de 500 en ARC, es adecuado para tareas de resolucion de problemas y generacion de fragmentos de codigo en entornos donde el ruso no sea requisito.
- Despliegue en una sola GPU de 48 GB: su tamano de repositorio (41,3 GB) y el soporte de vLLM con cache KV fp8 permiten servirlo en una A6000, L40S o similar, lo que lo hace apto para equipos con hardware limitado que necesiten un MoE con vision.
- Backend de agentes con latencia ajustada: los 2.194 tokens/s con 16 flujos y los 445 tokens/s en un flujo permiten atender cargas concurrentes moderadas en una unica tarjeta, util para prototipos y entornos de investigacion.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye scripts de build y comparacion (catalogo Docker/LLM/Qwen36-35B-A3B del proyecto Santify), lo que lo convierte en referencia para estudiar AWQ+GPTQ frente a AutoRound o FP8.

## Benchmarks y rendimiento

Resultados publicados por el autor en una GPU de 48 GB (sm89) con vLLM 0.33, cache KV fp8, MTP 3 y entrada fp8 en las capas int4:

| Compilacion | Tok/s 1 flujo | Tok/s 16 flujos | Perplejidad | ruMMLU | ARC | GSM8K | mgsm_ru | Trabajo | Agentico | Agentico, otro mundo |
|---|---|---|---|---|---|---|---|---|---|---|
| Esta (AWQ+GPTQ W4A8-FP8) | 445 | 2.194 | 6,208 | 1581/2000 | 476/500 | 474/500 | 224/250 | 37/39 | 102/156 | 210/312 |
| AutoRound W4A8-FP8 | 420 | 2.155 | 6,207 | 1581/2000 | 471/500 | 473/500 | 227/250 | 35/39 | 98/156 | 198/312 |
| Qwen3.6-35B-A3B-FP8 oficial | 320 | 1.543 | 6,122 | 1592/2000 | 479/500 | 480/500 | 228/250 | 36/39 | 94/156 | 183/312 |
| AWQ de terceros (asimétrica, entrada bf16) | 310 | 1.729 | 6,172 | 1596/2000 | 475/500 | 476/500 | 226/250 | 37/39 | 110/156 | 226/312 |

El autor aplica la prueba exacta de McNemar para comparaciones pareadas: frente a AutoRound W4A8-FP8 obtiene mejor precision en coordenadas de documentos (57 frente a 49 de 72, p = 0,021) y un 6 por ciento mas de velocidad; frente a la FP8 oficial mejora en tareas agenticas sobre datos nuevos (210 frente a 183, p < 0,001); frente a la AWQ asimetrica de terceros pierde en ese mismo conjunto (210 frente a 226, p = 0,029) pero es un 30 por ciento mas rapido. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 41,3 GB, por lo que la inferencia requiere al menos 48 GB para pesos mas cache KV en fp8; con contexto largo o mayor concurrencia conviene una GPU de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, A6000 48 GB. El autor valida explicitamente una tarjeta de 48 GB con arquitectura sm89.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en esta cuantizacion; seria necesario un formato GGUF con cuantizacion mas agresiva, no disponible en este repositorio.
- Opciones de despliegue: vLLM 0.33 con `--trust-remote-code`, `VLLM_MARLIN_INPUT_DTYPE=fp8`, `--kv-cache-dtype fp8` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`. El autor menciona un plugin Santify ru_guard que mantiene la entrada bf16 en la cabeza int8 y el borrador MTP, porque el vLLM estandar aplica fp8 a todas las capas WNA16. llama.cpp, Ollama y TGI no estan documentados para este repositorio.
- Latencia y throughput: 445 tokens/s con un flujo y 2.194 tokens/s con 16 flujos en una GPU de 48 GB sm89, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AWQ-GPTQ-W4A8-FP8 (este) | 35B totales / 3B activos (declarado) | No disponible | W4A8-FP8 | Apache 2.0 | Hugging Face, 51 descargas |
| Qwen3.6-35B-A3B-FP8 oficial | 35B totales / 3B activos | No disponible | FP8 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B-AutoRound-W4A8-FP8 | 35B totales / 3B activos | No disponible | W4A8-FP8 | Apache 2.0 | Hugging Face |
| AWQ de terceros (asimétrica, entrada bf16) | 35B totales / 3B activos | No disponible | AWQ int4 asimetrica | No disponible | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que no se dispone de datos de otros MoE comparables en la informacion proporcionada. En rendimiento, la version FP8 oficial es ligeramente superior en ruMMLU (1592 frente a 1581), ARC (479 frente a 476) y GSM8K (480 frente a 474), mientras que esta cuantizacion compensa con mayor velocidad y mejor comportamiento en tareas agenticas sobre datos nuevos.

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran ruso e ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea inferior.
- Precision: la cuantizacion int4 introduce perdida medible; la perplejidad sube de 6,122 (FP8 oficial) a 6,208 y se pierden entre 6 y 11 puntos en ARC y GSM8K respecto a la version FP8.
- Alucinacion: no se documentan evaluaciones de factualidad ni de tasas de alucinacion; al ser un modelo de 3B parametros activos, el riesgo en dominios especializados es relevante.
- Dependencia de vLLM: el repositorio esta pensado para vLLM 0.33 con kernel Marlin W4A8-FP8 y requiere `--trust-remote-code`; no hay soporte documentado para llama.cpp, Ollama ni TGI.
- Plugin necesario para precision optima: sin el plugin Santify ru_guard, el vLLM estandar aplica entrada fp8 a la cabeza int8 y al borrador MTP, lo que puede degradar la calidad.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.6-35B-A3B, que conviene revisar por separado.
- Madurez: 51 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (25-26 de noviembre de 2026) sin validacion independiente.
- Inconsistencia de parametros: safetensors reporta 19.143.149.424 parametros mientras la model card declara 35.000 millones; la discrepancia puede deberse al empaquetado de expertos y conviene verificarla antes de dimensionar infraestructura.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/synaptex/Qwen3.6-35B-A3B-AWQ-GPTQ-W4A8-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante AutoRound W4A8-FP8 del mismo autor: https://huggingface.co/synaptex/Qwen3.6-35B-A3B-AutoRound-W4A8-FP8
- Proyecto Santify (scripts de build y comparacion, catalogo Docker/LLM/Qwen36-35B-A3B): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
