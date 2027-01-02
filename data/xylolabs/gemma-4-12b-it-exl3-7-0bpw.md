# Xylolabs/gemma-4-12B-it-EXL3-7.0bpw

## Resumen

`Xylolabs/gemma-4-12B-it-EXL3-7.0bpw` es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo instructivo `google/gemma-4-12B-it`, publicada por Xylolabs con una tasa media de 7,0 bits por peso (bpw). El objetivo es reducir el peso en disco del modelo original de aproximadamente 12,4 GB a un checkpoint de 12,369 GB manteniendo una divergencia KL media de 0,1036 y un acuerdo top-1 del 90,65 % frente a la referencia en BF16. Las capas de vision, cuando existen, se cuantizan a 6 bpw.

El modelo resuelve el problema de desplegar un LLM instructivo de la familia Gemma 4 en GPUs con VRAM limitada usando el runtime ExLlamaV3/TabbyAPI, que carga directamente pesos EXL3 y aplica decodificacion especulativa y kernels optimizados para cuantizacion. Es relevante ahora porque permite ejecutar un modelo de 12B con cuantizacion de 7 bits en un unico acelerador consumer de gama alta, con una perdida de calidad medible y documentada mediante KL, y con licencia Apache-2.0.

La ficha cubre unicamente los datos disponibles en la informacion proporcionada (metadatos del Hub y model card); los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura en el Hub: `gemma4_unified`) |
| Parametros totales | 6.184.574.768 (metadatos del Hub; el nombre comercial indica 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 7,0 bpw medios; 6 bpw en las capas de vision elegibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), dos ficheros: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors` |

Metadatos adicionales: libreria `exllamav3`, pipeline `text-generation`, tamano del repositorio 12,4 GB, modelo base `google/gemma-4-12B-it` (revision `43c9d014b231474fa7212dbb48a762566c2b255d`), relacion `base_model_relation: quantized`, etiqueta `7-bit`, region `us`. Descargas y likes en el momento de la consulta: 0.

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento (PTQ) del modelo base, no de un modelo entrenado desde cero. El proceso aplica cuantizacion EXL3 con un presupuesto medio de 7,0 bits por peso, reservando 6 bpw para las capas de vision consideradas elegibles; el resto de capas sigue el esquema EXL3 del runtime ExLlamaV3. No se documenta en la model card el metodo exacto de ajuste de escalas (por ejemplo, optimizacion de pesos o calibracion con datos concretos).

El modelo base `google/gemma-4-12B-it` es un modelo instructivo multimodal de la familia Gemma 4; los datos de entrenamiento del base (tokens, composicion del dataset, uso de RLHF/DPO o cualquier tecnica de alineacion) no estan disponibles en la informacion proporcionada. La evaluacion publicada por Xylolabs se limita a texto: 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, ejecutadas con ExLlamaV3 1.7.5 sobre una NVIDIA H200.

## Capacidades

- Generacion de texto instructiva y conversacional para el modelo base `gemma-4-12B-it`.
- Capacidades de vision heredadas del modelo base: la model card menciona capas de vision cuantizadas a 6 bpw, aunque la evaluacion publicada cubre solo texto.
- Razonamiento, codigo y matematicas: atribuibles al modelo base, sin datos de benchmark en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el Hub no declara idiomas.
- Modo de pensamiento (thinking mode): no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Servicio de chat en GPU unica: carga del checkpoint EXL3 de 12,4 GB en TabbyAPI para servir conversaciones multi-turno con el modelo base; el formato EXL3 esta pensado para inferencia de baja latencia en un solo acelerador, y la perdida de calidad esta acotada a KL media 0,1036 frente a BF16.
- Despliegue en estacion de trabajo con una RTX 4090 (24 GB): el checkpoint de 12,369 GB deja margen para cache KV y overhead del runtime, lo que permite ejecutar un modelo de clase 12B en hardware consumer.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye CSV (`accuracy-by-size.csv`) y graficas de KL por tamano, utiles para pipelines internos que deciden el nivel bpw optimo antes de servir en produccion.
- Sustitucion de BF16 en entornos de investigacion: cuando la precision BF16 no es imprescindible pero se quiere reducir el footprint en disco y VRAM con una diferencia cuantificada y reproducible (80+40+40 ventanas de evaluacion).
- Inferencia en cluster con H200 o A100/H100: el checkpoint se evaluo en H200 con ExLlamaV3 1.7.5, por lo que es adecuado para entornos de centro de datos que ya usan TabbyAPI.
- Pruebas de extremo a extremo de aplicaciones multimodales en texto: aunque las capas de vision se cuantizan a 6 bpw, la evaluacion publicada es solo de texto; conviene usarlo en flujos text-only hasta validar el comportamiento multimodal.

## Benchmarks y rendimiento

Los unicos datos publicados son de fidelidad de cuantizacion respecto a BF16, no de tareas. Ejecutado con ExLlamaV3 1.7.5 en NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 7.0 bpw | 12,369359 GB | 0,108377982 | 0,116791835 | 0,085605298 | 0,103591705 | 90,6470 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 12,4 GB solo para pesos (12,369 GB de checkpoint); hay que sumar cache KV y buffers del runtime ExLlamaV3/TabbyAPI, no cuantificados en la informacion disponible.
- GPU recomendadas: NVIDIA H200, entorno en el que Xylolabs ejecuto la evaluacion (ExLlamaV3 1.7.5). No se especifican otros modelos de GPU.
- Cabe en GPU consumer: si, dados los 12,4 GB de pesos, encaja en tarjetas de 24 GB como la RTX 4090 con margen para cache KV; en tarjetas de 16 GB el margen es reducido y no esta confirmado en la informacion disponible.
- Opciones de despliegue: TabbyAPI (metodo documentado por el autor: descarga a `models/` y arranque con `./start.sh --model-name gemma-4-12B-it-EXL3-7.0bpw`). No se documentan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs EXL3 7.0 bpw (esta ficha) | 6.184.574.768 en metadatos; nombre 12B | no disponible | Mean KL 0,1036; top-1 90,65 % frente a BF16 | Apache-2.0 | Hugging Face, formato EXL3 |
| google/gemma-4-12B-it (BF16) | no disponible | no disponible | Referencia de comparacion | no disponible | Hugging Face, revision `43c9d014b2` |
| Otras cuantizaciones de gemma-4-12B-it | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros formatos de cuantizacion (GGUF, AWQ, GPTQ) del mismo modelo base ni de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada es solo sobre texto; el comportamiento multimodal del checkpoint (capas de vision a 6 bpw) no esta validado.
- La comparacion se hace frente a BF16 del mismo modelo, no frente a modelos de referencia como Llama 3.1 8B o Qwen 2.5; no hay evidencia de rendimiento en tareas (MMLU, HumanEval, GSM8K).
- La cuantizacion introduce degradacion medible: KL media 0,1036 y acuerdo top-1 del 90,65 %, es decir, aproximadamente un 9 % de discrepancias top-1 frente a BF16.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base puede tener los sesgos tipicos de datasets web y de datos de alineacion.
- Riesgo de alucinacion: no disponible; no se ha publicado medicion especifica.
- Idiomas soportados: no declarados en el Hub; no hay garantia documentada de rendimiento en castellano u otros idiomas.
- Ventana de contexto: no disponible; no usar en aplicaciones que dependan de un contexto largo sin verificar la configuracion oficial del modelo base.
- Restricciones de licencia: el repositorio declara Apache-2.0 (con `LICENSE` y `NOTICE`), copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; no obstante, conviene revisar las condiciones del modelo base `google/gemma-4-12B-it` antes de uso comercial, porque su licencia no esta en la informacion disponible.
- Dependencia de runtime: el checkpoint usa `exllamav3` y no se indica soporte en otros motores, lo que limita la portabilidad.
- El repositorio no tenia descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-EXL3-7.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark details: https://huggingface.co/Xylolabs/gemma-4-12B-it-EXL3-7.0bpw/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/gemma-4-12B-it-EXL3-7.0bpw/blob/main/accuracy-by-size.csv
