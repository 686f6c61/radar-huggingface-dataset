# tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-ple2-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-hc8-ple2-mtp es una cuantizacion de 3,5 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tc3oliver para su uso con oMLX sobre Apple Silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad de procesamiento de imagen y texto, y esta variante concreta emplea una rotacion de Hadamard sobre los pesos junto con una tabla de embeddings n-gram almacenada a 2 bits, lo que reduce el peso en disco a 26,7 GB frente a los 31,8 GB de la variante con tabla a 4 bits.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un MoE de gran tamano en Macs de 32 GB mediante offload de la tabla n-gram a SSD, manteniendo velocidades de decodificacion cercanas a los 100 tokens por segundo y una calidad de tarea casi identica a la del modelo BF16 de referencia. Incluye soporte de vision, tool calling y decodificacion especulativa mediante una cabeza MTP (multi-token prediction) integrada.

El checkpoint esta pensado exclusivamente para el runtime oMLX y no es compatible con llama.cpp, vLLM ni otros motores de inferencia convencionales. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision y cabeza MTP |
| Parametros totales | 28.484.631.187 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han probado prompts de 33.460 tokens) |
| Tipos de cuantizacion | 3,5 bits con rotacion de Hadamard; tabla n-gram a 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidades multimodales (image-text-to-text). Esta variante cuantizada conserva la arquitectura del modelo original e incorpora dos elementos tecnicos propios: una rotacion de Hadamard aplicada a los pesos antes de la cuantizacion (etiqueta `hadamard`), que reduce el error de cuantizacion, y una tabla de embeddings n-gram (PLE, probablemente "positional language embedding" o similar) que en esta version se almacena a 2 bits en lugar de 4. Ademas, incluye una cabeza MTP (multi-token prediction) que permite decodificacion especulativa con profundidad fija de 1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card no documenta el proceso de entrenamiento del modelo original, solo el de cuantizacion. La cuantizacion se realizo con el formato oQ (omlx quantized) y el resultado se valida midiendo la divergencia KL frente al modelo BF16 de referencia sobre un corpus generado, con una divergencia KL media de 0,07121 y un p99 de 0,9830.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (desactivable mediante `enable_thinking: false`).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling, con un rendimiento medido de 0,920 en la tarea de tool calling.
- Razonamiento matematico: 0,970 en GSM8K.
- Generacion de codigo: 0,896 en HumanEval+.
- Uso de herramientas en conversaciones largas: 0,990 en una conversacion de 57K tokens y 100 turnos.
- Decodificacion especulativa mediante cabeza MTP integrada.
- Offload de la tabla n-gram a SSD para reducir el uso de memoria.
- API compatible con OpenAI a traves de oMLX.

## Casos de uso

- Asistente de programacion en local para desarrolladores con Mac: el modelo genera codigo Python y resuelve tareas tipo HumanEval+ con 0,896 de acierto, y su soporte de tool calling permite integrarlo en flujos de edicion de codigo con acceso a herramientas externas.
- Automatizacion de tareas con llamadas a funciones en produccion: con 0,920 en tool calling y 0,990 en conversaciones de 100 turnos y 57K tokens, es adecuado para agentes que encadenan multiples llamadas a APIs manteniendo coherencia a lo largo de contextos largos.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y combinarla con texto en una misma conversacion.
- Razonamiento matematico asistido: con 0,970 en GSM8K, sirve para resolver problemas aritmeticos de varios pasos en entornos educativos o de analisis financiero local.
- Despliegue en Mac de 32 GB con offload: la configuracion con `qwen4_ple_ssd_offload` activado permite completar peticiones de 32K tokens con un limite de memoria de 21 GB, lo que habilita prototipado de agentes en hardware de consumo.
- Generacion de texto largo con contexto extenso: la ventana de contexto permite prompts de hasta 33.460 tokens con velocidades de decodificacion de 98,7 tok/s, util para resumenes de documentacion tecnica o analisis de repositorios.
- Evaluacion de modelos cuantizados: la model card publica metricas detalladas de divergencia KL por categoria, lo que lo convierte en un caso de estudio para investigadores que comparan tecnicas de cuantizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando esta variante con la de tabla a 4 bits y con el modelo BF16 de referencia:

| Metrica | oQ3.5h-hc8-ple2-mtp | oQ3.5h-hc8-mtp | BF16 |
|---|---|---|---|
| KL media vs BF16 | 0,07121 | 0,06303 | referencia |
| KL p99 vs BF16 | 0,9830 | 0,7798 | referencia |
| Acuerdo top-1 con BF16 | 0,8220 | 0,8268 | referencia |
| Perplejidad | 7,001 | 6,964 | 6,923 |
| GSM8K | 0,970 [0,936; 0,986] n=200 | 0,980 [0,950; 0,992] n=200 | no ejecutado |
| HumanEval+ | 0,896 [0,840; 0,934] n=164 | 0,890 [0,833; 0,929] n=164 | no ejecutado |
| Tool calling | 0,920 [0,874; 0,950] n=200 | 0,920 [0,874; 0,950] n=200 | no ejecutado |

Divergencia KL por categoria (32.704 posiciones, referencia BF16):

| Categoria | KL media (esta) | KL media (base) | p99 (esta) | p99 (base) | Top-1 (esta) | Top-1 (base) |
|---|---|---|---|---|---|---|
| Codigo | 0,0179 | 0,0171 | 0,228 | 0,194 | 0,949 | 0,948 |
| Prosa | 0,0556 | 0,0537 | 0,240 | 0,213 | 0,612 | 0,620 |
| JSON de tool-call | 0,0322 | 0,0230 | 0,456 | 0,294 | 0,907 | 0,908 |
| Wikitext | 0,1791 | 0,1583 | 2,002 | 1,763 | 0,821 | 0,832 |
| Global | 0,0712 | 0,0630 | 0,983 | 0,780 | 0,822 | 0,827 |

Velocidad medida en Apple M4 Max de 64 GB, una peticion a la vez, 256 tokens de salida:

| Offload | Tokens de prompt | Primer token (s) | Decodificacion (tok/s) |
|---|---|---|---|
| off | 1.133 | 0,71 | 106,4 |
| off | 8.475 | 4,98 | 101,5 |
| off | 33.460 | 20,01 | 98,7 |

Con limite de memoria de 21 GB (Mac de 32 GB emulado) y offload activado: 3 de 3 peticiones de 32K tokens completadas a 94,8 tok/s, con 48-80 s hasta el primer token.

## Requisitos de hardware

- Memoria en disco: 26,7 GB de pesos (24,9 GiB) con la tabla n-gram residente; 19,0 GB (17,7 GiB) con offload a SSD activado.
- Memoria en proceso: 25,5 GB de pico durante peticiones en frio con offload desactivado.
- Mac de 32 GB: configuracion recomendada con `qwen4_ple_ssd_offload` activado; completa peticiones de 32K tokens bajo un limite de 21 GB.
- Mac de 48 GB: se recomienda la variante oQ4h-hc8-ple2 u oQ4h-hc8 con offload.
- Mac de 64 GB: se recomienda oQ4h-hc8, con menor divergencia respecto a BF16.
- GPU: exclusivamente Apple Silicon (M-series); no es compatible con CUDA.
- Despliegue: oMLX (commits probados: 46a31ded), servidor en puerto 8000 por defecto, API compatible con OpenAI.
- No compatible con llama.cpp, Ollama, vLLM ni TGI.
- Throughput: 106,4 tok/s con prompts de 1K; 98,7 tok/s con prompts de 33K (M4 Max, 64 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5h-hc8-ple2-mtp | 28,5B (MoE) | no disponible | 3,5 bits + tabla 2 bits | Apache 2.0 | Hugging Face (oMLX) |
| Qwen4-35B-A3B-oQ3.5h-hc8-mtp | 28,5B (MoE) | no disponible | 3,5 bits + tabla 4 bits | Apache 2.0 | Hugging Face (oMLX) |
| Qwen4-35B-A3B-oQ4h-hc8 | 28,5B (MoE) | no disponible | 4 bits | Apache 2.0 | Hugging Face (oMLX) |
| Qwen4-35B-A3B-BF16 | 28,5B (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Mayor deriva respecto a BF16 que la variante con tabla a 4 bits: KL media 0,071 frente a 0,063, y p99 de 0,983 frente a 0,780.
- El mayor deterioro se concentra en el JSON de tool-call (KL media 0,032 frente a 0,023; p99 0,456 frente a 0,294) y en wikitext (KL media 0,179 frente a 0,158).
- Los benchmarks son subconjuntos muestreados, no ejecuciones de leaderboard, con intervalos de confianza del 95 % a los tamanos indicados.
- El modelo BF16 de referencia no pudo ejecutarse en la maquina de pruebas, por lo que no hay comparacion directa de tareas contra el.
- Exclusivo para Apple Silicon y el runtime oMLX; no funciona en CUDA ni en otros motores.
- Requiere `trust_remote_code: true` porque el tokenizer y la plantilla de chat son archivos Python del modelo base.
- En Macs de 32 GB es necesario activar el offload a SSD, lo que incrementa el tiempo hasta el primer token (48-80 s en peticiones de 32K).
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta variante.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-ple2-mtp
- Variante con tabla a 4 bits: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp
- Variante 4 bits con PLE: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-ple2-mtp
- Variante 4 bits: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
