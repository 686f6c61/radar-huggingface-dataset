# risorc/risorc-Bilge-9B-NVFP4

## Resumen

risorc-Bilge-9B-NVFP4 es una cuantización no oficial del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de un modelo de generación de texto de 9B parámetros (según el nombre del repositorio) convertido al formato NVFP4 (W4A4) de NVIDIA, que cuantiza tanto pesos como activaciones a 4 bits en bloques, mediante llm-compressor 0.15.0 y compressed-tensors 0.20.1. El resultado ocupa 6,79 GB en disco frente a los 18,06 GB del BF16 original.

La relevancia de esta versión radica en que permite ejecutar un modelo de 9B en GPUs Blackwell (RTX 50, B200) con un consumo de memoria sugerido de 8 GB o más, manteniendo una calidad media de 63,51 puntos en el conjunto de benchmarks turcos frente a 65,93 del BF16, es decir, una pérdida de 2,42 puntos. Está pensado para servir con vLLM (probado con vLLM 0.35.0, transformers ≥ 5 y RTX 5090) y también es cargable con transformers.

Es importante señalar que se trata de un modelo base sin plantilla de chat: no conversa, sino que continúa texto. Los idiomas soportados son turco (tr) e inglés (en), y la licencia es la TÜBİTAK Bilge Community License (bilge-community-1.0), que parte de Apache-2.0 con términos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags; no se detalla en la model card) |
| Parametros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | NVFP4 (W4A4, pesos y activaciones a 4 bits en bloques); `lm_head` sin cuantizar |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con términos adicionales) |
| Formato de pesos | compressed-tensors (NVFP4), safetensors; cargable con vLLM y transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Bilge-9B-base más allá de los tags de Hugging Face, que lo asocian a la familia Qwen3. Esta versión concreta es una cuantización del modelo base original: no se ha realizado entrenamiento ni fine-tuning, solo conversión de formato y cuantización. La cuantización NVFP4 (W4A4) se calibró con 256 muestras de 512 tokens, aplicando el formato de punto flotante de 4 bits en bloques de NVIDIA tanto a pesos como a activaciones, y dejando la cabeza de salida (`lm_head`) sin cuantizar.

El modelo base es un modelo de tipo base, sin plantilla de chat ni ajuste por instrucciones: su función es continuar texto. Los tokens especiales son `<|im_start|>` como BOS (id 0) y `<|im_end|>` como fin de texto (id 1). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto por continuación (modelo base, sin plantilla de chat).
- Razonamiento y respuesta a preguntas mediante few-shot en el prompt.
- Matemáticas: resolución de problemas tipo GSM8K en turco (52,84 puntos en la versión NVFP4).
- Comprensión lectora y sentido común en turco (ARC-TR, HellaSwag-TR, PIQA-TR).
- Capacidades multilingües limitadas a turco e inglés.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- No se mencionan capacidades de visión ni audio.
- No dispone de plantilla de chat; para preguntas y respuestas se recomienda usar ejemplos few-shot.

## Casos de uso

- Continuación de texto en turco: el modelo está diseñado para completar texto dado un prefijo, por lo que encaja en tareas de autocompletado, redacción asistida o generación de borradores en turco con decodificación de temperatura 0,6 y top_p 0,9.
- Respuesta a preguntas en turco mediante few-shot: al no tener plantilla de chat, se pueden incluir varios ejemplos de pregunta-respuesta en el prompt para obtener respuestas de comprensión lectora o conocimiento general.
- Evaluación de cuantizaciones: el repositorio incluye un arnés de evaluación reproducible sobre los conjuntos oficiales turcos de BILGEM-AI, útil para comparar NVFP4 con BF16, FP8, AWQ-INT4 o GPTQ-INT4 en el mismo entorno.
- Despliegue de alto rendimiento en vLLM: con 205 tok/s por stream y 5600 tok/s totales con 32 streams en una RTX 5090, es adecuado para servir cargas concurrentes de generación de texto en GPUs Blackwell.
- Investigación sobre cuantización W4A4: sirve como referencia práctica de cómo afecta NVFP4 a un modelo de 9B en tareas turcas, con una pérdida media de 2,42 puntos frente a BF16.
- Generación de texto en entornos con VRAM limitada: con 6,79 GB en disco y 8 GB+ de memoria sugerida, permite ejecutar un modelo de 9B en GPUs de gama consumer Blackwell.
- Procesamiento de texto en inglés: aunque el foco es el turco, el modelo mantiene perplejidad en inglés de 17,31 (frente a 16,29 en BF16), por lo que puede usarse para continuación de texto en inglés.

## Benchmarks y rendimiento

Resultados de calidad (mismo arnés para todas las variantes, conjuntos oficiales turcos de BILGEM-AI):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 (-0,03) | 18,32 | 16,33 |
| NVFP4 (este repo) | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 (-2,42) | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 (-2,08) | 18,72 | 16,83 |
| AWQ-INT4 | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 (-1,46) | 18,57 | 16,67 |
| GPTQ-INT4 | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 (-1,20) | 18,49 | 16,60 |
| INT8-W8A8 | 10,23 | n/m | n/m | n/m | n/m | n/m | n/m | n/m |

Velocidad con vLLM en una RTX 5090, 256 tokens nuevos por petición:

| Modelo | 1 stream (tok/s) | 8 streams (tok/s total) | 32 streams (tok/s total) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2368 |
| FP8 | 139 | 1092 | 3941 |
| NVFP4 | 205 | 1590 | 5600 |
| NVFP4A16 | 199 | 1541 | 4569 |
| AWQ-INT4 | 210 | 1624 | 4713 |
| GPTQ-INT4 | 211 | 1634 | 4751 |

Nota del autor: estos resultados no coinciden con los de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BİLGEM no están publicados; solo PIQA-TR se reproduce con fidelidad. El ruido del arnés es de aproximadamente ±0,3 puntos.

## Requisitos de hardware

- VRAM estimada: 8 GB o más (pesos más caché KV; vLLM preasigna lo que se le permita). Tamaño en disco: 6,79 GB.
- GPU diseñadas para NVFP4: Blackwell, es decir, RTX 50 (probado en RTX 5090 con driver 610 y CUDA 13) y B200.
- Cabe en GPU consumer Blackwell (RTX 50); no se indica compatibilidad con GPUs anteriores a Blackwell para NVFP4.
- Opciones de despliegue: vLLM ≥ 0.35 (recomendado, con endpoint de completions) y transformers ≥ 5.
- Latencia y throughput: 205 tok/s por stream, 1590 tok/s con 8 streams y 5600 tok/s con 32 streams en una RTX 5090 con vLLM.
- El endpoint recomendado es `/v1/completions`, no chat, porque el modelo no tiene plantilla de chat.

## Comparativa con modelos similares

| Modelo | Tamano (GB) | Media benchmark | Velocidad 32 streams (tok/s) | Formato | Licencia |
|---|---:|---:|---:|---|---|
| BF16 (original) | 18,06 | 65,93 | 2368 | BF16 | bilge-community-1.0 |
| FP8 | 10,23 | 65,90 | 3941 | FP8 | bilge-community-1.0 |
| NVFP4 (este repo) | 6,79 | 63,51 | 5600 | NVFP4 W4A4 | bilge-community-1.0 |
| AWQ-INT4 | 6,45 | 64,47 | 4713 | AWQ INT4 | bilge-community-1.0 |
| GPTQ-INT4 | 6,42 | 64,73 | 4751 | GPTQ INT4 | bilge-community-1.0 |

Frente a las alternativas INT4 del mismo modelo, NVFP4 sacrifica entre 0,96 y 1,22 puntos de media adicionales, pero ofrece mayor throughput en cargas concurrentes (5600 frente a 4713 y 4751 tok/s con 32 streams) y requiere hardware Blackwell. Frente a BF16, reduce el tamaño en disco un 62 % y multiplica por más de dos el throughput con 32 streams.

## Limitaciones y advertencias

- Es una cuantización no oficial de la comunidad: no está creada, probada, respaldada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Es un modelo base sin plantilla de chat: no responde a instrucciones conversacionales; requiere continuación de texto o few-shot.
- La cuantización NVFP4 degrada el rendimiento frente a BF16, especialmente en GSM8K-TR (57,54 a 52,84) y en ARC-TR (73,38 a 69,20).
- Con `repetition_penalty` de 1,1 (valor por defecto de `generation_config.json`), la puntuación de GSM8K-TR cae de 57,5 a menos de 1; para números, código y few-shot debe usarse `repetition_penalty: 1.0`.
- Requiere GPUs Blackwell para aprovechar NVFP4; en hardware anterior el soporte no está garantizado.
- La licencia bilge-community-1.0 incluye términos de uso aceptable adicionales a Apache-2.0; deben revisarse antes de uso comercial.
- El modelo base original no documenta detalles de entrenamiento, sesgos ni riesgos de alucinación en la información disponible.
- Los benchmarks del autor no son comparables con los de la model card original debido a diferencias en los prompts; solo deben usarse para comparar cuantizaciones entre sí.
- El recuento de parámetros (9B) proviene del nombre del modelo y no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-NVFP4
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección de cuantizaciones de risorc: https://huggingface.co/risorc
- Sitio del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
- Conjuntos de evaluación: https://huggingface.co/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/BILGEM-AI/Hellaswag-TR, https://huggingface.co/BILGEM-AI/PIQA-TR, https://huggingface.co/BILGEM-AI/GSM8K-TR
