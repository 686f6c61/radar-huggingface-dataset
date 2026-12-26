# seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit es una cuantización de precisión mixta en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario seudonym. El checkpoint empaqueta el modelo de lenguaje en `oQ6e` (6,70 bits por peso, `group_size=64`, escalas en bfloat16) y mantiene el torre de visión completo en BF16 sin cuantizar, dentro de un repositorio de 27,2 GB.

El objetivo es ejecutar un modelo de 30.000 millones de parámetros con capacidades de visión y tool calling sobre Apple Silicon (etiquetado para Apple M5), preservando casi por completo el comportamiento del modelo base: la model card declara una divergencia KL de 0,0135 frente a BF16 sobre 7.496 tokens, con un 97,24% de coincidencia top-1 y un incremento de perplejidad de solo el 0,56%.

Es relevante ahora porque demuestra que una cuantización de 6 bits bien calibrada, combinada con decodificación especulativa DFlash-2, permite velocidades de decodificación de 75,4 tok/s en greedy sobre M5 Max y 998 tok/s de prefill en 20,6K tokens, con una puntuación de 108/122 (88,5%) en una batería propia de cinco pilares con `reasoning_effort: "low"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo multimodal con torre de vision ViT-G/14 Perception Encoder de ~1,8B y modelo de lenguaje de 30B) |
| Parametros totales | 30B (segun la denominacion del modelo base; el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita (se evaluan ventanas de 32K y 64K en la model card) |
| Tipos de cuantizacion | `oQ6e` de 6 bits con precision mixta (6,70 bpw en el LLM, `group_size=64`, escalas `bfloat16`, `lm_head` y 32 proyecciones de alta sensibilidad promovidas a 8 bits); torre de vision en BF16 completo |
| Idiomas soportados | No disponibles (calibracion con matriz de importancia `oqe_code_multilingual` de 8 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`, el tag de pipeline es `mlx-vlm`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Muse-Glimmer-1.5-30B no se detalla en la informacion disponible. La model card identifica una torre de vision de tipo ViT-G/14, en concreto el Perception Encoder de ~1,8B de parametros (paper arXiv:2504.13181), con los modulos `vision_tower`, `vision_adapter` y `vision_projection` mantenidos en BF16 nativo, lo que representa 3,84 GB del repositorio.

La cuantizacion se realizo con oMLX 0.8.7 usando calibracion residente en BF16 con la matriz de importancia `oqe_code_multilingual` (128 x 512, aplicada a 416 de 416 capas lineales, sin discrepancias) y una asignacion de sensibilidad por capas de 52 niveles que promueve `lm_head` y 32 proyecciones de maxima sensibilidad a 8 bits. El modelo puede acoplarse a un borrador especulativo DFlash-2 (1,87 GB) para acelerar la decodificacion greedy, con `dflash_block_size: 16` y modo adaptativo. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en pipeline `image-text-to-text`.
- Comprension de imagenes: capturas de pantalla, graficos y OCR, respaldada por el codificador de vision ViT-G/14 en BF16 sin cuantizar.
- Generacion de codigo y razonamiento matematico con resultados declarados en LiveCodeBench v6, HumanEval+, MATH-500 y AIME 2026.
- Tool calling declarado en las etiquetas del modelo y evaluado en escenarios de agente (20 casos de ATEM v2).
- Modo de razonamiento configurable mediante `reasoning_effort`, con perfiles `low` y `high`.
- Decodificacion especulativa con borrador DFlash-2, con paridad exacta 4/4 en las pruebas indicadas.
- Recuperacion en ventanas largas de 32K y 64K, segun la bateria de evaluacion del autor.
- Multilingue: la calibracion cubre 8 idiomas, aunque la lista oficial de idiomas soportados no esta disponible.

## Casos de uso

- Asistente de desarrollo sobre macOS: el modelo puede integrarse mediante MLX en un flujo local de autocompletado y generacion de funciones, aprovechando los resultados de 97,56% en HumanEval y 92,07% en HumanEval+.
- Revision de capturas y documentacion tecnica: la torre de vision en BF16 permite analizar capturas de pantalla, diagramas y graficos sin perdida adicional por cuantizacion, algo adecuado para soporte tecnico y bug triage.
- Agente con tool calling en local: las pruebas de 20.500 tokens de contexto caliente reportan 71,8-73,5 tok/s y 0,43 s de TTFT en turnos de herramienta, lo que permite ejecutar agentes multi-paso sobre M5 Max sin salida a la nube.
- Analisis de documentos extensos: las ventanas de 32K y 64K permiten resumir informes o contratos largos en un unico turno si se dispone de memoria unificada suficiente.
- Extraccion de datos de imagenes: OCR y transcripcion estructurada de facturas, tickets o capturas, con el peso de la vision mantenido en BF16 para preservar la precision en texto pequeno.
- Tutorizacion de matematicas: el 98,6% en MATH-500 y el 86,67% en AIME 2026 lo hacen apto para explicar y resolver problemas de nivel universitario y de competicion.
- Prototipado de investigacion en Apple Silicon: como punto de partida reproducible para comparar precisiones (oQ6e frente a QAD-INT4) y medir efectos de la cuantizacion en el rendimiento, dado el dashboard de benchmarks publicado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo | LiveCodeBench v6 (175 problemas, split `release_v6`) | Pass@1 (%) | 72,57 |
| Generacion de codigo | HumanEval+ (EvalPlus v0.1.10, split test) | HumanEval Pass@1 (%) | 97,56 |
| Generacion de codigo | HumanEval+ (EvalPlus v0.1.10, split test) | HumanEval+ Pass@1 (%) | 92,07 |
| Razonamiento matematico | MATH-500 (split test) | Pass@1 (%) | 98,60 |
| Razonamiento matematico | AIME 2026 (MathArena, split train) | Pass@1 (%) | 86,67 |

Metricas adicionales de la model card (declaradas por el autor, no en el model-index):

| Metrica | oQ6e-MLX-6bit | QAD-INT4-MLX-4bit |
|---|---:|---:|
| Divergencia KL frente a BF16 (7.496 tokens) | 0,0135 | 0,1454 |
| Coincidencia top-1 | 97,24% | 89,25% |
| Delta de perplejidad | +0,56% | +3,42% |
| Suite STEM de 95 items | 79/95 (83,2%) | 79/95 (83,2%) |
| Suite de 5 pilares de 122 items (`low` effort) | 108/122 (88,5%) | 97/122 (79,5%) |
| Prefill en frio de 20,6K tokens | 998 tok/s | 1.027 tok/s |
| Decodificacion con KV caliente de 20,5K tokens | 71,8-73,5 tok/s (0,43 s TTFT) | 90,4 tok/s (0,38 s TTFT) |
| Decodificacion muestra de codigo (`1.0 / 0.95 / 64`, `block=8`) | 58,0 tok/s | no disponible |

No hay resultados para MMLU, GSM8K ni otros benchmarks no listados.

## Requisitos de hardware

- Tamano del repositorio: 27,2 GB (27,17 GB de pesos segun la model card); con el borrador DFlash-2 de 1,87 GB el conjunto ronda los 29,1 GB.
- Destino declarado: Apple Silicon, con etiquetas especificas para Apple M5 y referencia a una configuracion Apple M5 Max de 128 GB para las mediciones publicadas.
- No se han publicado estimaciones de VRAM para GPU NVIDIA o AMD; el formato MLX esta orientado a la memoria unificada de Apple Silicon.
- Opciones de despliegue: el autor usa oMLX 0.8.7 con `mlx-vlm` y `mlx`. No se mencionan vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- Rendimiento declarado en M5 Max (128 GB): 998 tok/s de prefill en frio de 20,6K tokens, 75,4 tok/s de decodificacion greedy media con DFlash-2 (`dflash_block_size: 16`, modo adaptativo), 71,8-73,5 tok/s en turnos de agente con 20,5K tokens y KV caliente, y una aceleracion greedy de 2,69x al combinar el borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit (este) | 30B | `oQ6e` 6 bits (6,70 bpw), vision BF16 | No disponible | Apache 2.0 | MLX safetensors | Hugging Face, 27,17 GB |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 30B | 4 bits con vision PTQ 4/8 bits | No disponible | Apache 2.0 | MLX safetensors | Hugging Face, 17,40 GB |
| Muse-Glimmer-1.5-30B (base, meta-models) | 30B | BF16 | No disponible | Apache 2.0 | safetensors | Hugging Face |
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | Borrador DFlash-2 | INT4 QAT | No aplica | Apache 2.0 | MLX safetensors | Hugging Face, 1,87 GB |

No se dispone de datos de benchmarks frente a modelos comparables de otros fabricantes; las unicas comparaciones publicadas son frente al hermano de 4 bits, con la diferencia de 11 puntos en la suite de 122 items a favor de `oQ6e` (p = 0,0074 en McNemar) y la menor divergencia KL frente a BF16.

## Limitaciones y advertencias

- El recuento de parametros de 30B no esta verificado y la arquitectura del LLM no se documenta en la informacion disponible.
- Los benchmarks y las metricas de fidelidad son declarados por el autor y figuran como no verificados en el model-index; conviene replicarlos antes de usarlos como criterio de produccion.
- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos, toxicidad ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el delta de perplejidad de +0,56% es una medida de fidelidad frente a BF16, no de veracidad.
- La cuantizacion a 6 bits, aunque cercana a BF16, introduce deriva: 2,76% de discrepancia top-1 y 0,0135 de KL sobre 7.496 tokens.
- El formato MLX limita el despliegue a Apple Silicon; no hay versiones GGUF, vLLM o TGI indicadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar aparte los terminos del modelo base de Meta y de los componentes de vision citados (arXiv:2504.13181).
- La longitud de contexto no esta declarada de forma oficial; las referencias a 32K/64K provienen de la bateria de pruebas, no de la ficha tecnica.
- La diferencia de rendimiento frente al checkpoint de 4 bits es contrapuesta: mejor calidad, pero menor velocidad en agente con KV caliente (71,8-73,5 frente a 90,4 tok/s).

## Enlaces

- Repositorio del modelo: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5 30B MLX + DFlash-2: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Dashboard de benchmarks (HF Space): https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Borrador especulativo DFlash-2: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Hermano 4 bits QAD-INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
- Segundo paper citado en las etiquetas: https://arxiv.org/abs/2609.19969
