# Thermostatic/tlahtolli-synth-4b-preview

## Resumen

Tlahtolli-Synth-4B (preview) es un modelo de fusion multi-borrador para traduccion entre espanol, ingles y nahuatl/pipil, desarrollado por Thermostatic como tercera pieza (Pillar #3) de un ecosistema de cinco pilares dedicado al nahuatl. Su funcion no es traducir directamente, sino recibir varias traducciones candidatas de una misma frase fuente y sintetizar una unica version mas limpia y precisa. Se inicializa a partir de `neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview` y conserva la arquitectura Qwen3.5 de 4B parametros (4.539.265.536 parametros segun metadatos del Hub, repositorio de 9,1 GB en safetensors).

El modelo se entrena exclusivamente con objetivos humanos autenticos: los borradores candidatos que aparecen en el prompt se enmascaran con `-100` en la funcion de perdida, de modo que no hay objetivos SFT sinteticos de nahuatl. Es relevante porque demuestra que una etapa de sintesis sobre multiples hipotesis mejora la traduccion hacia nahuatl sin necesidad de generar datos sinteticos, un cuello de botella habitual en lenguas de bajos recursos. La version es una preview (creada en diciembre de 2026, con 57 descargas y 0 likes en el momento de la consulta) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (clase `AutoModelForImageTextToText`, `enable_thinking=False`) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | nah (nahuatl), nhe (nahuatl de la Huasteca Oriental), azz (nahuatl de la Sierra de Puebla), nlv (nahuatl de Orizaba), es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de 4,5B parametros con interfaz de modelo multimodal (`AutoModelForImageTextToText`) aunque el uso documentado es de generacion de texto para traduccion. Se inicializa desde el checkpoint RL `neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview` y se especializa en una tarea de fusion: dado un prompt con N borradores de traduccion diversos, produce una traduccion final sintetizada.

El detalle tecnico mas destacable es el enmascarado estricto de los borradores candidatos (`-100` en la perdida), lo que garantiza que el modelo aprenda solo de objetivos humanos reales y no de traducciones generadas por otros modelos. Los datos proceden de corpus nahuan seculares auditados, con deduplicacion NFKD e INALI contra todos los splits de desarrollo, test y contraste (`LeakGuardV4`), y con 0% de objetivos sinteticos de nahuatl. No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset. El modelo se evalua en un conjunto de desarrollo sin fuga de 14 splits y 2.100 frases.

## Capacidades

- Fusion multi-borrador: recibe varias traducciones candidatas de una misma frase y genera una version unica mas precisa.
- Traduccion espanol ↔ nahuatl/pipil e ingles ↔ nahuatl/pipil con condicionamiento explicito de variante dialectal (`nhe`, `azz`, `nlv`, entre otras).
- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento desactivado por defecto (`enable_thinking=False`), pensado para inferencia directa.
- Pesos autonomos: no requiere cargar adaptadores LoRA ni PEFT.
- Capacidad emergente de calibracion de fluidez: el sistema `EvoMerge-4B` lo selecciona automaticamente con pesos de 0,30 a 0,68 para la capa `final_norm_lm_head`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion asistida de documentos oficiales al nahuatl: se generan varios borradores con traductores del ecosistema (Pillar 1) y Tlahtolli-Synth-4B los fusiona en una sola salida, reduciendo errores de fluidez y ortografia antes de la revision humana.
- Publicacion de material educativo bilingue: para libros de texto en espanol-nahuatl, el modelo sintetiza borradores de varios especialistas direccionales (`→NAH` y `NAH→`) y produce una version coherente con la variante dialectal solicitada.
- Localizacion de interfaces y contenidos digitales: integrado en un pipeline que genera 4-8 candidatos por frase y aplica fusion, util para menus, avisos y cadenas cortas donde la consistencia terminologica importa.
- Investigacion en traduccion automatica de bajos recursos: sirve como componente de reranking y fusion dentro de experimentos de MBR (minimum Bayes risk) o seleccion por estimador de calidad (`QE-4B`), con resultados medidos de 35,67 chrF++ en el conjunto `SEL36_OOF`.
- Archivado y recuperacion de patrimonio documental: al combinar varios borradores de transcripcion y traduccion de textos coloniales, el modelo ayuda a consolidar una lectura unica revisable por filologos.
- Evaluacion de sistemas de traduccion: como juez generativo de fusion, permite comparar la calidad de distintos traductores midiendo cuanto mejora la salida fusionada frente a cada borrador individual.
- Generacion de subtitulos y transcripciones bilingues: para contenido audiovisual en comunidades nahuahablantes, donde se necesita una traduccion rapida y consistente con la variante local.

## Benchmarks y rendimiento

Resultados en el conjunto de desarrollo sin fuga (14 splits, 2.100 frases), metrica chrF++ salvo donde se indica:

| Modelo / modo | ALL (chrF++) | →NAH (raw / INALI) | NAH→ | AMNLP es→nah (ChrF) |
|---|---:|---:|---:|---:|
| RL11-4B single-shot greedy (base) | 34,22 | 29,90 / 33,15 | 38,54 | 32,42 |
| Tlahtolli-Synth-4B single-shot fusion (greedy) | 34,75 (+0,53) | 30,14 / 33,36 | 39,36 (+0,82) | 32,41 |
| SEL32_OOF (QE-4B sobre 32 borradores) | 35,59 | 31,02 / 34,39 | 40,17 | 33,04 |
| SEL36_OOF (SEL32 + 4 borradores fusionados con Synth-4B) | 35,67 (+0,08) | 31,24 / 34,48 | 40,09 | 32,86 |

Datos adicionales de la model card: en direccion `NAH→`, la fusion greedy alcanza 39,36, superando al especialista `Fork-REV` (39,13) en 0,23 puntos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB (no se publican pesos GGUF oficiales, por lo que la cuantizacion requeriria convertir los safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16.
- GPU de consumo: cabe en tarjetas de 16 GB o mas en bf16; en 8 bits o 4 bits podria ejecutarse en GPUs de 8-12 GB, aunque no hay conversiones oficiales publicadas.
- Opciones de despliegue: al ser pesos Qwen3.5 estandar, es compatible con vLLM, TGI y transformers (`AutoModelForImageTextToText`). No se documentan integraciones con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: no disponibles. Existe una demo ZeroGPU en Hugging Face Spaces con el ecosistema 4B + ByT5, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (dev chrF++) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Tlahtolli-Synth-4B (este) | 4,5B | no disponible | 34,75 greedy / 39,36 NAH→ | Apache 2.0 | Hugging Face, preview |
| neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview (Pillar 1) | 4B | no disponible | 35,33 dev / 35,06 test | Apache 2.0 | Hugging Face, preview |
| neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview (base de este) | 4B | no disponible | 34,22 dev / 33,72 test | Apache 2.0 | Hugging Face, preview |
| neuraltranslate-nahuatl-qwen4-35b-a3b-preview (MoE) | 35B (A3B) | no disponible | 34,93 AMNLP ChrF (MBR@8) | Apache 2.0 | Hugging Face, preview |
| neuraltranslate-nahuatl-byt5-large-preview | 1,23B | no disponible | 29,07 test | Apache 2.0 | Hugging Face, preview |

La comparativa relevante es interna al ecosistema Tlahtolli: frente al traductor generalista `klsdoa-preview`, Synth-4B no compite en traduccion directa sino en fusion de borradores, donde aporta +0,53 chrF++ sobre su base `RL11-4B` y +0,08 sobre la seleccion `SEL32_OOF` en el conjunto `SEL36_OOF`. No se conocen modelos publicos comparables especializados en fusion multi-borrador para nahuatl.

## Limitaciones y advertencias

- Es una version preview: el autor no garantiza estabilidad de pesos, formato de prompt ni resultados en produccion.
- El modelo esta disenado para fusionar borradores, no para traducir desde cero; usarlo como traductor single-shot degrada su rendimiento respecto a los especialistas del Pillar 1.
- La longitud de contexto no esta documentada, lo que impide planificar prompts con muchos borradores largos sin pruebas previas.
- Solo cubre nahuatl/pipil, espanol e ingles; no hay evaluacion multilingue fuera de ese ambito.
- Riesgo de alucinacion en traduccion de terminos tecnicos o neologismos sin equivalentes documentados en los corpus de entrenamiento.
- Sesgos potenciales derivados de la composicion de los corpus nahuan seculares auditados; no se publica analisis de sesgo.
- En la direccion es→nah el rendimiento (32,41 ChrF en AMNLP) es ligeramente inferior al de la seleccion con `QE-4B` (33,04), por lo que conviene combinarlo con un estimador de calidad.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado de Qwen3.5 conviene revisar las condiciones de la licencia del modelo base.
- No hay pesos cuantizados oficiales ni soporte documentado para llama.cpp u Ollama, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-synth-4b-preview
- Modelo base (RL11-4B): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Traductor flagship del ecosistema (Pillar 1): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Traductor evolutivo (Pillar 1): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-evomerge-preview
- Especialista direccional NAH→ (Pillar 1): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview
- Estimador de calidad QE-4B (Pillar 2): https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Juez 4B (Pillar 2): https://huggingface.co/Thermostatic/tlahtolli-judge-4b-preview
- Modelo MoE 35B-A3B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Modelo ByT5-large: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-byt5-large-preview
- Demo ZeroGPU 4B + ByT5: https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-preview
- Demo ZeroGPU 35B-A3B MoE: https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-35b-preview
