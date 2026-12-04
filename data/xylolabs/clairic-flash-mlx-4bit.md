# Xylolabs/clairic-flash-MLX-4bit

## Resumen

clairic-flash-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo Cloudflare/clairic-flash, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 (segun el tag `qwen3_5`) y cuenta con 8.953.803.264 parametros totales, es decir, aproximadamente 9 mil millones. Esta version esta empaquetada en formato MLX con safetensors y pensada para ejecutarse de forma nativa en el framework MLX de Apple, lo que permite inferencia local en equipos con chip de la serie M.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware de consumo Apple: el repositorio ocupa 5,2 GB y, segun la model card, el modelo cabe en equipos con 16 GB de memoria unificada manteniendo una ventana de contexto de 32K. La cuantizacion utiliza una mezcla de precisiones (4, 6 y 8 bits con affine g=64 y normas/escalas en BF16) calibrada con el metodo Hessian OBS, lo que busca preservar la fidelidad respecto al modelo BF16 de referencia.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. No obstante, la informacion disponible sobre el modelo original (idiomas, datos de entrenamiento, benchmarks de tareas) es limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit OBS con mezcla 4-bit/6-bit/8-bit, affine g=64, normas/escalas/biases en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado 4-bit |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clairic-flash, del que la informacion proporcionada no detalla la arquitectura interna mas alla del tag `qwen3_5`, que sugiere una arquitectura transformer de la familia Qwen 3.5. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion de esta version es puramente de cuantizacion: Xylolabs aplica un esquema MLX de 4 bits con calibracion Hessian OBS y precision mixta (4/6/8 bits) sobre las capas lineales, manteniendo normas, escalas y sesgos en BF16. Segun la model card, esta configuracion alcanza una divergencia KL media de 0,028139 frente a la referencia BF16 en WikiText-2, con una tasa de coincidencia top-1 del 92,67%; en texto held-out, la KL es de 0,029051 y la coincidencia top-1 del 92,46%. El repositorio incluye ademas una version de 8 bits emparejada (Xylolabs/clairic-flash-MLX-8bit) para quienes necesiten mayor fidelidad.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen3.5, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con una ventana de 32K tokens, ejecutandose integramente en un MacBook Air o Mac mini de 16 GB sin conexion a la nube.
- Prototipado de aplicaciones de texto en Apple Silicon: desarrolladores que quieran iterar rapidamente con `mlx_lm.generate` pueden desplegar el modelo en local con un solo comando, sin necesidad de GPU dedicada.
- Generacion de codigo en entornos de desarrollo locales: con ~9 B de parametros y contexto de 32K, es adecuado para autocompletado y asistencia de codigo en IDE sobre hardware Apple, siempre que se valide su calidad en la tarea concreta.
- Procesamiento de documentos largos en local: la ventana de 32K permite resumir o extraer informacion de documentos de decenas de paginas en equipos de 16-24 GB de memoria unificada.
- Chatbot de atencion al cliente en despliegues edge: al caber en hardware de consumo y tener licencia Apache 2.0, puede integrarse en aplicaciones de escritorio o servidores ligeros con requisitos de privacidad estrictos.
- Educacion e investigacion: util como banco de pruebas para estudiar el impacto de la cuantizacion 4-bit MLX en la calidad de generacion, dado que la model card publica metricas de KL y top-1 frente a BF16.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de versiones 4-bit y 8-bit del mismo modelo permite medir el compromiso entre tamano y fidelidad en pipelines de investigacion.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 5,14 GB |
| WikiText-2 KL (media) | 0,028139 |
| WikiText-2 top-1 | 92,67% |
| Held-out KL (media) | 0,029051 |
| Held-out top-1 | 92,46% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB (MacBook Air / Mac mini) para contexto de 32K.
- Equipos compatibles segun la model card: MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta disenado para Apple Silicon.
- Cabe en GPU de consumo: si, en el sentido de que cabe en equipos Apple con memoria unificada de 16 GB o superior; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-MLX-4bit | ~8,95 B | 32K | MLX safetensors 4-bit | Apache 2.0 | Version cuantizada para Apple Silicon |
| Xylolabs/clairic-flash-MLX-8bit | ~8,95 B | 32K | MLX safetensors 8-bit | Apache 2.0 | Mayor fidelidad, mayor tamano |
| Cloudflare/clairic-flash | ~8,95 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion respecto a BF16: la coincidencia top-1 es del ~92,5 %, lo que implica que aproximadamente 1 de cada 13 tokens predichos difiere del modelo de referencia.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento uniforme fuera del ingles sin validacion previa.
- La ventana de contexto de 32K es menor que la de algunos modelos contemporaneos; verificar si el modelo base soporta contextos mayores no es posible con la informacion disponible.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales sin reconversion.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia y condiciones del modelo base Cloudflare/clairic-flash antes de un uso comercial a gran escala.
- El modelo tiene un numero de descargas muy bajo (10) y ninguna valoracion, por lo que su validacion en produccion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Version 8-bit emparejada: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
