# risorc/risorc-Bilge-9B-AWQ-INT4

## Resumen

risorc-Bilge-9B-AWQ-INT4 es una cuantización comunitaria no oficial del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de un modelo de lenguaje de 9.000 millones de parámetros orientado a generación de texto en turco e inglés, convertido a formato AWQ de 4 bits (W4A16 asimétrico) mediante llm-compressor 0.15.0 y compressed-tensors 0.20.1, con el objetivo de reducir el peso en disco de 18,06 GB (BF16) a 6,45 GB y permitir su despliegue en GPUs de gama alta de consumo.

La relevancia de esta versión radica en que ofrece un equilibrio medido entre compresión y calidad: según la tabla de benchmarks del autor, la cuantización AWQ-INT4 pierde solo 1,46 puntos de media frente al BF16 original (64,47 frente a 65,93) en un conjunto de tareas en turco, mientras multiplica por más de dos el rendimiento en inferencia con vLLM (210 tok/s en un solo stream frente a 85 tok/s en BF16 sobre una RTX 5090).

Es importante señalar que se trata de un modelo base, no ajustado para chat: no dispone de plantilla conversacional y está pensado para continuación de texto y evaluación few-shot. La cuantización no implica entrenamiento ni fine-tuning adicional; solo conversión de formato y compresión de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repo); detalles internos no disponibles |
| Parametros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | AWQ 4-bit W4A16 asimétrico (`compressed-tensors`); `lm_head` sin cuantizar |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | TÜBİTAK Bilge Community License (`bilge-community-1.0`, Apache-2.0 con términos adicionales) |
| Formato de pesos | safetensors en formato `compressed-tensors` (compatible con vLLM y transformers) |

## Arquitectura y entrenamiento

El modelo original Bilge-9B-base es un transformer de 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM, con foco en turco e inglés. Los tags del repositorio lo asocian a la arquitectura Qwen3, aunque la model card no detalla la configuración interna (número de capas, dimensiones, mecanismos de atención). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

Esta versión concreta es una cuantización AWQ de 4 bits con activaciones en 16 bits (W4A16 asimétrico), calibrada con 256 muestras de 512 tokens. La cabeza de salida (`lm_head`) se mantiene sin cuantizar. No se realizó entrenamiento ni fine-tuning: únicamente conversión de formato y compresión de pesos. El proceso se llevó a cabo con llm-compressor 0.15.0 y compressed-tensors 0.20.1, y se probó con vLLM 0.35.0 y transformers ≥ 5 sobre una RTX 5090 (driver 610, CUDA 13).

## Capacidades

- Generación de texto por continuación: el modelo es base, sin plantilla de chat; se le proporciona texto y lo continúa.
- Razonamiento y conocimiento general evaluado en turco mediante ARC-TR, HellaSwag-TR y PIQA-TR.
- Resolución de problemas matemáticos evaluada con GSM8K-TR (8-shot, coincidencia exacta del número final).
- Capacidad multilingüe limitada a turco e inglés.
- Evaluación few-shot: la model card recomienda incluir ejemplos en el prompt para tareas de preguntas y respuestas.
- Inferencia optimizada mediante vLLM con el formato `compressed-tensors`; también cargable con `transformers`.
- Tokens especiales: inicio de secuencia `<|im_start|>` (id 0) y fin de texto `<|im_end|>` (id 1).
- No dispone de tool calling, function calling, modo thinking, visión ni audio según la información disponible.

## Casos de uso

- Continuación de texto en turco para generación de contenido editorial: el modelo está entrenado y evaluado en turco, por lo que puede completar artículos, descripciones o textos largos a partir de un prefijo, con la ventaja de un peso en disco de 6,45 GB que permite desplegarlo en una GPU de consumo.
- Evaluación académica de cuantizaciones: este repositorio incluye un harness reproducible con ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR, útil para comparar el impacto de AWQ-INT4 frente a BF16, FP8, NVFP4 y GPTQ-INT4 en el mismo entorno.
- Servicio de inferencia de alto rendimiento con vLLM: con 210 tok/s por stream y 4.713 tok/s agregados en 32 streams sobre una RTX 5090, es adecuado para cargas batched en entornos con presupuesto de VRAM ajustado (8 GB+ recomendados).
- Preguntas y respuestas en turco mediante few-shot: incluyendo ejemplos en el prompt, el modelo puede responder consultas de conocimiento general, aprovechando su rendimiento en ARC-TR (71,16) y PIQA-TR (72,91).
- Resolución de problemas aritméticos en turco: con configuración 8-shot, greedy y sin penalización de repetición, alcanza 54,21 en GSM8K-TR, útil para prototipos de asistentes matemáticos en ese idioma.
- Investigación sobre compresión de modelos: el repositorio documenta los scripts y datos brutos de benchmarks, lo que lo convierte en una referencia práctica para estudiar el compromiso calidad-velocidad de distintas cuantizaciones sobre un mismo modelo base.
- Despliegue en entornos con GPU de gama alta de consumo: la combinación de 6,45 GB en disco y 8 GB+ de VRAM sugeridos permite ejecutar el modelo en tarjetas como la RTX 5090 utilizada en las pruebas del autor.

## Benchmarks y rendimiento

Calidad (mismo harness para todas las variantes vLLM, conjuntos oficiales completos de BILGEM-AI en turco):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 (-0,03) | 18,32 | 16,33 |
| NVFP4 | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 (-2,42) | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 (-2,08) | 18,72 | 16,83 |
| AWQ-INT4 (este repo) | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 (-1,46) | 18,57 | 16,67 |
| GPTQ-INT4 | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 (-1,20) | 18,49 | 16,60 |
| INT8-W8A8 | 10,23 | n/m | n/m | n/m | n/m | n/m | n/m | n/m |

Velocidad con vLLM en una RTX 5090, 256 tokens nuevos por petición:

| Modelo | 1 stream (tok/s) | 8 streams (tok/s total) | 32 streams (tok/s total) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2.368 |
| FP8 | 139 | 1.092 | 3.941 |
| NVFP4 | 205 | 1.590 | 5.600 |
| NVFP4A16 | 199 | 1.541 | 4.569 |
| AWQ-INT4 | 210 | 1.624 | 4.713 |
| GPTQ-INT4 | 211 | 1.634 | 4.751 |

Notas metodológicas del autor: ARC-TR usa 1.172 preguntas de test; HellaSwag-TR, 1.554 ítems; PIQA-TR, 1.838 ítems de validación; GSM8K-TR, 1.319 problemas en 8-shot greedy sin penalización de repetición. La perplejidad se mide sobre 64 ventanas de 512 tokens de Wikipedia en turco y wikitext-2 test en inglés. El ruido entre ejecuciones del harness es de aproximadamente ±0,3 puntos. El autor advierte que estos números no coinciden con los de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BİLGEM no están publicados; solo PIQA-TR se reproduce con fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB o más recomendados por el autor (pesos + caché KV); vLLM preasigna la memoria que se le permita.
- Peso en disco: 6,45 GB.
- GPU recomendadas: RTX 5090 (probada por el autor con driver 610 y CUDA 13); por tamaño, cabe en GPUs de consumo con 8-12 GB o más de VRAM, aunque solo la RTX 5090 está verificada en la documentación.
- Cabe en GPU de consumo: sí, según el requisito de 8 GB+ indicado por el autor.
- Opciones de despliegue: vLLM ≥ 0.35 (recomendado, formato `compressed-tensors`), transformers ≥ 5. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput medidos: 210 tok/s en un stream, 1.624 tok/s totales con 8 streams y 4.713 tok/s con 32 streams sobre una RTX 5090.
- Ajuste de generación: usar el endpoint de completions (modelo base sin plantilla de chat). vLLM aplica por defecto `repetition_penalty: 1.1` desde `generation_config.json`; para números, código o few-shot debe pasarse `repetition_penalty: 1.0`, ya que con 1.1 la puntuación en GSM8K-TR cayó de 57,5 a menos de 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad media (harness del autor) | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| risorc-Bilge-9B-AWQ-INT4 | 9B | no disponible | 64,47 | 6,45 GB | bilge-community-1.0 | Hugging Face (este repo) |
| Bilge-9B-base BF16 | 9B | no disponible | 65,93 | 18,06 GB | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Bilge-9B GPTQ-INT4 | 9B | no disponible | 64,73 | 6,42 GB | bilge-community-1.0 | Hugging Face (colección risorc) |
| Bilge-9B NVFP4 | 9B | no disponible | 63,51 | 6,79 GB | bilge-community-1.0 | Hugging Face (colección risorc) |

La comparativa se limita a variantes de cuantización del mismo modelo base, que es la información disponible. No se dispone de datos de modelos de otros autores con los que comparar directamente en el mismo harness.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no está diseñado para conversación directa; requiere continuación de texto o few-shot.
- Cuantización comunitaria no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- La penalización de repetición por defecto (1.1) degrada gravemente tareas numéricas: el autor reporta una caída de GSM8K-TR de 57,5 a menos de 1; debe desactivarse para números, código y few-shot.
- Riesgo de alucinación inherente a modelos de lenguaje de 9B sin ajuste conversacional; no se han publicado evaluaciones de seguridad ni de sesgos.
- Cobertura lingüística limitada a turco e inglés; no hay datos sobre otros idiomas.
- La longitud de contexto no está documentada en la model card; el ejemplo de despliegue limita a 4.096 tokens.
- Restricciones de licencia: la TÜBİTAK Bilge Community License (Apache-2.0 con términos adicionales) incluye términos de uso aceptable que aplican a estos archivos; "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y se usa solo para identificar el origen del modelo.
- Los benchmarks del autor no son comparables con los de la model card original ni con otros leaderboards, porque los prompts exactos de BİLGEM no están publicados.
- El recuento de parámetros de 9B procede del nombre del modelo y no está verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-AWQ-INT4
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección de cuantizaciones de risorc: https://huggingface.co/risorc
- Benchmarks y scripts de cuantización: https://huggingface.co/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Web del cuantizador: https://risorc.com
- Conjuntos de evaluación en turco: https://huggingface.co/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/BILGEM-AI/Hellaswag-TR, https://huggingface.co/BILGEM-AI/PIQA-TR, https://huggingface.co/BILGEM-AI/GSM8K-TR
