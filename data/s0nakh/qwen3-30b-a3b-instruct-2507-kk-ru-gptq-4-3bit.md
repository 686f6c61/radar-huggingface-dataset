# s0nakh/Qwen3-30B-A3B-Instruct-2507-kk-ru-GPTQ-4-3bit

## Resumen

Qwen3-30B-A3B-Instruct-2507-kk-ru-GPTQ-4-3bit es una cuantización mixta de precisión del modelo Qwen3-30B-A3B-Instruct-2507, desarrollada por s0nakh (DataRigLab) mediante la herramienta LinguaSqueeze, un cuantizador consciente del idioma para modelos de mezcla de expertos (MoE). El objetivo es comprimir el modelo original de 61,1 GB a 15,24 GB (factor 4,0x) preservando la calidad en kazajo y ruso, dos idiomas de bajos recursos, de modo que quepa en una sola GPU de 24 GB en lugar de requerir hardware de servidor.

La innovación principal reside en la asignación no uniforme de bits por experto: en cada capa, los expertos que canalizan el 90 % del tráfico de kazajo y ruso conservan 4 bits, mientras que el resto se cuantiza a 3 bits. Cada experto se calibra con GPTQ (group size 128) exclusivamente sobre los tokens de kazajo y ruso enrutados hacia él. Las capas de atención usan 8 bits y los embeddings y normas permanecen en 16 bits.

El modelo conserva la arquitectura MoE del Qwen3 original con 27 167 766 528 parámetros totales y aproximadamente 3 mil millones de parámetros activos por token. Está pensado como vista previa de investigación y referencia reproducible para la compresión de modelos en lenguas de bajos recursos, no como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con cuantización mixta GPTQ |
| Parametros totales | 27 167 766 528 |
| Parametros activos | ~3 mil millones (A3B) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-30B-A3B-Instruct-2507; no especificada en la información) |
| Tipos de cuantizacion | Mixta: expertos a 4 bits (90 % del tráfico kk+ru) y 3 bits (resto), atención a 8 bits, embeddings y normas a 16 bits; GPTQ group size 128 |
| Idiomas soportados | kk (kazajo), ru (ruso), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano en disco | 15,24 GB |
| Modelo base | Qwen/Qwen3-30B-A3B-Instruct-2507 |
| Herramienta de cuantizacion | LinguaSqueeze (antes LinguaPrune), github.com/s0nakh/linguasqueeze |
| Fecha de creacion | 2026-11-12 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Instruct-2507, un transformer de mezcla de expertos con 27,17 mil millones de parámetros totales y unos 3 mil millones activos por token. Sobre esa base, LinguaSqueeze realiza un perfilado del enrutador capa por capa para medir qué expertos reciben el tráfico de kazajo y ruso. En cada capa, los expertos que acumulan el 90 % de ese tráfico se mantienen a 4 bits y el resto se reduce a 3 bits, logrando una media efectiva cercana a 4/3 bits por peso de experto.

La calibración GPTQ (group size 128) se efectúa únicamente con los tokens de kazajo y ruso enrutados a cada experto, usando 64 artículos de Wikipedia por idioma. Las capas de atención se cuantizan a 8 bits y los embeddings y normas se dejan en 16 bits. Un control experimental con el mismo presupuesto de memoria (notebook 07c) demuestra que la selección dirigida por idioma importa: elegir aleatoriamente el mismo número de expertos a 4 bits degrada la perplejidad en kazajo entre +3,5 % y +5,0 %, y conservar los expertos menos usados la degrada un +6,3 %, frente al +1,3 % de esta asignación. El pipeline se distribuye como herramienta de línea de comandos (`pip install linguasqueeze`).

## Capacidades

- Generación de texto conversacional en kazajo, ruso e inglés, con calidad cercana al modelo de 16 bits en tareas de preguntas y respuestas, resúmenes y redacción.
- Razonamiento y conocimiento factual evaluado mediante KazMMLU (examen completo de 22 889 preguntas) y comprensión lectora multilingüe mediante Belebele.
- Capacidades heredadas del Qwen3-30B-A3B-Instruct-2507 original (código, matemáticas, tool calling, agentes), aunque no se han validado específicamente en esta cuantización según la información disponible.
- Soporte multilingüe limitado a kk, ru y en; el resto de idiomas del modelo base no está evaluado ni garantizado.
- No se documenta modo thinking, visión ni audio en esta ficha.

## Casos de uso

- Atención al cliente en kazajo y ruso: el modelo puede gestionar conversaciones multi-turno en ambos idiomas sobre una GPU de 24 GB, sustituyendo al original de 61 GB que no cabe en hardware de gama media.
- Generación de resúmenes y borradores en kazajo: adecuado para redactar informes, correos y documentos administrativos donde el original no es desplegable por memoria.
- Preguntas y respuestas sobre dominio kazajo: con una caída de precisión de solo 1,7 puntos en KazMMLU (60,4 % frente a 62,1 %), sirve para asistentes de consulta factual en servidores modestos.
- Investigación en compresión de modelos: como referencia reproducible con puntuaciones por pregunta y comparación directa contra GGUF (IQ4_XS, UD-Q3_K_XL) en el mismo examen.
- Baseline para cuantización de lenguas de bajos recursos: punto de partida para quien comprima otros MoE a kazajo, ruso u otros idiomas minoritarios.
- Despliegue en entornos con dos T4 de 15 GB: el autor lo ejecutó en dos T4; útil para laboratorios con GPUs antiguas y presupuesto limitado.
- Evaluación comparativa de runtimes: permite contrastar PyTorch frente a llama.cpp, ya que los GGUF equivalentes se puntuaron en llama.cpp y este modelo en PyTorch.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el archivo escrito (no simulación). La perplejidad se mide sobre pasajes paralelos de Belebele (150 por idioma); menor es mejor.

| Metrica | Original (16-bit) | Este modelo |
|---|---|---|
| Tamano en disco | 61,1 GB | 15,24 GB (4,0x) |
| Perplejidad, kazajo / ruso / inglés | — | +1,3 % / +0,4 % / +3,2 % |
| KazMMLU (22 889 preguntas), kk / ru (accuracy) | 62,1 % / 70,9 % | 60,4 % / 69,3 % |
| Belebele, kk / ru / en (accuracy) | 77,3 % / 92,7 % / 92,7 % | 78,7 % / 91,3 % / 93,3 % |

Comparación con GGUF populares del mismo modelo, puntuados en llama.cpp, con perplejidad relativa al 16-bit:

| Archivo | Tamano | Kazajo | Ruso | Inglés |
|---|---|---|---|---|
| IQ4_XS | 16,38 GB | +4,3 % | +3,6 % | +6,5 % |
| Este modelo | 15,24 GB | +1,3 % | +0,4 % | +3,2 % |
| UD-Q3_K_XL | 13,83 GB | +5,7 % | +3,0 % | +5,7 % |

El autor advierte que los GGUF se puntuaron en llama.cpp y este modelo en PyTorch, y que el control Q6_K ya añade +0,6–0,8 % en llama.cpp, por lo que parte de la diferencia proviene del runtime y no de la cuantización.

## Requisitos de hardware

- VRAM estimada: 15,24 GB de pesos; con overhead de activaciones y caché KV, el autor indica que cabe en una GPU de 24 GB.
- GPUs recomendadas: RTX 3090/4090 (24 GB) para una sola tarjeta; el autor lo probó en dos T4 de 15 GB y señala que las ejecuciones en una sola tarjeta no están testeadas.
- Cabe en GPU de consumo de 24 GB; no se documenta su funcionamiento en tarjetas de 16 GB o menos.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints según los tags. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos safetensors.
- Latencia y throughput: el autor califica el único runtime medido como lento (véase limitaciones); no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad kk (perplejidad) | Tamano | Licencia |
|---|---|---|---|---|---|
| Este modelo (GPTQ 4/3-bit) | 27,17 B totales / ~3 B activos | no disponible | +1,3 % | 15,24 GB | apache-2.0 |
| Qwen3-30B-A3B-Instruct-2507 IQ4_XS (GGUF) | 27,17 B totales / ~3 B activos | no disponible | +4,3 % | 16,38 GB | apache-2.0 |
| Qwen3-30B-A3B-Instruct-2507 UD-Q3_K_XL (GGUF) | 27,17 B totales / ~3 B activos | no disponible | +5,7 % | 13,83 GB | apache-2.0 |
| Qwen3-30B-A3B-Instruct-2507 (16-bit) | 27,17 B totales / ~3 B activos | no disponible | referencia | 61,1 GB | apache-2.0 |

No se dispone de comparación con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Estado de vista previa de investigación: el autor lo etiqueta explícitamente como "research preview" y "not yet for production".
- El único runtime medido es lento y las ejecuciones en una sola tarjeta no están testeadas; solo se validó en dos T4 de 15 GB.
- La cuantización está optimizada para kazajo y ruso; el inglés sufre una degradación de perplejidad del +3,2 %, mayor que en los otros dos idiomas.
- Los idiomas distintos de kk, ru y en no están evaluados ni garantizados.
- Riesgo de alucinación inherente al modelo base Qwen3-30B-A3B-Instruct-2507, no cuantificado en esta ficha.
- Sesgos: no documentados por el autor; se heredan los del modelo base.
- La comparación con GGUF mezcla runtimes (llama.cpp frente a PyTorch), lo que introduce incertidumbre en las diferencias reportadas.
- Licencia apache-2.0, que permite uso comercial, pero el estado de investigación desaconseja despliegues en producción sin validación adicional.
- No se especifica la longitud de contexto efectiva tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/s0nakh/Qwen3-30B-A3B-Instruct-2507-kk-ru-GPTQ-4-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio LinguaSqueeze: https://github.com/s0nakh/linguasqueeze
- Notebook de control de asignación (07c): https://github.com/s0nakh/linguasqueeze/blob/main/notebooks/07c_allocation_control.py
- Hermano de 4 bits: https://huggingface.co/s0nakh/Qwen3-30B-A3B-Instruct-2507-kk-ru-GPTQ-4bit
- DataRigLab: https://datariglab.kz
- Papers referenciados en los tags: arxiv:2505.09388, arxiv:2210.17323, arxiv:2308.16884, arxiv:2601.18306, arxiv:2611.07654 (títulos no disponibles en la información)
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
