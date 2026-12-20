# Pavelonia/Qwen2.5-Coder-7B-Instruct-OBLITERATED

## Resumen

Qwen2.5-Coder-7B-Instruct-OBLITERATED es una variante "abliterada" del modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, publicada por el usuario Pavelonia en Hugging Face. La modificacion consiste en la eliminacion del comportamiento de rechazo (refusal) mediante tecnicas de ingenieria de activaciones conocidas como abliteration, aplicadas con el metodo `advanced` de la herramienta OBLITERATUS.

El modelo conserva la arquitectura original Qwen2 (transformer decoder-only con 7.615.616.512 parametros) y el objetivo declarado de la modificacion es eliminar las capas de censura del modelo base, produciendo una variante "uncensored" orientada a generacion de codigo y texto sin rechazos por politica de contenido.

Es relevante porque ilustra una practica creciente en la comunidad open source: la publicacion de derivados abliterados de modelos populares para investigacion sobre seguridad, jailbreaks y comportamiento de rechazo. No obstante, el repositorio no incluye documentacion tecnica detallada sobre el proceso, evaluaciones ni datos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada del modelo base |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado en la informacion disponible) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-Coder-7B-Instruct: un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros. La modificacion aplicada no altera la topologia de la red, sino que ajusta los pesos mediante abliteration, una tecnica de ingenieria de activaciones que identifica la direccion de activacion asociada al comportamiento de rechazo y la proyecta fuera de los pesos del modelo.

El proceso se realizo con el metodo `advanced` de OBLITERATUS, una herramienta open source de elder-plinius para eliminar refusal behavior. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni sobre evaluaciones de la degradacion producida por el proceso de abliteration. Tampoco se documenta si el modelo fue sometido a un fine-tuning posterior para recuperar capacidades.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento y resolucion de problemas de programacion, segun las capacidades del modelo base.
- Comportamiento "uncensored": el proceso de abliteration busca eliminar los rechazos ante peticiones que el modelo base declinaria.
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio (el modelo base Qwen2.5-Coder soporta mas idiomas, pero el derivado declara solo `en`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para este derivado concreto.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre seguridad de LLM: el modelo sirve como objeto de estudio para analizar como la abliteration afecta al comportamiento de rechazo y a la calidad de las respuestas, comparando con el modelo base.
- Evaluacion de robustez de filtros de contenido: permite probar si los sistemas de moderacion externos detectan respuestas generadas por un modelo sin refusal interno.
- Generacion de codigo en entornos de investigacion: al derivar de Qwen2.5-Coder, mantiene la utilidad para tareas de programacion, aunque sin evaluaciones que confirmen el nivel de degradacion.
- Red teaming y pruebas de jailbreak: util para estudiar la eficacia de tecnicas de abliteration frente a mecanismos de seguridad de modelos.
- Experimentos academicos sobre alineacion: permite comparar el comportamiento de un modelo alineado frente a su version abliterada en tareas controladas.
- Prototipado de pipelines de generacion de texto en ingles: puede integrarse con `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`, segun el ejemplo de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15-16 GB para los 7.615.616.512 parametros (2 bytes por parametro mas overhead de activaciones).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 4-5 GB (requiere generar pesos GGUF o AWQ/GPTQ, no incluidos en la informacion disponible).
- GPU recomendadas: A100 40GB, H100, L40S para fp16; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: `transformers` (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible, aunque al ser un Qwen2 estandar son compatibles en principio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pavelonia/Qwen2.5-Coder-7B-Instruct-OBLITERATED | 7.615.616.512 | No disponible | No disponible | Hugging Face | Derivado abliterado del base |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7.615.616.512 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face | Modelo base oficial |
| Otras variantes abliteradas de Qwen2.5-Coder | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- La abliteration puede degradar la calidad general del modelo y aumentar la tasa de alucinaciones; no se han publicado evaluaciones que cuantifiquen este efecto.
- La licencia no esta disponible en la informacion proporcionada, lo que impide confirmar si se permite uso comercial; el modelo base Qwen2.5-Coder tiene su propia licencia que debe verificarse.
- El modelo declara soporte solo para ingles en sus metadatos, a pesar de que el base soporta mas idiomas.
- El proceso de abliteration elimina rechazos de seguridad, lo que implica riesgo de generar contenido danino o inapropiado en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- No hay documentacion sobre el dataset, hiperparametros ni metodologia detallada del metodo `advanced`.
- El repositorio ocupa 15.2 GB, lo que sugiere la inclusion de los pesos en precision completa; no se ofrecen versiones cuantizadas.
- El modelo se publica con fecha de creacion 2026-12-19 segun los metadatos, dato que debe tratarse con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pavelonia/Qwen2.5-Coder-7B-Instruct-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
