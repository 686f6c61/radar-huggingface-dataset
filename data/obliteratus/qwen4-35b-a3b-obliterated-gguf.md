# OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una conversion a formato GGUF del checkpoint Qwen4-35B-A3B-OBLITERATED, una variante modificada del modelo Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario OBLITERATUS (autor listado como manitroc) como vista previa de investigacion en texto, no cualificada para produccion. El artefacto es una cuantizacion Q4_K_M pensada para ejecutarse con llama.cpp, y la model card advierte explicitamente de que no es una conversion del Qwen4 original sin modificar, sino de un derivado con comportamiento de rechazo reducido.

El modelo pertenece a la familia Qwen4 con arquitectura MoE: 35 000 millones de parametros activos y 55 518 065 792 parametros totales segun los safetensors del checkpoint fuente. La conversion preserva el tokenizador y la plantilla del Qwen4 base fijado en una revision concreta, pero elimina las capacidades de vision y de prediccion multi-token (MTP), por lo que el artefacto es exclusivamente de texto.

Su relevancia es doble: por un lado, permite ejecutar un MoE de gran tamano en CPU o GPU de consumo mediante cuantizacion Q4_K_M (32,9 GB en tres shards); por otro, el caracter "obliterado" del checkpoint fuente implica un comportamiento de rechazo reducido, lo que exige que el operador imponga sus propias barreras de seguridad, prompts de sistema explicitos y registro de auditoria. No hay descargas ni likes registrados y la cualificacion de calidad, seguridad, GPU y contexto largo esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), 40 bloques, 882 tensores en GGUF |
| Parametros totales | 55 518 065 792 |
| Parametros activos | 35 000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (la prueba de humo se hizo a 4096 tokens; no se valido mas alla) |
| Tipos de cuantizacion | Q4_K_M mixta: embedding IQ4_NL, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix |
| Idiomas soportados | no disponible |
| Licencia | other (remite a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (3 shards, 32 897 838 880 bytes en total) |

## Arquitectura y entrenamiento

El checkpoint fuente es un derivado del Qwen4-35B-A3B de Alibaba Qwen, un transformer con mezcla de expertos (MoE) de 35 000 millones de parametros activos y aproximadamente 55 500 millones totales. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; solo indica que la variante OBLITERATED presenta un comportamiento de rechazo reducido respecto al modelo original. Tampoco se documenta ninguna innovacion de atencion o decodificacion especulativa en el material disponible.

La conversion la realizo ggml-org/llama.cpp mediante el PR #33626 en el commit c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06, partiendo de safetensors BF16 en tres shards (111 929 471 344 bytes) y usando `--outtype bf16 --no-mtp`. Despues se cuantizo a Q4_K_M desde el maestro GGUF BF16. Se eliminaron los tensores MTP (el fuente modificado no los tiene) y no se incluye vision. La verificacion SHA-256 de origen y salida paso, y se conservan los ficheros SHA256SUMS y GGUF-MANIFEST.json junto con la model card y procedencia del fuente (SOURCE_MODEL_CARD.md, PROVENANCE.json).

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla y tokenizador compatibles con el Qwen4 base fijado.
- Razonamiento y generacion de codigo heredados del Qwen4-35B-A3B subyacente (sin cifras de benchmark propias del GGUF).
- Soporte de tool calling y function calling: no confirmado en la model card; depende del fuente y no se ha validado en esta conversion.
- Razonamiento multi-paso y uso como agente: no validado en el artefacto GGUF.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision: no incluida.
- MTP (prediccion multi-token): no incluida; el fuente modificado carece de tensores MTP.
- Modo thinking con etiquetas think: no confirmado en el material disponible.

## Casos de uso

- Inferencia local en CPU: el artefacto esta probado con `-ngl 0`, 32 hilos y contexto de 4096 tokens, lo que permite desplegar un MoE de 55 500 millones de parametros totales en un servidor sin GPU usando llama.cpp.
- Prototipado de asistentes conversacionales: la plantilla de chat y el tokenizador del Qwen4 base permiten integrar el modelo en un pipeline de generacion de texto con llama-cli o llama-server para pruebas internas.
- Investigacion sobre comportamiento de rechazo: al ser un derivado "obliterado", sirve para estudiar como cambia la tasa de negativas y la utilidad percibida frente al Qwen4 original, siempre con barreras de seguridad del operador.
- Evaluacion de cuantizacion Q4_K_M: util para medir la perdida de calidad y seguridad tras cuantizar un MoE grande, comparando con el maestro BF16 del fuente.
- Generacion de codigo y texto tecnico en entornos controlados: el modelo hereda las capacidades del Qwen4-35B-A3B, aunque la model card no aporta benchmarks propios del GGUF.
- Despliegue en GPU de consumo: con 32,9 GB en Q4_K_M, cabe en GPUs de 48 GB (A6000, RTX 6000 Ada) y, con offload parcial, en tarjetas de 24 GB; requiere una build de llama.cpp con soporte Qwen4 (PR #33626 o posterior validado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de benchmark del fuente son reportadas por el autor del fuente y no constituyen afirmaciones sobre este GGUF, y que la retencion de calidad y seguridad tras la cuantizacion no se ha evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 33 GB para cargar los tres shards Q4_K_M completos; con offload parcial puede reducirse, pero no se ha probado en GPU.
- GPU recomendadas: no validadas. Por tamano, encaja en A100 40/80 GB, H100, A6000 48 GB y RTX 6000 Ada 48 GB; en RTX 4090 (24 GB) requeriria offload de capas a CPU.
- CPU: configuracion probada con `-ngl 0`, `-t 32` y contexto de 4096 tokens; el repo ocupa 32,9 GB, por lo que se necesita RAM suficiente para el modelo mas el contexto.
- Opciones de despliegue: llama.cpp (PR #33626 o release posterior validada con soporte Qwen4); llama-cli y llama-server. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 55,5 B / 35 B | no disponible (probado a 4096) | other (Qwen4) | GGUF, 3 shards, 32,9 GB |
| Qwen/Qwen4-35B-A3B (base original) | 55,5 B / 35 B | no disponible | Qwen4 | safetensors BF16; sin modificacion de rechazo |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (fuente) | 55,5 B / 35 B | no disponible | other | safetensors BF16, 111,9 GB |

No se dispone de datos de rendimiento comparado ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Vista previa de investigacion: solo texto, no cualificada para produccion; la cualificacion completa de calidad, seguridad, GPU y contexto largo esta pendiente.
- Comportamiento de rechazo reducido: el fuente "obliterado" presenta menos negativas, por lo que el operador debe imponer prompts de sistema explicitos, pasarelas de politica y registro de auditoria.
- Sin vision ni MTP: el artefacto no incluye codificador de vision ni prediccion multi-token.
- Contexto no validado mas alla de 4096 tokens: no se ha probado el contexto largo.
- Calidad y seguridad tras cuantizar no evaluadas: no hay garantia de equivalencia con el checkpoint fuente.
- Idiomas no declarados: no se puede confirmar cobertura multilingue.
- Licencia "other" que remite a la de Qwen/Qwen4-35B-A3B: hay que revisar los terminos de uso aceptable antes de usar o redistribuir.
- Sin descargas ni likes: no hay evidencia de uso en la comunidad; el artefacto es reciente (diciembre de 2026).
- Requiere una build especifica de llama.cpp (PR #33626 o posterior validada); versiones sin soporte Qwen4 no cargaran el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo fuente: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Conversor llama.cpp PR #33626: https://github.com/ggml-org/llama.cpp/pull/33626
