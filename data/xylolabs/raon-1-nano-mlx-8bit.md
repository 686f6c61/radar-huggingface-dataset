# Xylolabs/Raon-1-nano-MLX-8bit

## Resumen

Raon-1-nano-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, desarrollada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un transformer de 3.130.797.136 parametros (aproximadamente 3,1 mil millones) que admite una longitud de contexto de 256K tokens segun la tabla de hardware de la model card. Esta version elimina el bloque MTP (multi-token prediction) del modelo original y conserva un modo de razonamiento activado por defecto.

La relevancia de esta ficha reside en que ofrece una ruta de despliegue local en Mac con una degradacion de calidad muy contenida respecto al BF16 original: la model card reporta una divergencia KL de 0,001343 en WikiText-2 y un 97,14% de acuerdo top-1 frente a BF16. Frente a la cuantizacion 4-bit GPTQ de KRAFTON (1,81 GB), la version MLX 8-bit (3,36 GB) mejora el acuerdo top-1 de aproximadamente el 80% al 97%, un salto sustancial que justifica el mayor consumo de memoria.

El modelo esta orientado a generacion de texto y conversacion, con soporte declarado de coreano e ingles, y se distribuye bajo licencia Apache 2.0. Es una opcion practica para desarrolladores que trabajan en macOS y necesitan un modelo compacto con contexto muy largo y modo de razonamiento integrado, sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base KRAFTON/Raon-1-nano; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 3.130.797.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (esta version); el modelo base dispone de 4-bit MLX y 4-bit GPTQ como referencias de comparacion |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 3,4 GB; fichero 8-bit de 3,36 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento: no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se indica es que el modelo base incorpora un bloque MTP (multi-token prediction) que esta version MLX elimina durante la conversion. El modelo conserva la logica de plantilla de chat de KRAFTON, implementada en el fichero `raon_mlx_model.py`, que se distribuye con sus avisos en `NOTICE` y las licencias en `LICENSES/`.

La innovacion tecnica destacable de esta ficha es el propio proceso de cuantizacion a 8 bits en MLX, que segun las metricas reportadas mantiene una fidelidad muy alta respecto a BF16 (KL de 0,001343 en WikiText-2, 0,001630 en datos de chat y 0,001125 en held-out). El modelo base tiene un modo de razonamiento activado por defecto que puede desactivarse mediante el parametro `enable_thinking` en la configuracion de la plantilla de chat. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno, con modo de razonamiento activado por defecto (etiquetas think) y posibilidad de respuesta directa desactivando `enable_thinking`.
- Razonamiento paso a paso en el modo thinking, segun el comportamiento descrito en la model card.
- Soporte de contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues limitadas a coreano e ingles.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso mas alla del modo thinking.
- No se documenta capacidad de vision ni audio.
- No se documentan capacidades especificas de codigo o matematicas.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.chat` en Apple Silicon y gestiona conversaciones multi-turno con un contexto de hasta 256K tokens, lo que permite mantener historiales largos sin truncar.
- Analisis de documentos extensos en coreano o ingles: la ventana de 256K tokens permite procesar informes, contratos o articulos largos en una sola pasada, con el modo thinking activado para tareas de sintesis.
- Generacion de texto asistida por lotes: mediante `mlx_lm.generate` se pueden procesar prompts de forma desatendida en un Mac Studio, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de razonamiento: el modo thinking por defecto facilita experimentar con cadenas de razonamiento y comparar su efecto desactivando `enable_thinking`.
- Desarrollo y evaluacion de pipelines MLX: al ser una cuantizacion 8-bit con alta fidelidad a BF16, sirve como sustituto ligero del modelo base en pruebas de integracion y validacion de calidad.
- Despliegue en entornos con memoria unificada limitada: con 3,4 GB de pesos, cabe en configuraciones de 36 GB de memoria unificada o superiores, segun la tabla de hardware de la model card.
- Traduccion y asistencia bilingue coreano-ingles: el soporte declarado de ambos idiomas permite tareas de traduccion y redaccion cruzada, aunque no se documenta calidad especifica.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion (KL y acuerdo top-1 frente a BF16), no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,36 GB | 0,001343 | 97,14% | 0,001630 | 97,75% | 0,001125 | 97,43% |
| MLX 4-bit | 2,18 GB | 0,011911 | 93,53% | 0,025136 | 92,88% | 0,010451 | 94,06% |
| KRAFTON 4-bit GPTQ | 1,81 GB | 0,107279 | 80,32% | 0,130774 | 82,63% | 0,098860 | 81,16% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 3,4 GB de pesos en 8-bit; la model card lista configuraciones desde 36 GB de memoria unificada en adelante.
- GPU recomendadas: Apple Silicon de la familia M5 (Mac Studio M5 Max con GPU de 32 o 40 nucleos, M5 Ultra con GPU de 40 u 80 nucleos), segun la tabla de hardware de la model card.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada de 36 GB o superior; no se documenta soporte para GPUs NVIDIA en esta version MLX.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Raon-1-nano-MLX-8bit | 3,13B | 256K | MLX 8-bit, 3,36 GB | Apache 2.0 | Fidelidad top-1 del 97,14% frente a BF16 |
| Xylolabs Raon-1-nano MLX 4-bit | 3,13B (base) | 256K | MLX 4-bit, 2,18 GB | Apache 2.0 | Top-1 del 93,53%; menor huella |
| KRAFTON/Raon-1-nano 4-bit GPTQ | 3,13B (base) | 256K | GPTQ 4-bit, 1,81 GB | Apache 2.0 | Top-1 del 80,32%; menor calidad |
| KRAFTON/Raon-1-nano (BF16) | 3,13B | 256K | BF16, no disponible | Apache 2.0 | Referencia de calidad original |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento funcional con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una degradacion medible aunque pequena: KL de 0,001343 y acuerdo top-1 del 97,14% frente a BF16, con perdida de aproximadamente el 3% de coincidencia en la prediccion del token mas probable.
- El modelo solo declara soporte de coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede ser deficiente.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en la model card.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El modo de razonamiento esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva con `enable_thinking`.
- Esta version esta pensada exclusivamente para `mlx-lm` en Apple Silicon; no es portable a otros runtimes sin conversion adicional.
- El bloque MTP del modelo base se elimina en esta conversion, por lo que no se dispone de esa capacidad de prediccion multi-token.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y los ficheros `NOTICE` y `LICENSES/` del modelo base de KRAFTON.
- El modelo se creo y actualizo en fechas de 2026 segun los metadatos, con solo 149 descargas, lo que implica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
