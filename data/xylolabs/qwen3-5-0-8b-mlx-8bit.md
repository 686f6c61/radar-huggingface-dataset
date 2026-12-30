# Xylolabs/Qwen3.5-0.8B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs (repositorio tensix-bfp-gptq). El modelo original pertenece a la familia Qwen 3.5 de Alibaba y esta pensado para tareas de image-text-to-text y conversacion, con 0,8 mil millones de parametros nominales segun la denominacion del modelo base.

La version cuantizada emplea GPTQ con un esquema propio descrito como "OBS/GPTQ" sobre los pesos del language tower, mientras que la torre de vision se mantiene en BF16. El resultado es un repositorio de 1,0 GB con pesos safetensors consumibles desde mlx-lm en hardware Apple Silicon, orientado a despliegues locales de baja latencia en equipos con memoria unificada.

Su relevancia radica en que ofrece una cuantizacion de 8 bits que preserva la calidad casi a nivel de referencia BF16 (KL medio de 0,0012 y acuerdo top-1 superior al 97 % en los tres conjuntos evaluados), aporta un drafter MTP en 8 bits de 24 MB para decodificacion especulativa y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; hereda la del modelo base Qwen/Qwen3.5-0.8B (registro con tag `qwen3_5`, multimodal image-text-to-text) |
| Parametros totales | No disponible (segun el identificador, 0,8B en el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (OBS/GPTQ sobre el language tower; torre de vision en BF16); disponibles tambien versiones 4-bit y 6-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 1,0 GB; arquitectura deolo 1,02 GB en el benchmark de precision) |

## Arquitectura y entrenamiento

El modelo es una conversion y cuantizacion del checkpoint Qwen/Qwen3.5-0.8B (revision `2fc06364`) realizada por Xylolabs. El pipeline de cuantizacion es GPTQ con seleccion tipo OBS aplicada sobre los pesos lineales del modelo de lenguaje a 8 bits, mientras que la torre de vision se preserva intacta en BF16, lo que explica que la precision perceptual multimodal se mantenga con tan solo 1,02 GB de pesos.

No se ha publicado en la model card informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recurrio a RLHF o DPO. Para el entrenamiento se remite a la model card upstream, que no se reproduce en la informacion disponible.

Como innovacion destacada, la distribucion incluye un drafter MTP (Multi-Token Prediction) de 8 bits en `model-mtp.safetensors` (24 MB, 29 tensorse `language_model.mtp.*`), añadido el 20 de diciembre de 2026 y compatible con `oMLX >= 0.8.6rc1` mediante la opcion `mtp_enabled = true`. Este drafter permite decodificacion especulativa en motores MLX, reduciendo la latencia de generacion token a token.

## Capacidades

- Generacion de texto conversacional de un solo turno y multi-turno, segun los tags `conversational` del repositorio.
- Comprension multimodal image-text-to-text: el pipeline declarado es `image-text-to-text` y la torre de vision se conserva en BF16 para preservar la calidad de entrada visual.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen 3.5; la model card no detalla metricas.
- Soporte de decodificacion especulativa mediante el drafter MTP incluido (`mtp_enabled = true` en oMLX).
- Ejecucion en hardware Apple Silicon a traves de mlx-lm y oMLX.
- Capacidades de tool calling y agentes: no documentadas de forma explicita en la model card; el prompt de "quickstart with agents" se refiere al uso del agente de codigo para ejecutar el modelo, no a las capacidades del modelo.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional on-device para aplicaciones de macOS/iOS: con un repo de 1,0 GB y soporte en mlx-lm, el modelo cabe en la memoria unificada de cualquier Mac con chip M y permite conversaciones multi-turno sin conexion, cumpliendo requisitos de privacidad al no salir los datos del dispositivo.
- Clasificacion y descripcion de imagenes en pipelines locales: al ser image-text-to-text, el modelo puede generar leyendas, responder preguntas sobre una imagen o extraer texto de capturas mediante una interfaz de entrada visual, orientado a aplicaciones de accesibilidad o archivo fotografico personal.
- Prototipado de asistentes de codigo en portatiles Apple: puede integrarse en editores basados en MLX o en plugins que llamen a `mlx_lm.generate` para autocompletar o explicar fragmentos, con la ventaja de no depender de GPU dedicada.
- Pruebas de evaluacion de calidad de cuantizaciones: junto con las variantes 4-bit y 6-bit del mismo autor, sirve como referencia para medir el efecto de la cuantizacion (KL y acuerdo top-1) en una carga multimodal concreta.
- Inferencia de baja latencia en agentes interactivos: activando `mtp_enabled = true` en oMLX >= 0.8.6rc1 con el drafter MTP, se reduce el coste por token en generaciones largas, util en asistentes con ciclos de razonamiento iterativo.
- Docencia e investigacion sobre cuantizacion: el repositorio documenta un pipeline OBS/GPTQ con torre de vision en BF16, por lo que es un caso practico reproducible para estudiar perdida de calidad por cuantizacion en modelos multimodales.

## Benchmarks y rendimiento

Los resultados de calidad frente a la referencia BF16 publicados en la model card son los siguientes:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,02 GB | 0,001132 | 97,99 % | 0,001239 | 98,09 % | 0,001217 | 97,89 % |
| Xylolabs MLX 6-bit | 0,84 GB | 0,004391 | 96,00 % | 0,005776 | 95,62 % | 0,005256 | 95,62 % |
| Xylolabs MLX 4-bit | 0,65 GB | 0,063234 | 84,86 % | 0,082466 | 84,34 % | 0,076741 | 84,17 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a un archivo `BENCHMARKS.md` del repositorio del que no se ha incluido contenido.

## Requisitos de hardware

- Tamano de pesos: 1,02 GB segun la medicion del autor para el archivo de 8 bits; el repositorio completo ocupa 1,0 GB.
- VRAM/memoria unificada: debe considerarse al menos el tamano de los pesos mas la cache KV; no hay cifra oficial de memoria pico y no debe inferirse de los parametros sin verificar.
- Hardware objetivo: mlx-lm y oMLX estan disenados para Apple Silicon (chips de la serie M con memoria unificada), por lo que no requieren GPU dedicada.
- Cabe en equipos consumer Apple Silicon con 8 GB de memoria unificada como minimo conservador; el autor no publica requisitos oficiales de memoria.
- Opciones de despliegue documentadas: `mlx_lm.generate` (CLI), oMLX (`omlx serve --model-dir`) con soporte de drafter MTP a partir de 0.8.6rc1. No se documentan vLLM, llama.cpp ni TGI para este formato MLX.
- Latencia y throughput: no disponibles de forma publicada; el autor solo indica que la decodificacion especulativa MTP esta disponible en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | No disponible (base 0,8B) | 1,02 GB (8-bit) | No disponible | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | No disponible (base 0,8B) | 0,84 GB (6-bit) | No disponible | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | No disponible (base 0,8B) | 0,65 GB (4-bit) | No disponible | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.5-0.8B (base BF16) | 0,8B | No disponible | No disponible | Apache 2.0 | Safetensors |

Frente a las variantes 4-bit y 6-bit del mismo autor, la 8-bit mejora de forma sustancial el acuerdo con BF16: 97,99 % frente a 84,86 % (4-bit) y 96,00 % (6-bit) en top-1 sobre WikiText-2. El coste es de 0,18 GB adicionales respecto a la 6-bit. Frente al modelo base BF16, la version 8-bit aporta reduccion de tamano manteniendo KL medio del orden de 1,2e-3.

## Limitaciones y advertencias

- El modelo base tiene 0,8 mil millones de parametros; cabe esperar riesgo de alucinacion alto en tareas de conocimiento y baja fiabilidad en razonamiento de multiples pasos.
- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad; no hay evidencia publicada sobre sesgos demograficos o idiomaticos en esta cuantizacion.
- Los resultados de calidad se refieren unicamente a divergencia KL y acuerdo top-1 respecto a BF16; no hay benchmarks de tareas que validen capacidades (codigo, matematicas, vision).
- El formato MLX esta orientado a Apple Silicon; en GPU NVIDIA o en Linux x86 no es ejecutable directamente con mlx-lm, y no se publica una variante GGUF o safetensors para vLLM.
- La torre de vision se mantiene en BF16, por lo que el modelo no es uniformemente de 8 bits y la precision de tareas visuales depende de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y la licencia del modelo base upstream.
- El drafter MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores la decodificacion especulativa no esta disponible.
- No hay informacion publicada sobre la longitud de contexto efectiva tras la cuantizacion, lo que impide garantizar el comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit/blob/main/BENCHMARKS.md
