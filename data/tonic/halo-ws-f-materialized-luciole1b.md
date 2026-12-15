# Tonic/halo-ws-f-materialized-luciole1b

## Resumen

`Tonic/halo-ws-f-materialized-luciole1b` es un checkpoint de generacion de texto de aproximadamente 1.319 millones de parametros, publicado por el usuario Tonic en el marco de la competicion Halo (pista de "weight-space" con adaptadores LoRA entrenados sobre trayectorias generadas). No es un modelo entrenado desde cero: es la materializacion de un adaptador LoRA denominado "F" (weight-bit-writer) sobre el modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1`, que a su vez tiene una arquitectura de 24 capas y dimension oculta de 2048.

El interes tecnico del artefacto no esta en sus capacidades conversacionales, sino en el metodo: un adaptador LoRA se entrena para emitir los bits crudos de bloques de pesos a partir de coordenadas y estadisticas, y esos bloques se parsean y se vuelcan en un checkpoint completo. El resultado, segun la model card, reproduce exactamente la perplejidad del ancestro (1.4408 frente a 1.4408, ratio 1.0000) con el mismo tamano de fichero (2.639 GB), lo que lo convierte en una demostracion reproducible de reescritura de pesos en espacio de pesos.

Es relevante ahora porque documenta un flujo completo y verificable (adaptadores, scripts de materializacion y evaluacion head-to-head) para experimentar con tecnicas de compresion, destilacion o generacion de pesos guiada por LLM, con licencia Apache 2.0 y pesos en safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, 2048 de dimension oculta, segun la model card); tags del Hub: nemotron |
| Parametros totales | 1.319.309.312 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponibles (heredados del modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint final es un transformer decoder-only de 24 capas y 2048 de dimension oculta, con 1.319.309.312 parametros y un fichero de pesos de 2.639 GB. La arquitectura y la forma son identicas a las del modelo origen `OpenLLM-France/Luciole-1B-Instruct-1.1`; el tag `nemotron` aparece en los metadatos del Hub, aunque la model card describe la arquitectura como "24 layers x 2048 hidden".

El entrenamiento se realizo en la pista "ft-hf weight-space" de Halo: se entrenaron dos adaptadores LoRA sobre el modelo base con SFT sobre trayectorias generadas. El adaptador W (kernel-writer) se entreno para emitir kernels CUDA a partir de un prompt, con pares (prompt, kernel de referencia + benchmark) y evaluacion sobre un conjunto de kernels reservado. El adaptador F (weight-bit-writer) se entreno para emitir los bits crudos de un bloque de pesos a partir de coordenadas de bloque y estadisticas; el modo "stats-prompt" mantiene los bits bien formados con una tasa de parseo cercana al 100 %. Los bloques generados se parsean y se materializan en un checkpoint completo, que es el que se publica aqui. No se indican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Luciole-1B-Instruct-1.1.
- Razonamiento y respuesta a instrucciones en el marco de un modelo instruct de 1B.
- Capacidad multilingue: no disponible en los metadatos; depende del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: el artefacto funciona como "writer" de pesos; el adaptador F genera bits de bloques de pesos y el adaptador W genera kernels CUDA, ambos cargables con `peft` sobre su modelo base.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en reescritura de pesos en espacio de pesos: el checkpoint sirve como referencia reproducible para validar que un adaptador LoRA puede regenerar bits de pesos y materializar un modelo con perplejidad identica al ancestro (ratio 1.0000).
- Experimentos de compresion y cuantizacion guiada por LLM: el flujo de "stats-prompt" con tasa de parseo cercana al 100 % permite probar generacion de bloques de pesos bajo distintas condiciones y comparar la perplejidad resultante.
- Evaluacion head-to-head de tecnicas de generacion de pesos: los scripts `daytona_eval_h2h.py` y los JSON de `Tonic/halo-demo-v1` permiten reproducir la comparacion contra el ancestro por familia con el mismo harness y el mismo conjunto de semillas.
- Generacion de kernels CUDA como linea base: el adaptador W, entrenado con pares (prompt, kernel + benchmark), se puede usar para estudiar la calidad de kernels generados por modelos pequenos frente a un conjunto reservado.
- Despliegue de un asistente conversacional ligero en local: al ser un modelo de 1.3B en safetensors y licencia Apache 2.0, cabe en GPU de consumo y sirve para prototipos de chat o clasificacion de texto en entornos con recursos limitados.
- Reproduccion de pipelines de investigacion: el codigo en `github.com/Josephrp/halo-1/tree/submission` (incluidos `daytona_multimodel.py`, `daytona_fullgen.py` y `daytona_materialize.py`) y el Space `Tonic/euskalquant` permiten materializar variantes propias con este writer sobre el modelo base.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplejidad frente al modelo origen, medida con el mismo harness y el mismo conjunto de semillas:

| Metrica | Materializado (este repo) | Modelo origen | Delta |
|---|---|---|---|
| Perplejidad | 1.4408 | 1.4408 | ratio 1.0000 |
| Tamano del fichero de pesos | 2.639 GB | 2.639 GB | identico |
| Arquitectura | 24 capas x 2048 oculto | 24 capas x 2048 oculto | misma forma |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los JSON de evaluacion estan en `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2.6-3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 1.5-2 GB; con 4 bits, alrededor de 1-1.5 GB (estimaciones por tamano de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamano y solo tendrian sentido en evaluaciones por lotes.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o superiores; tambien en GPUs integradas con suficiente memoria compartida si se cuantiza.
- Opciones de despliegue: `transformers` con `device_map="auto"` (metodo indicado en la model card); al ser safetensors y transformers, es compatible con vLLM, TGI y llama.cpp tras conversion a GGUF, aunque el autor no documenta estos despliegues.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tonic/halo-ws-f-materialized-luciole1b` (este) | 1.319.309.312 | no disponible | Perplejidad 1.4408 (ratio 1.0000 frente al origen) | apache-2.0 | Hugging Face, 480 descargas |
| `OpenLLM-France/Luciole-1B-Instruct-1.1` (modelo origen) | no disponible en la informacion | no disponible | Perplejidad 1.4408 | no disponible | Hugging Face |
| `Qwen/Qwen3-4B-Instruct-2507` (modelo base declarado en metadatos) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar contexto, benchmarks o licencia de los modelos alternativos.

## Limitaciones y advertencias

- El modelo es una materializacion de pesos, no un modelo entrenado para una tarea nueva: su comportamiento debe ser identico al de `OpenLLM-France/Luciole-1B-Instruct-1.1`, con la misma perplejidad (1.4408) y el mismo tamano (2.639 GB).
- La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; no es posible evaluar sesgos adquiridos en el entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un modelo de 1.3B, por lo que cabe esperar un comportamiento limitado en tareas de razonamiento complejo.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no aparecen en los metadatos del Hub y dependen del modelo base.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero la model card no detalla condiciones adicionales; conviene verificar la licencia del modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1` antes de uso comercial.
- Caveat para produccion: el artefacto esta orientado a investigacion (competicion Halo, pista weight-space); no hay evidencia publicada de estabilidad, latencia ni calidad conversacional en produccion.
- El tag `nemotron` en los metadatos del Hub no coincide con la descripcion de arquitectura de la model card (24 capas x 2048 oculto); conviene verificar la configuracion real antes de asumir una arquitectura concreta.
- El adaptador F requiere el modo "stats-prompt" para mantener los bits bien formados; fuera de ese modo la tasa de parseo puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-luciole1b
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Dataset de evaluacion: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Coleccion EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Codigo y explicacion: https://github.com/Josephrp/halo-1/tree/submission
- Explicacion completa: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
