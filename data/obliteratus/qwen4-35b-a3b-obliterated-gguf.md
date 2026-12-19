# OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF es la conversion a formato GGUF del checkpoint Qwen4-35B-A3B-OBLITERATED, una variante del modelo Qwen/Qwen4-35B-A3B publicada por el usuario OBLITERATUS (autor manitcor). El modelo original es un transformer MoE de aproximadamente 35.500 millones de parametros totales con unos 3.000 millones de parametros activos (de ahi el sufijo A3B), y esta variante concreta se presenta como una modificacion BT6 con comportamiento de rechazo reducido respecto al modelo base.

El repositorio contiene un unico artefacto cuantizado en Q4_K_M dividido en tres shards que suman 32.897.838.880 bytes, generado a partir de un maestro BF16 GGUF convertido con llama.cpp PR #33626. La relevancia practica es que permite ejecutar un MoE de ~35B en hardware modesto gracias a la cuantizacion y a la activacion dispersa, aunque el propio autor la etiqueta como "research preview - text only, not release-qualified".

Se trata de un modelo conversacional de generacion de texto, sin vision ni MTP, con licencia Apache 2.0 y 11.988 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre Qwen4-35B-A3B; detalles de capas no disponibles) |
| Parametros totales | 55.518.065.792 segun metadatos del Hub; 35.500 millones segun el nombre del modelo (discrepancia no resuelta) |
| Parametros activos | Aproximadamente 3.000 millones (deducido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible; la configuracion de prueba fue de 4.096 tokens y el contexto largo no se ha validado |
| Tipos de cuantizacion | Q4_K_M mixto: embedding IQ4_NL, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards, 882 tensores, 40 bloques); origen BF16 safetensors en 3 shards de 111.929.471.344 bytes |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni sus datos de entrenamiento. Por el nombre y los metadatos se infiere que Qwen4-35B-A3B es un transformer de mezcla de expertos con ~35B totales y ~3B activos, pero no se proporcionan detalles sobre numero de capas, dimensiones, funcion de activacion de routers, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La modificacion "OBLITERATED" corresponde a un ajuste BT6 aplicado por el autor sobre el checkpoint Qwen4-35B-A3B original (revision 849378c8db0d4537b7c6731738147378729d8920). La model card indica que la fuente reporta un comportamiento de rechazo reducido, lo que implica un ajuste de alineacion orientado a disminuir negativas del modelo. La conversion a GGUF se hizo con `--outtype bf16 --no-mtp` y posteriormente se cuantizo a Q4_K_M; la fuente modificada no contiene tensores MTP, por lo que la decodificacion especulativa multi-token no esta disponible.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla y tokenizer tomados de la revision fijada de Qwen4 base.
- Modelo solo texto: la vision y el MTP no estan incluidos en esta conversion.
- Soporte multilingue: no disponible; no se especifican idiomas.
- Tool calling y function calling: no documentado en la model card.
- Razonamiento multi-paso y comportamiento de agentes: no documentado.
- Comportamiento de rechazo reducido por la modificacion BT6, lo que cambia la distribucion de respuestas frente al base.
- No se documentan modos think, audio ni otras capacidades especiales.

## Casos de uso

- Evaluacion de investigacion sobre alineacion y rechazo: el modelo sirve para estudiar como una modificacion BT6 altera las tasas de negativa frente al Qwen4-35B-A3B original, comparando respuestas con y sin prompt de sistema.
- Experimentacion local con MoE grande en CPU: el shard Q4_K_M cabe en 32,9 GB y funciona con llama.cpp en configuracion CPU (`-ngl 0`), lo que permite probar un MoE de ~35B en estaciones de trabajo sin GPU dedicada.
- Pipelines de generacion de texto por lotes con guardrails propios: al ser un modelo de rechazo reducido, encaja en entornos donde el operador ya dispone de filtros de politica a nivel de aplicacion y necesita menos friccion del modelo.
- Prototipado de asistentes conversacionales en contextos controlados: la plantilla de chat y el tokenizer compatibles permiten integrarlo en servidores compatibles con endpoints de generacion de texto.
- Banco de pruebas para cuantizacion: el repo incluye manifiesto, checksums y una receta mixta detallada, util para estudiar el impacto de Q4_K_M con IQ4_NL en el embedding, Q8_0 en 304 tensores y BF16/F32 en el resto.
- Investigacion academica sobre modelos abiertos: licencia Apache 2.0 y pesos publicos permiten reproducir experimentos sobre comportamiento de rechazo y cuantizacion en un modelo de ~35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente de que las cifras del modelo fuente son reportadas por la fuente y no son afirmaciones sobre este GGUF, y que la retencion de calidad y seguridad tras la cuantizacion no se ha evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: alrededor de 33 GB solo para los pesos, mas overhead de contexto y KV cache; el repo no publica cifras medidas.
- GPU recomendadas: no disponibles en la documentacion; por tamano, encajan A100 40/80 GB, H100 y configuraciones multi-GPU consumer.
- Cabe en GPU consumer: si, en configuraciones de 48 GB o superiores (por ejemplo RTX A6000 o dos RTX 4090 de 24 GB) si se reparte el modelo; en una sola RTX 4090 de 24 GB no cabe completo en Q4_K_M.
- Despliegue: llama.cpp PR #33626 en `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06` o una version posterior validada con soporte Qwen4; el repo no menciona vLLM, Ollama ni TGI.
- Configuracion probada: CPU con `-ngl 0 -t 32 -c 4096`, carga del primer shard y descubrimiento automatico de los restantes.
- Latencia y throughput: no disponibles; la inferencia en GPU no se ha probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF | ~35B totales / ~3B activos (segun nombre) | No disponible (prueba a 4.096 tokens) | Apache 2.0 | Preview de investigacion, solo texto |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | No disponible | No disponible en esta ficha | Modelo base original |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ~35B totales / ~3B activos | No disponible | Apache 2.0 | Fuente BF16 safetensors del GGUF |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Etiquetado como research preview y no apto para produccion: la calificacion de calidad, seguridad, GPU y contexto largo esta incompleta.
- Comportamiento de rechazo reducido: la fuente reporta menos negativas, por lo que el operador debe asumir la responsabilidad de los guardrails a nivel de aplicacion, con prompts de sistema explicitos, pasarelas de politica y registro de auditoria.
- Sin vision ni MTP: no sirve para tareas multimodales ni para decodificacion especulativa multi-token.
- Contexto largo sin validar: solo se ha probado a 4.096 tokens; el rendimiento mas alla de esa ventana es desconocido.
- Calidad tras cuantizacion sin evaluar: no hay comparacion frente al BF16 ni frente al modelo base.
- Discrepancia de parametros: los metadatos del Hub indican 55.518.065.792 parametros mientras el nombre sugiere 35B; conviene verificar antes de dimensionar hardware.
- Idiomas no declarados: no se puede asumir cobertura multilingue concreta.
- Licencia Apache 2.0, pero la model card pide revisar tambien los terminos de uso aceptable del upstream Qwen4 antes de usar o redistribuir.
- Riesgo de alucinacion: no se han publicado evaluaciones; al ser un modelo modificado sin qualificacion completa, debe tratarse como no verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo fuente BF16: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversor llama.cpp PR #33626: https://github.com/ggml-org/llama.cpp/pull/33626
- Revision del conversor: `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06`
- Revision del modelo fuente: `e933657bd3d583d63f6f45333f68a47b7f87408f`
- Revision del modelo base original: `849378c8db0d4537b7c6731738147378729d8920`
