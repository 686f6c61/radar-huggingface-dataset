# Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview

## Resumen

NeuralTranslate Nahuatl 35B-A3B Preview es un modelo de traduccion automatica neuronal especializado en lenguas indigenas de Mexico y Centroamerica (nahuatl y pipil) desarrollado por Thermostatic. Se construye sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos, afinada mediante un pipeline de post-entrenamiento que combina CPT anclado, SFT y RL con GSPO sobre 256 expertos.

El modelo resuelve un problema concreto: la traduccion de baja y muy baja recursos entre espanol/ingles y siete variantes de nahuatl y pipil (nah, nhe, nhw, azz, nlv, nhn, nci, ppl). Su relevancia actual radica en que establece el record historico en la tarea AmericasNLP es→nah con un ChrF de 34,93 usando MBR@8 (frente al SOTA publicado de 27,25 en 2023), y mantiene un rendimiento solido en direccion NAH→ con 39,53 en dev.

El modelo esta etiquetado como "preview" y el propio autor recomienda, para despliegue diario en una sola GPU de consumo, su modelo hermano mas pequeno de 4B (neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview), que obtiene mejor puntuacion global en Meta BOUQuET con un solo pase greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre Qwen4, transformer con 40 capas y tabla PLE de n-gramas en capa 2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor menciona soporte en transformers >= 5.27 y vLLM) |
| Idiomas soportados | nah, nhe, nhw, azz, nlv, nhn, nci, ppl (variantes de nahuatl y pipil), es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 111 GB |
| Numero de expertos | 256 (mencionado en la receta de RL GSPO) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 35B parametros totales con 3B activos por token, heredado de Qwen4-35B-A3B. Incluye una tabla de embeddings n-grama PLE (Layer-2 PLE) de aproximadamente 38 GB que, segun el quickstart del autor, debe mantenerse en RAM de CPU mientras las 40 capas del transformer (~65,5 GB en BF16) se colocan en una GPU de 80 GB. Esta separacion es una innovacion practica para hacer viable la inferencia en hardware de gama alta pero no infinita.

El entrenamiento se estructura en tres fases documentadas: Stage-1 con CPT anclado sobre MoE y "Living Secular Anneal" (484k + 126k documentos); Stage-2 con SFT sin fuga de datos (Zero-Bleed SFT), que alcanza 31,95 de ChrF; y Stage-3A/3B/3C con RL usando GSPO sobre 256 expertos, que eleva el resultado a 33,94 greedy y 34,44 con MBR@8. El autor declara 0% de objetivos sinteticos de entrenamiento en nahuatl y 0% de fuga de benchmarks, verificado con LeakGuardV4. Todos los pesos estan verificados con manifiesto SHA256 en SHA256SUMS.json.

## Capacidades

- Traduccion automatica bidireccional entre espanol/ingles y siete variantes de nahuatl y pipil (nah, nhe, nhw, azz, nlv, nhn, nci, ppl).
- Traduccion es→nah y NAH→es con soporte para variantes dialectales especificadas en el prompt (por ejemplo, "nahuatl de la Huasteca Oriental (nhe)").
- Generacion de texto condicionada por prompt de chat mediante apply_chat_template.
- Decodificacion greedy y decodificacion con MBR@8 (Minimum Bayes Risk con 8 candidatos), esta ultima con mejor ChrF.
- Capacidad de seguir instrucciones de formato estricto ("Responde solo con la traduccion").
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentacion publica y material administrativo al nahuatl: el modelo puede traducir textos largos del espanol a variantes especificas de nahuatl, util para gobiernos y ONG que necesitan publicar contenido en lenguas indigenas con calidad superior a los sistemas NMT genericos (ChrF 34,93 frente a 18,69 de madlad400-3b-mt).
- Localizacion de interfaces y contenidos digitales: integrado en un pipeline de traduccion por lotes con vLLM, el modelo traduce cadenas de UI y articulos de ayuda al nahuatl, especificando la variante dialectal en el prompt.
- Investigacion linguistica y preservacion de lenguas: el modelo sirve como herramienta de anotacion asistida y generacion de corpus paralelos para linguistas que trabajan con variedades de nahuatl, aprovechando su cobertura de siete codigos ISO.
- Traduccion inversa (NAH→es) para acceso a contenido en lenguas indigenas: con 39,53 ChrF en dev y 38,24 en test bloqueado, el modelo permite digitalizar y hacer accesible contenido escrito en nahuatl a hablantes de espanol.
- Sistemas de atencion ciudadana multilingue: desplegado en un servicio de chat o formulario, el modelo traduce consultas y respuestas entre espanol y nahuatl, con la variante configurable segun la region del usuario.
- Evaluacion comparativa de modelos de traduccion de bajos recursos: el modelo y sus benchmarks publicados (dev, locked test, AmericasNLP) sirven como referencia para investigadores que desarrollan nuevos sistemas NMT para lenguas indigenas.
- Generacion de subtitulos y transcripciones traducidas: en pipelines de video, el modelo traduce guiones del espanol al nahuatl para audiencias hablantes de la lengua.

## Benchmarks y rendimiento

Los resultados publicados por el autor usan el mismo pipeline de sacrebleu y prompts por defecto sin modificar. La tabla siguiente resume los datos principales:

| Metrica | Greedy | MBR@8 |
|---|---|---|
| Dev ALL (14 splits, 2.100 frases) | 33,94 | 34,44 |
| Locked Test ALL (3.600 frases) | 32,84 | 33,34 |
| Locked Test →NAH (Raw / INALI) | 27,84 / 31,47 | 28,45 / 32,13 |
| Locked Test NAH→ | 37,84 | 38,24 |
| Dev →NAH (Raw / INALI) | 28,58 / 32,15 | 29,34 / 32,85 |
| Dev NAH→ | 39,30 | 39,53 |
| AmericasNLP es→nah (ChrF oficial) | 33,94 | 34,93 |

Comparativa con modelos de la misma tarea (ChrF, segun tabla del autor):

| Modelo | Parametros | AmericasNLP es→nah | Dev ALL |
|---|---|---|---|
| NeuralTranslate 35B-A3B (MBR@8) | 35B (3B activos) | 34,93 | 34,44 |
| NeuralTranslate 35B-A3B (Greedy) | 35B (3B activos) | 33,94 | 33,94 |
| Qwen3.5-4B Preview (Stage-2 Soup) | 4B | no disponible | 32,16 |
| ByT5-Large Preview (beam=5) | 1,23B | 28,80 | 29,36 |
| AmericasNLP 2023 SOTA publicado | no disponible | 27,25 | no disponible |
| google/madlad400-3b-mt (beam=4) | 3B | 18,69 | 18,34 |
| google/madlad400-10b-mt (beam=4) | 10B | 17,95 | 17,75 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 65,5 GB para las 40 capas del transformer en GPU, mas unos 38 GB de la tabla PLE de n-gramas en RAM de CPU. Total en GPU: ~66 GB; RAM adicional: ~38 GB.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100 80GB) para alojar las 40 capas en BF16. El quickstart del autor asume explicitamente una GPU de 80 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 sin cuantizacion agresiva; no se documentan recetas de cuantizacion para este modelo.
- Opciones de despliegue: transformers >= 5.27 (con trust_remote_code=True) y vLLM, segun el quickstart.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ChrF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralTranslate 35B-A3B Preview | 35B (3B activos) | no disponible | 34,93 MBR@8 / 33,94 greedy (AMNLP es→nah) | Apache 2.0 | Hugging Face |
| NeuralTranslate Qwen3.5-4B KL-SDOA | 4B | no disponible | 30,54 greedy (AMNLP es→nah), 35,06 locked test ALL | no disponible en la informacion | Hugging Face |
| ByT5-Large Preview | 1,23B | no disponible | 28,80 (beam=5) | no disponible | Hugging Face |
| google/madlad400-3b-mt | 3B | no disponible | 18,69 (beam=4) | no disponible | Hugging Face |
| google/madlad400-10b-mt | 10B | no disponible | 17,95 (beam=4) | no disponible | Hugging Face |

El modelo 35B-A3B destaca en la direccion es→nah (record AmericasNLP) pero el 4B hermano obtiene mejor puntuacion global en Meta BOUQuET y es mas adecuado para despliegue en una sola GPU de consumo.

## Limitaciones y advertencias

- Etiqueta "preview": el autor indica que no es la version recomendada para despliegue diario; recomienda el modelo 4B para ese caso.
- Requisitos de hardware elevados: ~66 GB de VRAM en GPU mas ~38 GB de RAM de CPU, lo que excluye GPU de consumo sin cuantizacion no documentada.
- Cobertura limitada a siete variantes de nahuatl/pipil y a espanol/ingles; no se documenta soporte para otras lenguas indigenas de la region.
- Riesgo de alucinacion en traduccion de terminologia tecnica o cultural sin equivalentes documentados; no se publican tasas de error por dominio.
- Sesgos potenciales derivados de los datos de entrenamiento (484k + 126k documentos) no cuantificados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como "preview" y sin garantias de soporte.
- La evaluacion usa prompts por defecto sin modificar; el rendimiento en prompts personalizados o con contexto largo no esta documentado.
- No se documentan resultados de cuantizacion (GGUF, INT8, etc.) ni latencias de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Modelo hermano 4B recomendado: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifiesto de integridad: SHA256SUMS.json (en el repositorio de Hugging Face)
- Recursos graficos de benchmarks: assets/benchmark_overall_comparison.png, assets/4b_frontier_progression.png, assets/per_variety_breakdown.png, assets/americasnlp_sota_comparison.png (en el repositorio de Hugging Face)
