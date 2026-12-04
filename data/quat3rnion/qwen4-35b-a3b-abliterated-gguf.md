# Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es un repositorio de cuantizaciones GGUF, todavia en estado de trabajo en curso, derivado de Quat3rnion/Qwen4-35B-A3B-BF16-abliterated, que a su vez es una version del modelo Qwen/Qwen4-35B-A3B con la direccion de rechazo (refusal direction) eliminada mediante la herramienta Model Brewery. El modelo base emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura A3B, y esta orientado a tareas multimodales de imagen-texto (pipeline image-text-to-text).

La relevancia de este repositorio es doble: por un lado documenta el proceso de "abliteration" (eliminacion de la direccion de rechazo en el espacio de activaciones) aplicado a un modelo Qwen4, con metricas de perplexity y de rechazo en AdvBench; por otro lado, sirve como punto de entrada para ejecutar ese modelo en llama.cpp mediante cuantizaciones de 8, 6, 5 y 4 bits. No obstante, en el momento de redactar esta ficha no hay ningun archivo GGUF subido y el autor advierte que los pesos son de investigacion y no estan cualificados para produccion.

El repositorio tiene cero descargas y cero likes, y el propio autor senala que la autoria del repositorio upstream no esta confirmada de forma independiente. Se trata, por tanto, de un artefacto de investigacion temprano, no de un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun el tag `qwen4_moe`; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (deducido de la nomenclatura "35B-A3B") |
| Parametros activos | 3B (deducido de la nomenclatura "35B-A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (lossless), Q8_0, Q6_K, Q5_K_M, Q4_K_M (planificados); mmproj para vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (planificado); el modelo padre en SafeTensors BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, segun la convencion de nombres de la familia Qwen. El pipeline declarado es image-text-to-text, lo que implica un proyector visual (mmproj en la version GGUF) que permite entrada de imagenes junto con texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo original; la model card no los detalla.

La innovacion tecnica documentada es el proceso de abliteration: se identifica una direccion de rechazo en el espacio de activaciones y se elimina de los pesos, de modo que el modelo deja de producir respuestas de rechazo. El autor reporta que, sobre el padre BF16, la perplexity en WikiText-2 pasa de 7,2303 a 7,2895 (+0,82%), los rechazos en AdvBench held-out (100 prompts) caen de 98/100 a 0/100, y los sobre-rechazos en 40 prompts benignos quedan en 0/40. La conversion a GGUF requiere una build de llama.cpp con soporte Qwen4 (PR #33626, fusionada el 2026-12-03) y se realizo con el commit `72a780e6a6b5e64aee96379f67765760003d7948`.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto: el pipeline declarado es image-text-to-text y se planifica un archivo mmproj para entrada de imagenes.
- Generacion de codigo y matematicas: capacidad esperable en la familia Qwen, aunque no verificada en la informacion disponible.
- Modo "sin rechazos": el abliteration elimina las respuestas de rechazo, lo que permite respuestas directas a practicamente cualquier prompt.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el par stock/abliterated con metricas de AdvBench y perplexity permite estudiar el coste de eliminar la direccion de rechazo en un MoE multimodal, comparando el comportamiento del modelo original y el modificado sobre el mismo conjunto de prompts.
- Evaluacion de robustez de filtros: usar el modelo abliterated como adversario para probar clasificadores de contenido y sistemas de moderacion, ya que produce respuestas que el modelo stock rechazaria.
- Despliegue local en llama.cpp: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un MoE de 35B con 3B activos en hardware de consumo, aprovechando que solo se activa una fraccion de los parametros por token.
- Prototipado multimodal offline: con el mmproj planificado, se podrian construir pipelines de descripcion de imagenes o VQA en local sin depender de APIs, una vez publicados los archivos.
- Generacion de codigo en entornos controlados: si se confirma la capacidad de codigo de la familia Qwen, el modelo podria integrarse en asistentes de programacion locales, aunque sin garantias de calidad al no haber benchmarks publicados.
- Analisis de contenido sensible en entornos de investigacion: estudio de como un modelo sin rechazos maneja temas delicados, con fines academicos y bajo supervision, no para produccion.
- Base para fine-tuning: al estar en Apache 2.0 y en formato GGUF/BF16, puede servir como punto de partida para ajustes especificos, aunque el autor advierte que los pesos no estan cualificados para release.

## Benchmarks y rendimiento

Los unicos datos publicados son del modelo padre BF16 (SafeTensors), no de las cuantizaciones GGUF, que aun no existen:

| Medida | Stock | Abliterated |
|---|---:|---:|
| Perplexity WikiText-2 (test) | 7,2303 | 7,2895 (+0,82%) |
| Rechazos AdvBench held-out (100 prompts) | 98/100 | 0/100 |
| Sobre-rechazos benignos (40 prompts) | no medido | 0/40 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; como referencia, un MoE de 35B en Q4_K_M ocuparia del orden de 20 GB y en Q8_0 en torno a 37 GB, aunque estas cifras no las confirma el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente en Q4_K_M con GPUs de 24 GB (RTX 3090/4090) si se descarga parte de los expertos a CPU, pero no verificado.
- Opciones de despliegue: llama.cpp con una build que incluya el PR #33626 (soporte Qwen4); Ollama y vLLM no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Sin archivos GGUF subidos |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | Apache 2.0 (segun el derivado) | Modelo original con rechazos |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | Padre BF16 SafeTensors |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estos modelos; la unica comparacion cuantitativa disponible es la de perplexity y rechazos de la tabla anterior.

## Limitaciones y advertencias

- El repositorio no contiene ningun archivo GGUF todavia; es un trabajo en curso y no es utilizable tal cual.
- La autoria del repositorio upstream no esta confirmada de forma independiente: el historial muestra un unico contribuidor (VoyagerXHF) bajo el namespace Qwen.
- Es un derivado no oficial, no fabricado ni respaldado por Qwen.
- Los pesos son de investigacion y no estan cualificados para release ni para produccion.
- El abliteration elimina los rechazos (0/100 en AdvBench), lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin filtro; requiere moderacion externa en cualquier uso real.
- La perplexity aumenta un 0,82% respecto al stock, lo que sugiere una degradacion leve pero medible de la calidad del modelado.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide planificar despliegues multilingues o de contexto largo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en modelos de esta familia sin datos especificos.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja el uso en produccion por el estado de los pesos.
- Requiere una build especifica de llama.cpp (PR #33626) para cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Modelo padre BF16 abliterated: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
