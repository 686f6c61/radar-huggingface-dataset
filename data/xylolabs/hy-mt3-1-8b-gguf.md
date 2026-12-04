# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la distribucion cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-1.8B, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo original lo desarrolla Tencent y esta especializado en traduccion multilingue, cubriendo 105 idiomas segun la model card. Esta ficha se centra en la version GGUF, que es la que el repositorio distribuye de forma efectiva.

Se trata de un modelo de 1.791.080.448 parametros (aproximadamente 1,8B) con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La relevancia de esta distribucion radica en que ofrece varios niveles de cuantizacion (desde Q8_0 de 1,91 GB hasta Q3_K_M de 0,95 GB) con metricas de degradacion medidas frente a BF16, lo que facilita desplegar traduccion de calidad en hardware modesto, incluida CPU.

El autor incluye una matriz de importancia (imatrix) propia y graficas de divergencia KL y chrF++ por nivel de cuantizacion, lo que permite elegir el compromiso tamano/calidad con datos concretos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traduccion; pesos en GGUF para llama.cpp) |
| Parametros totales | 1.791.080.448 (aprox. 1,8B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | 105 idiomas (entre ellos es, en, zh, fr, de, ja, ko, ar, hi, ru, pt, it, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix incluida) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/Hy-MT3-1.8B ni sus datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: Xylolabs genera los niveles GGUF empleando una matriz de importancia propia (`Hy-MT3-1.8B.imatrix`, 4,81 MB) publicada el 2026-11-29, y evalua cada nivel mediante divergencia KL frente a BF16 sobre WikiText-2, datos de chat y texto reservado (40/20/20 fragmentos de 512 tokens), ademas de chrF++ sobre 200 segmentos de WMT24++ por direccion.

El modelo base es de tipo conversacional (tag `conversational`) y esta orientado a traduccion (pipeline `translation`). El token EOS es el 120020 (end-of-turn), y los ejemplos de la model card usan `--jinja` para aplicar la plantilla de chat.

## Capacidades

- Traduccion automatica multilingue en 105 idiomas, con instrucciones en lenguaje natural para indicar el idioma destino.
- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Salida controlada: la model card muestra prompts que piden solo el resultado traducido, sin explicaciones adicionales.
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU, con soporte de plantilla Jinja.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir articulos y manuales entre pares como en-es o en-ja con prompts que fuerzan salida limpia; su tamano de 1,8B permite ejecutarlo en una sola GPU consumer o incluso en CPU con Q4_K_M.
- Localizacion de interfaces y cadenas de aplicacion: con cuantizaciones de 1,03-1,13 GB (IQ4_XS, Q4_K_M) se puede integrar en pipelines de CI/CD que traduzcan ficheros de recursos en cada release sin depender de APIs externas.
- Traduccion en tiempo real de mensajes de chat: la baja huella de memoria y la ejecucion con llama-server permiten desplegar un endpoint HTTP que traduzca mensajes multi-turno con contexto de 8192 tokens.
- Atencion al cliente multilingue: el modelo puede traducir consultas de usuarios en idiomas como arabe, hindi o tailandes a un idioma comun para su procesamiento posterior, manteniendo la licencia Apache 2.0 sin coste por token.
- Subtitulado y transcripcion: traduccion de segmentos cortos de audio transcrito a otros idiomas, usando temperatura 0 para salidas deterministas como en el ejemplo de la model card.
- Investigacion en traduccion automatica: el repositorio incluye metricas chrF++ y KL por cuantizacion, lo que lo hace util como linea base reproducible en experimentos de compresion de modelos de traduccion.
- Despliegue en entornos con hardware limitado: la variante Q3_K_M (0,95 GB) permite ejecutar traduccion en dispositivos con poca RAM, a costa de una mayor divergencia (KL de 0,17 en WikiText-2).

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de cuantizacion frente a BF16 (chrF++ sobre WMT24++ y divergencia KL), no benchmarks estandar de traduccion como BLEU o COMET frente a otros modelos.

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | chrF++ |
|---|---:|---:|---:|---:|---:|
| BF16 | 3,59 GB | - | - | - | 41,84 |
| Q8_0 | 1,91 GB | 0,001531 | 0,001249 | 0,001884 | 41,80 |
| Q8_0 (Tencent) | 1,91 GB | 0,001531 | 0,001249 | 0,001884 | 41,96 |
| Q6_K | 1,47 GB | 0,008176 | 0,005346 | 0,010349 | 41,73 |
| Q4_K_M (Tencent) | 1,35 GB | 0,027942 | 0,025075 | 0,041251 | 41,77 |
| Q5_K_M | 1,30 GB | 0,015369 | 0,012669 | 0,021031 | 41,76 |
| Q4_K_M | 1,13 GB | 0,049448 | 0,044399 | 0,064152 | 41,44 |
| Q4_K_S | 1,08 GB | 0,057202 | 0,050579 | 0,072634 | 41,20 |
| IQ4_XS | 1,03 GB | 0,074203 | 0,056116 | 0,091231 | 41,35 |
| Q3_K_M | 0,95 GB | 0,171603 | 0,149093 | 0,250698 | 40,27 |

No se han publicado resultados de benchmarks estandar (BLEU, COMET, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1 y 2 GB para los pesos en cuantizaciones Q3-Q8; hay que sumar la memoria del contexto KV segun la longitud configurada.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para Q4-Q8 (por ejemplo, RTX 3060, RTX 4060, RTX 4090); tambien funciona en Apple Silicon via Metal.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- CPU: las cuantizaciones Q3_K_M y IQ4_XS (en torno a 1 GB) permiten inferencia en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`) con `--jinja` y `-ngl 99` para descargar todas las capas en GPU; se requiere la version `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-GGUF (este) | 1,8B | no disponible | 105 | Apache 2.0 | GGUF |
| Hy-MT3-1.8B (Tencent, original) | 1,8B | no disponible | 105 | Apache 2.0 | safetensors (segun el base_model) |
| Otros modelos de traduccion de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Riesgo de alucinacion o de anadir texto no solicitado: la model card insiste en pedir explicitamente que solo se devuelva la traduccion, lo que sugiere que sin esa instruccion el modelo puede generar explicaciones adicionales.
- La calidad cae de forma notable en Q3_K_M (chrF++ 40,27 frente a 41,84 en BF16; KL de 0,17 en WikiText-2), por lo que no es recomendable para produccion con requisitos de calidad.
- El contexto maximo no esta documentado; el ejemplo usa 8192 tokens, pero no se confirma que sea el limite real del modelo.
- Aunque la licencia es Apache 2.0, conviene revisar `LICENSE.txt` y `NOTICE` del repositorio por si incluyen avisos adicionales sobre el modelo base.
- El rendimiento real en idiomas de bajos recursos dentro del conjunto de 105 idiomas no esta cuantificado en la informacion disponible.
- Requiere una version reciente de llama.cpp; versiones antiguas pueden no interpretar correctamente la plantilla Jinja o el token EOS.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de KL por cuantizacion: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de chrF++ por cuantizacion: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF/resolve/main/accuracy-chrf-dark.png
