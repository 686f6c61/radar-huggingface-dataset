# ray0rf1re/hyperNix.4-nano-v3-3-hf

## Resumen

hyperNix.4-nano-v3-3-hf es un checkpoint experimental publicado por el desarrollador independiente ray0rf1re bajo el paraguas del proyecto HyperNix. No es un modelo entrenado de forma independiente: se trata de los pesos ya entrenados de hyperNix.4-nano (3,48 millones de parametros) reordenados para que encajen en la arquitectura HyperNix0xV3-3, de modo que exista un checkpoint real que la clase `HyperNix0xV33ForCausalLM` pueda cargar. Segun la model card, calcula la misma funcion que el modelo V3 original, con logits que coinciden con una tolerancia de aproximadamente 2e-4 en fp32.

El modelo es un transformer de tipo decoder-only, entrenado desde cero ("from-scratch") y orientado a generacion de texto conversacional en ingles. Con solo 3,5 millones de parametros y un contexto de entrenamiento de 1664 tokens, su proposito es la investigacion y el experimento con arquitecturas y tecnicas de entrenamiento de modelos muy pequenos, no el uso en produccion. La model card es explicita: produce texto que parece fluido pero que con frecuencia es incorrecto o incoherente.

La relevancia actual es limitada pero concreta: sirve como banco de pruebas para el diseno HyperNix0xV3-3, que incorpora mecanismos como puertas de salto (skip gates), reinyeccion de bucles y una cache KV con compresion TurboQuant a 3 bits. Es un artefacto de investigacion de nicho, con 112 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (HyperNix0xV3-3: prelude, core con bucles y coda) |
| Parametros totales | 3.482.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens (entrenado); comportamiento mas alla no probado |
| Tipos de cuantizacion | no disponible (la cache KV usa TurboQuant a 3 bits por defecto, configurable a 0 bits para cache completa) |
| Idiomas soportados | en (ingles) |
| Licencia | other (derivada de multiples datasets con terminos distintos) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint reordena los cuatro bloques entrenados del modelo V3 original en la estructura de HyperNix0xV3-3: `blocks.0` pasa a `prelude.0`, `blocks.1` y `blocks.2` se colocan como `core.0` y `core.1` con `n_loops=1`, y `blocks.3` ocupa `coda.0`. Los tensores adicionales que introduce la arquitectura V3-3 se configuran para que no alteren el calculo: las puertas de salto quedan abiertas (`skip.weight`=0, `skip.bias`=30, de modo que la sigmoide da aproximadamente 1) y, con una sola pasada, la reinyeccion de bucle se desactiva (`inject_scale`=0, `loop_embed`=0, `inject_norm`=1). Ademas, `tool_layer=False` y `layer_drop=0`.

Los datos de entrenamiento declarados incluyen fineweb-edu, AO3-2020, Stack v3, Nemotron-Pretraining-SFT-v1 y smoltalk2. La model card no detalla el numero de tokens vistos, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; solo indica que no hay entrenamiento de seguridad o alineacion mas alla de lo que aporte smoltalk2. La innovacion tecnica destacable es la cache de decodificacion `HyperNix0xV33Cache`, que mantiene exactas las claves y valores recientes y comprime los antiguos con TurboQuant a `kv_bits=3`, con opcion de cache sin perdida a `kv_bits=0`. El tokenizador, la plantilla de chat ChatML y la configuracion de generacion son los del modelo hyperNix.4-nano original.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat ChatML.
- Razonamiento basico y respuesta a instrucciones simples, con calidad muy limitada por el tamano.
- Generacion de codigo y aritmetica: tecnicamente posible, pero la model card advierte que no es fiable.
- Soporte de tool calling: no disponible (el checkpoint fija `tool_layer=False`).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: cache KV con compresion TurboQuant configurable; sin vision ni audio.
- Parada de generacion en los tokens `<|im_end|>` y `<|endoftext|>`.

## Casos de uso

- Investigacion de arquitecturas de modelos pequenos: estudiar el diseno HyperNix0xV3-3 (puertas de salto, bucles, cache comprimida) cargando un checkpoint real y comparando logits con el modelo V3 de referencia.
- Validacion de implementaciones en Transformers: servir como caso de prueba para la integracion upstream de `HyperNix0xV33ForCausalLM`, verificando que la reordenacion de bloques reproduce la misma funcion.
- Experimentos de compresion de cache KV: comparar la calidad de generacion con `kv_bits=3` frente a `kv_bits=0` (cache sin perdida) en un modelo diminuto y controlado.
- Docencia y divulgacion: ilustrar el ciclo completo de entrenamiento from-scratch, tokenizacion, plantilla de chat y generacion en un modelo que cabe en cualquier equipo.
- Pruebas de pipelines de inferencia: validar flujos de `apply_chat_template`, decodificacion y parada de generacion en entornos de CI sin requisitos de GPU.
- Exploracion de tecnicas de entrenamiento con datos mixtos: analizar el efecto de combinar corpus web, ficcion, codigo e instrucciones en un modelo de 3,5M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan unos pocos MB y el modelo cabe holgadamente en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 esta sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: transformers con la rama `add-hypernix0x-models` del repositorio de trail-b1az3r (instalacion via `pip install "git+https://github.com/trail-b1az3r/transformers@add-hypernix0x-models"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Nota: los lotes no deben rellenarse con padding, ya que los resumenes por chunks agruparian el padding.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers from-scratch de ~3,5M de parametros con arquitectura HyperNix0xV3-3). El propio modelo base hyperNix.4-nano-hf es la referencia natural, pero comparte pesos y funcion, por lo que no constituye una alternativa independiente.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo declara explicitamente no apto para produccion.
- Con 3,5M de parametros genera texto que parece fluido pero con frecuencia es incorrecto o incoherente; no es fiable para hechos, codigo ni aritmetica.
- Sin entrenamiento de seguridad ni alineacion mas alla de smoltalk2; puede producir contenido adulto, sesgado u ofensivo.
- Contexto entrenado de solo 1664 tokens; el comportamiento mas alla de esa longitud no esta probado.
- Solo ingles.
- Licencia `other`: los pesos derivan de datasets con terminos distintos. AO3-2020 es CC BY-NC 4.0 (solo uso no comercial), Stack v3 es ODC-By con licencias por archivo, Nemotron-Pretraining-SFT-v1 esta bajo la NVIDIA Open Data License y es de acceso restringido, e incluye datos sinteticos de modelos Qwen y DeepSeek cuyos terminos pueden aplicar. Revisar cada dataset antes de reutilizar.
- Requiere una rama no publicada de transformers; la integracion upstream esta propuesta pero no liberada.
- Los lotes no deben rellenarse con padding.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano-v3-3-hf
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4-nano-hf
- Modelo original V3: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Rama de transformers con soporte: https://github.com/trail-b1az3r/transformers/tree/add-hypernix0x-models
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
