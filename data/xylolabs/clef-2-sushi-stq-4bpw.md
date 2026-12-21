# Xylolabs/clef-2-Sushi-STQ-4bpw

## Resumen

`clef-2-Sushi-STQ-4bpw` es una version cuantizada del modelo `Cloudflare/clef-2`, publicada por Xylolabs. Se trata de una cuantizacion trellis STQ (Sushi) a 4 bits por peso (4bpw) de los pesos expertos del modelo original, manteniendo en BF16 la torre de vision, la cabeza conjunta (`joint_head.safetensors`) y los fragmentos n-gram PLE. El modelo base es un modelo de decision multimodal (`image-text-to-text`) etiquetado como `decision-model` y asociado a la familia `qwen4_moe`.

El objetivo de esta variante es reducir de forma drastica el espacio en disco y los requisitos de memoria respecto al modelo original (los pesos expertos pasan a 16,26 GB frente a 61,01 GB totales), conservando una alta fidelidad funcional: la model card reporta un KL medio de 0,068203 y un 89,22 % de Top-1 respecto al BF16 de referencia, con una coincidencia del 100 % (49/49) en las preguntas de decision evaluadas.

Es relevante porque permite desplegar un modelo multimodal de decision de gran tamano en infraestructura mas modesta, con una perdida de precision medida y documentada. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`); pesos expertos cuantizados con trellis STQ; torre de vision y cabeza conjunta en BF16 |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ trellis 4bpw (4 bits por peso) en capas expertas; BF16 en torre de vision, `joint_head` y fragmentos n-gram PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 22,8 GB; requiere descargar aparte los fragmentos `ngram-00000..00009` del modelo base) |

## Arquitectura y entrenamiento

El modelo base `Cloudflare/clef-2` es un modelo multimodal de tipo image-text-to-text con arquitectura MoE (tag `qwen4_moe`) orientado a tareas de decision. Esta variante no reentrena el modelo: aplica una cuantizacion trellis STQ a 4 bits por peso sobre las capas expertas, dejando sin cuantizar la torre de vision, la cabeza conjunta (`joint_head.safetensors`, 218,4 MB en BF16 upstream) y los fragmentos n-gram PLE. Incluye tambien `mtp-0.safetensors` y `ngram-00010.safetensors`, junto con el tokenizer y el processor originales de Clef-2.

La evaluacion de fidelidad se realizo en NVIDIA H200 con decodificacion trellis STQ exacta en PyTorch, comparando contra el BF16 upstream sobre WikiText-2, chat y texto reservado, y sobre 20 registros de decision deterministas de Clef-2 (49 preguntas de tipo `choice`, `noul` y `score`) usando la `JointSchemaHead` BF16 sin modificar. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento de entradas imagen-texto (pipeline `image-text-to-text`).
- Toma de decisiones estructuradas mediante la cabeza conjunta `JointSchemaHead`, con preguntas de tipo `choice`, `noul` y `score`.
- Soporte de vision a traves de la torre de vision mantenida en BF16.
- Uso de n-gram PLE (fragmentos `ngram-*`) para el componente de lenguaje.
- Soporte de prediccion multi-token (archivo `mtp-0.safetensors`).
- Capacidades de tool calling, agentes, razonamiento multi-paso o multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y decision estructurada: el modelo puede responder preguntas de tipo `choice`, `noul` y `score` mediante la `JointSchemaHead`, lo que lo hace adecuado para pipelines de enrutamiento o seleccion de opciones con salida esquematizada.
- Procesamiento de documentos con imagen: al mantener la torre de vision en BF16, puede recibir imagenes junto con texto para tareas de extraccion o decision multimodal.
- Despliegue con restricciones de memoria: la cuantizacion a 4bpw reduce los pesos expertos a 16,26 GB, permitiendo servir el modelo en GPUs con menos VRAM que las necesarias para el BF16 completo.
- Evaluacion de fidelidad de cuantizacion: util como referencia para comparar tecnicas de cuantizacion trellis frente al modelo base, con metricas KL y Top-1 documentadas.
- Inferencia de bajo coste en produccion: el modelo base esta orientado a decision, por lo que encaja en servicios que requieren respuestas deterministas y verificables sobre conjuntos de opciones.
- Investigacion en modelos MoE multimodales: permite estudiar el impacto de la cuantizacion selectiva (expertos en 4bpw, resto en BF16) en tareas de decision.

## Benchmarks y rendimiento

| Variante | Capas expertas | Pesos totales | KL medio | Top-1 medio | Coincidencia de decision (49 Q) | KL de decision |
|---|---:|---:|---:|---:|---:|---:|
| `Sushi-STQ-4bpw` | 16,26 GB | 61,01 GB | 0,068203 | 89,22 % | 49/49 (100,00 %) | 0,000704 |

Las metricas se midieron en NVIDIA H200 (PyTorch, decodificacion trellis STQ exacta) frente al BF16 upstream sobre WikiText-2, chat y texto reservado, y sobre 20 registros de decision deterministas de Clef-2 (49 preguntas). Las metricas por split estan en `BENCHMARKS.md` del repositorio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos expertos cuantizados ocupan 16,26 GB y el repo completo 22,8 GB, por lo que se requiere al menos esa cantidad de memoria mas overhead de inferencia.
- GPU recomendadas: la evaluacion se realizo en NVIDIA H200; no se especifican otras GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible; el tamano de pesos (16,26 GB en expertos) supera la VRAM de la mayoria de GPU de consumo, aunque no se confirma.
- Opciones de despliegue: no se indican frameworks concretos (vLLM, llama.cpp, Ollama, TGI); la model card menciona PyTorch con decodificacion trellis STQ exacta y una guia de ejecucion en Model Zoo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/clef-2-Sushi-STQ-4bpw` | no disponible (expertos 16,26 GB) | no disponible | KL medio 0,068203; Top-1 89,22 %; decision 49/49 | Apache-2.0 | Hugging Face (86 descargas) |
| `Cloudflare/clef-2` (base, BF16) | no disponible | no disponible | Referencia BF16 | Apache-2.0 | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medida: KL medio de 0,068203 y Top-1 del 89,22 % frente al BF16, por lo que no es equivalente exacto al modelo base.
- El repositorio no incluye los fragmentos `ngram-00000..00009`; es necesario descargarlos del modelo base, renombrarlos y verificar sus hashes SHA-256 antes de usar el modelo.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el `LICENSE` y revisarse el `NOTICE` de modificaciones.
- La evaluacion se realizo en H200 con decodificacion trellis STQ exacta; el rendimiento en otros entornos o con decodificacion aproximada no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-sushi-stq-4bpw/
- Repositorio Sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
