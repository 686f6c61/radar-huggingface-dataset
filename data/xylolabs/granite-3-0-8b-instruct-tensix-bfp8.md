# Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8

## Resumen

Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8 es una cuantizacion del modelo ibm-granite/granite-3.0-8b-instruct de IBM, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo desarrolla Xylolabs y no modifica el modelo base: se limita a transformar los pesos para que puedan cargarse y ejecutarse de forma eficiente en hardware de Tenstorrent mediante su stack de software (tt-metal, TT-NN, tt-forge).

El repositorio contiene tres variantes de pesos: un checkpoint en bf16 con la escala residual plegada, una version BFP8 (bfloat8_b en atencion y MLP, resto en bf16) y una version BFP4 (bfloat4_b en atencion y MLP). Los formatos BFP8 y BFP4 se almacenan como tiles Tensix empaquetados y se cargan con la herramienta tensix-runner, o bien se desempaquetan a bf16 para usarlos con Transformers. La variante BFP8 ocupa 9,277 GB empaquetada y presenta una divergencia media de KL de 0,00120 frente al modelo en BF16, lo que la convierte en la opcion de compromiso entre tamano y fidelidad.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de un artefacto de despliegue para un hardware concreto. Resulta de interes para equipos que ya dispongan de aceleradores Tenstorrent y quieran ejecutar un modelo de 8B con licencia Apache 2.0, pero no es utilizable en GPU convencionales sin desempaquetar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de granite-3.0-8b-instruct); pesos reempaquetados para tiles Tensix |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no debe inferirse de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (corresponde al modelo base) |
| Tipos de cuantizacion | bf16 con escala residual plegada; BFP8 (bfloat8_b en atencion y MLP, resto bf16); BFP4 (bfloat4_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible en la model card; las evaluaciones de KL usan texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas bf16/ (bf16 directo), bfp8-packed/ y bfp4-packed/ (tiles Tensix empaquetados con tensix_pack.json y quant4.json) |

## Arquitectura y entrenamiento

El modelo subyacente es granite-3.0-8b-instruct de IBM, un transformer decoder-only de la familia Granite 3.0. La model card de esta ficha no describe la arquitectura interna ni el proceso de entrenamiento del modelo base: no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO. Esa informacion debe consultarse en la model card original de IBM.

La innovacion tecnica de esta publicacion no esta en el modelo, sino en el proceso de cuantizacion. Xylolabs aplica un esquema de block floating point (bfloat8_b y bfloat4_b) sobre las capas de atencion y MLP, manteniendo el resto en bf16, y pliega las escalas residuales en los pesos. Los tensores resultantes se almacenan directamente en el formato de tiles que espera la NPU Tensix, evitando la conversion en tiempo de carga. La herramienta tensix-runner ejecuta estos pesos, y el paquete tensix-bfp-gptq permite desempaquetarlos a bf16 para su uso con Transformers.

## Capacidades

Las capacidades funcionales corresponden al modelo base granite-3.0-8b-instruct, no a la cuantizacion, que se limita a preservarlas con una perdida controlada:

- Generacion de texto conversacional con plantilla de chat (la model card evalua el formato chat explicitamente).
- Razonamiento e instrucciones generales, heredados del modelo instruct de IBM.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no verificadas en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Multilingue: la evaluacion de KL cubre ingles y coreano; el conjunto completo de idiomas del modelo base no se detalla aqui.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Despliegue en NPU Tenstorrent: ejecutar granite-3.0-8b-instruct en placas Wormhole o Blackhole con tensix-runner, usando la carpeta bfp8-packed para reducir el espacio en memoria un 43 % respecto a bf16 (9,277 GB frente a 16,34 GB) con una KL media de 0,00120.
- Inferencia de baja potencia: la model card reporta 67,0 W de consumo en decodificacion con BFP8 en un chip Blackhole, lo que hace la variante adecuada para entornos con restricciones energeticas.
- Servicio de chat en produccion sobre hardware Tenstorrent: la variante BFP8 alcanza 28,8 tok/s en decodificacion (tg128) y 4.181 tok/s en prefill (pp512), suficiente para cargas interactivas de batch 1.
- Validacion de calidad de cuantizacion: usar las metricas de KL frente a BF16 para decidir entre BFP8 y BFP4 segun la tolerancia del caso de uso; BFP4 (KL 0,06716) es mas agresivo y requiere evaluacion propia.
- Investigacion en cuantizacion block floating point: el repositorio y la herramienta tensix-bfp-gptq permiten reproducir el pipeline de empaquetado y desempaquetado sobre otros modelos.
- Desempaquetado a bf16 para pipelines estandar: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint bf16 cargable con Transformers, util para comparar salidas entre la NPU y una GPU de referencia.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de cuantizacion y de rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner f46e7e1 sobre TT-NN 0.83.0).

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| bf16/ | 16,34 | 0,000832725213 |
| bfp8-packed/ | 9,277 | 0,00120 |
| bfp4-packed/ | 5,292 | 0,06716 |

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| bf16/ | 4.092 | 125,1 | 20,0 | 19,1 | 65,4 |
| bfp8-packed/ | 4.181 | 122,5 | 28,8 | 26,9 | 67,0 |

La model card indica que 32 tokens greedy en dispositivo coinciden con Transformers sobre los mismos pesos, y que las capas 0, 20 y 39 alcanzan un PCC de al menos 0,99997. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole. No es un modelo pensado para GPU convencionales.
- Memoria: la carpeta BFP8 empaquetada ocupa 9,277 GB y la BFP4 5,292 GB; el checkpoint bf16 ocupa 16,34 GB. Estas cifras son tamanos de carpeta, no estimaciones de VRAM.
- GPU: no aplica para la ejecucion nativa; para uso en GPU es necesario desempaquetar a bf16 y cargar con Transformers, lo que requiere memoria proporcional a 16,34 GB de pesos mas overhead.
- Consumer GPU: no confirmado; el modelo no esta disenado para GPU de consumo.
- Despliegue: tensix-runner (version e4361257 o posterior) para las carpetas empaquetadas; Transformers tras desempaquetar con tensix_bfp.packed. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 4.181 tok/s en prefill pp512, 28,8 tok/s en decode tg128 y 26,9 tok/s a profundidad 4096 con BFP8 en un chip Blackhole; 67,0 W de consumo en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tensix-BFP8 | no disponible (base 8B) | no disponible | Tiles Tensix, NPU Tenstorrent | Apache 2.0 | Hugging Face, 120 descargas |
| ibm-granite/granite-3.0-8b-instruct | 8B | no disponible en esta ficha | safetensors, GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |
| Cuantizaciones GGUF del modelo base (Q4_K_M y similares) | 8B | no disponible | GGUF, llama.cpp | Apache 2.0 | no verificado en esta ficha |

La comparacion relevante es frente al modelo base sin cuantizar: la variante BFP8 reduce el tamano de 16,34 GB a 9,277 GB con una KL media de 0,00120. No se dispone de datos para comparar con otras cuantizaciones del mismo modelo en terminos de rendimiento en hardware equivalente.

## Limitaciones y advertencias

- Dependencia de hardware: los formatos empaquetados solo se cargan con tensix-runner y NPU Tensix; no son utilizables directamente en GPU ni CPU.
- Perdida de fidelidad: BFP8 presenta una KL media de 0,00120 y BFP4 de 0,06716 frente a BF16; la variante BFP4 puede degradar la calidad en tareas sensibles.
- Idiomas evaluados: la validacion de KL se limita a ingles y coreano; el comportamiento en castellano no esta verificado en esta model card.
- Sesgos y alucinacion: no se documentan en la informacion proporcionada; deben evaluarse sobre el modelo base de IBM.
- Licencia: Apache 2.0 permite uso comercial, pero las modificaciones se documentan en NOTICE y la citacion debe referirse a ibm-granite/granite-3.0-8b-instruct.
- Recuento de parametros: el dato del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Madurez: 120 descargas y 0 likes; el repositorio ha cambiado de estructura varias veces (fusion de carpetas en noviembre de 2026, eliminacion de las carpetas sin empaquetar en diciembre de 2026), lo que puede romper scripts existentes.
- Compatibilidad: requiere tensix-runner e4361257 o posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Commit de referencia de tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
