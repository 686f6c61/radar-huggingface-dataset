# Usman-Javaid1234/qwen2.5-0.5b-urdu-sft-only

## Resumen
`Usman-Javaid1234/qwen2.5-0.5b-urdu-sft-only` es un modelo de lenguaje de 0,5B parámetros derivado de `Qwen/Qwen2.5-0.5B` mediante ajuste supervisado (SFT) bilingüe urdu-inglés. Lo desarrollan Usman Javaid, Moneeb ur Rahman y Muhammad Hammad Irfan (NUST SEECS, CS 417) como modelo de comparación: aplica SFT directamente sobre el base, sin preentrenamiento continuado (CPT), para medir qué aporta el CPT en su línea de trabajo.

El entrenamiento usó 11.135 ejemplos de instrucciones en formato ChatML con LoRA r=32 durante 2,0 épocas, con pérdida solo sobre las respuestas y entrenando también las filas de embedding de los tokens `<|im_start|>`/`<|im_end|>`, que no están entrenadas en el base de Qwen2.5. El resultado es un modelo conversacional pequeño enfocado en calidad lingüística y fidelidad de idioma en urdu formal, no en conocimiento factual.

Es relevante ahora como referencia metodológica reproducible y de bajo coste: muestra cuánto de la mejora en urdu proviene del SFT frente al CPT, con métricas de perplejidad, chrF y jueces LLM publicadas. Su principal limitación es el tamaño (0,5B) y que parte de los datos SFT es generada o traducida automáticamente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (base Qwen2.5-0.5B), adaptado mediante LoRA r=32 |
| Parametros totales | 0,5B (según el modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur (urdu), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
Se trata de un transformer decoder-only de la familia Qwen2, heredado de `Qwen/Qwen2.5-0.5B`, con ajuste supervisado mediante LoRA de rango 32. El corpus de SFT son 11.135 ejemplos bilingües procedentes de `large-traversaal/urdu-instruct`, `CohereLabs/aya_dataset`, `csebuetnlp/xlsum` (filtrado para resúmenes fieles), `yahma/alpaca-cleaned` y `databricks/databricks-dolly-15k`, formateados en ChatML con pérdida calculada solo sobre las respuestas y 2,0 épocas. Además se entrenaron las filas de embedding de `<|im_start|>` y `<|im_end|>`, que están sin entrenar en el modelo base.

El autor etiqueta el modelo con `continual-pretraining`, pero la denominación "SFT only (no CPT)" y la descripción indican que en esta versión no se aplicó preentrenamiento continuado; forma parte de un conjunto comparativo frente a variantes `cpt_u*` (p. ej. `cpt_u75_20M`) y a la variante `sft_cpt`. No se documenta RLHF ni DPO, ni datos sobre composición específica del dataset más allá de los repositorios citados.

## Capacidades
- Generación de texto conversacional bilingüe urdu-inglés en formato ChatML.
- Pregunta-respuesta sobre contenido general (calidad limitada por el tamaño).
- Resumen de texto en urdu e inglés.
- Traducción urdu-inglés e inglés-urdu (chrF en→ur 16,82; ur→en 20,31 en el modelo sft_base).
- Coincidencia de idioma elevada: 100% de coincidencia de idioma y 0% de code-switching en respuestas en urdu según las métricas publicadas.
- Tasa de detención correcta del 93%, con una media de 55,9 tokens por respuesta.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo de razonamiento explícito.

## Casos de uso
- Investigación metodológica sobre SFT frente a CPT: este es el uso principal declarado; sirve como línea base `sft_base` para aislar el efecto del preentrenamiento continuado en urdu en el mismo tamaño de modelo.
- Experimentos de ajuste fino a bajo coste: con 0,5B parámetros y LoRA r=32 el entrenamiento es viable en una única GPU de consumo, útil para validar recetas de datos y prompts en investigación académica.
- Evaluación de fidelidad de idioma en urdu formal: la tasa del 100% de coincidencia de idioma permite estudiar control de idioma en modelos pequeños sin entrenamiento de RLHF.
- Demostraciones de traducción académica urdu↔inglés en entornos de docencia (CS 417 u otros cursos), donde su licencia Apache-2.0 y su tamaño permiten ejecución local en portátil con GPU modestas.
- Resumen de documentos formales en urdu en prototipos de investigación, siempre que se respete la licencia CC BY-NC-SA 4.0 de XL-Sum (no comercial) sobre parte de los datos.
- Pruebas de pipelines de generación de texto en `transformers` y texto de referencia para comparar con modelos mayores de Qwen2.5 en tareas urdu antes de escalar.

## Benchmarks y rendimiento
| Modelo | PPL urdu | PPL inglés | LLM-judge overall | chrF en→ur | chrF ur→en | Coincidencia idioma | Code-switching urdu | Tasa de parada |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| base | 13,86 | 14,84 | 2,42 | 8,79 | 1,83 | 75% | 27% | 62% |
| instruct | 14,83 | 15,70 | 3,00 | 14,73 | 24,35 | 78% | 43% | 92% |
| sft_base (este modelo) | 10,71 | 15,54 | 3,33 | 16,82 | 20,31 | 100% | 0% | 93% |
| sft_cpt | 6,19 | 15,66 | 3,52 | 19,27 | 24,56 | 100% | 0% | 95% |

La perplejidad en urdu del modelo baja un 22,8% respecto al base (BPB 1,273 frente a 1,412); la de inglés sube un 4,7%. En el juez, el desglose muestra `qa/ur` 2,70 (base 2,00), `summarization/ur` 2,83 (base 2,10) y `translation/ur` 3,63 (base 1,33), frente a `translation/en` 2,50. Los prompts en urdu promedian 3,06 y en inglés 3,60.

## Requisitos de hardware
- VRAM para inferencia: en fp16/bf16, aproximadamente 1,1-1,3 GB de pesos y en torno a 2-3 GB con caché KV y activaciones. Los encargados de la evaluación no proporcionan cifras medidas.
- El modelo cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso iGPU/CPU con cuantización de 4/8 bits (no se distribuyen pesos GGUF en el repo).
- Tamaño del repositorio: 1,0 GB (safetensors de transformers).
- Despliegues compatibles según etiquetas: `transformers` y `text-generation-inference` (TGI), además de `endpoints_compatible`. Para llama.cpp/Ollama habría que convertir los pesos externamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Rendimiento relativo |
|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 0,5B | no disponible | Apache-2.0 | PPL urdu 13,86; judge 2,42 |
| Este modelo (sft_base) | 0,5B | no disponible | Apache-2.0 | PPL urdu 10,71; judge 3,33 |
| sft_cpt (mismo autor) | 0,5B | no disponible | Apache-2.0 | PPL urdu 6,19; judge 3,52 |
| instruct (Qwen2.5-0.5B-Instruct) | 0,5B | no disponible | Apache-2.0 | PPL urdu 14,83; judge 3,00 |

En la información disponible no aparece contexto declarado para ninguno de ellos. Frente al base y al instruct, este modelo mejora la perplejidad en urdu y la coincidencia de idioma, pero queda por detrás de `sft_cpt` en perplejidad urdu (-55,4% frente a -22,8% sobre el base) y en el juez (3,52).

## Limitaciones y advertencias
- Modelo de 0,5B: comete errores factuales y puede alucinar; no debe usarse como fuente fiable de información.
- Entrenado principalmente en urdu formal escrito (enciclopedias, noticias, web); flojo en roman Urdu, poesía y redes sociales.
- Parte de los datos de SFT es generada mecánicamente (Urdu-Instruct) o traducida por máquina, con artefactos de estilo persistentes.
- XL-Sum, usado para resúmenes en urdu, tiene licencia CC BY-NC-SA 4.0: restringe su uso a investigación y docencia y puede afectar a usos comerciales pese a que el repo declara Apache-2.0.
- Modelo de trabajo de curso: sin ajustes de seguridad más allá de lo presente en los datos.
- En las porciones de los encargados se aprecia un uso de inglés algo degradado respecto al base (PPL inglés 15,54 frente a 14,84), por lo que conviene validar el equilibrio urdu/inglés en producción.
- No se documenta ventana de contexto ni cuantizaciones; las respuestas deben acotarse mediante `max_new_tokens` y el token de parada `<|im_end|>`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Usman-Javaid1234/qwen2.5-0.5b-urdu-sft-only
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Datasets citados: https://huggingface.co/datasets/wikimedia/wikipedia , https://huggingface.co/datasets/statmt/cc100 , https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu , https://huggingface.co/datasets/large-traversaal/urdu-instruct , https://huggingface.co/datasets/CohereLabs/aya_dataset , https://huggingface.co/datasets/csebuetnlp/xlsum , https://huggingface.co/datasets/yahma/alpaca-cleaned , https://huggingface.co/datasets/databricks/databricks-dolly-15k
- No se han encontrado en la búsqueda web enlaces adicionales relevantes (paper, demo o repositorio) para este modelo.
