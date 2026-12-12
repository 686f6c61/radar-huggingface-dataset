# risorc/risorc-Bilge-9B-FP8

## Resumen

risorc-Bilge-9B-FP8 es una cuantizacion no oficial en FP8 (W8A8 con activaciones dinamicas) del modelo base Bilge-9B-base, desarrollado por TUBITAK BILGEM. La cuantizacion la firma el usuario risorc y se distribuye en formato `compressed-tensors`, pensada principalmente para servirse con vLLM aunque tambien es cargable con `transformers`. No se ha realizado ningun entrenamiento ni ajuste fino: solo conversion de formato y cuantizacion de los pesos originales.

El modelo subyacente es un transformer decoder-only de 9.031.693.312 parametros (unos 9B), especializado en turco e ingles, con un tokenizer que emplea `<|im_start|>` como BOS (id 0) y `<|im_end|>` como fin de texto (id 1). Al tratarse de un modelo base, no dispone de plantilla de chat: su funcion es continuar texto, no mantener conversaciones.

La relevancia de esta version radica en la reduccion de huella: pasa de 18,06 GB en BF16 a 10,23 GB en disco, con una perdida media de solo 0,03 puntos en el conjunto de evaluacion turco del autor, y un incremento de throughput de aproximadamente 1,6x frente a BF16 en vLLM sobre una RTX 5090. Es una opcion practica para desplegar Bilge-9B en GPUs con soporte FP8 nativo (Ada, Hopper, Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, segun tags) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | FP8 W8A8 con activaciones dinamicas (`FP8_DYNAMIC`); `lm_head` sin cuantizar |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors en formato `compressed-tensors` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza de transformer decoder-only de aproximadamente 9B parametros, con herencia de la familia Qwen3 segun las etiquetas del repositorio. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Estos datos corresponden a la model card original de BILGEM-AI/Bilge-9B-base, que no forma parte de la informacion proporcionada.

En cuanto a la cuantizacion, esta version aplica FP8 W8A8 con escalado dinamico de activaciones, un esquema data-free generado con llm-compressor 0.15.0 y compressed-tensors 0.20.1. Los pesos y las activaciones se almacenan en float de 8 bits, mientras que la cabeza de salida (`lm_head`) permanece sin cuantizar para preservar la calidad de la distribucion de logits. El resultado se acelera de forma nativa en GPUs con soporte FP8 (Ada, Hopper y Blackwell). No se realizo ningun tipo de entrenamiento o ajuste fino sobre los pesos cuantizados.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat).
- Razonamiento y respuesta a preguntas en formato few-shot, escribiendo ejemplos en el propio prompt.
- Razonamiento matematico basico (evaluado con GSM8K-TR en configuracion de 8 ejemplos y decodificacion greedy).
- Comprension lectora y sentido comun en turco (ARC-TR, HellaSwag-TR, PIQA-TR).
- Generacion de texto libre en turco e ingles.
- No dispone de soporte nativo de tool calling ni function calling segun la informacion disponible.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades multimodales (vision o audio) segun la informacion disponible.
- Sin soporte de agentes o razonamiento multi-paso nativo; cualquier flujo de este tipo requeriria orquestacion externa sobre el endpoint de completions.

## Casos de uso

- Continuacion de texto en turco para generacion de contenido editorial: el modelo base puede completar parrafos, articulos o descripciones a partir de un prefijo, con temperatura 0,6 y top_p 0,9 para texto libre.
- Respuesta a preguntas en turco mediante few-shot: incluyendo varios ejemplos pregunta-respuesta en el prompt se obtiene un comportamiento de QA sin necesidad de plantilla de chat, adecuado para asistentes de documentacion interna.
- Evaluacion comparativa de cuantizaciones: sirve como referencia FP8 frente a BF16, NVFP4, AWQ-INT4 y GPTQ-INT4 en el mismo harness, util para decidir el formato de despliegue en produccion.
- Servicio de inferencia de alto throughput con vLLM: con 139 tok/s en un solo stream y 3.941 tok/s agregados con 32 streams en una RTX 5090, es apto para cargas batch o APIs con concurrencia moderada.
- Procesamiento de texto a gran escala en turco: tareas de etiquetado, resumen extractivo o normalizacion donde se prioriza coste por token sobre calidad conversacional.
- Base para ajuste fino posterior: al ser un modelo base cuantizado en FP8, puede emplearse como punto de partida para experimentos de evaluacion, aunque para fine-tuning real convendria partir de los pesos BF16 originales.
- Experimentacion en investigacion linguistica del turco: permite medir perplejidad y rendimiento en tareas turcas con un modelo de ~9B que cabe en 12 GB de VRAM.

## Benchmarks y rendimiento

Resultados del harness del autor sobre los conjuntos oficiales turcos de BILGEM-AI (BF16 como referencia):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 (este repo) | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 (-0,03) | 18,32 | 16,33 |
| NVFP4 | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 (-2,42) | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 (-2,08) | 18,72 | 16,83 |
| AWQ-INT4 | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 (-1,46) | 18,57 | 16,67 |
| GPTQ-INT4 | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 (-1,20) | 18,49 | 16,60 |

Velocidad en vLLM sobre una RTX 5090, 256 tokens nuevos por peticion:

| Modelo | 1 stream (tok/s) | 8 streams (tok/s total) | 32 streams (tok/s total) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2.368 |
| FP8 | 139 | 1.092 | 3.941 |
| NVFP4 | 205 | 1.590 | 5.600 |
| NVFP4A16 | 199 | 1.541 | 4.569 |
| AWQ-INT4 | 210 | 1.624 | 4.713 |
| GPTQ-INT4 | 211 | 1.634 | 4.751 |

El autor advierte que estos numeros no son comparables con los de la model card original (54,35 / 58,40 / 72,91 / 51,48), ya que los prompts exactos de BILGEM no estan publicados y solo PIQA-TR se reproduce con fidelidad. El ruido entre ejecuciones del harness es de aproximadamente ±0,3 puntos.

## Requisitos de hardware

- VRAM estimada: 12 GB o mas para pesos mas cache KV, segun el autor. Los pesos ocupan 10,23 GB en disco.
- GPUs recomendadas: cualquier GPU con soporte FP8 nativo, es decir, arquitecturas Ada (RTX 4090, L40S), Hopper (H100) o Blackwell (RTX 5090, B200). Probado con RTX 5090 con driver 610 y CUDA 13.
- Cabe en GPUs de consumo con 16 GB o mas de VRAM (RTX 4080/4090/5090). En GPUs sin soporte FP8 nativo la aceleracion se pierde y puede requerir emulacion.
- Opciones de despliegue: vLLM 0.35 o superior (recomendado, con `vllm serve`), y carga con `transformers` version 5 o superior. El formato `compressed-tensors` no es directamente compatible con llama.cpp u Ollama, que requieren GGUF.
- Latencia y throughput: 139 tok/s en un stream y 3.941 tok/s agregados con 32 streams en RTX 5090, frente a 85 y 2.368 respectivamente en BF16.
- Endpoint: debe usarse el endpoint de completions (`/v1/completions`), no el de chat, al no existir plantilla de conversacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmark TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-FP8 | 9,03B | no disponible | 65,90 | bilge-community-1.0 | Hugging Face (este repo) |
| Bilge-9B-base BF16 | 9,03B | no disponible | 65,93 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Bilge-9B NVFP4 | 9,03B | no disponible | 63,51 | bilge-community-1.0 | Hugging Face (risorc) |
| Bilge-9B AWQ-INT4 | 9,03B | no disponible | 64,47 | bilge-community-1.0 | Hugging Face (risorc) |
| Bilge-9B GPTQ-INT4 | 9,03B | no disponible | 64,73 | bilge-community-1.0 | Hugging Face (risorc) |

No se dispone de informacion sobre modelos de otros desarrolladores comparables en tamano y especializacion linguistica en turco dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni sigue instrucciones de sistema; requiere few-shot o continuacion de texto.
- La cuantizacion es no oficial y no esta respaldada, probada ni avalada por TUBITAK ni por TUBITAK BILGEM; los pesos han sido modificados respecto al original.
- Riesgo de alucinacion inherente a un modelo base de ~9B sin alineamiento conversacional.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera bajo.
- La licencia bilge-community-1.0 (Apache-2.0 con terminos adicionales) impone condiciones de uso aceptable que deben revisarse antes de cualquier explotacion comercial; incluye clausulas de marca registrada sobre "Tubitak Bilge".
- Con `repetition_penalty` de 1,1 (valor por defecto en `generation_config.json`) el rendimiento en GSM8K-TR cae de 57,5 a menos de 1, por lo que debe fijarse a 1,0 en tareas numericas, de codigo o con few-shot.
- El formato `compressed-tensors` limita el despliegue a vLLM y transformers; no es compatible con llama.cpp, Ollama ni TGI sin conversion previa.
- La longitud de contexto no esta documentada en la informacion disponible; el ejemplo de despliegue limita a 4.096 tokens, lo que puede ser insuficiente para casos con documentos largos.
- Sin soporte nativo de tool calling, agentes o modo de razonamiento explicito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-FP8
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Sitio del autor: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset Hellaswag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
