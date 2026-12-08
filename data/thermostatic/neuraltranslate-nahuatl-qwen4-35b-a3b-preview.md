# Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview

## Resumen

NeuralTranslate Nahuatl Qwen4-35B-A3B (Preview) es un modelo de traduccion automatica neuronal trilingue (espanol ↔ nahuatl e ingles ↔ nahuatl) desarrollado por Thermostatic. Se construye mediante ajuste fino del modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos, y esta especializado en variedades vivas del nahuatl (nhe, nhw, azz, nlv, nhn, nci) y el pipil (ppl).

El modelo resuelve un problema concreto: la traduccion de alta calidad hacia y desde lenguas indigenas con recursos limitados, un ambito donde los sistemas NMT genericos rinden mal. El autor reporta mejoras sustanciales sobre el modelo base sin ajustar y sobre MADLAD-400, con un chrF++ de 33,94 en decodificacion greedy sobre un conjunto de desarrollo sin fuga de datos.

Es relevante porque combina un backbone MoE grande con un pipeline de entrenamiento en tres etapas (CPT, SFT y RL con GSPO) y porque publica pesos abiertos bajo licencia Apache 2.0, con manifiesto SHA256 de los pesos. La model card insiste en cero nahuatl sintetico y cero fuga de benchmarks en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (qwen4_moe_text), 256 expertos enrutados + 1 compartido + tabla PLE de n-gramas de 20B en capa 2 |
| Parametros totales | 55.518.065.792 (segun safetensors); el autor declara 35B totales / 3B activos |
| Parametros activos | 3B (declarado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | nah, nhe, nhw, azz, nlv, nhn, nci, ppl, es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados, un experto compartido y una tabla PLE (probabilistic lookup embedding) de n-gramas de 20B parametros en la capa 2. El ajuste fino emplea rsLoRA de alto rango (r_dense=64, r_expert=16) con routers, embeddings y PLE descongelados durante la etapa de CPT.

El entrenamiento se organiza en tres etapas. La primera combina CPT anclado sobre 484.000 documentos nahuas deduplicados con un anneal sobre 126.000 documentos seculares vivos (corpus biblicos en cuarentena). La segunda es un SFT por buckets de longitud (128-1024) sobre bitexto paralelo secular, pivotes EN↔NAH sin perdida, tareas lexicas y ortograficas, y un 12% de replay de chat ES/EN. La tercera aplica RL GSPO a nivel de secuencia con 16 rollouts por prompt via vLLM, routers MoE congelados al 100% y una recompensa verificable de cuatro senales (chrF++, puente morfologico INALI, anti-copia insensible a acentos y pureza dialectal -t/-tl, y formato anti-repeticion). Esta etapa eleva el desarrollo de 31,95 a 33,94 chrF++.

## Capacidades

- Traduccion bidireccional espanol ↔ nahuatl e ingles ↔ nahuatl, con soporte de multiples variedades (nhe, nhw, azz, nlv, nhn, nci) y pipil.
- Generacion de texto y traduccion en modalidad de un solo turno (single-turn), segun la receta de SFT.
- Tareas lexicas y de normalizacion ortografica, incluidas variantes con y sin acentos.
- Manejo de pureza dialectal (-t/-tl) y morfologia nahuatl mediante el puente INALI usado en la recompensa de RL.
- Decodificacion con MBR@8 ademas de greedy, con ganancias medibles sobre greedy.
- Capacidades multilingues limitadas al conjunto declarado (nah, nhe, nhw, azz, nlv, nhn, nci, ppl, es, en); el backbone Qwen4 conserva presumiblemente capacidades generales, pero no se documentan en la model card.
- No se documenta soporte de tool calling, function calling, agentes ni vision.

## Casos de uso

- Traduccion de documentacion oficial y materiales publicos al nahuatl: el modelo traduce espanol ↔ nahuatl con chrF++ de 33,94 en desarrollo, adecuado para borradores que un revisor humano nativo valide antes de publicacion.
- Localizacion de interfaces y textos de aplicaciones para comunidades nahuablantes: permite generar cadenas en varias variedades (nhe, azz, nlv) y ajustar la variante segun la region objetivo.
- Digitalizacion y traduccion de archivos y corpus historicos seculares: el entrenamiento con corpus seculares vivos (sin bleed biblico) lo hace apropiado para material no religioso.
- Preservacion linguistica y creacion de bitextos paralelos: util para generar pares es↔nah y en↔nah que alimenten otros sistemas o estudios linguisticos, con la advertencia de revision humana.
- Investigacion en NMT de bajos recursos: sirve como linea base fuerte y reproducible (pesos abiertos, manifiesto SHA256) para comparar tecnicas de RL y MoE en lenguas indigenas.
- Traduccion asistida en atencion ciudadana: borradores de respuestas en nahuatl a partir de espanol para servicios publicos, con revision posterior por hablantes nativos.
- Soporte a proyectos de educacion bilingue: generacion de glosas y material de apoyo espanol-nahuatl para docentes, siempre con validacion linguistica.

## Benchmarks y rendimiento

Resultados reportados por el autor con pipeline sacrebleu. chrF++ en dev sin fuga (14 splits, 2.100 frases) y test BOUQuET intacto (12 splits, 3.600 frases).

| Modelo | Parametros (activos) | Decodificacion | dev (14 splits) | test BOUQuET (12 splits) | AmericasNLP es→nah (ChrF oficial) |
|---|---|---:|---:|---:|---:|
| NeuralTranslate Qwen4-35B-A3B-Preview | 35B (3B) | MBR@8 | 34,44 | 33,34 | 34,93 |
| NeuralTranslate Qwen4-35B-A3B-Preview | 35B (3B) | Greedy | 33,94 | 32,84 | 33,94 |
| NeuralTranslate Qwen3.5-4B-Preview | 4B (4B) | Greedy | 32,16 | 32,12 | no disponible |
| NeuralTranslate ByT5-Large-Preview | 1,23B (1,23B) | beam=5 | 29,36 | 29,07 | 28,80 |
| AmericasNLP 2023 SOTA publicado | no disponible | no disponible | no disponible | no disponible | 27,25 |
| Qwen4-35B-A3B base zero-shot | 35B (3B) | Greedy | 19,84 | no disponible | 21,11 |
| google/madlad400-3b-mt | 3B (3B) | beam=4 | 18,34 | 17,54 | 18,69 |
| google/madlad400-10b-mt | 10B (10B) | beam=4 | 17,75 | 17,18 | 17,95 |

Desglose por direccion en dev: →NAH 28,58 / 32,15 (raw / INALI) y NAH→ 39,30 en greedy. En test: →NAH 27,84 / 31,47 y NAH→ 37,84.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 111 GB en safetensors; en bf16/fp16 requiere aproximadamente 111 GB de VRAM (sin contar overhead de activaciones y KV cache). No se documentan cuantizaciones oficiales.
- GPU recomendadas: para bf16 completo, multiples A100 80GB o H100 80GB (2-3 GPUs). No se dispone de datos de despliegue en consumer GPU.
- Cabe en consumer GPU: no en precision completa; sin cuantizaciones publicadas no se puede confirmar viabilidad en RTX 4090 (24 GB).
- Opciones de despliegue: la model card menciona vLLM para rollouts de RL; no se detallan otras (llama.cpp, Ollama, TGI) ni conversiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | dev chrF++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralTranslate Qwen4-35B-A3B-Preview | 35B (3B) | no disponible | 33,94 (greedy) | Apache 2.0 | Hugging Face, pesos abiertos |
| NeuralTranslate Qwen3.5-4B-Preview | 4B (4B) | no disponible | 32,16 (greedy) | no disponible | Hugging Face |
| NeuralTranslate ByT5-Large-Preview | 1,23B | no disponible | 29,36 (beam=5) | no disponible | Hugging Face |
| google/madlad400-3b-mt | 3B | no disponible | 18,34 (beam=4) | no disponible | Hugging Face |

El modelo de 35B supera al de 4B en aproximadamente 1,8 chrF++ en dev y al ByT5-Large en unos 4,6 chrF++, a costa de un tamano 28 veces mayor que este ultimo. Frente a MADLAD-400-3B la ventaja es de mas de 15 puntos en dev.

## Limitaciones y advertencias

- Disenado para traduccion de un solo turno; no se documenta comportamiento conversacional multi-turno ni agentes.
- Longitud de contexto no especificada; no se recomienda asumir ventanas largas.
- Riesgo de alucinacion y de traducciones plausibles pero incorrectas en variedades con pocos datos; la model card no cuantifica tasas de error por variedad.
- Sesgos derivados del corpus: aunque se excluyen textos biblicos en la etapa de anneal, el CPT inicial incluye 484.000 documentos cuyo sesgo tematico no se detalla.
- Cobertura limitada a las lenguas declaradas; fuera de ellas el comportamiento no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la calidad en produccion exige revision por hablantes nativos.
- Estado "preview": pesos y receta pueden cambiar; el autor no garantiza estabilidad.
- El dato de parametros totales en safetensors (55.518.065.792) difiere del "35B" declarado en la model card; conviene verificar el conteo real antes de planificar despliegue.
- No se publican cuantizaciones, por lo que el despliegue eficiente en hardware limitado no esta resuelto.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifiesto de pesos SHA256SUMS.json (en el repo): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview/blob/main/SHA256SUMS.json
- AmericasNLP (shared task): https://americasnlp.github.io/
- Meta BOUQuET: https://github.com/facebookresearch/bouquet
- MADLAD-400: https://huggingface.co/google/madlad400-3b-mt
- No se han encontrado en la informacion disponible papers, blogs o demos adicionales del autor.
