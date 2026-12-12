# RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA

## Resumen

Qwen4-35B-A3B-EuroGEC-QSA es un adaptador LoRA de corrección gramatical (GEC, *grammar error correction*) y traducción multilingüe europea, desarrollado por Rhein Industries sobre el modelo base Qwen/Qwen4-35B-A3B. El adaptador es extremadamente compacto: 7,38 MB y 3.870.720 parámetros entrenables (el dato de safetensors del repo, 4.198.400, corresponde al total serializado del adaptador). Se entrenó en BF16 puro sobre 32.000 ejemplos equilibrados de 12 idiomas europeos (cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk) procedentes del dataset público RheinIndustries/EuroGEC-Real-12L v4.5.

La innovación principal es la colocación arquitectónica: el entrenamiento afecta únicamente a las 10 capas de atención completa QSA del modelo base (capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39), con LoRA de rango 16 y alpha 32 sobre q_proj, k_proj, v_proj, o_proj e index_qk_proj. Las 30 capas Linear Gated DeltaNet, los 40 MLP MoE y la tabla N-gram PLE de 20,5B parámetros residente en CPU permanecen congelados. Esto da un adaptador de 0,011 % del tamaño del modelo base, apto para servir dinámicamente en vLLM o SGLang sin duplicar pesos.

El checkpoint está marcado por el autor como archivado y superado por una versión posterior (EuroGEC-v2). Se mantiene público para reproducibilidad del estudio de colocación de N-gram PLE y componentes, y no se recomienda para producción. Su interés actual es como referencia metodológica de adaptación quirúrgica de bajo coste sobre arquitecturas híbridas MoE con atención lineal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido MoE con capas QSA attention y Linear Gated DeltaNet |
| Parametros totales | 4.198.400 (pesos safetensors del adaptador); 3.870.720 parámetros entrenables |
| Parametros activos | No aplica al adaptador; el base Qwen4-35B-A3B es MoE (35B totales, 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (tag del repo); variante NVFP4 publicada aparte; entrenamiento en BF16 |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 idiomas europeos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF, MLX (apple-silicon) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo híbrido que combina 10 capas de atención completa QSA con 30 capas Linear Gated DeltaNet, 40 MLP de tipo MoE y una tabla N-gram PLE de 20,5B parámetros residente en CPU (backbone de texto de 70,08 GB en GPU). El LoRA se limita a las proyecciones q_proj, k_proj, v_proj, o_proj e index_qk_proj de las 10 capas QSA, con r=16 y alpha=32, dejando intactos el resto de componentes. El autor documenta que esta colocación concreta surge de un estudio empírico de reactividad de colocación de N-gram PLE y componentes.

El entrenamiento usó 32.000 ejemplos (1.000 pasos con batch de 32) en BF16 puro, extraídos exclusivamente del split `train` público de EuroGEC-Real-12L v4.5, con una composición del 70 % de GEC minimal-edit en texto plano y 30 % de JSON explicado en idioma nativo. No se menciona uso de RLHF ni DPO. El adaptador declara `modules_to_save: null`, lo que permite cargarlo con `PeftModel.from_pretrained(...)` o servirlo con `--lora-modules` en vLLM/SGLang sin duplicar pesos del base. El autor verifica round-trip bit-equivalente con `peft>=0.15`.

## Capacidades

- Corrección gramatical multilingüe (GEC) con edición mínima quirúrgica en 12 idiomas europeos.
- Generación de explicaciones gramaticales estructuradas en JSON en el idioma nativo del texto.
- Traducción entre 66 pares (132 direcciones) de idiomas europeos, incluyendo pares directos no ingleses X↔Y.
- Control de sobreedición en texto ya correcto (clean over-edit rate del 2,8 % en JSON explicado).
- Retención de capacidades generales del modelo base: matemáticas verificables, lógica, código Python/SQL y recuerdo factual (97,5 % de retención declarada).
- Servido multi-tenant dinámico como LoRA en vLLM y SGLang.
- Compatibilidad con llama.cpp, GGUF y MLX en Apple Silicon.
- No se documentan tool calling, function calling ni modo de agentes multi-paso en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Corrección gramatical en producción editorial: el adaptador aplica ediciones mínimas sobre textos en 12 idiomas europeos con una tasa de sobreedición baja (8,9 % en GEC plano, 2,8 % en JSON explicado), lo que reduce el riesgo de reescrituras no deseadas en flujos de publicación automatizada.
- Revisión ortográfica y gramatical en herramientas ofimáticas: integrado como LoRA servido en vLLM, permite atender a múltiples usuarios o tenants con un único modelo base en memoria y adaptadores ligeros por cliente.
- Traducción intraeuropea directa: cubre 66 pares de idiomas sin pasar por el inglés, útil en administraciones públicas y empresas que operan entre lenguas como checo, polaco, griego o sueco con chrF++ declarado de 60,53 en pares X↔Y no ingleses.
- Generación de feedback educativo explicado: el modo JSON explicado en idioma nativo permite devolver al estudiante la corrección junto con la justificación gramatical, adecuado para plataformas de aprendizaje de lenguas.
- Preprocesado de corpus multilingües: normalización gramatical previa a pipelines de entrenamiento o indexación de documentos en 12 idiomas europeos.
- Evaluación comparativa de técnicas de adaptación: al ser un checkpoint de estudio reproducible, sirve como referencia para investigar colocación de LoRA en arquitecturas híbridas MoE con atención lineal.
- Despliegue en hardware de consumo: la variante GGUF y MLX permite ejecutar el modelo base cuantizado con el adaptador en equipos Apple Silicon o GPUs consumer, aunque con las limitaciones de memoria del base de 35B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre splits públicos de test:

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 (OE) | JSON explicado valido · F0.5 (OE) | EuroMT 66 pares chrF++ (X↔Y / EN↔X) | Retencion |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base congelado) | — | 0,4276 (37,2 %) | 73,3 % · 0,4910 (22,2 %) | 60,76 (59,85 / 65,49) | 72,5 % |
| **EuroGEC-QSA (este)** | 7,38 MB | **0,6975** (8,9 %) | 91,7 % · **0,7382** (2,8 %) | **61,14** (60,04 / 66,88) | 97,5 % |
| EuroPolyglot-QSA-Shared-PLE | 97,02 MB | 0,7201 (7,2 %) | 93,3 % · 0,6977 (5,6 %) | 62,50 (61,22 / 69,21) | 95,0 % |
| EuroPolyglot-LoRA | 41,19 MB | 0,7224 (6,7 %) | 95,0 % · 0,7106 (5,6 %) | 62,27 (61,21 / 67,85) | 95,0 % |

Métricas del model-index declaradas para el split de test: Edit F0.5 = 0,7192; Clean Over-Edit Rate = 0,0556; Explained JSON Corrected F0.5 = 0,7429; 66-Pair chrF++ = 61,69; Direct Non-English X↔Y chrF++ = 60,53. Existe una discrepancia menor entre estas cifras y las de la tabla de la model card (0,6975 frente a 0,7192 en F0.5), atribuible a distintas ejecuciones o subconjuntos de evaluación.

## Requisitos de hardware

- El adaptador en sí ocupa 7,38 MB, pero requiere cargar el modelo base Qwen4-35B-A3B completo.
- El autor reporta un backbone de texto de 70,08 GB en GPU en BF16, más una tabla N-gram PLE de 20,5B parámetros residente en CPU; se necesita un servidor con GPU de gran memoria (A100 80 GB, H100 80 GB) para BF16 completo.
- Existe una variante NVFP4 preparada para RTX 5090 con 303–309 tok/s con MTP3 y cero error de cuantización según el autor.
- En GPUs consumer solo es viable mediante cuantización GGUF o MLX, con degradación esperada y limitaciones de memoria del modelo base.
- Opciones de despliegue: vLLM y SGLang con `--lora-modules` para servido dinámico; llama.cpp y Ollama para GGUF; MLX para Apple Silicon; PEFT nativo con `PeftModel.from_pretrained(...)`.
- Latencia y throughput: no disponibles para este adaptador en BF16; solo se declara el dato de la variante NVFP4 en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GEC F0.5 (OE) | chrF++ 66 pares | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EuroGEC-QSA (este) | 3,87M entrenables sobre base 35B MoE | No disponible | 0,6975 (8,9 %) | 61,14 | Apache 2.0 | Publico (archivado) |
| EuroPolyglot-QSA-Shared-PLE | 97,02 MB de adaptador | No disponible | 0,7201 (7,2 %) | 62,50 | No disponible | Publico |
| EuroPolyglot-LoRA | 41,19 MB de adaptador | No disponible | 0,7224 (6,7 %) | 62,27 | No disponible | Publico |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | 0,4276 (37,2 %) | 60,76 | No disponible | Publico |

Los tres adaptadores comparten el mismo modelo base y dataset, por lo que la comparación es directa. El presente checkpoint sacrifica ligeramente precisión GEC frente a EuroPolyglot a cambio de un tamano de adaptador 5–13 veces menor y una retención general superior (97,5 % frente a 95,0 %). No se dispone de comparación con modelos GEC de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint archivado y superado por RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2; el autor recomienda no usarlo en producción.
- Resultados de benchmarks no verificados (`verified: false`) y con discrepancias internas entre model-index y tabla de la model card.
- El adaptador solo modifica 10 capas de atención; capacidades no cubiertas por el entrenamiento dependen íntegramente del modelo base.
- Cobertura limitada a 12 idiomas europeos; no se documenta rendimiento en otras lenguas.
- La traducción hacia algunos idiomas puede degradarse respecto al base (el autor reporta, por ejemplo, una caída de −2,19 chrF++ en checo).
- Riesgo de alucinación y sesgos heredados del modelo base Qwen4-35B-A3B, no evaluados específicamente en la información disponible.
- Requiere cargar el modelo base completo (70,08 GB en BF16 más tabla PLE en CPU), lo que limita el despliegue a hardware de gama alta salvo cuantización.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Qwen4-35B-A3B por separado.
- No se documentan soporte de tool calling ni modo de agentes, por lo que no debe asumirse en integraciones que los requieran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Version sucesora recomendada: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2
- Variante NVFP4 para RTX 5090: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA-NVFP4
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Demo del estudio en Hugging Face Spaces: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Dataset de evaluacion GEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset de evaluacion de traduccion: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
