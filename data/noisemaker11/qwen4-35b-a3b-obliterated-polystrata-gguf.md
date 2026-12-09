# Noisemaker11/Qwen4-35B-A3B-OBLITERATED-PolyStrata-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-PolyStrata-GGUF es un conjunto de dos builds cuantizados en formato GGUF del modelo Qwen4-35B-A3B-OBLITERATED, una ablación (abliteration) del Qwen4-35B-A3B de Alibaba Qwen. Lo publica el usuario Noisemaker11 dentro de su proyecto PolyStrata, un fork del motor de inferencia PolyStrata orientado a ejecutar modelos grandes en hardware de consumo. El objetivo declarado es correr un modelo de mezcla de expertos (MoE) de aproximadamente 35 mil millones de parámetros en una única RTX 3070 de 8 GB junto con 64 GB de DDR4.

El modelo base es una arquitectura MoE de la familia Qwen4, con 56.376.690.560 parámetros totales según los pesos safetensors del repositorio (el nombre comercial "35B-A3B" sugiere unos 35B totales y 3B activos, aunque la cifra real de safetensors es superior). La ablación elimina el comportamiento de rechazo del modelo original, de modo que responde a peticiones que el Qwen4 original declinaría.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización mixta guiada por programación dinámica (los builds `UD-IQ4_XS-Q8PLE` y `DP-Q6Q8-29G`) con métricas de divergencia KL frente a una referencia `Q8_0`; por otro, expone las limitaciones de ejecutar un MoE de este tamaño en una GPU de 8 GB, incluyendo el incumplimiento del propio umbral de calidad del autor en el build rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen4 |
| Parametros totales | 56.376.690.560 (pesos safetensors del repo); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 266.240 tokens medidos en el motor PolyStrata; hasta 262.144 tokens en los ajustes oficiales de Qwen citados |
| Tipos de cuantizacion | `UD-IQ4_XS` (4 bits) + tabla de embeddings `Q8_0`; `DP-Q6Q8-29G` (6/8 bits mixtos elegidos por tensor con programacion dinamica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por build) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia Qwen4. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del Qwen4-35B-A3B original. La variante OBLITERATED es una abliteration: una modificacion de los pesos que elimina la direccion de rechazo aprendida, de modo que el modelo deja de negarse a responder ciertas peticiones.

La aportacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion. El build `DP-Q6Q8-29G` elige la precision de cada tensor (6 o 8 bits) mediante programacion dinamica para minimizar la divergencia KL frente a una referencia `Q8_0`, y alcanza un KLD de 0,0230 en PolyStrata sobre la RTX 3070 (0,0240 en llama.cpp sobre CPU), por debajo del ruido de la propia referencia `Q8_0` consigo misma (0,0166) y del BF16 frente a `Q8_0` (0,0249). El build `UD-IQ4_XS-Q8PLE`, de 4 bits, logra 0,057 de KLD, por encima del umbral de calidad autoimpuesto por el autor (0,025); tres intentos de recuperacion (KL-healing, lectura de prompt en bucle y builds mixtos de 20 y 24 GiB) no cerraron la brecha. El shard 2, que contiene la tabla de embeddings por capa en `Q8_0`, es identico byte a byte en ambos builds.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento (thinking) activable y desactivable mediante etiquetas think.
- Razonamiento matematico y de nivel experto: el autor reporta puntuaciones en GPQA Diamond, AIME 2025 y AIME 2026 para el build de 4 bits.
- Generacion de codigo: evaluado con LiveCodeBench v6 y una puerta de 40 tareas de HumanEval + GSM8K (38/40 en el build rapido).
- Contexto largo: se midieron prompts de 14,8K, 19,6K y pruebas de recuperacion a 256K y 512K tokens (estas ultimas en una GPU en la nube limitada a la VRAM de la 3070).
- Inferencia concurrente: el motor reporta 118 tokens/s agregados con cuatro chats simultaneos en el banco del motor, unos 80 a traves del gateway.
- Capacidades de tool calling, function calling, agentes y multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo se integra en un flujo tipo OpenCode (el autor cita un primer chat real de 19,6K tokens) y sirve para autocompletar, explicar y refactorizar codigo sin enviar datos a la nube, con 37-45 tokens/s en el build de mayor calidad.
- Razonamiento matematico y cientifico offline: con GPQA Diamond en 173/198 y AIME 2025 en 28/30 en el build de 4 bits, es adecuado para resolver problemas de nivel experto en un equipo de escritorio con una sola GPU de 8 GB.
- Procesamiento de documentos largos: la ventana de 266.240 tokens permite resumir, extraer y consultar contratos, informes o bases de codigo extensas en una sola pasada, siempre que el hardware soporte el contexto completo (la 3070 se detiene por temperatura a 256K).
- Servicio de chat concurrente de baja escala: los 118 tokens/s agregados con cuatro conversaciones simultaneas permiten montar un pequeño gateway interno para un equipo, con el build rapido y cuantizacion de 4 bits.
- Investigacion sobre cuantizacion: los dos builds y el registro de mediciones (KLD, throughput, latencia de primer token) sirven como banco de pruebas reproducible para estudiar tecnicas de cuantizacion mixta por tensor.
- Experimentacion sin restricciones de rechazo: al ser una abliteration, se usa en entornos de investigacion de seguridad y alineamiento para estudiar el comportamiento de modelos sin la capa de rechazo, asumiendo la responsabilidad del uso.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con 64 GB de DDR4 y una RTX 3070, el modelo corre en hardware de consumo, lo que lo hace viable para prototipado y demos locales.

## Benchmarks y rendimiento

Datos reportados por el autor. El build de 4 bits se evaluo en commits anteriores del motor; el build `DP-Q6Q8-29G` no tiene puntuacion de examenes.

| Benchmark | UD-IQ4_XS-Q8PLE | DP-Q6Q8-29G |
|---|---|---|
| GPQA Diamond | 173/198 (87,4%) | no ejecutado |
| AIME 2025 | 28/30 | no ejecutado |
| AIME 2026 | 29/30 | no ejecutado |
| LiveCodeBench v6 | 30 de los primeros 36 problemas | no ejecutado |
| HumanEval + GSM8K (40 tareas) | 38/40 | no ejecutado |
| KLD vs Q8_0 (PolyStrata, 3070) | 0,057 | 0,0230 |
| KLD vs Q8_0 (llama.cpp, CPU) | 0,062 | 0,0240 |
| Tokens/s, un chat | 66-70 | 37-45 |
| Tokens/s, cuatro chats | 118 total (motor), ~80 (gateway) | no medido |
| Primer token de razonamiento, prompt 14,8K | 6,4 s | no medido |
| Primer token de razonamiento, prompt 19,6K, motor arrancando | 14,2 s | no medido |

Referencias de calibracion del KLD: `Q8_0` frente a si mismo con y sin flash-attention es 0,0166; BF16 sin cuantizar frente a `Q8_0` es 0,0249. Una comparacion del build rapido frente a `Q8_0` en ajustes oficiales de Qwen (temperatura 1,0, hasta 262.144 tokens) se interrumpio antes de terminar; en los items comunes las diferencias no fueron significativas (GPQA +1,1 puntos en 178 items, AIME 2025 -4,2 en 24, AIME 2026 0,0 en 30, LiveCodeBench -9,2 en 65).

## Requisitos de hardware

- VRAM: el build rapido ocupa 20,5 GB en el shard de pesos y 21,8 GB en el shard de embeddings; el build de calidad ocupa 31,5 GB y 21,8 GB respectivamente. En la RTX 3070 de 8 GB el motor descarga capas a la RAM del sistema (64 GB de DDR4-3200 en el equipo de referencia).
- GPU recomendadas: RTX 3070 8 GB es el minimo validado por el autor; para mantener todo en VRAM hacen falta tarjetas de 24 GB o mas (RTX 4090, A6000) o de datacenter (A100, H100) para el build de 6/8 bits.
- Cabe en GPU de consumo solo parcialmente: la 3070 funciona con offload a RAM; una RTX 4090 de 24 GB puede alojar el build rapido completo.
- Despliegue: requiere el motor PolyStrata (rama `jonslatest` del fork del autor); llama.cpp estandar rechaza el shard 1 porque no lleva `split.tensors.count`. No se mencionan vLLM, Ollama ni TGI como compatibles.
- Latencia y throughput: 66-70 tokens/s (build rapido, un chat) y 37-45 tokens/s (build de calidad) en la 3070; 118 tokens/s agregados con cuatro chats. Primer token de razonamiento en 6,4-14,2 s segun longitud del prompt y estado del motor.
- Limitacion termica: un prompt de 256K tokens en la 3070 se detiene por el limite de seguridad de 80 C del equipo, no por memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-PolyStrata-GGUF (este) | 56,4B totales | 266.240 | Apache-2.0 | GGUF (2 shards) | Cuantizacion mixta DP; requiere PolyStrata |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | no disponible | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar; misma abliteration |
| dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF | no disponible | no disponible | Apache-2.0 | GGUF | Conversion GGUF de partida del autor |
| Qwen/Qwen4-35B-A3B | no disponible | 262.144 (ajustes oficiales citados) | Apache-2.0 | no disponible | Modelo original con rechazo intacto |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- El build rapido incumple el umbral de calidad del propio autor (KLD 0,057 frente a 0,025), lo que implica una degradacion medible frente a la referencia `Q8_0`; para uso en produccion donde la fidelidad importe, el build `DP-Q6Q8-29G` es la opcion, a costa de menor velocidad.
- El build de calidad no tiene puntuacion de examenes ni mediciones de concurrencia ni de latencia de primer token.
- La abliteration elimina el comportamiento de rechazo: el modelo respondera a peticiones que el original declina. El autor lo advierte explicitamente y la responsabilidad de uso recae en el operador.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje y agravado por la cuantizacion agresiva del build de 4 bits.
- Idiomas soportados no documentados; no hay garantia de calidad fuera de los idiomas del modelo base.
- Dependencia de un fork no estandar del motor (rama `jonslatest` de PolyStrata); llama.cpp estandar no carga los shards. Esto limita la portabilidad y la reproducibilidad fuera del entorno del autor.
- En la RTX 3070 el contexto completo de 256K no es alcanzable por limite termico (80 C), no por memoria; las pruebas de 256K y 512K se validaron en una GPU en la nube.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero el caracter abliterado puede entrar en conflicto con las politicas de uso de plataformas que alojan el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Noisemaker11/Qwen4-35B-A3B-OBLITERATED-PolyStrata-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- GGUF de partida: https://huggingface.co/dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF
- Repositorio del proyecto (herramientas, benches, STATE.md): https://github.com/Noisemaker111/qwen4-jonslatest
- Fork del motor PolyStrata (rama `jonslatest`): https://github.com/Noisemaker111/PolyStrata
- Motor PolyStrata upstream: https://github.com/simplexai-labs/PolyStrata
