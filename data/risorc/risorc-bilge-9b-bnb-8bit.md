# risorc/risorc-Bilge-9B-bnb-8bit

## Resumen

risorc-Bilge-9B-bnb-8bit es una cuantización no oficial en 8 bits (LLM.int8 mediante bitsandbytes) del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo original es un transformer de 9.033.241.600 parámetros orientado a generación de texto en turco e inglés, distribuido como modelo base sin plantilla de conversación: no mantiene diálogo, sino que continúa texto a partir de un prompt. Esta variante concreta ha sido convertida y cuantizada por el usuario risorc sin entrenamiento ni ajuste fino adicionales, y ocupa 10,23 GB en disco frente a los 18,06 GB del BF16 original.

La relevancia de esta versión radica en que reduce el espacio en disco y la VRAM necesaria para inferencia manteniendo una degradación medida y documentada frente al modelo original: en el arnés de evaluación del autor, la media de cuatro tareas turcas pasa de 65,93 en BF16 a 72,44 / 60,36 / 72,74 en ARC-TR, HellaSwag-TR y PIQA-TR (GSM8K-TR no medido en esta variante), con una perplejidad en turco de 18,33 frente a 18,27 del original. Es, por tanto, una opción práctica para desplegar Bilge-9B en GPUs con menos memoria, siempre que se acepten las limitaciones de una cuantización comunitaria no respaldada por el desarrollador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del Hub); modelo base sin plantilla de chat |
| Parametros totales | 9.033.241.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits LLM.int8 (bitsandbytes); la cabeza de salida no está cuantizada |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License: Apache-2.0 con términos adicionales) |
| Formato de pesos | safetensors (cuantización bitsandbytes, librería transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es BILGEM-AI/Bilge-9B-base, un transformer de 9.033 millones de parámetros etiquetado en el Hub dentro de la familia Qwen3. Esta variante no introduce cambios arquitectónicos: es una conversión de formato más cuantización LLM.int8 de los pesos originales, sin entrenamiento ni fine-tuning posterior. La cabeza de salida (output head) se mantiene sin cuantizar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card de esta cuantización tampoco documenta innovaciones técnicas propias más allá del proceso de cuantización, y advierte explícitamente de que se trata de una cuantización comunitaria no creada, probada ni respaldada por TÜBİTAK BİLGEM.

## Capacidades

- Generación de texto por continuación de prompt (modelo base, sin plantilla de conversación).
- Razonamiento y conocimiento general evaluado en tareas turcas: ARC-TR, HellaSwag-TR y PIQA-TR.
- Resolución de problemas matemáticos de primaria (GSM8K-TR en el modelo original, no medido en esta variante).
- Soporte bilingüe turco e inglés, con perplejidad medida en Wikipedia turca y wikitext-2 inglés.
- Capacidad de few-shot prompting: la model card recomienda incluir ejemplos en el prompt para tareas de pregunta-respuesta.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Tokens especiales: `<|im_start|>` como BOS (id 0) y `<|im_end|>` como fin de texto (id 1).

## Casos de uso

- Generación de texto en turco para contenidos editoriales: el modelo continúa texto a partir de un prompt en turco con perplejidad de 18,33, adecuado para borradores y completado de párrafos cuando no se requiere formato conversacional.
- Evaluación comparativa de cuantizaciones: el repositorio incluye un arnés reproducible sobre los conjuntos oficiales BILGEM-AI (ARC-Challenge-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR) que permite medir el impacto de distintas cuantizaciones frente a BF16 en la misma configuración.
- Clasificación y respuesta a preguntas mediante log-likelihood: las tareas ARC-TR y PIQA-TR se resuelven puntuando opciones o soluciones candidatas, un patrón aplicable a sistemas de selección de respuestas en turco.
- Investigación sobre modelos turcos de código abierto: útil para estudiar el comportamiento de Bilge-9B en entornos con VRAM limitada (10,23 GB en disco más 1-2 GB adicionales de VRAM) antes de invertir en el BF16 de 18,06 GB.
- Few-shot prompting para tareas estructuradas: con ejemplos en el prompt y sin penalización de repetición, el modelo puede completar formatos de pregunta-respuesta y extracción de números.
- Despliegue en GPUs de gama alta para inferencia por lotes: al requerir NVIDIA GPU por bitsandbytes, encaja en servidores con A100 o H100 para procesar grandes volúmenes de texto turco o inglés.
- Base para experimentos de ajuste posterior: al ser un modelo base sin plantilla de chat, es un punto de partida para fine-tuning con instrucciones en turco, aunque la licencia impone términos adicionales.

## Benchmarks y rendimiento

Resultados del arnés del autor sobre los conjuntos oficiales BILGEM-AI (prompts y protocolos documentados en la model card; ruido de ejecución de ±0,3 puntos):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| bnb-4bit | 6,42 | 71,67 | 59,85 | 73,01 | 53,37 | 64,48 (-1,45) | 18,71 | 16,67 |
| bnb-8bit (este repo) | 10,23 | 72,44 | 60,36 | 72,74 | no medido | no medido | 18,33 | 16,36 |
| bnb-dyn-4bit | 7,31 | 72,61 | 60,04 | 73,29 | 55,34 | 65,32 (-0,61) | 18,52 | 16,56 |

Protocolos: ARC-TR con 1.172 preguntas del test; HellaSwag-TR con 1.554 ítems; PIQA-TR con 1.838 ítems de validación; GSM8K-TR con 1.319 problemas en 8-shot y decodificación greedy; PPL sobre 64 ventanas de 512 tokens de Wikipedia turca y wikitext-2 test en inglés.

Advertencia del autor: estos números no coinciden con los de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BİLGEM no están publicados; solo PIQA-TR se reproduce con fidelidad. La tabla sirve para comparar cuantizaciones entre sí y con BF16 en el mismo arnés, no frente a otras leaderboards.

## Requisitos de hardware

- VRAM estimada: 10,23 GB de pesos en disco más 1-2 GB adicionales, es decir, aproximadamente 11-12 GB de VRAM.
- Requiere GPU NVIDIA (bitsandbytes no funciona en CPU ni en aceleradores no NVIDIA para esta cuantización).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) para desarrollo e inferencia local.
- No cabe en GPUs consumer de 8-12 GB con margen suficiente; en RTX 3090/4090 (24 GB) o superiores sí.
- Opciones de despliegue: transformers (>=5) con bitsandbytes y `device_map="auto"`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta cuantización concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Tamano (GB) | Licencia |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Bilge-9B-base BF16 | 9,03 B | BF16 | 73,38 | 60,49 | 72,31 | 57,54 | 18,06 | bilge-community-1.0 |
| risorc-Bilge-9B-bnb-8bit | 9,03 B | 8 bits | 72,44 | 60,36 | 72,74 | no medido | 10,23 | bilge-community-1.0 |
| risorc-Bilge-9B-bnb-4bit | 9,03 B | 4 bits | 71,67 | 59,85 | 73,01 | 53,37 | 6,42 | bilge-community-1.0 |
| risorc-Bilge-9B-bnb-dyn-4bit | 9,03 B | 4 bits dinámica | 72,61 | 60,04 | 73,29 | 55,34 | 7,31 | bilge-community-1.0 |

La comparación con modelos de otros desarrolladores no está disponible en la información proporcionada; todas las alternativas documentadas son variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no mantiene conversaciones y responde por continuación de texto; para preguntas y respuestas hay que usar few-shot.
- Cuantización comunitaria no oficial: no está creada, probada ni respaldada por TÜBİTAK BİLGEM, y los archivos originales fueron modificados.
- La penalización de repetición de 1,1 recomendada para texto libre hace colapsar la puntuación de GSM8K-TR (de 57,5 a menos de 1); para números, código y formatos few-shot debe usarse sin penalización de repetición.
- GSM8K-TR no está medido en esta variante, por lo que su rendimiento en matemáticas no está verificado.
- Cobertura lingüística limitada a turco e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación inherente a un modelo de 9 B sin ajuste de instrucciones; no se documentan evaluaciones de seguridad ni de sesgos.
- La licencia bilge-community-1.0 añade términos más allá de Apache-2.0 (términos de uso aceptable, NOTICE y TRADEMARK.md), por lo que el uso comercial requiere revisar esas condiciones.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- Requiere GPU NVIDIA por bitsandbytes; no hay soporte documentado para CPU ni para formatos GGUF.
- Longitud de contexto no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-bnb-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección de cuantizaciones de risorc: https://huggingface.co/risorc
- Benchmarks y scripts de cuantización: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio del cuantizador: https://risorc.com
