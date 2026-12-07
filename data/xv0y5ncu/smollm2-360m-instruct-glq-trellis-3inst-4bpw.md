# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw

## Resumen

SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw es una version cuantizada del modelo instructivo SmolLM2-360M-Instruct de Hugging Face, publicada por el usuario xv0y5ncu. La cuantizacion se ha realizado con GLQ (Global Lookup-free Quantization) empleando un codebook trellis de estilo QTIP (TCQ) a 4 bits por peso, en la variante denominada 3INST, que evita el uso de tablas de busqueda (lookup-free) y aplica una tasa uniforme en todas las capas. El resultado es un checkpoint de 0,24 GiB de pesos que mantiene una perplejidad de 13,085 en wikitext-2, solo un 2,7 % por encima de la referencia bf16 (12,735).

El modelo base SmolLM2-360M-Instruct es un transformer decoder-only de 360 millones de parametros entrenado por Hugging Face sobre 4 billones de tokens con una mezcla de FineWeb-Edu, DCLM y The Stack, seguido de SFT y DPO con UltraFeedback. Esta pensado para ejecucion en dispositivo y entornos con recursos muy limitados. La version cuantizada conserva la licencia Apache 2.0 del original y esta orientada a servir con vLLM mediante el plugin glq.

La relevancia de esta ficha es practica: demuestra el compromiso entre huella de memoria, velocidad de decodificacion y calidad en un modelo diminuto, con mediciones reproducibles realizadas en una RTX PRO 6000 Blackwell. Es un ejemplo de cuantizacion agresiva (4 bpw) sobre un modelo ya de por si pequeno, con ganancias de throughput agregado frente a las variantes de 5 y 6 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun tag `llama`) |
| Parametros totales | 126.434.240 (segun safetensors del checkpoint cuantizado; el modelo base declara 360M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base SmolLM2 soporta contexto largo, pero no se especifica la cifra) |
| Tipos de cuantizacion | GLQ trellis (TCQ, estilo QTIP), variante 3INST, 4 bits por peso, tasa uniforme; existen variantes 3, 5 y 6 bpw del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `trellis`, plugin `glq` para vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del SmolLM2-360M-Instruct original. El modelo base es un transformer decoder-only con atencion causal estandar, entrenado por Hugging Face sobre 4 billones de tokens procedentes de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios. El alineamiento instructivo se realizo en dos fases: SFT con `smol-smoltalk` y datasets publicos, seguido de DPO con UltraFeedback binarizado. La model card original menciona soporte de function calling para la variante de 1.7B, no explicitamente para la de 360M.

La innovacion de este checkpoint es la cuantizacion GLQ con codebook trellis de tipo QTIP (TCQ). Se trata de una cuantizacion vectorial lookup-free: en lugar de tablas de codebook, usa una transformacion estructurada tipo trellis que permite decodificar los pesos sin busquedas, lo que facilita su implementacion en kernels de GPU. La variante 3INST aplica tres instancias de cuantizacion (probablemente etapas RVQ apiladas) y una tasa uniforme de 4 bits por peso en todas las capas. El proceso se ejecuto con `glq-quantize` usando 128 muestras de calibracion de 2048 tokens de longitud. Las variantes de 5 y 6 bpw anaden una segunda etapa RVQ apilada, lo que explica su mayor coste en memoria y su menor throughput.

## Capacidades

- Generacion de texto conversacional en formato chat, validado con la plantilla de chat del modelo base en la prueba de humo del autor.
- Instrucciones generales, reescritura de texto y resumen, heredadas del SFT del modelo base.
- Razonamiento basico y conocimiento factual propio de un modelo de 360M, con las limitaciones esperables de ese tamano.
- Generacion de codigo limitada: el modelo base incluye The Stack en el preentrenamiento, pero a esta escala la calidad es baja.
- Soporte de function calling: la model card original lo atribuye explicitamente solo a la variante de 1.7B, por lo que en 360M no esta garantizado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en dispositivos de borde y navegador: con 0,24 GiB de pesos en 4 bpw, el checkpoint cabe en memoria unificada de moviles y en entornos WebGPU/WASM, permitiendo asistentes locales sin conexion. La huella reducida frente a bf16 es el argumento principal.
- Servicio de alto throughput en GPU compartida: en la medicion del autor alcanza 6.478 tok/s agregados con batch 32 en una RTX PRO 6000 Blackwell, adecuado para clasificacion de texto, etiquetado o generacion masiva de respuestas cortas donde la calidad de un 360M sea suficiente.
- Prototipado rapido de pipelines de inferencia con vLLM: sirve para validar integraciones del plugin glq, CUDA graphs y plantillas de chat antes de escalar a modelos mayores con la misma cuantizacion.
- Filtrado y preprocesado de datos: tareas de deduplicacion semantica, reformateo de registros o generacion de metadatos en lotes grandes, donde el coste por token es el factor dominante.
- Educacion e investigacion sobre cuantizacion: el autor publica una escalera completa de 3, 4, 5 y 6 bpw con PPL y SQNR medidos, lo que lo convierte en un banco de pruebas controlado para estudiar el compromiso bits/calidad.
- Chatbots de soporte con respuestas acotadas: para FAQ y flujos guiados con contexto corto, donde la latencia de 16 ms de TTFT a batch 1 y los 303 tok/s en decodificacion permiten interaccion fluida.
- Generacion de texto auxiliar en IDE o herramientas de documentacion: autocompletado de comentarios y descripciones breves, aceptando la menor calidad frente a modelos mayores a cambio de ejecucion local.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una RTX PRO 6000 Blackwell con vLLM 0.27.1, glq 0.8.8, CUDA graphs completos, decodificacion de 256 tokens y muestra con plantilla de chat. La perplejidad es wikitext-2 con teacher forcing (seqlen 2048, 128 ventanas no solapadas), medida a traves de vLLM en la misma sesion que la referencia bf16.

| Rung | Pesos cargados | PPL wikitext-2 | Delta PPL | SQNR medio | tok/s B=1 | tok/s agregado B=32 |
|---|---|---|---|---|---|---|
| bf16 (referencia) | — | 12,735 | — | — | — | — |
| 6 bpw | 0,31 GiB | 12,755 | +0,16 % | 33,20 dB | 264 | 4.466 |
| 5 bpw | 0,27 GiB | 12,834 | +0,78 % | 27,67 dB | 264 | 4.383 |
| 4 bpw (este) | 0,24 GiB | 13,085 | +2,7 % | 22,04 dB | 303 | 6.478 |
| 3 bpw | 0,20 GiB | 14,173 | +11,3 % | 16,19 dB | 294 | 6.650 |

El TTFT fue de 16 ms a batch 1 en todas las variantes. No se ejecutaron evaluaciones de tareas (MMLU, HumanEval, GSM8K) a este tamano; el autor lo indica explicitamente. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,24 GiB solo de pesos en 4 bpw; con cache KV y overhead de runtime, el consumo total es de orden de 1 GiB o menos para contextos cortos.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria; el autor valido en RTX PRO 6000 Blackwell. Funciona tambien en RTX 4090, RTX 3090, A100 y H100, aunque a este tamano el cuello de botella es el lanzamiento de kernels, no la memoria.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con memoria unificada; el modelo base en bf16 ya ocupa menos de 1 GiB.
- Opciones de despliegue: vLLM con `--quantization glq` y glq >= 0.8.8 es la unica ruta validada. La ruta de transformers no ha sido probada para este checkpoint. No se menciona soporte de llama.cpp, Ollama ni TGI; dado que el formato es GLQ trellis y no GGUF, estos runtimes no son compatibles sin conversion.
- Latencia y throughput: TTFT de 16 ms a batch 1; 303 tok/s en decodificacion a batch 1 y 6.478 tok/s agregados a batch 32, medidos en RTX PRO 6000 Blackwell. En GPUs de gama menor el throughput absoluto sera inferior, pero la relacion frente a 5 y 6 bpw deberia mantenerse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL wikitext-2 | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Este checkpoint (GLQ 4 bpw) | 126,4 M (pesos cuantizados) | no disponible | 4 bpw trellis | 13,085 | Apache 2.0 | vLLM + glq |
| SmolLM2-360M-Instruct bf16 | 360 M | no disponible | bf16 | 12,735 | Apache 2.0 | transformers, vLLM |
| SmolLM2-360M-Instruct GLQ 6 bpw (mismo autor) | ~360 M equivalentes | no disponible | 6 bpw trellis | 12,755 | Apache 2.0 | vLLM + glq |
| SmolLM2-360M-Instruct GLQ 3 bpw (mismo autor) | ~360 M equivalentes | no disponible | 3 bpw trellis | 14,173 | Apache 2.0 | vLLM + glq |

La comparacion relevante es interna a la escalera del autor: 4 bpw ofrece un 2,7 % de degradacion de PPL frente a bf16 con un 23 % menos de memoria que 6 bpw y un throughput agregado un 45 % superior a 6 bpw. Frente a alternativas de otros autores (Qwen2.5-0.5B-Instruct, Llama-3.2-1B-Instruct) no hay datos de benchmarks en la informacion proporcionada para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- La cuantizacion a 4 bpw introduce una degradacion medible del 2,7 % en perplejidad; en tareas generativas la perdida puede ser mayor que en PPL, y no se han publicado evaluaciones de tareas.
- El modelo base de 360M tiene capacidad limitada de razonamiento, matematicas y codigo; no debe usarse para tareas que requieran precision factual alta.
- Riesgo de alucinacion elevado, inherente a un modelo de este tamano con 4 billones de tokens de preentrenamiento y alineamiento ligero.
- Idiomas soportados no documentados; se desconoce el comportamiento fuera del ingles.
- La ruta de transformers no esta validada para este checkpoint; solo vLLM con glq >= 0.8.8. Un uso fuera de ese runtime puede producir resultados incorrectos.
- Las cifras de PPL son internas a la sesion de medida del autor y no son comparables con series de PPL medidas con el harness de Hugging Face.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el checkpoint tiene 58 descargas y 0 likes, sin validacion independiente.
- El tag `llama` de arquitectura no implica que sea un modelo Llama de Meta; es la familia arquitectonica del modelo base SmolLM2.
- No hay soporte de GGUF ni de llama.cpp/Ollama, lo que limita el despliegue en entornos sin GPU o con runtimes alternativos.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw
- Variante 6 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw
- Variante 5 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw
- Variante 3 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio GLQ: https://github.com/cnygaard/glq
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio SmolLM: https://github.com/huggingface/smollm
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset de function calling: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Recetas de alineamiento: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
