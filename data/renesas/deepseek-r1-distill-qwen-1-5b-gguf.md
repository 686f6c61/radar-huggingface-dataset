# Renesas/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

Renesas/DeepSeek-R1-Distill-Qwen-1.5B-GGUF es una cuantizacion en formato GGUF preparada por Renesas del modelo de razonamiento distilled DeepSeek-R1-Distill-Qwen-1.5B (desarrollado originalmente por DeepSeek). El repositorio esta orientado al despliegue del modelo en el NPU NPX6 del SoC automotriz Renesas R-Car X5H mediante el kit de herramientas NPX_Toolkit, una version de llama.cpp con backend de NPU que expone CLI, servidor compatible con la API de OpenAI y utilidades de benchmark.

El modelo base es un transformer denso de 1.777 millones de parametros (aproximadamente 1,5B de parametros activos) derivado de Qwen y destilado para tareas de razonamiento. Puede generar texto general, resolver problemas de matematicas y codigo y funciona como modelo conversacional. La cuantizacion W8A8 de Renesas mantiene los pesos en enteros de 8 bits con una escala por fila (`ffn_down` en FP16) y reduce el tamano y la latencia de inferencia a costa de una pequeña perdida de calidad medible (KL divergence de 0,027 frente a F32).

Es relevante porque ofrece inferencia eficiente del modelo en hardware de automocion de bajo consumo, con un rendimiento publicado de 24,4 tokens/s de decodificacion en un NPU de 12 nucleos a 1066 MHz, y publica las huellas SHA-256, scripts de validacion y el procedimiento reproducible para generar la cuantizacion desde el archivo FP16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen estilado mediante destilacion de DeepSeek) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK (no se indica el maximo del modelo base en la model card) |
| Tipos de cuantizacion | FP16 (archivo externo de bartowski) y W8A8 (Q8_0 con row-scale, `ffn_down` en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` es un transformer denso de 1.777 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna, el numero de capas, cabezas de atencion, datos de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO. Se trata de un modelo de destilacion de la familia DeepSeek-R1 sobre una base Qwen, por lo que hereda las capacidades de razonamiento y conversacion del modelo original de DeepSeek. El modelo base mantiene la licencia MIT.

Renesas no entrena el modelo: su aportacion es una cuantizacion W8A8 reproducible construida a partir del GGUF FP16 publicado por bartowski con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, junto con los scripts de despliegue en el NPU NPX6 del R-Car X5H. La cuantizacion usa enteros de 8 bits con una escala por fila y mantiene `ffn_down` en FP16, lo que reduce el tamano y las operaciones en la NPU con una degradacion medible en calidad. El kit `NPX_Toolkit` esta construido sobre llama.cpp y ofrece `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench` y `llama-perplexity`.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y resolucion de problemas matematicos derivados de la destilacion de DeepSeek-R1; la model card no detalla el modo de antiguas etiquetas think, por lo que esta capacidad no se documenta como explicitamente configurable.
- Generacion de codigo (capacidad habitual de la familia Qwen, no verificada de forma especifica en la model card).
- Ejecucion local en hardware automotriz con NPU: `llama-server` compatible con la API de OpenAI.
- Soporte de inferencia por lotes con contexto cacheado (medido con 2048 tokens en cache).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente a bordo de vehiculos: el modelo puede ejecutarse en el NPU del R-Car X5H para gestionar conversaciones multi-turno con una ventana de contexto de 4096 tokens configurada en los ejemplos, sin enviar datos a la nube.
- Asistente de copiloto con razonamiento matemático: resuelve problemas de calculo y logica usando la herencia de DeepSeek-R1, con una latencia de 18,2 tokens/s en modo W8A8 con 2048 tokens en cache.
- Generacion de codigo en entornos de desarrollo con NPU: el servidor `llama-server` de NPX_Toolkit expone una API compatible con OpenAI y permite integraciones de autocompletado y revision en entornos con restriccion de red.
- Inferencia en produccion con presupuesto de potencia bajo: el NPU de 12 nucleos a 1066 MHz ofrece 24,4 tokens/s en W8A8 con 1 batch, adecuado para despliegues embebidos donde una GPU no es viable.
- Prototipado de aplicaciones de razonamiento sobre hardware ARM/Renesas: el SDK se ejecuta sobre xOS v4.32 y permite validar el modelo en placa antes de integrarlo en el firmware final.
- Sistemas de QA documental con contexto medio: con prefill de 1178-1318 tokens/s para prompts de 512 tokens, es viable procesar manuales o documentacion tecnica de longitud corta-media en el vehiculo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye SHA-256 de ambos archivos y scripts `llama-perplexity` para que otros equipos reproduzcan las mediciones de KL divergence y calidad.

## Benchmarks y rendimiento

Rendimiento del modelo en placa Renesas R-Car X5H (1 instancia NPX6, 12 nucleos, 1066 MHz, batch 1), segun la model card:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL divergence vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 17,5 | 1318 | 0,00056 | 99,5 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 24,4 | 1178 | 0,027 | 92,7 % |
| NPX_Toolkit 1.0-rc5 (2048 tokens en cache) | FP16 | 14,0 | 877 | no disponible | no disponible |
| NPX_Toolkit 1.0-rc5 (2048 tokens en cache) | W8A8 | 18,2 | 830 | no disponible | no disponible |

Benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) no disponibles en la informacion proporcionada. Las cifras de `llama-perplexity --kl-divergence` se midieron contra CPU F32 sobre 6 lotes de 256 tokens. La cuantizacion W8A8 genera un archivo verificado con perplejidad dentro de un 2 % o inferior respecto a la ejecucion W8A8 generada al vuelo.

## Requisitos de hardware

- VRAM/tamano recomendado: 18 432 MB de memoria NPU configurados en los scripts (`NPX_MEMORY_MB=18432`); el repositorio ocupa 2,3 GB.
- GPU/NPU recomendados: NPX6 NPU del Renesas R-Car X5H (12 nucleos, 1066 MHz). No se documentan pruebas en GPU.
- GPU de consumo: el modelo de 1,5B cabe en tarjetas consumer con llama.cpp, pero no se han publicado mediciones del repositorio en GPU.
- Opciones de despliegue: NPX_Toolkit (llama.cpp con backend NPU), con `llama-cli`, `llama-server` y `llama-bench`; el archivo GGUF tambien es compatible con herramientas estandar de llama.cpp fuera del SDK, aunque la model card no publica mediciones para otros backends.
- Requiere xOS v4.32 procesador y el driver de NPU cargado para que `--list-devices` detecte el dispositivo.
- Latencia y throughput medidos: 24,4 tokens/s de decodificacion y 1178 tokens/s de prefill en W8A8; 17,5 y 1318 tokens/s en FP16.

## Comparativa con modelos similares

Dentro del propio repositorio se comparan las dos precisiones disponibles:

| Modelo | Precision | Parametros | Contexto | Decode (tok/s) | Prefill 512 (tok/s) | Licencia |
|---|---|---:|---|---:|---:|---|
| DeepSeek-R1-Distill-Qwen-1.5B (FP16) | FP16 | 1,777 M | 4096 en ejemplos | 17,5 | 1318 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B-GGUF (W8A8) | W8A8 Q8_0 row-scale | 1,777 M | 4096 en ejemplos | 24,4 | 1178 | MIT |

Comparativa con otros modelos de la misma categoria (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B): no disponible en la informacion proporcionada. El repositorio remite a la Renesas AI Dashboard para comparar metricas entre modelos, pero no incluye los valores.

## Limitaciones y advertencias

- El modelo es un distillation de 1,5B: puede alucinar en tareas de razonamiento largo y en codigo complejo; su rendimiento cualitativo es inferior al de modelos mayores de la misma familia.
- La cuantizacion W8A8 degrada el modelo: KL divergence de 0,027 frente a F32 y 92,7 % de coincidencia en el top token, lo que puede afectar a tareas sensibles a la precision.
- No se documentan los idiomas soportados ni el tamano maximo de contexto del modelo base; los ejemplos usan 4096 tokens y no hay evidencia de soporte multilingue verificado.
- El SDK NPX_Toolkit 1.0-rc5 es una version candidata y debe descargarse desde el portal seguro de Renesas con login myRenesas; el SDK no es estandar en otros backends.
- El hardware objetivo (R-Car X5H, NPU NPX6, xOS v4.32) limita la portabilidad; los numeros publicados no son extrapolables a GPU o CPU sin medirlos.
- La licencia MIT del upstream permite uso comercial, pero conviene revisar los terminos de `LICENSE-Qwen2.5` incluido en el repositorio por sus restricciones adicionales de la base Qwen.
- Requiere verificar SHA-256 de los archivos descargados; la model card recomienda usar las revisiones exactas del Hub.

## Enlaces

- Repositorio: https://huggingface.co/Renesas/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- GGUF FP16 de referencia (bartowski): https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF/blob/9cc28b17e86fa2415fcb070f8ee5ec27c965aa61/DeepSeek-R1-Distill-Qwen-1.5B-f16.gguf
- Documentacion de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal seguro Renesas (SDK): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- NPX_Toolkit Space: https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Licencia MIT: https://opensource.org/license/mit
