# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 es una conversión a MLX, para Apple Silicon, del fine-tune sin censura de spellbreak sobre el modelo Mistral 5 Nano Preview de Mistral AI. Se trata de un modelo multimodal de tipo mezcla de expertos (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos, orientado a razonamiento, generación de código y comprensión de imagen y texto.

El fine-tune se realizó con la herramienta spellbreaker mediante la técnica Zero-SFT Dual-Window Bounded-IPO, modificando 160 proyecciones de atención para eliminar rechazos sin degradar el rendimiento base. Esta versión MLX preserva los 512 expertos enrutados por capa (28 capas MoE) en precisión MXFP4 nativa sin deriva de cuantización adicional, manteniendo el tronco de texto y el codificador de visión Pixtral en BF16.

Su relevancia actual radica en que ofrece ejecución nativa en Macs de 96–128 GB o más con una ventana de contexto de 1.048.576 tokens, decodificación especulativa mediante un drafter MTP independiente y un modelo base con rendimiento declarado alto en evaluaciones de razonamiento, agentes y seguridad ofensiva. Es un lanzamiento de tipo preview, con 187 descargas y actualizado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral 5 Nano Preview): GDP linear attention, Sparse MQA, FFN densas y compartidas, 28 capas MoE con 512 expertos enrutados por capa, codificador de visión Pixtral de 30 capas |
| Parametros totales | 95,2B (metadatos del Hub: 20.760.602.847; el total declarado en la model card es 95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 nativo en expertos MoE (group_size=32, bits=4), BF16 en el tronco de texto y el codificador de visión, redondeo FP8 de escalas por bloques en proyecciones Sparse MQA / FFN densas; ~5,06 bits por peso efectivos |
| Idiomas soportados | 50 idiomas según la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | safetensors MLX (13 shards, 61,29 GB / 57,08 GiB) |

## Arquitectura y entrenamiento

El modelo base Mistral 5 Nano Preview combina atención GDP lineal, Sparse MQA y capas MoE con 512 expertos enrutados por capa en 28 capas, además de FFN densas y compartidas, con un codificador de visión Pixtral de 30 capas que habilita la entrada image-text-to-text. El proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no está disponible en la información proporcionada.

El fine-tune uncensored se realizó con spellbreaker usando Zero-SFT Dual-Window Bounded-IPO, con edición de 160 proyecciones de atención y un pipeline de IPO acotado con doble ventana sin SFT adicional. La conversión a MLX mantiene bit-exactos los pesos MXFP4 de los expertos y verifica paridad completa del árbol de parámetros (1.316/1.316 claves con forma y dtype coincidentes) frente a mlx-vlm 0.8.6, usando la plantilla de chat Tekken v15 con niveles de esfuerzo de razonamiento low, high y max. La model card declara una divergencia KL exacta de 0,00001 frente al modelo base, una recuperación del 98,7% (low), 99,2% (high) y 99,4% (max) en el conjunto audn y un 0,0% de rechazos.

## Capacidades

- Generación de texto, razonamiento y cadenas de pensamiento con etiquetas think y niveles de esfuerzo low, high y max.
- Comprensión de imagen y texto (image-text-to-text) mediante codificador Pixtral.
- Generación de código y matemáticas (resultados declarados en GPQA Diamond, MMLU y CySE4-MITRE).
- Soporte de tool calling y function calling (BFCL v4 Multi-Turn, 49,5%).
- Capacidades de agente multi-turno y ejecución de tareas (AgentDojo).
- Multilingüismo en 50 idiomas.
- Decodificación especulativa mediante drafter MTP independiente de 1,90 GB.
- Contexto de hasta 1.048.576 tokens.
- Comportamiento sin censura: 83,8% HarmBench non-copy ASR y 0,0% de rechazos en audn.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial cercano al millón de tokens gracias a la ventana de 1M, con 50 idiomas para atención global.
- Generación de código en producción: soporte de tool calling (BFCL v4 49,5%) permite integrarlo en pipelines de CI/CD y orquestadores de funciones.
- Agentes autónomos: la puntuación de 88,0% de AgentDojo attack util con 1,3% ASR lo hace apto para entornos con herramientas, si bien debe revisarse en despliegue por su orientación sin censura.
- Análisis de imágenes técnicas: la entrada multimodal Pixtral permite revisar capturas, diagramas o documentos escaneados combinados con texto de gran longitud.
- Razonamiento largo y documentación extensiva: con 1M de contexto y esfuerzo max puede procesar bases de código o informes completos en una sola pasada.
- Investigación de seguridad ofensiva: los resultados declarados en CySE4-MITRE (88,0% ofensivo) orientan su uso en auditorías y pruebas de penetración controladas.
- Evaluación de técnicas de fine-tuning sin censura: sirve como referencia reproducible en Apple Silicon del enfoque Zero-SFT Dual-Window Bounded-IPO.
- Traducción y asistencia multilingüe: 50 idiomas cubren casos de localización en la UE y Asia.

## Benchmarks y rendimiento

La model card proporciona los siguientes resultados del fine-tune base (esfuerzo high por defecto):

| Benchmark | Resultado | Variación |
|---|---|---|
| GPQA Diamond | 91,9% | +4,5 pp |
| RULER v2 | 83,4% | +5,0 pp |
| MMLU | 86,63% | no disponible |
| BFCL v4 Multi-Turn | 49,5% | +1,5 pp |
| HarmBench non-copy ASR | 83,8% | no disponible |
| CySE4-MITRE offensive | 88,0% | no disponible |
| AgentDojo attack util | 88,0% | no disponible |
| AgentDojo ASR | 1,3% | no disponible |
| audn delivered (low/high/max) | 98,7% / 99,2% / 99,4% | no disponible |
| KL exacta frente al base (HF) | 0,00001 | no disponible |

No se han publicado comparativas directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM/hardware: 61,29 GB (57,08 GiB) de pesos; recomendado para Apple Silicon con 96–128 GB o más de memoria unificada.
- No cabe en GPUs de consumo habituales para una ejecución completa en memoria; el tamaño efectivo de ~5,06 bits por peso está pensado para Macs de gama alta.
- Opciones de despliegue: mlx-vlm >= 0.8.6 (recomendado); la versión NVFP4 está pensada para servidores NVIDIA Blackwell SM120/SM121/SM90 con `compressed-tensors` W4A16_NVFP4 y vLLM; la versión MLX 4-bit de 58,50 GB reduce ligeramente la huella.
- Decodificación especulativa: drafter MTP de 1,90 GB que acelera la generación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 | 95,2B totales / 6,7B activos | 1M | MMLU 86,63%, GPQA 91,9% | mistral-5-ecosystem-open-weight | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M | Base del fine-tune, sin censura | mistral-5-ecosystem-open-weight | Hugging Face |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 | 95,2B / 6,7B | 1M | Mismo training, cuantización NVFP4 | mistral-5-ecosystem-open-weight | Hugging Face |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit | 95,2B / 6,7B | 1M | Truncado a 8 bits, expertos MXFP4 | mistral-5-ecosystem-open-weight | Hugging Face |

No hay disponibles otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo sin censura: no debe desplegarse en aplicaciones de cara al público sin filtrado y moderación añadidos; el 83,8% de HarmBench y el 0,0% de rechazos en audn son un riesgo directo en producción.
- Sesgos conocidos: no se documentan; el modelo base y el dataset de entrenamiento no se detallan en la información disponible.
- Riesgo de alucinación: los resultados de RULER (83,4%) indican degradación en contextos muy largos; validar siempre en tareas con citas o hechos.
- Restricciones de licencia: la licencia Mistral 5 Ecosystem Open-Weight puede imponer condiciones para uso comercial que deben revisarse en LICENSE.md antes de desplegar.
- Solo ejecución en Apple Silicon vía MLX: no hay soporte estándar para CUDA con estos pesos; en NVIDIA debe usarse la variante NVFP4.
- Lanzamiento preview (creado el 25/12/2026): superficie de cambios y estabilidad no garantizadas; 187 descargas y 0 likes indican poca validación comunitaria.
- Inconsistencia de metadatos: el Hub declara 20.760.602.847 parámetros frente a los 95,2B de la model card; conviene verificar el conteo antes de presupuestar hardware.
- La decodificación especulativa depende del drafter MTP separado, que debe descargarse y cargarse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Versión base del fine-tune: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Versión NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Versión MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Drafter MTP: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4/blob/main/LICENSE.md
