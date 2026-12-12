# risorc/risorc-Bilge-9B-NVFP4A16

## Resumen

risorc-Bilge-9B-NVFP4A16 es una cuantizacion no oficial del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El autor de la cuantizacion es risorc, que publica esta variante en formato NVFP4A16 (pesos en coma flotante de 4 bits NVFP4, activaciones en 16 bits) mediante compressed-tensors y llm-compressor. El modelo no ha sido reentrenado ni ajustado: solo se ha convertido el formato y cuantizado los pesos, dejando el `lm_head` sin cuantizar.

Se trata de un modelo base (no instruct, sin plantilla de chat) de arquitectura transformer con 9.031.693.312 parametros, orientado a generacion de texto en turco e ingles. Su relevancia practica esta en que reduce el peso en disco de 18,06 GB (BF16) a 6,79 GB, lo que permite desplegarlo en GPUs de consumo con 8 GB o mas de VRAM y obtener velocidades de decodificacion muy superiores a las del modelo original.

La cuantizacion esta pensada para vLLM (probada con vLLM 0.35.0, transformers >= 5, RTX 5090, driver 610, CUDA 13), aunque tambien es cargable con transformers. El autor documenta de forma transparente la perdida de calidad respecto a BF16 (una caida media de 2,08 puntos en su arnes de evaluacion) y las velocidades medidas, lo que facilita la decision de que variante usar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, tag `qwen3`); modelo base, sin plantilla de chat |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | NVFP4A16: pesos NVFP4 (4 bits float), activaciones en 16 bits, data-free; `lm_head` sin cuantizar; formato compressed-tensors |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | TÜBİTAK Bilge Community License (`bilge-community-1.0`, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors en formato compressed-tensors (NVFP4A16); 6,79 GB en disco |
| Modelo base | BILGEM-AI/Bilge-9B-base (relacion: quantized) |
| Herramientas de cuantizacion | llm-compressor 0.15.0, compressed-tensors 0.20.1 |
| Tokens especiales | BOS `<|im_start|>` (id 0), EOS `<|im_end|>` (id 1) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Bilge-9B-base de TÜBİTAK BİLGEM, un transformer de 9.031 millones de parametros etiquetado con la arquitectura `qwen3` en Hugging Face. No se ha realizado entrenamiento ni fine-tuning en esta version: los pesos originales se han convertido de formato y cuantizado a NVFP4A16. La cuantizacion es data-free (sin calibracion con datos), aplicada con llm-compressor 0.15.0 y compressed-tensors 0.20.1, y deja la cabeza de salida (`lm_head`) en su precision original.

La innovacion tecnica principal es el esquema NVFP4A16: los pesos se almacenan en coma flotante de 4 bits (NVFP4), mientras que las activaciones permanecen en 16 bits, lo que reduce el tamano a 6,79 GB manteniendo una fidelidad superior a la de esquemas INT4 como AWQ o GPTQ en algunas tareas (ARC-TR 70,39 frente a 71,16 y 71,08 respectivamente, si bien en GSM8K-TR queda por debajo). No se dispone de informacion sobre el dataset de entrenamiento original del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto por continuacion de prompt: es un modelo base, no conversacional; no tiene plantilla de chat y no responde a instrucciones de forma nativa sin ejemplos en el prompt.
- Razonamiento y conocimiento en turco: evaluado en ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR con resultados documentados.
- Capacidad bilingue turco-ingles, con perplejidad medida en Wikipedia turca (18,72) y en wikitext-2 ingles (16,83).
- Razonamiento matematico basico en turco mediante few-shot (GSM8K-TR con 8 ejemplos, 52,46 de exact match).
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Continuacion de texto en turco a gran escala: el modelo puede generar texto coherente en turco con un throughput de hasta 4.569 tokens/s con 32 streams en una RTX 5090, adecuado para tareas de aumento de datos o generacion masiva de contenido.
- Evaluacion comparativa de cuantizaciones: sirve como referencia practica para medir el impacto de NVFP4A16 frente a BF16, FP8, AWQ y GPTQ en un mismo arnes, gracias a los datos publicados por el autor.
- Despliegue en GPU de consumo: con 6,79 GB en disco y 8 GB o mas de VRAM recomendados, permite ejecutar un modelo de 9B en tarjetas como la RTX 5090 (probada) o GPUs consumer con suficiente memoria, usando vLLM.
- Generacion few-shot para tareas de clasificacion o extraccion: al ser un modelo base, se le pueden proporcionar ejemplos en el prompt para tareas de respuesta a preguntas, clasificacion o completado de plantillas en turco.
- Prototipado de pipelines de NLP en turco: util para experimentar con generacion de texto y razonamiento basico en turco antes de pasar a un modelo instruct o de mayor tamano.
- Servicio de inferencia de alto rendimiento con vLLM: el endpoint `/v1/completions` y el soporte de multiples streams (hasta 32) lo hacen adecuado para servir completados de texto con baja latencia en entornos de investigacion.
- Investigacion sobre cuantizacion: el repositorio de benchmarks asociado permite reproducir y analizar el compromiso entre tamano, velocidad y calidad en formatos de 4 bits.

## Benchmarks y rendimiento

Resultados del arnes del autor sobre los conjuntos oficiales completos de BILGEM-AI (turco):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 (-0,03) | 18,32 | 16,33 |
| NVFP4 | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 (-2,42) | 19,04 | 17,31 |
| NVFP4A16 (este repo) | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 (-2,08) | 18,72 | 16,83 |
| AWQ-INT4 | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 (-1,46) | 18,57 | 16,67 |
| GPTQ-INT4 | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 (-1,20) | 18,49 | 16,60 |
| INT8-W8A8 | 10,23 | n/m | n/m | n/m | n/m | n/m | n/m | n/m |

Velocidad con vLLM en una RTX 5090, 256 tokens nuevos por peticion:

| Modelo | 1 stream (tok/s) | 8 streams (tok/s total) | 32 streams (tok/s total) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2.368 |
| FP8 | 139 | 1.092 | 3.941 |
| NVFP4 | 205 | 1.590 | 5.600 |
| NVFP4A16 | 199 | 1.541 | 4.569 |
| AWQ-INT4 | 210 | 1.624 | 4.713 |
| GPTQ-INT4 | 211 | 1.634 | 4.751 |

Nota del autor: estos numeros no coinciden con los de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BİLGEM no estan publicados; solo PIQA-TR se reproduce con fidelidad. El ruido entre ejecuciones del arnes es de aproximadamente ±0,3 puntos.

## Requisitos de hardware

- VRAM estimada: 8 GB o mas (pesos mas cache KV; vLLM preasigna la memoria que se le permita). El modelo ocupa 6,79 GB en disco.
- GPU recomendadas: RTX 5090 (probada por el autor con driver 610 y CUDA 13); cualquier GPU con 8 GB o mas de VRAM que soporte NVFP4 (arquitecturas Blackwell en adelante para NVFP4 nativo).
- GPU de consumo: si cabe en GPUs consumer con 8 GB o mas de VRAM; la RTX 5090 es la unica verificada en la informacion disponible.
- Opciones de despliegue: vLLM >= 0.35 (recomendado, endpoint `/v1/completions`), transformers >= 5 (carga soportada). No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: 199 tok/s con 1 stream, 1.541 tok/s con 8 streams y 4.569 tok/s con 32 streams en una RTX 5090 con vLLM (256 tokens nuevos por peticion).
- Parametros de generacion: temperatura 0,6, top_p 0,9 y repetition_penalty 1,1 para texto libre; sin penalizacion de repeticion para numeros, codigo y few-shot (con 1,1 la puntuacion GSM8K-TR cae por debajo de 1).

## Comparativa con modelos similares

Comparativa entre las cuantizaciones del mismo modelo base Bilge-9B (misma categoria y mismo arnes):

| Modelo | Parametros | Tamano (GB) | Media benchmarks | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| risorc-Bilge-9B-NVFP4A16 | 9,03 B | 6,79 | 63,85 | bilge-community-1.0 | Hugging Face (este repo) |
| Bilge-9B-base BF16 | 9,03 B | 18,06 | 65,93 | bilge-community-1.0 | Hugging Face (original) |
| Bilge-9B FP8 | 9,03 B | 10,23 | 65,90 | bilge-community-1.0 | Coleccion risorc |
| Bilge-9B AWQ-INT4 | 9,03 B | 6,45 | 64,47 | bilge-community-1.0 | Coleccion risorc |
| Bilge-9B GPTQ-INT4 | 9,03 B | 6,42 | 64,73 | bilge-community-1.0 | Coleccion risorc |

No se dispone de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no mantiene conversaciones ni sigue instrucciones de forma nativa; requiere few-shot o continuacion de texto.
- Perdida de calidad respecto a BF16: caida media de 2,08 puntos en el arnes del autor, con un descenso notable en GSM8K-TR (57,54 a 52,46) y en ARC-TR (73,38 a 70,39).
- Sensibilidad a la penalizacion de repeticion: con repetition_penalty 1,1 la puntuacion en GSM8K-TR se desploma por debajo de 1; es obligatorio desactivarla para numeros, codigo y few-shot.
- Cuantizacion no oficial: no esta creada, probada, respaldada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM; los archivos han sido modificados (conversion de formato y cuantizacion).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Limitaciones de idioma: solo turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: la TÜBİTAK Bilge Community License (Apache-2.0 con terminos adicionales) incluye condiciones de uso aceptable que se aplican a estos archivos; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un uso comercial.
- Requisito de hardware para NVFP4: el autor solo ha verificado el funcionamiento en RTX 5090 (Blackwell); en arquitecturas anteriores el soporte de NVFP4 puede no estar disponible.
- Longitud de contexto no documentada: el ejemplo de despliegue limita `--max-model-len` a 4096, por lo que no se debe asumir una ventana mayor sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-NVFP4A16
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de cuantizaciones de risorc: https://huggingface.co/risorc
- Benchmarks y scripts: https://huggingface.co/risorc/risorc-Bilge-9B-quantization-benchmarks
- Web del autor de la cuantizacion: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset Hellaswag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
