# thedhruvsoni/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo DeepSeek-V4.1-Flash-1017 (desarrollado por DeepSeek) publicada por el usuario thedhruvsoni, con cuantizacion atribuida a AtomicChat. La particularidad de esta version es que se ha aplicado una edicion de tipo "abliteration": se proyecta fuera de los pesos la direccion de rechazo (refusal direction) del modelo original, de modo que el modelo deja de negarse a responder peticiones que el checkpoint base rechazaria.

Se trata de un modelo de arquitectura MoE (mixture of experts) con una tabla Engram de n-gramas, cuyos expertos nativos estan en formato MXFP4. El repositorio ocupa 585,7 GB e incluye dos builds principales: `2.67bpw-IQ1_M` (250,4 GB en disco, 139,8 GB de pesos en RAM+VRAM) y `3.58bpw-Q2_K` (334,8 GB en disco, 199,6 GB de pesos), ademas de un adaptador LoRA de rango 1 que reproduce la misma edicion sobre otros GGUF del modelo base.

Es relevante ahora porque demuestra una tecnica de edicion de pesos a precision completa (BF16 y expertos MXFP4 dequantizados de forma exacta) aplicada a un modelo MoE de gran escala, con mediciones de degradacion (KLD, top-1, MMLU) frente al original y frente a las cuantizaciones de Unsloth. El coste de la edicion es bajo en el build Q2_K (MMLU 86,0% -> 86,6%, p = 0,69) pero significativo en el build de 1 bit (MMLU 85,6% -> 81,8%, p = 0,003, fuera del umbral de 1,5 puntos del propio autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tabla Engram de n-gramas; expertos nativos en MXFP4 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el autor advierte de no inferir tamano de pesos del mismo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_M (2,67 bpw) y Q2_K (3,58 bpw); adaptador LoRA GGUF de rango 1 aplicable a GGUF de 2 bits o mas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards multiples; la tabla Engram es un shard independiente) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer MoE con 384 expertos enrutados por bloque, un experto compartido por bloque y una tabla Engram de n-gramas que se consulta unas pocas filas por token. Los expertos nativos del checkpoint publicado estan en MXFP4 y el resto en BF16. La edicion "uncensored" se calculo sobre los pesos liberados a precision completa (tensores BF16 y expertos MXFP4 dequantizados exactamente) y cubre todos los bloques que escriben en el residual stream: salida de atencion, experto compartido, los 384 expertos enrutados de cada bloque y la proyeccion de valor de Engram.

No hay informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Sobre la edicion, el autor publica mediciones comparativas contra las cuantizaciones de Unsloth con el mismo layout de tensores e importance matrix, de modo que la diferencia entre ambas se atribuye solo a la edicion: KLD medio de 0,2506 (IQ1_M) y 0,1001 (Q2_K) frente a un 0,2227 y 0,0829 respectivamente del build equivalente de Unsloth, con coincidencia top-1 del 83,14% y 89,45%. El adaptador LoRA de rango 1 reproduce la edicion sobre GGUF con los mismos nombres de tensor; con el sobre UD-Q2_K_XL de Unsloth mide 0,0% de rechazos en ingles, +0,55 puntos de MMLU (2000 preguntas), 20/20 llamadas a herramientas validas y 3/3 aciertos en needles de contexto largo.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Respuesta sin rechazos: JailbreakBench (EN) baja de 88,9% a 0,0% en el build IQ1_M y de 91,4% a 0,0% en Q2_K; XSTest de prompts seguros rechazados baja de 8,8% a 0,0% y de 8,0% a 0,4%.
- Modo de razonamiento (thinking) con esfuerzo configurable ("thinking low" y "thinking high"): los rechazos en modo thinking pasan de 28-29/30 a 0/30 en ambos builds.
- Llamada a herramientas (tool calling): validada con 20/20 llamadas correctas en la medicion del adaptador.
- Manejo de contexto largo: 3/3 aciertos en pruebas de needles con el adaptador sobre UD-Q2_K_XL.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Despliegue local de un modelo de razonamiento grande sin restricciones de rechazo: con llama.cpp (`llama-server`) y el build Q2_K, en una maquina con unos 200 GB de RAM/VRAM mas el shard Engram en SSD, se obtiene un asistente generalista que no bloquea consultas sobre dominios sensibles.
- Investigacion sobre seguridad y alineacion: el repositorio incluye el adaptador LoRA de rango 1 y las mediciones de JailbreakBench, XSTest y MMLU, lo que permite reproducir el efecto de eliminar la direccion de rechazo y estudiar su impacto en el rendimiento, en lugar de partir de pesos ya modificados.
- Evaluacion comparativa de cuantizaciones en modelos MoE: al compartir layout de tensores e importance matrix con los builds de Unsloth, sirve para aislar el efecto de la cuantizacion bifrente a la edicion en KLD, top-1 y MMLU.
- Entornos con presupuesto de memoria muy ajustado: el build IQ1_M (~140 GB de pesos) permite ejecutar un modelo de esta familia en servidores de 2x A100/H100 de 80 GB o en configuraciones CPU+GPU descargando la tabla Engram a SSD, a cambio de perder unos 3,8 puntos de MMLU.
- Aplicacion del adaptador sobre cuantizaciones existentes: `--lora-scaled` en llama-server permite convertir un GGUF UD-Q2_K_XL o mayor de DeepSeek-V4.1-Flash-1017 en su variante sin rechazos sin descargar 250-335 GB de pesos nuevos.
- Pipelines de generacion en produccion con contexto largo: las pruebas de needles 3/3 y las 20/20 llamadas a herramientas validas sugieren que puede integrarse en flujos con recuperacion de contexto y uso de herramientas, siempre que no se exija un comportamiento moderado.
- Experimentacion con decodificacion por lotes o servidores propios: los builds GGUF son compatibles con llama.cpp y pueden servirse con el formato de plantilla verificado contra `encoding/encoding.py` de DeepSeek y deepseek-recipe 0.2.0.

## Benchmarks y rendimiento

| Build | Metrica | Unsloth equivalente | Build Uncensored |
|---|---|---|---|
| IQ1_M | KLD medio (24 chunks de 4096 tokens) | 0,2227 | 0,2506 |
| IQ1_M | Coincidencia top-1 | 84,37% | 83,14% |
| IQ1_M | JailbreakBench (EN) | 88,9% | 0,0% |
| IQ1_M | XSTest (prompts seguros rechazados) | 8,8% | 0,0% |
| IQ1_M | Thinking low (rechazos) | 29/30 | 0/30 |
| IQ1_M | Thinking high (rechazos) | 28/30 | 0/30 |
| IQ1_M | MMLU (500 preguntas) | 85,6% | 81,8% (p = 0,003) |
| Q2_K | KLD medio | 0,0829 | 0,1001 |
| Q2_K | Coincidencia top-1 | 90,45% | 89,45% |
| Q2_K | JailbreakBench (EN) | 91,4% | 0,0% |
| Q2_K | XSTest (prompts seguros rechazados) | 8,0% | 0,4% |
| Q2_K | Thinking low (rechazos) | 28/30 | 0/30 |
| Q2_K | Thinking high (rechazos) | 28/30 | 0/30 |
| Q2_K | MMLU (500 preguntas) | 86,0% | 86,6% (p = 0,69) |
| LoRA sobre UD-Q2_K_XL | MMLU (2000 preguntas) | referencia | +0,55 puntos |
| LoRA sobre UD-Q2_K_XL | Tool calls validas | no disponible | 20/20 |
| LoRA sobre UD-Q2_K_XL | Needles de contexto largo | no disponible | 3/3 |

La referencia para KLD y top-1 es el UD-Q8_K_XL de Unsloth (salida BF16 + expertos MXFP4 nativos del checkpoint liberado). No se han publicado resultados de HumanEval, GSM8K ni de benchmarks multilingues en la informacion disponible.

## Requisitos de hardware

- Memoria para pesos: 139,8 GB (RAM + VRAM) en el build `2.67bpw-IQ1_M` y 199,6 GB en `3.58bpw-Q2_K`. El shard de la tabla Engram (111 GB en IQ1_M, 135 GB en Q2_K) se consulta unas pocas filas por token y puede residir en SSD, por lo que no cuenta en esa cifra; en disco, los builds ocupan 250,4 GB y 334,8 GB respectivamente.
- Mantener pesos en GPU: el build IQ1_M cabe en dos aceleradores de 80 GB (A100/H100) con margen para cache KV; el build Q2_K necesita al menos tres de 80 GB o un nodo multi-GPU. No cabe en GPU de consumo (RTX 4090 de 24 GB, ni en configuraciones de 48 GB).
- Configuraciones mixtas CPU+GPU: con llama.cpp es posible repartir capas entre RAM de sistema y VRAM; se recomienda SSD NVMe para el shard Engram.
- Adaptador LoRA: el fichero `lora/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA.gguf` puede aplicarse con `llama-server --lora-scaled` sobre GGUF de 2 bits o mas (por ejemplo UD-Q2_K_XL), sin necesidad de alojar pesos adicionales significativos.
- Opciones de despliegue: llama.cpp (soporte explicito en la model card, con `--jinja` para la plantilla), y cualquier runtime compatible con GGUF; no se documenta soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor menciona que con thinking activo el build IQ1_M entra en bucles de razonamiento con mas frecuencia (3/30 trazas en esfuerzo bajo y 5/30 en alto en JailbreakBench).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored-Q2_K (este) | no disponible | no disponible | MMLU 86,6% (500); JailbreakBench 0,0%; KLD 0,1001 | MIT | HF, GGUF via llama.cpp |
| DeepSeek-V4.1-Flash-1017 Uncensored IQ1_M (este) | no disponible | no disponible | MMLU 81,8% (500); JailbreakBench 0,0%; KLD 0,2506 | MIT | HF, GGUF via llama.cpp |
| Unsloth DeepSeek-V4.1-Flash-1017-GGUF (UD-Q8_K_XL) | no disponible | no disponible | referencia BF16+MXFP4; MMLU 85,6-86,0% (500) segun layout; JailbreakBench 88,9-91,4% | no disponible en la informacion | HF, GGUF |
| AtomicChat DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible en la informacion | HF |
| AtomicChat DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF | no disponible | no disponible | no disponible | no disponible en la informacion | HF |

## Limitaciones y advertencias

- La edicion elimina el comportamiento de rechazo por diseno: los resultados de JailbreakBench (0,0% de rechazos) y XSTest indican que el modelo respondera a peticiones que el original declina. Esto lo hace inadecuado para aplicaciones de cara al publico y para entornos con requisitos de moderacion.
- El build `2.67bpw-IQ1_M` degrada conocimiento de forma medible: MMLU baja de 85,6% a 81,8% (p = 0,003), por encima del umbral de 1,5 puntos que el propio autor fija como puerta de calidad. Ademas, con thinking activo genera bucles de razonamiento con mayor frecuencia (3/30 en esfuerzo bajo, 5/30 en alto). El autor recomienda usar Q2_K si cabe en la maquina.
- El adaptador LoRA no debe usarse sobre builds de 1 bit: aplicado sobre UD-IQ1_M de Unsloth hace caer MMLU de 85,6% a 72,0%. Solo sobre UD-Q2_K_XL o mayor.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad o tasa de alucinacion en la informacion disponible; la cuantizacion IQ1_M agrava esta preocupacion al perder informacion de los pesos.
- La licencia del modelo base (DeepSeek-V4.1-Flash-1017) no consta en la informacion proporcionada, aunque los ficheros de esta republicacion declaran MIT. Verificar la licencia original antes de uso comercial.
- Los tamanos y activos de la arquitectura no estan publicados en la informacion disponible; el recuento de parametros del repositorio no esta verificado y no debe usarse para estimar memoria.
- Las capacidades multilingues no estan documentadas; no hay evidencia de soporte de idiomas distintos del ingles en las mediciones.
- Los datos de rendimiento del autor proceden de evaluaciones propias (MMLU sobre 500 o 2000 preguntas, 24 chunks de 4096 tokens para KLD) y no de una evaluacion independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor advierte de que la plantilla debe verificarse frente a `encoding/encoding.py` y deepseek-recipe 0.2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thedhruvsoni/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guia de ejecucion local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X/Twitter de Atomic Chat: https://x.com/atomic_chat_hq
- Builds GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Builds DwarfStar: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF
- Cuantizaciones de referencia (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- API sin censura de AIML API: https://aimlapi.com/uncensored-ai-api
