# risorc/risorc-Bilge-9B-GPTQ-INT4

## Resumen

risorc-Bilge-9B-GPTQ-INT4 es una cuantización no oficial de 4 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). El modelo original es un transformer decoder-only de 9.031.693.312 parámetros (aproximadamente 9B), orientado a generación de texto en turco e inglés. Esta versión concreta, publicada por el usuario risorc, aplica cuantización de pesos GPTQ de segundo orden en formato W4A16 y la empaqueta en `compressed-tensors` para su uso preferente con vLLM.

La relevancia de esta ficha reside en que documenta una vía práctica para ejecutar un modelo de 9B en GPUs de consumo: el checkpoint BF16 original ocupa 18,06 GB, mientras que esta cuantización INT4 baja a 6,42 GB, lo que permite inferencia en tarjetas con 8 GB o más de VRAM. La model card incluye un banco de pruebas comparativo entre variantes de cuantización (FP8, NVFP4, NVFP4A16, AWQ-INT4 y GPTQ-INT4) medido con un mismo arnés sobre los conjuntos oficiales turcos de BILGEM-AI, lo que permite cuantificar la pérdida de calidad de forma rigurosa.

Es importante subrayar que se trata de un modelo *base*, no de un modelo de chat: no incorpora plantilla de conversación ni ha sido ajustado con instrucciones, por lo que su uso esperado es la continuación de texto y el aprendizaje few-shot. La cuantización no implica entrenamiento ni fine-tuning; solo conversión de formato y reducción de precisión de pesos. El modelo se distribuye bajo la licencia TÜBİTAK Bilge Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tag `qwen3`) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | GPTQ 4-bit W4A16 en formato `compressed-tensors`; `lm_head` sin cuantizar |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | TÜBİTAK Bilge Community License 1.0 (`bilge-community-1.0`, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (formato `compressed-tensors`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer decoder-only de aproximadamente 9B parametros, coherente con la familia Qwen3 segun la etiqueta del repositorio. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original, ya que la model card de esta cuantizacion no reproduce esos datos. El modelo base fue desarrollado por TÜBİTAK BİLGEM y esta disponible en BILGEM-AI/Bilge-9B-base.

La innovacion tecnica de este repositorio es exclusivamente la cuantizacion. Se aplico GPTQ de segundo orden con calibracion sobre 256 muestras de 512 tokens, generando pesos de 4 bits con activaciones de 16 bits (W4A16). La cabeza de salida (`lm_head`) se mantiene en precision completa. El proceso se realizo con llm-compressor 0.15.0 y compressed-tensors 0.20.1. No hubo entrenamiento ni ajuste fino: los pesos solo se convirtieron y cuantizaron, y los archivos se modificaron respecto al original. El tokenizador es el del modelo original, con `<|im_start|>` como token BOS (id 0) y `<|im_end|>` como fin de texto (id 1).

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat): completa prompts de texto libre en turco e ingles.
- Razonamiento y respuesta a preguntas mediante prompting few-shot, ya que no ha sido ajustado para seguir instrucciones de forma nativa.
- Razonamiento aritmetico y resolucion de problemas matematicos de varios pasos, evaluado en GSM8K-TR con protocolo de 8 ejemplos.
- Comprension lectora y sentido comun en turco (ARC-TR, HellaSwag-TR, PIQA-TR).
- Capacidades bilingues turco-ingles, con perplexity medida en ambos idiomas (18,49 en turco y 16,60 en ingles para esta variante).
- No se documenta soporte de tool calling, function calling, uso como agente, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`) a traves de vLLM, usando el endpoint de completions.

## Casos de uso

- Continuacion de texto en turco para generacion de contenido editorial: el modelo base puede completar parrafos, articulos o descripciones a partir de un prompt inicial, aprovechando su entrenamiento bilingue y su perplexity baja en turco (18,49).
- Respuesta a preguntas mediante few-shot: al no tener plantilla de chat, se pueden incluir varios ejemplos pregunta-respuesta en el prompt para obtener respuestas estructuradas en tareas de soporte o documentacion interna.
- Generacion de codigo y texto tecnico con precaucion: la model card advierte que para numeros y codigo debe desactivarse la penalizacion por repeticion (`repetition_penalty: 1.0`), lo que permite usarlo en tareas de autocompletado de codigo si se ajusta el prompt.
- Razonamiento matematico asistido: con prompting de 8 ejemplos y decodificacion greedy, alcanza 54,89 en GSM8K-TR, util para prototipos de tutoria o verificacion de problemas aritmeticos.
- Despliegue en produccion con vLLM: el formato `compressed-tensors` y la integracion con vLLM 0.35 permiten servir el modelo con el endpoint compatible con OpenAI, con throughput medido de 211 tok/s en una sola RTX 5090 y 4751 tok/s con 32 flujos.
- Evaluacion y experimentacion en GPUs de consumo: con 6,42 GB en disco y 8 GB o mas de VRAM recomendados, es adecuado para pruebas locales de cuantizacion, comparativas de calidad y desarrollo de pipelines sin acceso a hardware de datacenter.
- Investigacion sobre cuantizacion: el repositorio de benchmarks asociado permite reproducir y comparar variantes (FP8, NVFP4, AWQ) con el mismo arnes, util para estudiar el impacto de la precision en modelos turcos.

## Benchmarks y rendimiento

Resultados del arnes propio del autor sobre los conjuntos oficiales turcos de BILGEM-AI (no comparables con otras leaderboards, ya que los prompts originales de BILGEM no estan publicados):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 | 18,32 | 16,33 |
| NVFP4 | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 | 18,72 | 16,83 |
| AWQ-INT4 | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 | 18,57 | 16,67 |
| **GPTQ-INT4 (este repo)** | **6,42** | **71,08** | **59,85** | **73,12** | **54,89** | **64,73** | **18,49** | **16,60** |
| INT8-W8A8 | 10,23 | n/m | n/m | n/m | n/m | n/m | n/m | n/m |

La variante GPTQ-INT4 pierde 1,20 puntos de media frente a BF16, la menor perdida entre las cuantizaciones de 4 bits comparadas. El ruido del arnes es de aproximadamente ±0,3 puntos. Velocidad medida en vLLM sobre una RTX 5090 con 256 tokens nuevos por peticion:

| Modelo | 1 flujo (tok/s) | 8 flujos (tok/s total) | 32 flujos (tok/s total) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2368 |
| FP8 | 139 | 1092 | 3941 |
| NVFP4 | 205 | 1590 | 5600 |
| NVFP4A16 | 199 | 1541 | 4569 |
| AWQ-INT4 | 210 | 1624 | 4713 |
| GPTQ-INT4 | 211 | 1634 | 4751 |

## Requisitos de hardware

- VRAM estimada: 8 GB o mas (pesos de 6,42 GB mas cache KV; vLLM preasigna segun la configuracion permitida).
- GPU recomendadas: RTX 5090 (probada con driver 610 y CUDA 13), A100, H100 para mayor concurrencia; GPUs de consumo con 8-12 GB de VRAM pueden ejecutar el modelo con ventanas de contexto moderadas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM, como la RTX 5090 del autor o modelos equivalentes de gama alta.
- Opciones de despliegue: vLLM 0.35 o superior (recomendado, con endpoint compatible con OpenAI), transformers 5 o superior para carga directa.
- Latencia y throughput: 211 tok/s con un flujo, 1634 tok/s totales con 8 flujos y 4751 tok/s con 32 flujos en una RTX 5090 (256 tokens nuevos por peticion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (media arnes) | Tamano en disco | Licencia |
|---|---|---:|---:|---:|---|
| risorc-Bilge-9B-GPTQ-INT4 | 9,03B | no disponible | 64,73 | 6,42 GB | Bilge Community 1.0 |
| Bilge-9B-base BF16 (original) | 9,03B | no disponible | 65,93 | 18,06 GB | Bilge Community 1.0 |
| Bilge-9B AWQ-INT4 (misma familia) | 9,03B | no disponible | 64,47 | 6,45 GB | Bilge Community 1.0 |
| Bilge-9B NVFP4 (misma familia) | 9,03B | no disponible | 63,51 | 6,79 GB | Bilge Community 1.0 |

No se dispone de datos de modelos de otras familias (por ejemplo, Qwen3-8B o Llama-3.1-8B) en la informacion proporcionada para establecer una comparacion cruzada fiable. La comparativa anterior se limita a variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones de forma nativa; requiere prompting few-shot o continuacion de texto.
- La cuantizacion es no oficial: no ha sido creada, probada, respaldada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Perdida de calidad respecto a BF16: 1,20 puntos de media en el arnes del autor, con mayor impacto en GSM8K-TR (de 57,54 a 54,89).
- La penalizacion por repeticion de 1.1 que aplica vLLM por defecto puede degradar gravemente tareas numericas o de codigo (el score de GSM8K-TR cae por debajo de 1); debe desactivarse en esos casos.
- Los resultados del arnes no son comparables con otras leaderboards ni con la model card original, ya que los prompts de BILGEM no estan publicados.
- Riesgo de alucinacion y sesgos inherente a un modelo de lenguaje base; no se documentan sesgos especificos en la informacion disponible.
- Limitaciones de idioma: solo turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Licencia con terminos de uso aceptable adicionales a Apache-2.0: es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un uso comercial; "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-GPTQ-INT4
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Dataset de benchmarks y scripts: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Conjuntos de evaluacion: https://huggingface.co/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/BILGEM-AI/Hellaswag-TR, https://huggingface.co/BILGEM-AI/PIQA-TR, https://huggingface.co/BILGEM-AI/GSM8K-TR
