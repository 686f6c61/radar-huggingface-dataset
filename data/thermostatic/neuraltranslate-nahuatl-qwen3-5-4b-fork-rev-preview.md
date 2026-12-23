# Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview

## Resumen

NeuralTranslate Nahuatl Qwen3.5-4B Fork-REV es un modelo de traduccion automatica neuronal especializado en el par direccional nahuatl a espanol e ingles, desarrollado por el usuario Thermostatic. Se construye como un ajuste fino (fine-tuning) del modelo base Qwen3.5-4B mediante aprendizaje por refuerzo con GSPO (Group Sequence Policy Optimization), y su proposito concreto es maximizar la calidad de traduccion en la direccion NAH→ES/EN para siete variantes de lenguas nahuas (codigos ISO 639-3: nah, nhe, nhw, azz, nlv, nhn, nci) y pipil (ppl).

El modelo resuelve un problema practico: las lenguas indigenas de Mesoamerica tienen recursos limitados y los traductores genericos multilingues rinden mal en estos pares. Fork-REV es un especialista de direccion unica (source-side back-translator) que se usa como componente congelado en pipelines de traduccion inversa y como padre en procesos de fusion evolutiva (EvoMerge-4B). Su relevancia actual radica en que forma parte de un ecosistema de cinco pilares de traduccion nahuatl que reporta resultados SOTA en AmericasNLP y Meta BOUQuET, superando a modelos genericos como MADLAD-400 de 3B y 10B.

El modelo tiene 4.539.265.536 parametros (aproximadamente 4.5B), se distribuye en formato safetensors con licencia Apache 2.0, y su repositorio ocupa 9.1 GB. Es un modelo de tipo text-generation con plantilla conversacional, aunque su uso principal es la traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el ID y los tags `qwen3_5`) |
| Parametros totales | 4.539.265.536 (~4.5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bfloat16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | nah, nhe, nhw, azz, nlv, nhn, nci, ppl (variantes de nahuatl y pipil), es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview |
| Pipeline | text-generation (conversacional) |
| Tamano del repo | 9.1 GB |
| Fecha de creacion | 2026-12-12 |
| Ultima actualizacion | 2026-12-21 |
| Descargas | 60 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4.5B parametros. Sobre esa base se aplica un ajuste fino con GSPO (Group Sequence Policy Optimization), una variante de optimizacion por politica usada en el ecosistema de RL para modelos de lenguaje. Segun la model card, Fork-REV es el especialista GSPO de "Wave-3" dedicado a la direccion NAH→ES/EN, con puntuaciones de 39.13 en dev y 37.60 en test bloqueado (chrF++).

El entrenamiento se realizo sobre corpus de nahuatl vivo y secular, con un 0% de objetivos sinteticos de nahuatl y un 0% de fuga de benchmarks, verificado mediante el sistema LeakGuardV4 (deduplicacion NFKD + INALI contra todos los splits de dev, test y contraste). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. El modelo se evalua con la misma pipeline de sacrebleu y prompts por defecto sin modificar, lo que permite comparaciones directas con otros modelos de la familia.

No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas. La model card si indica que el modelo se usa como back-translator congelado en el pipeline Mix v5 y como padre especialista en la ronda 2 de EvoMerge-4B (round2_318).

## Capacidades

- Traduccion direccional nahuatl a espanol e ingles (NAH→ES/EN) para siete variantes nahuas y pipil.
- Traduccion inversa (ES/EN→NAH) limitada: la model card indica que Fork-REV es un especialista de direccion NAH→ y que para una cobertura completa en ambas direcciones se recomienda el modelo klsdoa-preview.
- Generacion de texto conversacional con plantilla de chat (se muestra `apply_chat_template` con `enable_thinking=False`).
- Soporte de prompts en espanol para indicar la variante dialectal deseada (por ejemplo, "nahuatl de la Huasteca Oriental (nhe)").
- Capacidad de back-translation: traducir nahuatl autentico a fuentes ES/EN para entrenamiento de otros modelos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentos comunitarios: el modelo traduce textos en variantes nahuas (nhe, azz, nlv, etc.) a espanol o ingles con prompts que especifican la variante, util para digitalizar actas, cuentos y materiales educativos en lenguas indigenas.
- Back-translation para generacion de datos de entrenamiento: al ser un especialista NAH→ES/EN con 37.60 en test bloqueado, se usa como traductor fuente congelado en pipelines de aumento de datos (Mix v5) para producir pares ES/EN de alta calidad a partir de nahuatl humano.
- Evaluacion comparativa de modelos de traduccion: su integracion en la tabla de leaderboard con la misma pipeline de sacrebleu permite usarlo como referencia para medir mejoras de otros modelos en AmericasNLP 2021 y Meta BOUQuET.
- Investigacion en lenguas de bajos recursos: sirve como punto de partida para experimentos de RL (GSPO) y fusion evolutiva (EvoMerge) aplicados a lenguas indigenas, con datos auditados y sin fuga de benchmarks.
- Traduccion asistida en contextos de preservacion linguistica: investigadores y linguistas pueden traducir corpus orales transcritos en nahuatl a espanol para analisis morfologico o documentacion.
- Integracion en aplicaciones de chat multilingue: mediante la plantilla conversacional y `enable_thinking=False`, puede desplegarse en interfaces de traduccion bajo demanda con prompts que fijan la variante dialectal.
- Componente de sistemas de traduccion en cascada: al ser un especialista de direccion, se combina con el especialista inverso (klsdoa-preview o el enrutado KL-SDOA v2-337 + v2-318) para cubrir ambos sentidos en produccion.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la direccion NAH→ES/EN y a la evaluacion global del modelo dentro de la familia. Se presentan los valores relevantes de Fork-REV y de los modelos comparables de la misma tabla (chrF++ salvo donde se indica).

| Modelo | Parametros | Decodificacion | Dev NAH→ | Test bloqueado NAH→ | Test ALL (3.600 sents) |
|---|---:|---|---:|---:|---:|
| Fork-REV (este modelo) | 4B | Greedy | 39.13 (dev 7 splits) | 37.60 (6 splits, 1.800 sents) | no disponible en la tabla |
| RL11-4B Preview (modelo base) | 4B | Greedy | 38.54 | 37.74 | 33.72 |
| KL-SDOA v2-318 (monolitico) | 4B | Greedy | 39.06 | 38.18 | 35.06 |
| KL-SDOA v2-337 (especialista →NAH) | 4B | Greedy | 38.03 | 37.41 | 34.84 |
| Routed KL-SDOA v2-337 + v2-318 | 2×4B | Greedy | 39.06 | 38.18 | 35.23 |
| EvoMerge-4B Round-2 (round2_318) | 4B | Greedy | 39.09 | no disponible | no disponible |
| NeuralTranslate 35B-A3B Preview | 35B (3B activos) | MBR@8 | 39.53 | 38.24 | 33.34 |
| Qwen3.5-4B Preview (Stage-2 Soup) | 4B | Greedy | 38.15 | 37.02 | 32.12 |
| ByT5-Large Preview | 1.23B | beam=5 | 33.25 | 32.99 | 29.07 |
| google/madlad400-3b-mt | 3B | beam=4 | 21.49 | 20.92 | 17.54 |
| google/madlad400-10b-mt | 10B | beam=4 | 19.41 | 18.91 | 17.18 |

Notas: la model card indica que Fork-REV obtiene 39.13 en dev (7 splits NAH→, +0.59 sobre RL11-4B) y 37.60 en test bloqueado (Meta BOUQuET test, 6 splits, 1.800 frases). El modelo monolitico klsdoa-preview supera a Fork-REV en test bloqueado NAH→ (38.18 frente a 37.60) y ademas cubre →NAH. No se publican resultados de MMLU, HumanEval ni GSM8K, ya que el modelo esta orientado a traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 4.539.265.536 parametros ocupan aproximadamente 9.1 GB de pesos, por lo que se necesitan alrededor de 10-12 GB de VRAM para cargar el modelo con overhead de activaciones y cache KV (estimacion basada en el tamano del repo de 9.1 GB; no se proporciona una cifra oficial).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para inferencia en bfloat16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bfloat16 con margen.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en bfloat16; en GPUs de 12-16 GB seria necesario cuantizar a 8 bits o 4 bits, aunque el repo no distribuye variantes cuantizadas oficiales.
- Opciones de despliegue: la model card muestra `transformers >= 5.0` con `AutoModelForImageTextToText` y `trust_remote_code=True`. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI; al ser safetensors en bfloat16, vLLM y TGI son compatibles en principio, pero no hay confirmacion en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test NAH→ (chrF++) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Fork-REV (este modelo) | 4B | no disponible | 37.60 | Apache 2.0 | Hugging Face (60 descargas) |
| KL-SDOA v2-318 (monolitico) | 4B | no disponible | 38.18 | no disponible | Hugging Face (mismo autor) |
| NeuralTranslate 35B-A3B Preview | 35B (3B activos) | no disponible | 38.24 (MBR@8) | no disponible | Hugging Face (mismo autor) |
| google/madlad400-3b-mt | 3B | no disponible | 20.92 | Apache 2.0 (segun el modelo original) | Hugging Face |
| ByT5-Large Preview | 1.23B | no disponible | 32.99 | no disponible | Hugging Face |

Fork-REV es un especialista de direccion que sacrifica cobertura bidireccional a cambio de calidad en NAH→ES/EN. Frente al monolitico klsdoa-preview pierde 0.58 puntos en test bloqueado NAH→ pero este ultimo cubre tambien →NAH. Frente a MADLAD-400 supera ampliamente en el par nahuatl (37.60 frente a 20.92 en madlad400-3b-mt), aunque MADLAD es un modelo generico multilingue con una licencia y un proposito distintos.

## Limitaciones y advertencias

- Es un especialista de direccion NAH→ES/EN: su rendimiento en ES/EN→NAH es inferior (la model card recomienda klsdoa-preview para cobertura bidireccional).
- La model card no documenta sesgos conocidos, pero al entrenarse sobre corpus de lenguas indigenas de bajos recursos puede heredar sesgos de las fuentes y presentar menor cobertura en variantes con menos datos.
- Riesgo de alucinacion en traduccion: como todo modelo generativo, puede producir traducciones fluidas pero incorrectas en segmentos ambiguos o fuera de dominio; la evaluacion se limita a chrF++ y no a metricas de fidelidad semantica.
- Limitaciones de idioma: solo cubre las siete variantes nahuas y pipil listadas (nah, nhe, nhw, azz, nlv, nhn, nci, ppl) mas espanol e ingles; no hay soporte documentado para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales que no se detallan en la informacion disponible; conviene revisar la licencia del modelo base antes de produccion.
- El modelo es una "preview" con 60 descargas y 0 likes, lo que sugiere un estado experimental sin validacion comunitaria amplia.
- No se proporciona informacion sobre longitud de contexto, cuantizaciones oficiales, latencia ni recetas de despliegue en servidores de inferencia, lo que limita la planificacion de produccion.
- La evaluacion se basa en sacrebleu/chrF++ con prompts por defecto; no hay datos de evaluacion humana ni de dominios especificos (legal, medico, tecnico).

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview
- Modelo base: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Modelo monolitico recomendado (klsdoa-preview): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
