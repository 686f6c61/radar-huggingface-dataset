# paulmonday/Qwen4-35B-A3B-Wodehouse-LoRA

## Resumen

Qwen4-35B-A3B-Wodehouse-LoRA es un adaptador LoRA publicado por el usuario paulmonday sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y unos 3.000 millones activos, segun la nomenclatura del identificador). Su proposito es la transferencia de estilo: genera pasajes breves de ficcion en la prosa de P. G. Wodehouse, imitando su registro comico y su ritmo narrativo.

No es un modelo autonomo. El propio autor lo describe como el paso 2 de un proceso de tres fases: un LLM general fuerte (Claude, GPT o Gemini) redacta primero un brief detallado por escena, el adaptador produce un borrador de 250 a 450 palabras a partir de ese brief y, por ultimo, el modelo general refina y corrige la coherencia del texto. En las pruebas del autor, el 89 % de las palabras del resultado final proceden de los borradores del adaptador.

Es relevante como ejemplo de un patron de uso muy concreto: adaptadores especializados en estilo integrados en un pipeline multi-modelo, en lugar de intentar que un unico modelo resuelva a la vez estilo y coherencia narrativa. El adaptador esta entrenado con 3.033 pasajes de 16 libros de Wodehouse y solo funciona con el formato de brief exacto que se uso en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base MoE Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base (el adaptador LoRA no declara su numero exacto de parametros; rango 32) |
| Parametros activos | 3B en el modelo base (según nomenclatura A3B) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia (--max-model-len 8192) |
| Tipos de cuantizacion | no disponible (el autor indica que las versiones cuantizadas no estan probadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,3 GB, adaptador LoRA en formato vLLM) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 32 sobre el modelo base Qwen4-35B-A3B. Cubre capas de atencion, expertos compartidos y la capa de salida, lo que requiere flags especificos de vLLM (`--max-lora-rank 128`, `--max-expert-lora-rank 32`, `--enable-moe-shared-loras`, `--enable-lora-embedding-modules`). El fichero almacena tres adaptadores de rango 32 fusionados en `in_proj_qkv` como un unico tensor de rango 96, tal como exige vLLM.

El entrenamiento se realizo en una unica epoca con learning rate 1,9e-4 y tamano de batch 16 sobre la plataforma Tinker. El conjunto de datos consta de 3.033 pasajes extraidos de 16 obras de P. G. Wodehouse obtenidas de Project Gutenberg (entre ellas las series de Jeeves, Psmith, Mulliner y Ukridge); otros 40 pasajes se reservaron como validacion. Para cada pasaje, un LLM genero un brief estructurado con cinco etiquetas obligatorias (Setting, Characters, Narration, Context y Events), y el adaptador aprendio a reconstruir el texto original a partir del brief. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto narrativo en estilo Wodehouse (comedia de costumbres, dialogo ingenioso, narracion en primera persona con voz de narrador testigo).
- Generacion de pasajes de 250 a 450 palabras por brief, en ingles.
- Reproduccion de la estructura obligatoria de brief de cinco etiquetas en el orden entrenado.
- Integracion en pipeline de tres fases con un LLM externo para planificacion (outline) y edicion (refine).
- No soporta tool calling, razonamiento multi-paso ni capacidades de agente de forma nativa.
- No tiene modo thinking; el autor indica que el prompt se envia con "thinking off".
- Monolingue en ingles; no se ha entrenado para otros idiomas.

## Casos de uso

- Generacion asistida de ficcion comica: el adaptador redacta escenas a partir de briefs generados por un LLM fuerte, y un segundo paso de refinado corrige la coherencia. El patron de tres fases (outline-draft-refine) esta documentado en `pipeline.py` y en `prompts/outline.md` y `prompts/refine.md`.
- Experimentos de transferencia de estilo y fine-tuning de autor: util para investigar como una LoRA de rango 32 sobre un MoE captura el registro de un autor concreto y hasta que punto el estilo es separable de la logica narrativa.
- Prototipado de contenido editorial en tono clasico: para articulos de opinion, cronicas o newsletters que busquen un registro humoristico de epoca, siempre con un modelo de control aguas abajo.
- Evaluacion de pipelines modularizados: sirve como caso de estudio de arquitecturas en las que un adaptador pequeno resuelve el estilo y un LLM grande resuelve la planificacion y la edicion.
- Aplicaciones educativas de escritura creativa: generar borradores de ejemplo con un estilo dado para que el alumno los revise o los reescriba.
- Pruebas de integracion de LoRA en vLLM con MoE: el repositorio documenta los flags necesarios para servir adaptadores que tocan expertos compartidos y la capa de salida (rank efectivo 96 en `in_proj_qkv`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta unicamente una metrica propia del proceso: el 89 % de las palabras del texto final de sus historias de prueba proceden de los borradores del adaptador (medido como secuencias compartidas de cuatro palabras), y en el ejemplo publico con Claude Opus en las fases 1 y 3 la cifra es aproximadamente del 85 %.

## Requisitos de hardware

- GPU de referencia: NVIDIA RTX PRO 6000 con 96 GB de VRAM; el autor reporta un uso de aproximadamente 87 GB con los ajustes del ejemplo (`--gpu-memory-utilization 0.92`, `--max-model-len 8192`, `--max-num-seqs 32`).
- El modo de operacion probado mantiene la tabla n-gram de 41 GB del modelo base en RAM del sistema (`--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`).
- No se han probado tarjetas mas pequenas ni versiones cuantizadas del modelo base.
- Despliegue: vLLM nightly `0.36.0rc1.dev304+g11fe12931` con transformers 5.27.1; vLLM 0.35.0 no soporta el modelo base. Opciones como PEFT/transformers, SGLang, llama.cpp o fusionar el adaptador en el modelo base no han sido probadas.
- Requiere instalar el conector con `uv pip install -U --pre vllm --extra-index-url https://wheels.vllm.ai/nightly/cu132 --torch-backend=cu132`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / adaptador | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Wodehouse-LoRA | 35B totales / 3B activos (modelo base) | 8.192 tokens configurados | Sin benchmarks publicados; 89 % de palabras del borrador en el pipeline del autor | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible en la información suministrada | no disponible | Apache 2.0 (segun la ficha) | Hugging Face |
| Otros adaptadores de estilo LoRA sobre modelos Qwen | no disponible | no disponible | no disponible | variable (segun autor) | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- No debe usarse en solitario: el autor advierte de que el adaptador juzga mal la trama, pierde el hilo de quien sabe que y produce historias incoherentes. Requiere un brief detallado y un paso de refinado con un LLM fuerte.
- Funciona solo con el formato exacto de brief de cinco etiquetas (`Setting`, `Characters`, `Narration`, `Context`, `Events`) y con el prompt literal de `TEMPLATE` en `pipeline.py`; con otro prompt el comportamiento es impredecible.
- Monolingue en ingles: no se ha entrenado ni evaluado en castellano.
- Contexto limitado a 8.192 tokens en la configuracion probada.
- Riesgo de alucinacion narrativa: el autor documenta explicitamente que inventa eventos incoherentes en el borrador (el ejemplo de `examples/bees` muestra un fallo de logica que solo se corrige en la fase 3).
- Dependencia de GPU de gama profesional: se probo solo en una tarjeta de 96 GB; las tarjetas de consumo y las cuantizaciones no estan testeadas.
- Requiere `--trust-remote-code`, lo que ejecuta codigo Python del repositorio del modelo base.
- La licencia Apache 2.0 del adaptador no exime de comprobar las condiciones del modelo base y de las obras originales usadas para el entrenamiento.
- Riesgo de sesgo de estilo: el texto generado imita un registro literario anglosajon de principios del siglo XX, con los estereotipos de genero y clase propios de esa epoca.

## Enlaces

- Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Wodehouse-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de vLLM nightly: https://wheels.vllm.ai/nightly/cu132
- Ficheros citados en la model card (rutas relativas del repo): `pipeline.py`, `prompts/outline.md`, `prompts/refine.md`, `examples/bees/story.md`
