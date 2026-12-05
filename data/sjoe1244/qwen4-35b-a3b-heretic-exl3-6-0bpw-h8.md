# sjoe1244/Qwen4-35B-A3B-heretic-exl3-6.0bpw-h8

## Resumen

Qwen4-35B-A3B-heretic-exl3-6.0bpw-h8 es una cuantizacion EXL3 realizada por sjoe1244 sobre el modelo aimeri/Qwen4-35B-A3B-heretic, que a su vez es una version "heretic" (con los mecanismos de rechazo eliminados, tambien llamada abliterated) del Qwen/Qwen4-35B-A3B original de Alibaba. El modelo es un transformer MoE multimodal con capacidad de vision (pipeline image-text-to-text) y modo de razonamiento activado por defecto.

La relevancia de esta publicacion es practica: empaqueta un modelo MoE de gran contexto en un formato EXL3 de 6.0 bits por peso que cabe en una unica GPU de consumo de 32 GB (RTX 5090) manteniendo ventanas de hasta 196.608 tokens. Incluye el encoder de vision a 4 bits y la cabeza de salida a 8 bits, y descarta deliberadamente la cabeza MTP de borrador por su bajo rendimiento tras la eliminacion de rechazos.

El modelo conserva la tabla de embeddings n-gram de K=6 del Qwen4 original (15,7 GB en disco), que puede cargarse en RAM del sistema para evitar lecturas de disco por token. Esta pensado para despliegue local con TabbyAPI y exllamav3, no para produccion en la nube a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con encoder de vision |
| Parametros totales | 14.068.576.000 (segun safetensors; el nombre "35B-A3B" del modelo base no coincide con el conteo real de este repo) |
| Parametros activos | no disponible (el nombre sugiere A3B, es decir, ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | hasta 196.608 tokens verificado en RTX 5090; 262.144 no cabe en 32 GB |
| Tipos de cuantizacion | EXL3 6.0 bpw (decoder), 8 bpw (lm_head), 4 bpw (vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con torre de vision, disenado para entrada image-text-to-text. La cuantizacion EXL3 emplea un codebook mul1, escalas de salida automaticas y calibracion con 250 filas por 2048 columnas. Se conservan las 137 capas de embeddings por capa identicas al Qwen4-35B-A3B original (verificadas 137/137), lo que permite reutilizar la tabla n-gram de K=6 en stock.

El proceso de "heretic" (eliminacion de rechazos) lo realizo aimeri sobre los pesos BF16 originales; no se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. La cabeza MTP (multi-token prediction) de Qwen se elimino en la conversion porque fue entrenada contra los pesos originales y genera borradores pobres tras la modificacion. El tokenizer incluye un encoder de chat en Python (trust_remote_code) y se aportan ficheros tokenizer-compat para cargadores basados en Jinja.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (thinking) activado por defecto: produce un razonamiento breve antes de la respuesta.
- Razonamiento aritmetico y respuesta a preguntas con trampa (verificado en las pruebas de sanidad del autor).
- Entrada de imagenes (vision) a 4 bits, con soporte image-text-to-text.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible, aunque es esperable en la familia Qwen4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible (idiomas no declarados).
- Sin filtros de rechazo (abliterated): responde a peticiones que el modelo original rechazaria.

## Casos de uso

- Despliegue local en una sola GPU de consumo: con 6.0 bpw y cache_mode "8,6" ocupa unos 30,6 GB en una RTX 5090 con 131.072 tokens de contexto, lo que permite ejecutar un MoE multimodal de forma privada en estacion de trabajo.
- Analisis de documentos largos con imagenes: la ventana de hasta 196.608 tokens y la torre de vision permiten procesar informes escaneados, capturas o diagramas junto a texto extenso en una sola pasada.
- Asistente de investigacion sin censura: util para estudiar comportamientos del modelo, red teaming y evaluacion de sesgos, ya que la eliminacion de rechazos permite obtener respuestas que el modelo base bloquearia.
- Generacion de ficcion y contenido creativo sin restricciones tematicas: el modo conversacional y el razonamiento previo ayudan a mantener coherencia en narrativas largas.
- Procesamiento por lotes offline con TabbyAPI: el throughput de unos 195 tokens/s en RTX 5090 permite tareas de sintesis y extraccion sobre corpus medianos en local.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de EXL3 6.0 bpw frente a BF16 en tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas de carga y velocidad en TabbyAPI con exllamav3 1.7.0 sobre una RTX 5090:

| Contexto | VRAM usada | Resultado |
|---|---|---|
| 131.072 tokens | ~30,6 GB | carga, ~195 tokens/s de generacion |
| 196.608 tokens | ~31,4 GB | carga |
| 262.144 tokens | no disponible | no cabe en 32 GB |

## Requisitos de hardware

- VRAM estimada: unos 30,6 GB a 131.072 tokens y 31,4 GB a 196.608 tokens con cache_mode "8,6", vision activada y ngram_ram activado.
- GPU recomendadas: RTX 5090 (32 GB) verificada por el autor; previsiblemente A100 80 GB, H100 y RTX 6000 Ada por encima de 32 GB.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; 262.144 tokens no caben en 32 GB.
- Opciones de despliegue: TabbyAPI (main desde 2026-12-04, commit 5a9afb1) con exllamav3 1.7.0 o superior; requiere exllamav3 >= 1.7.0 por el soporte de Qwen4.
- La tabla n-gram (15,7 GB) se puede cargar en RAM del sistema con ngram_ram: true; nunca consume VRAM.
- Throughput observado: ~195 tokens/s de generacion en RTX 5090 a 131.072 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (EXL3 6.0 bpw) | 14,07B (conteo safetensors) | hasta 196.608 verificado | si (4 bpw) | Apache 2.0 | EXL3 safetensors |
| aimeri/Qwen4-35B-A3B-heretic (BF16) | no disponible | no disponible | si | Apache 2.0 | safetensors BF16 |
| Qwen/Qwen4-35B-A3B (original) | no disponible | no disponible | si | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Filtros de seguridad eliminados: el proceso heretic/abliterated suprime gran parte del filtrado, por lo que puede generar contenido sensible o inapropiado; la responsabilidad de uso recae en el operador.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones de fidelidad.
- Cabeza MTP eliminada: no hay decodificacion especulativa integrada; si se quiere, hay que anadirla despues con util/convert_mtp.py.
- Requiere exllamav3 >= 1.7.0 y TabbyAPI reciente; no es compatible con llama.cpp, Ollama ni TGI en este formato.
- Contexto limitado por VRAM: 262.144 tokens no caben en 32 GB.
- Tokenizer con encoder Python (trust_remote_code): revisar los ficheros tokenizer-compat antes de integrar en cargadores Jinja.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue.
- Discrepancia entre el nombre "35B-A3B" y los 14,07B de parametros contados en safetensors: conviene verificar el conteo real antes de planificar recursos.
- Uso comercial permitido por Apache 2.0, pero las obligaciones de atribucion y las advertencias de seguridad del modelo base siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjoe1244/Qwen4-35B-A3B-heretic-exl3-6.0bpw-h8
- Modelo base heretic: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
