# ZoomieProject/Qwen3.8-27B-Zoomie-FP8

## Resumen

Qwen3.8-27B-Zoomie-FP8 es un empaquetado de pesos (weight pack) del modelo Qwen3.8-27B de Qwen, cuantizado a FP8 siguiendo la receta de Zoomie. Lo publica ZoomieProject y esta pensado exclusivamente para el binario de servicio de Zoomie, un motor de inferencia que se compila para una unica familia de GPU y no acepta otros packs. No es, por tanto, un checkpoint generico de transformers ni un GGUF para llama.cpp: es un artefacto de despliegue cerrado a su runtime.

El modelo base es un transformer de 27B parametros con torre de vision y capas MTP (multi-token prediction), del que se conserva la torre de vision en BF16 y se descartan las capas MTP. La cuantizacion usa compressed-tensors e llmcompressor, con pesos FP8 y escalas por canal de salida en MLP, atencion (q/k/v/o) y lm_head, embeddings FP8 con escala por fila y cache KV FP8 con escalas estaticas calibradas por tensor.

Es relevante ahora porque demuestra una via de cuantizacion FP8 con verificacion numerica publicada: el autor compara el checkpoint servido en vLLM contra el original BF16 con top-1 y divergencia KL por prompt, y publica los informes. El pack ocupa 31,10 GiB y requiere unos 35,1 GiB de VRAM, por lo que queda fuera de GPUs de consumo de 32 GB y apunta a RTX PRO 6000 Blackwell, H100 y H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de vision y capas MTP (no empaquetadas); tag `qwen3_5` |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 para pesos y activaciones (MLP, atencion q/k/v/o, lm_head), embeddings FP8 por fila, cache KV FP8 estatica; resto de lineales y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.zoomie` (pack propio de Zoomie), 31,10 GiB; checkpoint de origen en safetensors con compressed-tensors |
| Tamano del repo | 33,4 GB |
| Familias de GPU soportadas | `sm120f` (RTX PRO 6000 Blackwell) y `sm90a` (H100, H200) |
| VRAM estimada | ~35,1 GiB (pack + contexto CUDA, buffers y cache KV minima) |
| SHA-256 del pack | `0fdd0a5a22babb0b250db6f86a2fe5d2391f5c5bbcb2746e6cd032a21dab8051` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal con torre de vision y capas MTP. Esta publicacion no entrena ni ajusta el modelo: solo transforma los pesos. La receta (`tools/publish/recipes/qwen3_5/fp8`) se aplico con llmcompressor 0.15.0, compressed-tensors 0.20.1, transformers 5.20.2 y accelerate 1.16.0 sobre el checkpoint BF16 de Qwen en la revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`.

El esquema de cuantizacion es mixto y selectivo. Las capas MLP, las proyecciones de atencion q/k/v/o y el lm_head (cuando no esta atado al embedding) llevan pesos FP8 con una escala por canal de salida y activaciones FP8 con escala dinamica por token. Los embeddings usan FP8 con una escala por fila. La cache KV se cuantiza a FP8 con escalas estaticas por tensor, calibradas. El resto de capas lineales y la torre de vision permanecen en BF16. Las capas MTP no se incluyen en el pack. El binario de servicio se compila para una familia de GPU concreta y verifica el SHA-256 del pack antes de arrancar.

## Capacidades

- Generacion de texto y razonamiento en el mismo rango de comportamiento que el modelo base BF16, segun la verificacion numerica publicada (top-1 cercano al 99% frente a la referencia).
- Procesamiento de imagenes: la torre de vision se conserva en BF16 y el autor publica resultados de verificacion sobre 5 prompts de imagen.
- Salidas estructuradas: JSON schema, tool call obligatorio y gramaticas de guidance, con 4 de 4 pruebas superadas en ambas familias de GPU.
- Soporte de tool calling y function calling, derivado del modelo base y confirmado por las pruebas de salidas estructuradas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (el modelo base Qwen3 lo incorpora habitualmente, pero esta ficha no lo confirma).

## Casos de uso

- Despliegue de inferencia multimodal en produccion sobre H100/H200: el pack esta verificado en `sm90a` con top-1 del 98,68% en texto y 98,21% en imagen frente a la referencia de mismos pesos, lo que permite sustituir el BF16 por FP8 reduciendo huella de memoria con perdida numerica medida y acotada.
- Servicio de salidas estructuradas para agentes: las pruebas de JSON schema, tool call requerido y gramaticas pasan 4 de 4 en ambas familias, lo que lo hace adecuado para backends que necesitan respuestas parseables de forma fiable.
- Procesamiento de documentos con imagen: al conservar la torre de vision en BF16 y cuantizar solo el tronco de texto, sirve para pipelines de extraccion de datos de capturas, formularios o graficos donde la fidelidad visual importa.
- Evaluacion comparativa de cuantizacion: los informes publicados en `ZoomieProject/zoomie-check` permiten reproducir la comparacion FP8 frente a BF16 con top-1 y KL por prompt, util para equipos que auditan recetas de cuantizacion antes de adoptarlas.
- Inferencia por lotes en una sola GPU profesional: con `max_seqs = 256` configurado en el ejemplo de build, el planificador de Zoomie admite concurrencia alta sobre una RTX PRO 6000 Blackwell de 188 SMs.
- Entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin las restricciones de licencias copyleft o de uso condicionado.

## Benchmarks y rendimiento

Verificacion de la release Zoomie v0.1.0, medida el 2026-12-01 sobre el commit `bd1f4e7d`. Cada prompt se puntua con teacher forcing sobre la continuacion greedy de la referencia BF16. Top-1 es la fraccion de posiciones donde coincide el token mas probable; KL media se mide en nats sobre el top 20 de la referencia mas un bucket de cola.

| Familia | GPU | Prompts | Top-1 mismos pesos | KL media mismos pesos | Top-1 vs BF16 | KL media vs BF16 | Resultado |
|---|---|---|---|---|---|---|---|
| `sm120f` | RTX PRO 6000 Blackwell SE, 188 SMs | texto | 98,91% | 0,0033 | 99,02% | 0,0037 | pass |
| `sm120f` | RTX PRO 6000 Blackwell SE, 188 SMs | imagen | 98,70% | 0,0055 | 98,45% | 0,0057 | pass |
| `sm90a` | H100 80GB HBM3, 132 SMs | texto | 98,68% | 0,0038 | 98,56% | 0,0042 | pass |
| `sm90a` | H100 80GB HBM3, 132 SMs | imagen | 98,21% | 0,0059 | 98,54% | 0,0064 | pass |

Brecha de cuantizacion (vLLM sirviendo este checkpoint frente a vLLM sirviendo el BF16 original):

| Prompts | Top-1 | KL media |
|---|---|---|
| texto | 99,02% | 0,0038 |
| imagen | 98,86% | 0,0051 |

Salidas estructuradas: 4 de 4 en `sm120f` y 4 de 4 en `sm90a`. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~35,1 GiB (31,10 GiB del pack mas unos 4 GiB para contexto CUDA, buffers de trabajo y cache KV minima).
- GPUs soportadas: RTX PRO 6000 Blackwell (familia `sm120f`); H100 y H200 (familia `sm90a`).
- No cabe en una RTX 5090 de 32 GB, segun indica el autor.
- El binario de servicio se compila por familia de GPU; no hay build generico.
- La compilacion (`zoomie build`) se ejecuta en un host Linux x86_64 con toolkit CUDA y no necesita GPU.
- Opciones de despliegue: exclusivamente `zoomie-serve` con el pack `model.zoomie`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI sobre este artefacto; vLLM se usa solo como referencia de comparacion en la verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-Zoomie-FP8 | 27B | no disponible | FP8 (pesos y activaciones) + BF16 parcial | Apache-2.0 | Solo binario Zoomie, por familia de GPU |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | BF16 | Apache-2.0 | Ecosistema estandar (transformers, vLLM) |
| Checkpoint compressed-tensors FP8 de referencia | 27B | no disponible | FP8 | Apache-2.0 | vLLM 0.32.1rc1 (usado como referencia en la verificacion) |

La diferencia practica frente al BF16 no esta en capacidad sino en huella (31,10 GiB frente al tamano BF16) y en el acoplamiento al runtime: el pack solo funciona con un binario Zoomie compilado para `sm120f` o `sm90a`. No se dispone de datos de benchmarks comparativos con otros modelos de 27B en la informacion proporcionada.

## Limitaciones y advertencias

- Acoplamiento total al runtime: el pack solo lo acepta un binario Zoomie compilado para una familia de GPU concreta; no es portable a otros motores sin reconvertir desde el checkpoint de origen.
- No cabe en GPUs de consumo de 32 GB; requiere hardware profesional o de centro de datos.
- Las capas MTP no estan empaquetadas, por lo que cualquier capacidad asociada a decodificacion multi-token del modelo base no esta disponible en este artefacto.
- La cuantizacion introduce una brecha medible frente a BF16 (top-1 entre 98,45% y 99,02% segun caso, KL media hasta 0,0064 nats); en tareas de alta sensibilidad conviene validar sobre el dominio propio.
- La torre de vision se mantiene en BF16, de modo que el ahorro de memoria se concentra en el tronco de texto.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen3.8-27B.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no los declara.
- Licencia Apache-2.0, permisiva para uso comercial, sujeta a los terminos del modelo base.
- El repositorio tiene 47 descargas y 0 likes en el momento de la consulta, con lo que la validacion externa es practicamente nula; los unicos datos de calidad son los del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.8-27B-Zoomie-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio Zoomie: https://github.com/dillon-blake/Zoomie
- Documentacion de build: https://github.com/dillon-blake/Zoomie/blob/main/docs/build.md
- Dataset de verificacion: https://huggingface.co/datasets/ZoomieProject/zoomie-check
- Informe `sm120f` texto: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.8-27B/fp8/sm120f/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Informe `sm90a` texto: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.8-27B/fp8/sm90a/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
