# Wolkyen/Pluto-Decide

## Resumen

Pluto Decide es un modelo de clasificación y toma de decisiones desarrollado por Wolkyen, un fine-tune del modelo base LiquidAI/LFM3-1.7B de Liquid AI. Con 1.728.801.536 parámetros totales (aproximadamente 1,73 mil millones), el modelo está diseñado específicamente para tareas de decisión estructurada: elegir entre 2 y 5 opciones, emitir una probabilidad booleana o asignar una puntuación en una escala ordenada de 2 a 5 niveles. Su enfoque es el protocolo `pplx-decider`, que estructura las entradas con campos `State:`, `Question:` y `Options:` (etiquetadas de A a E) y permite leer probabilidades calibradas directamente de los logits del siguiente token en una sola pasada.

El modelo se distribuye en formato BF16 Safetensors (3,46 GB) con la plantilla ChatML embebida, un system prompt específico y un archivo `decision_config.json` que define los códigos de respuesta en los token IDs 41 a 45 y una temperatura de calibración de 2,27. Además, el autor publica dos repositorios complementarios de cuantizaciones GGUF (principal y Flash) que cubren desde BF16 hasta IQ1_M, lo que permite desplegarlo en hardware muy limitado.

La relevancia de Pluto Decide reside en su especialización: en lugar de ser un modelo generativo de propósito general, está optimizado para una tarea concreta de clasificación con salida calibrada y determinista, con un rendimiento medido del 87,65 % de precisión global en decisiones de 2 a 5 opciones y una invariancia al orden de las opciones del 94,80 %. Está disponible únicamente en inglés y bajo licencia LFM1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de LiquidAI/LFM3-1.7B, clase `Lfm3ForCausalLM`) |
| Parametros totales | 1.728.801.536 (aproximadamente 1,73 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (Safetensors), BF16, F16, Q8_0, Q4_K_M, Q4_0, NVFP4, IQ3_M, IQ3_XS (GGUF principal); Flash_IQ3_XS, Flash_IQ2_XS, Flash_IQ1_M (GGUF Flash) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | Safetensors (BF16) y GGUF (múltiples cuantizaciones) |

## Arquitectura y entrenamiento

Pluto Decide es un fine-tune del modelo LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,73 mil millones de parámetros. El checkpoint se distribuye como `Lfm3ForCausalLM` en BF16 Safetensors, con la plantilla ChatML embebida (`chat_template.jinja`) configurada con `enable_thinking=False` por defecto (etiquetas think desactivadas) y un system prompt de decisión integrado. El modelo incorpora un archivo `decision_config.json` que define los códigos de respuesta A–E en los token IDs 41–45 y una temperatura de lectura calibrada de 2,27, junto con una `generation_config.json` con valores deterministas por defecto.

La innovación principal es el protocolo `pplx-decider`: las entradas se estructuran con los campos `State:`, `Question:` y `Options:` (etiquetadas de A a E), y el modelo soporta tres tipos de tarea: `choice` (2 a 5 opciones), `noul` (probabilidad booleana) y `score` (2 a 5 niveles ordenados). La lectura de la decisión se realiza en una sola pasada forward, leyendo probabilidades calibradas directamente de los logits del siguiente token sobre los códigos de opción activos, o bien generando una única letra de respuesta determinista (`max_new_tokens=1`, `do_sample=False`). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada entre 2 y 5 opciones (tarea `choice`), con salida de letra única o distribución de probabilidad calibrada.
- Emisión de probabilidad booleana (tarea `noul`) para decisiones binarias.
- Asignación de puntuación en escala ordenada de 2 a 5 niveles (tarea `score`).
- Lectura de probabilidades calibradas en una sola pasada forward sobre los logits de los códigos A–E.
- Generación determinista de una única letra de respuesta (`max_new_tokens=1`, `do_sample=False`).
- Cumplimiento de formato del vocabulario completo del 100 % en modo greedy sin enmascaramiento de logits.
- Invariancia al orden de las opciones (simetría del 94,80 %).
- Soporte del protocolo `pplx-decider` con prompts estructurados `State:` / `Question:` / `Options:`.
- Capacidades multilingües: únicamente inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutamiento de decisiones en pipelines: usar la tarea `choice` para seleccionar entre 2 y 5 rutas o acciones posibles en un flujo automatizado, leyendo la letra ganadora de forma determinista con una sola pasada.
- Moderación y clasificación binaria: emplear la tarea `noul` para obtener una probabilidad calibrada de que un contenido cumpla o no un criterio, integrándola como señal numérica en un sistema de filtrado.
- Puntuación de calidad o relevancia: usar la tarea `score` para asignar niveles ordenados de 2 a 5 a documentos, respuestas o resultados de búsqueda, aprovechando la calibración de la temperatura de lectura.
- Clasificación temática de textos: el modelo muestra un 95–100 % de acierto en clasificación de tema (dbpedia_14) en los benchmarks publicados, por lo que es adecuado para etiquetar documentos por categoría.
- Respuesta a preguntas de opción múltiple: con precisión medida del 80–85 % en CommonsenseQA y ARC-Challenge, puede usarse para resolver ítems de test con opciones A–E en una sola pasada.
- Toma de decisiones de bajo coste en el borde: las cuantizaciones Flash (0,49–0,76 GB, aproximadamente 0,9–1,1 GB de VRAM/RAM) permiten desplegar el modelo en dispositivos con recursos muy limitados para decisiones simples.
- Evaluación A/B o selección de variantes: la invariancia al orden del 94,80 % permite presentar opciones en cualquier orden sin sesgar la decisión, útil para comparar alternativas de contenido.

## Benchmarks y rendimiento

Evaluación de decisión en BF16 Safetensors (2–5 opciones):

| Métrica | Resultado medido |
|---|---|
| Precisión global 2–5 opciones | 87,65 % |
| Invariancia al orden de opciones (simetría) | 94,80 % |
| Desviación absoluta media en empate a 2 opciones (`\|P(A) - 0.50\|`) | 0,0069 (máximo 0,0412) |
| Cumplimiento de formato del vocabulario completo (greedy, sin enmascaramiento) | 100,00 % |

Benchmark multi-tema de 120 preguntas (3 temas × 4 recuentos de opciones × 10 preguntas; datasets `tau/commonsense_qa` validation, `allenai/ai2_arc` ARC-Challenge test y `fancyzhx/dbpedia_14` test):

| Variante | Global (120) | Commonsense (40) | Science QA (40) | Clasificación temática (40) | 2 / 3 / 4 / 5 opciones (%) | RTX 3060 `pp512` (tok/s) | RTX 3060 `tg128` (tok/s) |
|---|---|---|---|---|---|---|---|
| BF16 Safetensors | 85,00 % | 80,00 % | 80,00 % | 95,00 % | 80,0 / 86,7 / 83,3 / 90,0 | — | — |
| BF16 GGUF | 83,33 % | 75,00 % | 80,00 % | 95,00 % | 76,7 / 86,7 / 83,3 / 86,7 | 5858,30 | 89,49 |
| F16 GGUF | 82,50 % | 75,00 % | 80,00 % | 92,50 % | 73,3 / 86,7 / 83,3 / 86,7 | 8159,21 | 90,06 |
| Q8_0 GGUF | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,3 / 90,0 / 80,0 / 86,7 | 9070,97 | 153,96 |
| Q4_K_M GGUF | 87,50 % | 77,50 % | 85,00 % | 100,00 % | 93,3 / 93,3 / 80,0 / 83,3 | 8271,76 | 222,59 |
| Q4_0 GGUF | 87,50 % | 80,00 % | 82,50 % | 100,00 % | 96,7 / 90,0 / 80,0 / 83,3 | 8518,36 | 241,67 |
| NVFP4 GGUF | 80,00 % | 75,00 % | 72,50 % | 92,50 % | 73,3 / 83,3 / 80,0 / 83,3 | 6425,91 | 157,81 |
| IQ3_M GGUF | 87,50 % | 85,00 % | 77,50 % | 100,00 % | 93,3 / 93,3 / 86,7 / 76,7 | 7959,34 | 202,70 |
| IQ3_XS GGUF | 89,17 % | 87,50 % | 80,00 % | 100,00 % | 96,7 / 93,3 / 86,7 / 80,0 | 8093,95 | 204,35 |
| Flash_IQ3_XS GGUF | 87,50 % | 87,50 % | 75,00 % | 100,00 % | 96,7 / 93,3 / 86,7 / 73,3 | 8181,23 | 212,72 |
| Flash_IQ2_XS GGUF | 76,67 % | 67,50 % | 62,50 % | 100,00 % | 83,3 / 76,7 / 83,3 / 63,3 | 6961,58 | 200,67 |
| Flash_IQ1_M GGUF | 59,17 % | 55,00 % | 37,50 % | 85,00 % | 66,7 / 66,7 / 56,7 / 46,7 | 6902,32 | 237,75 |

Las velocidades se midieron en una NVIDIA GeForce RTX 3060 (12 GB VRAM) con `llama-bench -p 512,128 -n 128,32 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -r 3`. Las GGUFs con imatrix se evaluaron sobre el sorteo inicial de 120 preguntas; BF16 Safetensors, BF16 GGUF, F16 GGUF y NVFP4 GGUF sobre el sorteo extendido de 120 preguntas.

## Requisitos de hardware

- VRAM/RAM mínima para BF16 Safetensors: aproximadamente 4,0 GB (archivo de 3,46 GB más unos 0,5 GB de caché KV y buffers de runtime).
- VRAM/RAM para GGUFs principales (BF16, F16, NVFP4, Q8_0–IQ3_XS): entre aproximadamente 1,2 GB y 4,0 GB según cuantización (archivos de 0,83 GB a 3,47 GB).
- VRAM/RAM para Flash GGUFs (IQ3_XS–IQ1_M): entre aproximadamente 0,9 GB y 1,1 GB (archivos de 0,49 GB a 0,76 GB).
- Cabe en GPUs de consumo: sí, incluso en tarjetas con 4 GB o menos usando cuantizaciones Flash; las mediciones publicadas usan una RTX 3060 de 12 GB.
- GPUs recomendadas: RTX 3060 (medida en los benchmarks), así como cualquier GPU consumer con al menos 4 GB para BF16 o 1 GB para las Flash GGUFs; para mayor throughput, A100 o H100 no están documentadas en la información disponible.
- Opciones de despliegue: transformers (Safetensors) y llama.cpp/GGUF (las velocidades publicadas se obtuvieron con `llama-bench`). No se documentan vLLM, TGI ni Ollama en la información disponible.
- Throughput medido en RTX 3060: prefill `pp512` entre 5.858 y 9.071 tok/s según variante; generación `tg128` entre 89 y 242 tok/s. La latencia real de decisión es muy baja al requerir una sola pasada y `max_new_tokens=1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pluto Decide (Wolkyen) | 1,73 mil millones | No disponible | Clasificación/decisión 2–5 opciones, `pplx-decider` | LFM1.0 | Hugging Face (Safetensors y GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,73 mil millones | No disponible | Generación de texto de propósito general | LFM1.0 | Hugging Face |
| Alternativas de clasificación de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables de la misma categoría, por lo que no es posible una comparación cuantitativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Está especializado en decisiones estructuradas con el protocolo `pplx-decider`; no es un modelo generativo de propósito general y su uso fuera de ese formato puede degradar los resultados.
- La calibración de probabilidades depende de la temperatura de lectura configurada (2,27) y de los token IDs 41–45; modificarlos sin recalibrar invalida la lectura de probabilidades.
- Las cuantizaciones más agresivas pierden precisión de forma notable: Flash_IQ1_M cae al 59,17 % global y al 37,50 % en Science QA, por lo que no es recomendable para tareas exigentes.
- Riesgo de alucinación y de sesgo inherente al modelo base LFM3-1.7B; no se documentan evaluaciones de sesgo específicas.
- La licencia LFM1.0 es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en producción.
- No se documenta la longitud de contexto soportada, lo que impide garantizar entradas largas en producción.
- El número de descargas (37) y de likes (1) es muy bajo, lo que sugiere poca validación comunitaria independiente.
- El modelo se distribuye con `custom_code` y requiere confiar en el código remoto del repositorio al cargarlo con transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wolkyen/Pluto-Decide
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUFs principales: https://huggingface.co/Wolkyen/Pluto-Decide-GGUF
- GGUFs Flash: https://huggingface.co/Wolkyen/Pluto-Decide-Flash-GGUF
- Sitio del autor: https://wolkyen.com
