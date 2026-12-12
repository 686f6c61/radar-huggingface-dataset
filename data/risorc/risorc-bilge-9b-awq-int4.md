# risorc/risorc-Bilge-9B-AWQ-INT4

## Resumen

risorc-Bilge-9B-AWQ-INT4 es una cuantizacion no oficial en 4 bits (AWQ, W4A16 asimetrica) del modelo base Bilge-9B-base, desarrollado por TUBITAK BILGEM. La cuantizacion la publica el usuario independiente risorc y no cuenta con el respaldo, prueba ni soporte del organismo original. El modelo resultante ocupa 6,45 GB en disco frente a los 18,06 GB de la version BF16, lo que permite desplegarlo en GPUs de consumo con 8 GB o mas de VRAM.

Se trata de un modelo exclusivamente base: no incorpora plantilla de chat ni ha recibido ajuste por instrucciones, por lo que su funcion es la continuacion de texto. Esta especializado en turco e ingles, y su relevancia practica radica en que ofrece una via de inferencia economica para un modelo de 9.031 millones de parametros, con una perdida de calidad medida de solo 1,46 puntos de media respecto al BF16 original en el conjunto de evaluacion del propio autor de la cuantizacion.

La arquitectura subyacente corresponde a la familia Qwen3 (etiqueta `qwen3` en el repo), con pesos en formato `compressed-tensors` compatibles con vLLM y transformers. La licencia es la Bilge Community 1.0, basada en Apache 2.0 con terminos adicionales de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun etiquetas del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | AWQ INT4, W4A16 asimetrica, formato compressed-tensors; `lm_head` sin cuantizar |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (Apache 2.0 con terminos adicionales) |
| Formato de pesos | safetensors en compressed-tensors (compatible con vLLM y transformers) |

## Arquitectura y entrenamiento

El modelo original Bilge-9B-base es un transformer decoder-only de 9.031 millones de parametros. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO; estos datos no estan publicados en la model card consultada. El tokenizador emplea `<|im_start|>` como token de inicio (BOS, id 0) y `<|im_end|>` como fin de texto (id 1).

La aportacion de este repositorio es exclusivamente de compresion: no se realizo entrenamiento ni ajuste fino. La cuantizacion AWQ se aplico con calibracion sobre 256 muestras de 512 tokens, usando llm-compressor 0.15.0 y compressed-tensors 0.20.1. La cabeza de salida (`lm_head`) se mantiene sin cuantizar para preservar la calidad de la distribucion de tokens. El resultado es un checkpoint W4A16 que reduce el peso a aproximadamente un tercio del original.

## Capacidades

- Generacion y continuacion de texto en turco e ingles.
- Razonamiento basico y respuesta a preguntas en formato few-shot (el modelo no tiene plantilla de chat, por lo que requiere ejemplos en el propio prompt).
- Resolucion de problemas matematicos de varios pasos, evaluado en GSM8K-TR con protocolo de 8 ejemplos.
- Razonamiento de sentido comun y fisica cotidiana (ARC-TR, HellaSwag-TR, PIQA-TR).
- Capacidad multilingue limitada a turco e ingles; no se documentan otros idiomas.
- No dispone de soporte nativo de tool calling ni de function calling.
- No incorpora modo de razonamiento explicito ni capacidades de vision o audio.
- No esta disenado para uso agentico multi-paso sin un framework externo que gestione el bucle.

## Casos de uso

- Generacion de texto en turco a gran escala: el modelo puede producir articulos, resumenes o descripciones a partir de un prefijo, con un coste de inferencia reducido gracias a los 6,45 GB de pesos.
- Clasificacion y puntuacion por verosimilitud: al ser un modelo base, permite calcular la log-probabilidad de etiquetas o respuestas candidatas, util para evaluacion automatica y ranking de opciones.
- Investigacion sobre cuantizacion: sirve como referencia reproducible para comparar AWQ frente a FP8, NVFP4 o GPTQ sobre el mismo modelo base y el mismo arnes de evaluacion.
- Despliegue en hardware de consumo: con 8 GB de VRAM es viable ejecutarlo en una RTX 5090 o GPUs similares mediante vLLM, lo que facilita prototipos locales sin acceso a clústeres.
- Aplicaciones de continuacion de texto especializadas en turco: redaccion asistida, generacion de descripciones de producto o completado de plantillas, siempre con ejemplos few-shot en el prompt.
- Base para ajuste fino posterior: al estar en formato transformers y compressed-tensors, puede servir como punto de partida para tareas concretas, aunque la cuantizacion limita la precision numerica para entrenamiento.
- Evaluacion comparativa de formatos de cuantizacion en produccion: el repositorio incluye datos de throughput y calidad que permiten decidir entre AWQ, GPTQ, FP8 y NVFP4 segun el compromiso entre velocidad y fidelidad.

## Benchmarks y rendimiento

Resultados del arnes propio del autor sobre los conjuntos oficiales turcos de BILGEM-AI (vLLM, misma configuracion para todas las variantes):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 | 18,32 | 16,33 |
| NVFP4 | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 | 18,72 | 16,83 |
| AWQ-INT4 (este repo) | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 | 18,57 | 16,67 |
| GPTQ-INT4 | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 | 18,49 | 16,60 |

Rendimiento en vLLM sobre una RTX 5090, 256 tokens nuevos por peticion:

| Modelo | 1 flujo (tok/s) | 8 flujos (tok/s total) | 32 flujos (tok/s total) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2.368 |
| FP8 | 139 | 1.092 | 3.941 |
| NVFP4 | 205 | 1.590 | 5.600 |
| NVFP4A16 | 199 | 1.541 | 4.569 |
| AWQ-INT4 | 210 | 1.624 | 4.713 |
| GPTQ-INT4 | 211 | 1.634 | 4.751 |

El ruido entre ejecuciones del arnes es de aproximadamente ±0,3 puntos. El autor advierte que estos numeros no coinciden con los de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BILGEM no estan publicados; solo PIQA-TR se reproduce con fidelidad. Por tanto, la tabla sirve para comparar cuantizaciones entre si, no frente a otros leaderboards.

## Requisitos de hardware

- VRAM estimada: 8 GB o mas para pesos mas cache KV; vLLM reserva la memoria que se le permita.
- GPU probada: RTX 5090 con driver 610 y CUDA 13.
- Cabe en GPUs de consumo: si, con 8 GB o mas (RTX 5090, RTX 4090, RTX 3090 y similares con suficiente VRAM).
- Despliegue recomendado: vLLM 0.35.0 o superior; tambien cargable con transformers 5 o superior.
- Throughput medido: 210 tok/s en un solo flujo y 4.713 tok/s agregados con 32 flujos en RTX 5090.
- Alternativas de despliegue como llama.cpp, Ollama o TGI: no disponibles en la informacion proporcionada para este formato compressed-tensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---:|---|---:|---|---|
| risorc-Bilge-9B-AWQ-INT4 | 9,03 B | no disponible | AWQ INT4 | 6,45 GB | bilge-community-1.0 | Cuantizacion no oficial, solo turco/ingles |
| Bilge-9B-base (BF16) | 9,03 B | no disponible | safetensors | 18,06 GB | bilge-community-1.0 | Modelo original de TUBITAK BILGEM |
| risorc-Bilge-9B-GPTQ-INT4 | 9,03 B | no disponible | GPTQ INT4 | 6,42 GB | bilge-community-1.0 | Media 64,73; ligeramente superior en calidad |
| risorc-Bilge-9B-FP8 | 9,03 B | no disponible | FP8 | 10,23 GB | bilge-community-1.0 | Practicamente identico al BF16 en calidad |

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no responde a instrucciones de forma conversacional; requiere few-shot o continuacion de texto.
- La cuantizacion AWQ introduce una perdida de calidad medible: 1,46 puntos de media frente al BF16, con mayor impacto en GSM8K-TR (57,54 a 54,21).
- El uso de `repetition_penalty` mayor que 1,0 degrada gravemente tareas numericas; el autor reporta que con 1,1 la puntuacion en GSM8K-TR cae por debajo de 1.
- Riesgo de alucinacion inherente a los modelos base, sin mecanismos de verificacion ni rechazo.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Idiomas: solo turco e ingles; el rendimiento en castellano no esta evaluado.
- Licencia bilge-community-1.0: Apache 2.0 con terminos adicionales de uso aceptable; es obligatorio revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- Cuantizacion no oficial: no esta probada, respaldada ni soportada por TUBITAK ni TUBITAK BILGEM; la marca "Tubitak Bilge" se usa solo para identificar el origen.
- Compatibilidad limitada: el formato compressed-tensors esta pensado para vLLM; otros runners pueden no cargarlo sin conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-AWQ-INT4
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Datos y scripts de benchmarks: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Conjuntos de evaluacion: https://huggingface.co/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/BILGEM-AI/Hellaswag-TR, https://huggingface.co/BILGEM-AI/PIQA-TR, https://huggingface.co/BILGEM-AI/GSM8K-TR
