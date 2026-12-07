# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3 es un artefacto de despliegue en formato `.ninfer` para el motor de inferencia NInfer (rama `master` de iamwavecut/ninfer-all), construido a partir de Gemma 4 31B it, el modelo denso multimodal de Google entrenado con cuantizacion consciente (QAT) en Q4_0. El artefacto empaqueta en un unico fichero de 17,77 GiB los pesos del modelo base, el asistente de prediccion multi-token (MTP) y la torre de vision, sin recuantizar ninguna matriz: los bloques ggml se conservan byte a byte y el motor los multiplica en su sitio.

El modelo resuelve el problema de servir un modelo de 31B multimodales en una sola GPU de consumo (RTX 3090, 24 GB) combinando cuantizacion QAT Q4_0 con decodificacion especulativa mediante el asistente MTP, lo que acelera la generacion de tokens sin alterar los pesos del modelo principal. Anade vision (imagenes y video) a traves de la torre mmproj del release oficial, con proyector `gemma4v` de 27 bloques y ancho 1152.

Es relevante ahora porque demuestra un pipeline completo de inferencia local de un modelo de 31B con vision, tool calling y salida estructurada en hardware de gama alta de consumo, y porque documenta una remediacion del tokenizer (tokens glitch) con mediciones de repeticion exacta. El artefacto es especifico de NInfer: las builds estandar de NInfer rechazan este fichero, y solo la linea `ninfer-all` desde el commit `acdad409` soporta la familia Gemma 4 y los formatos `gguf_*` con los anchos del 31B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con 60 bloques: 50 de atencion de ventana deslizante y 10 de atencion completa; MLP GeGLU denso de ancho 21.504 |
| Parametros totales | 31B (denominacion del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso, sin expertos enrutados) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 (1.236 parametros en 259 objetos), Q6_K (tabla de tokens y cabeza atada), BF16 (111 objetos, torre de vision), FP32 (610 objetos, normas y escalares de capa) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.ninfer` (contenedor propio de NInfer; pesos internos ggml Q4_0/Q6_K/BF16/FP32); fichero de 19.083.583.232 bytes, SHA-256 `29586cf510538ac9ad5df3a6fe5159c34d34b0ac523157dbdfb0c8ce1305d101` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B it, un transformer denso con 60 bloques de ancho 5376, de los cuales 50 usan atencion de ventana deslizante y 10 atencion completa, con un MLP GeGLU denso de ancho 21.504. Google lo entreno con cuantizacion consciente (QAT) dirigida a Q4_0, de modo que los pesos ya estan optimizados para ese formato y no requieren recuantizacion posterior. El artefacto de WaveCut conserva los bloques Q4_0 del GGUF oficial (`gemma-4-31B_q4_0-it.gguf`, revision `59dde245`) byte a byte; Q, K y V de cada bloque comparten un mismo padre, igual que las filas gate y up del MLP. La tabla de tokens y la cabeza atada van en Q6_K, y las normas y escalares de capa en FP32.

Sobre el modelo principal se anade un asistente de prediccion multi-token (MTP) en Q4_0, procedente del GGUF de Unsloth (`mtp-gemma-4-31B-it.gguf`, revision `43cc1aeb`) y correspondiente al asistente QAT sin cuantizar de Google. El asistente consta de cuatro bloques de ancho 1024 que leen la cache KV del propio modelo y los estados de ancho 5376, con su tabla de tokens Q4_0 como cabeza; se usa para decodificacion especulativa con la opcion `--spec mtp`. La torre de vision es el `gemma-4-31B-it-mmproj.gguf` del release (proyector `gemma4v` de llama.cpp): 27 bloques de ancho 1152 con matrices BF16, normas FP32, proyeccion de parches y tabla de posiciones en BF16, y vectores de estandarizacion mas proyeccion al ancho del modelo de texto. El tokenizer, la plantilla de chat, la configuracion de generacion y el procesador de imagen y video provienen de `google/gemma-4-31B-it` en la revision `842da379`, con la remediacion de tokens glitch aplicada (298 merges de 260 tokens con embeddings colapsados eliminados y `𡉺` renombrado `<glitch_pruned_249788>`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en un canal propio cuando la peticion activa el modo thinking.
- Comprension de imagenes y video mediante la torre de vision incluida en el artefacto (pipeline image-text-to-text).
- Tool calling: las llamadas a herramientas en el marcado de Gemma se devuelven como tool calls en formato OpenAI.
- Salida estructurada.
- Servicio concurrente de una a ocho peticiones con reutilizacion de prefijo de prompt, incluidas las imagenes.
- Decodificacion especulativa con el asistente MTP (`--spec mtp`) para acelerar la generacion.
- Ejecucion del modelo completo en una sola GPU.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin soporte de expertos enrutados: las opciones `--expert-residency host|disk` y `--tensor-parallel` son rechazadas por ser un modelo denso.

## Casos de uso

- Asistente multimodal local en estacion de trabajo con RTX 3090: el artefacto cabe en 24 GB de VRAM y permite alternar texto, imagen y video en la misma sesion sin depender de la nube, adecuado para entornos con requisitos de privacidad.
- Analisis de documentos escaneados y capturas: la torre de vision procesa la imagen y el modelo de texto extrae, resume o responde preguntas sobre el contenido, con reutilizacion de prefijo para varias preguntas sobre la misma imagen.
- Agente con tool calling en produccion interna: el motor devuelve las llamadas a herramientas como tool calls de OpenAI, lo que permite integrarlo en orquestadores de agentes existentes sin adaptadores propios.
- Generacion de salida estructurada para pipelines de datos: la salida estructurada del motor facilita extraer campos JSON de texto libre o de imagenes de forma verificable.
- Servicio de chat multi-turno con contexto reutilizado: la reutilizacion de prefijo de prompt, imagenes incluidas, reduce el coste de reprocesar conversaciones largas en un despliegue de una a ocho peticiones concurrentes.
- Prototipado de investigacion en decodificacion especulativa: el asistente MTP en Q4_0 permite medir la aceleracion de la generacion frente a la decodificacion autoregresiva estandar en el mismo hardware.
- Evaluacion de cuantizacion QAT en local: al conservar los bloques Q4_0 originales sin recuantizar, sirve para comparar la calidad del modelo QAT frente al modelo sin cuantizar en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una medicion de repeticion exacta: ante 30 cadenas de tokens glitch, el artefacto actual reproduce 24 de forma exacta en modo greedy y con thinking desactivado, frente a 16 del artefacto anterior (revision `d032b2d8`), con pesos identicos byte a byte.

## Requisitos de hardware

- VRAM estimada: el fichero `.ninfer` ocupa 17,77 GiB; se ejecuta el modelo completo en una sola GPU, por lo que se necesita una GPU con al menos 24 GB de VRAM para alojar pesos y cache KV con margen.
- GPU recomendadas: RTX 3090 (unica configuracion medida por el autor); otras builds compilan el modelo pero no han sido medidas.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en GPUs de 24 GB o mas; no se confirma para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente el motor NInfer, rama `master` de iamwavecut/ninfer-all desde el commit `acdad409`; las builds estandar de NInfer rechazan este fichero. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con `--spec mtp` esta pensada para reducir la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3 | 31B (denso) | No disponible | `.ninfer`, solo NInfer `ninfer-all` | Apache 2.0 | Hugging Face, 4.220 descargas |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B (denso) | No disponible | GGUF, motores compatibles con ggml | Licencia Gemma 4 | Hugging Face (modelo base) |
| unsloth/gemma-4-31B-it-qat-GGUF | 31B (denso) | No disponible | GGUF, motores compatibles con ggml | Licencia Gemma 4 | Hugging Face (proveedor del asistente MTP) |

La comparativa se limita a las variantes del mismo modelo base citadas en la informacion proporcionada; no se dispone de datos de rendimiento para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer `ninfer-all` desde el commit `acdad409`; otras builds de NInfer y el resto de motores de inferencia no pueden cargar el fichero.
- Sin paralelismo tensorial ni residencia de expertos: el modelo es denso y el motor rechaza `--tensor-parallel` y `--expert-residency`.
- Medido unicamente en RTX 3090; el rendimiento en otras GPUs no esta verificado.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son inherentes a los modelos de lenguaje; conviene validar la salida en produccion.
- Tokens glitch: la remediacion del tokenizer corrige la codificacion de 260 tokens, pero la repeticion exacta medida es de 24 de 30 cadenas, no del 100 por cien.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 en el artefacto, con enlace a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial de Gemma 4 antes de desplegar en produccion.
- Proyecto mantenido por un unico autor que solicita patrocinio para costear las GPU; riesgo de continuidad del mantenimiento del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3
- Repositorio del motor NInfer: https://github.com/Neroued/ninfer
- Rama `ninfer-all`: https://github.com/iamwavecut/ninfer-all
- Commit con soporte de los anchos del 31B: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- Documentacion de conversion de Gemma 4: https://github.com/iamwavecut/ninfer-all/blob/master/docs/gemma4.md#converting
- Modelo base QAT GGUF: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente QAT sin cuantizar: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- GGUF de Unsloth con el asistente MTP: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Modelo de texto de referencia: https://huggingface.co/google/gemma-4-31B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Contacto del autor: https://selit.ski/#contact
