# Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix

## Resumen

FLUX.2-klein-4B-Tenstorrent-Tensix es una publicacion de pesos parciales del modelo de difusion FLUX.2 klein 4B de Black Forest Labs, reempaquetados por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo completo ni de un checkpoint listo para inferencia: el repositorio contiene unicamente un subconjunto de los pesos del denoiser en bfloat16, mientras que el text encoder, el VAE y los operandos de condicionamiento y modulacion se omiten de forma explicita.

El modelo base, FLUX.2 klein 4B, es un modelo de difusion texto-a-imagen e imagen-a-imagen de aproximadamente 4.000 millones de parametros, orientado a generacion y edicion de imagenes. Esta variante concreta resuelve el problema de portar esos pesos a un backend de hardware alternativo a las GPU NVIDIA, preservando los layouts de tensor documentados en un fichero `component.json` y ofreciendo un cargador de componentes por streaming.

Su relevancia es fundamentalmente de infraestructura: sirve como pieza para pipelines de inferencia sobre NPU de Tenstorrent, un ecosistema abierto que busca alternativas de coste y disponibilidad frente a CUDA. El repositorio tiene 7,4 GB, licencia Apache 2.0 y esta etiquetado como `model-components`, lo que subraya que su uso requiere integrar manualmente el resto de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser tipo transformer) del modelo base FLUX.2 klein 4B; en este repo solo se distribuyen pesos parciales del denoiser |
| Parametros totales | Aproximadamente 4.000 millones (modelo base); el repo contiene un subconjunto del denoiser en BF16 (7,41 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | BF16 unicamente en este repositorio; no se incluyen variantes cuantizadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (declarada por la release de Black Forest Labs; el cargador de Xylolabs tambien es Apache 2.0) |
| Formato de pesos | safetensors en BF16, organizados por componentes; incluye `component.json` y `load_components.py` |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Pipeline | image-to-image |
| Tamano del repositorio | 7,4 GB |

## Arquitectura y entrenamiento

El modelo base FLUX.2 klein 4B es un modelo de difusion para generacion y edicion de imagenes. La model card de esta variante no detalla la arquitectura interna del denoiser, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esa informacion corresponderia a la release original de Black Forest Labs y no se reproduce aqui.

La innovacion tecnica de este repositorio es el empaquetado para Tensix: los pesos del denoiser se han seleccionado y dispuesto en BF16 preservando layouts de tensor especificos, y se acompanan de un cargador por streaming (`load_components.py`) que permite iterar sobre componentes individuales (por ejemplo `ctx_emb`) sin cargar todo el modelo en memoria. La integracion en produccion exige respetar esos layouts y aportar el resto de componentes de la arquitectura y del pipeline, que no estan incluidos.

## Capacidades

- Generacion de imagenes a partir de texto (heredada del modelo base FLUX.2 klein 4B), aunque este repo no es ejecutable por si solo.
- Edicion de imagenes imagen-a-imagen (`pipeline_tag: image-to-image`).
- Carga selectiva de pesos del denoiser por componente mediante `iter_component`.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) como backend alternativo.
- No incluye capacidades de texto, razonamiento, codigo, tool calling ni agentes: es un modelo de difusion, no un LLM.
- Soporte multilingue limitado al ingles segun los metadatos.
- No se documentan modos especiales (thinking, vision adicional, audio) en la informacion disponible.

## Casos de uso

- Despliegue de generacion de imagenes en infraestructura Tenstorrent: el repositorio aporta los pesos del denoiser necesarios para montar un pipeline de difusion sobre Wormhole o Blackhole, combinando estos tensores con el text encoder y el VAE obtenidos por separado.
- Edicion de imagenes imagen-a-imagen en entornos sin GPU NVIDIA: util para equipos que ya operan aceleradores Tensix y quieren incorporar un modelo de difusion de ~4B parametros sin depender de CUDA.
- Investigacion en portabilidad de modelos de difusion: los layouts documentados en `component.json` permiten estudiar como se reorganizan los pesos de un denoiser para un backend de NPU concreto.
- Benchmarking de hardware: al disponer de pesos BF16 del denoiser, se puede medir throughput y latencia de la fase de denoising en Tensix frente a GPU.
- Construccion de pipelines personalizados: el cargador por streaming facilita cargar solo los componentes necesarios en memoria, util en dispositivos con memoria limitada.
- Prototipado de herramientas de edicion de imagen en un stack open source con licencia Apache 2.0, sin restricciones de uso comercial derivadas de la licencia.
- Integracion en plataformas de inferencia que requieran formatos safetensors y control explicito sobre la disposicion de los tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole). No esta pensado para GPU ni CPU convencionales.
- Memoria: el subconjunto del denoiser en BF16 ocupa 7,41 GB; a ello hay que sumar el text encoder, el VAE y los operandos de condicionamiento, que no se incluyen en este repo.
- VRAM en GPU: no disponible; no se documentan requisitos para GPU.
- GPU recomendadas: no aplica; el empaquetado esta orientado a Tensix.
- Compatibilidad con GPU de consumo: no disponible para este repositorio; el modelo base podria ejecutarse en GPU, pero los pesos aqui publicados estan preparados para Tensix.
- Opciones de despliegue: carga via PyTorch y safetensors con `load_components.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion parcial).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Tenstorrent-Tensix (este repo) | ~4B (base); subconjunto del denoiser | Difusion, pesos parciales | Tenstorrent Tensix | Apache 2.0 | Hugging Face |
| black-forest-labs/FLUX.2-klein-4B | ~4B | Difusion, modelo completo | GPU (no especificado en la info) | Apache 2.0 | Hugging Face |
| Otras variantes de FLUX.2 klein | No disponible | Difusion | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo ejecutable completo: faltan el text encoder, el VAE y los operandos de condicionamiento y modulacion. La integracion manual es obligatoria.
- Solo se distribuyen pesos del denoiser en BF16; no hay versiones cuantizadas ni otros formatos.
- Esta disenado exclusivamente para Tenstorrent Tensix; no es directamente usable en GPU o CPU sin trabajo de conversion adicional.
- Idiomas soportados: solo ingles segun los metadatos.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad de imagen en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse el `NOTICE` que lista la fuente, los cambios y el alcance del archivo; se recomienda citar la release original de Black Forest Labs.
- Al ser un reempaquetado de pesos, cualquier problema de calidad o seguridad del modelo base se hereda sin que este repo lo mitigue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix/blob/main/LICENSE
- Cargador de componentes: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix/blob/main/denoiser-bf16/load_components.py
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de herramientas Tensix de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
