# PiotrSty/HIP-polish-morphbpe-32k

## Resumen

HIP-polish-morphbpe-32k es un tokenizador BPE a nivel de byte (byte-level BPE) para polaco con un vocabulario de 32.000 tokens, desarrollado por PiotrSty. Su particularidad es que aplica la variante MorphBPE: durante el entrenamiento nunca se contabilizan las fusiones que cruzan una frontera de morfema, de modo que las reglas de merge aprendidas respetan en mayor medida la estructura morfológica del polaco. Las fronteras se obtuvieron de la segmentación UD Polish-PDB (preceding_part/stem/following_part) para formas conocidas y de Morfessor Baseline para el resto.

El modelo se entrenó sobre 350 millones de caracteres procedentes de 11 corpus polacos de PiotrSty, junto con un diccionario de segmentación que cubre 816.882 tipos de palabra. En inferencia se usa como un BPE byte-level estándar, sin segmentador ni coste adicional en tiempo de ejecución, siguiendo el planteamiento del artículo MorphBPE (Asgari et al., ACL Findings 2026).

Es relevante ahora porque permite evaluar empíricamente si las restricciones de merge conscientes de la morfología mejoran la alineación con las fronteras morfológicas del polaco. Frente a un BPE vanilla de 32k entrenado con el mismo corpus y el mismo pre-tokenizador, aumenta el recall de MorphScore de 0,158 a 0,253 (+60% relativo), a costa de un aumento del 11% en fertility (2,1038 frente a 1,8937).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con restricciones de merge conscientes de morfología (MorphBPE) |
| Parametros totales | No disponible (tokenizador, no modelo de lenguaje; vocabulario de 32.000 tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo que lo use; el tokenizador no impone límite) |
| Tipos de cuantizacion | No aplica (tokenizador; no tiene pesos cuantificables) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`); sin ficheros safetensors ni GGUF |

## Arquitectura y entrenamiento

Tokenizador byte-level BPE con alfabeto de 256 bytes, `byte_fallback` y codificación sin pérdida (lossless). El vocabulario final es de 32.000 tokens. El pre-tokenizador combina un marcador de frontera de morfema (U+E000) para el split inicial con el patrón ByteLevel de GPT-2. La innovación clave del entrenamiento es que las fusiones candidatas que cruzan una frontera de morfema no se cuentan al calcular los merges, de manera que las reglas aprendidas evitan unir piezas morfológicas distintas. Las fronteras se derivan de UD Polish-PDB (campos preceding_part, stem y following_part) para las formas presentes en el diccionario y de Morfessor Baseline para el resto.

Los datos de entrenamiento son 350 millones de caracteres procedentes de 11 corpus polacos del autor, complementados con el diccionario de segmentación de 816.882 tipos de palabra. En inferencia no hay segmentador ni coste extra: el tokenizador se comporta como un BPE byte-level estándar, exactamente como describe el artículo MorphBPE (Asgari et al., ACL Findings 2026). El autor no documenta el uso de RLHF/DPO (no aplica a un tokenizador ni se ofrece) ni el detalle de la composición exacta de los 11 corpus más allá de su carácter abierto.

## Capacidades

- Segmentación y decodificación lossless de texto polaco con `byte_fallback`.
- Alineación mejorada con fronteras de morfema respecto a un BPE vanilla equivalente (recall de MorphScore 0,253 frente a 0,158).
- Compresión razonable: fertility de 2,1038 tokens/palabra, 3,51 caracteres/token y 3,71 bytes/token sobre Wikipedia en polaco.
- Compatibilidad directa con la librería `tokenizers` de Hugging Face mediante `Tokenizer.from_file`.
- Uso independiente del pipeline de inferencia: no requiere segmentador externo en tiempo de ejecución.
- No incluye tool calling, agentes, capacidades multimodales, visión, audio ni modo de razonamiento: es un tokenizador, no un modelo generativo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en polaco: el tokenizador reduce la fragmentación de morfemas y puede usarse como vocabulario base en pretraining o fine-tuning de modelos específicos para polaco.
- Sistemas de análisis morfológico: al alinear merges con fronteras de morfema, facilita pipelines downstream de POS tagging o lematización que necesitan segmentar palabras en unidades morfológicas.
- Búsqueda y recuperación léxica en polaco: un vocabulario que respeta prefijos y sufijos productivos mejora la consistencia de la tokenización entre formas de una misma familia léxica.
- Evaluación de tokenizadores: sirve como referencia experimental para comparar aproximaciones MorphBPE, Unigram y SuperBPE con el mismo corpus y vocabulario de 32k.
- Sistemas de moderación o filtrado léxico: la tokenización estabilizada de raíces y flexiones permite construir listas de términos por morfema en lugar de por forma exacta.
- Ajuste de ventanas de contexto en deployment: conocer la fertility real (2,1038 tokens/palabra) permite dimensionar presupuestos de contexto en aplicaciones con texto polaco.

## Benchmarks y rendimiento

Compresión (fertility, tokens/palabra; menor es mejor). Evaluado en `eval_pl_wiki.txt`: 8.018.068 caracteres y 1.085.412 palabras de `wikimedia/wikipedia` 20231101.pl.

| Tokenizador | Vocab | Fertility | Chars/token | Bytes/token |
|---|---:|---:|---:|---:|
| **HIP-polish-morphbpe-32k** | 32.000 | 2,1038 | 3,51 | 3,71 |
| Control BPE vanilla 32k | 32.000 | 1,8937 | 3,90 | 4,12 |
| HIP-polish-superbpe-32k | 32.750 | 1,8410 | 4,01 | 4,24 |
| HIP-polish-unigram-32k | 32.000 | 2,0064 | 3,68 | 3,89 |
| HIP-polish-superbpe-64k | 63.982 | 1,6204 | 4,56 | 4,82 |
| HIP-polish-unigram-64k | 64.000 | 1,7865 | 4,14 | 4,37 |
| o200k (GPT-4o) | 200.019 | 2,4190 | 3,05 | 3,23 |

MorphScore Polish (n = 10.916, MorphScore v2 con `freq_scale=True` y `exclude_single_tok=False`, datos de `catherinearnett/morphscore`, UD Polish-PDB).

| Tokenizador | Recall ↑ | Precision ↑ | Tokens/char medio |
|---|---:|---:|---:|
| allegro/plt5-base | 0,862 | 0,723 | 0,246 |
| HIP-polish-unigram-64k | 0,803 | 0,677 | 0,260 |
| HIP-polish-unigram-32k | 0,763 | 0,594 | 0,311 |
| allegro/herbert-base-cased | 0,703 | 0,693 | 0,226 |
| HIP-polish-superbpe-256k | 0,353 | 0,264 | 0,287 |
| Qwen3 (151k) | 0,360 | 0,146 | 0,415 |
| o200k (GPT-4o) | 0,300 | 0,136 | 0,384 |
| HIP-polish-superbpe-32k | 0,275 | 0,120 | 0,377 |
| **HIP-polish-morphbpe-32k** | 0,253 | 0,136 | 0,345 |
| Control BPE vanilla 32k | 0,158 | 0,118 | 0,340 |

Comparación emparejada (mismo corpus, mismo pre-tokenizador, mismo vocabulario de 32k):

| Tokenizador | Recall | Precision | TCR |
|---|---:|---:|---:|
| **HIP-polish-morphbpe-32k** | **0,253** | 0,136 | 0,345 |
| Control BPE vanilla 32k | 0,158 | 0,118 | 0,340 |

## Requisitos de hardware

- VRAM: no aplica. Es un tokenizador; el uso de memoria es de unos pocos MB para cargar `tokenizer.json`.
- GPU recomendadas: ninguna; funciona en CPU sin requisitos específicos.
- Cabe en cualquier equipo, incluidos portátiles modestos y entornos de contenedor sin GPU.
- Despliegue: librería `tokenizers` (Python/Rust) de Hugging Face; integrable en cualquier middleware que consuma `tokenizer.json` (transformers, vLLM, TGI, llama.cpp siempre que el fichero sea compatible con la infraestructura). No requiere vLLM ni Ollama para su carga.
- Latencia y throughput: no disponibles en la información proporcionada; el coste de inferencia es el de un BPE byte-level estándar, sin segmentador adicional.

## Comparativa con modelos similares

| Tokenizador | Vocab | Fertility (wiki pl) | MorphScore recall | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| HIP-polish-morphbpe-32k | 32.000 | 2,1038 | 0,253 | Apache 2.0 | HF (0 descargas, 0 likes) |
| HIP-polish-unigram-32k | 32.000 | 2,0064 | 0,763 | No disponible en la información | HF (mismo autor) |
| HIP-polish-superbpe-32k | 32.750 | 1,8410 | 0,275 | No disponible en la información | HF (mismo autor) |
| o200k (GPT-4o) | 200.019 | 2,4190 | 0,300 | No disponible | Tokenizador comercial de OpenAI |
| Qwen3 (151k) | ~151.000 | No disponible | 0,360 | No disponible | Citado en el benchmark MorphScore |

## Limitaciones y advertencias

- El recall y la precision de MorphScore son considerablemente inferiores a los de tokenizadores Unigram (0,763 / 0,594) y del nativo `allegro/plt5-base` (0,862 / 0,723); las reglas de merge byte-level se generalizan cruzando fronteras en inferencia.
- La fertility empeora un 11% respecto al BPE vanilla emparejado: el tokenizador no está optimizado para compresión.
- Solo está entrenado y validado para polaco (pl); no hay datos para otros idiomas.
- Riesgo de alucinación: no aplica al tokenizador, pero sí a cualquier modelo que lo use, que debe evaluarse aparte.
- Sesgos: el corpus procede de 11 corpus abiertos del autor, cuya composición detallada no se documenta; puede haber sesgos de dominio en los textos de origen.
- Licencia Apache 2.0 en `LICENSE`; los datos de entrenamiento conservan sus propias licencias y atribuciones en `NOTICE`. El tokenizador contiene estadísticas aprendidas (pesos de merge), no texto fuente reproducido.
- No hay pipeline declarado ni descargas/likes registrados; el proyecto se presenta como experimento de comparación más que como artefacto productivo consolidado.
- La información de entrenamiento no detalla número exacto de pasos de pre-tokenización, composición por fuente de los corpus ni validación externa de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-polish-morphbpe-32k
- Sitio de Fabryka AI (agradecimientos en la model card): https://fabryka.ai/
- Artículo MorphBPE (Asgari et al., ACL Findings 2026): referenciado en la model card sin URL directa
- MorphScore: dataset `catherinearnett/morphscore` en Hugging Face (referenciado sin URL directa)
- UD Polish-PDB: referenciado en la model card sin URL directa
- `wikimedia/wikipedia` (20231101.pl): dataset de evaluación referenciado sin URL directa
