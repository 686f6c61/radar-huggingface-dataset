# XiajieGuo/vyutpatti-tangut-4b-rlvr-v3.1

## Resumen

Vyutpatti-Tangut-4B v3.1 es un modelo de lenguaje de 4.441.898.496 parámetros, ajustado por XiajieGuo sobre la base XiajieGuo/vyutpatti-tangut-4b-sft-v3.1, orientado a la filología del tangut (xixia) y a los estudios budísticos. El modelo parte de una arquitectura Qwen3 y ha sido refinado mediante RLVR con GRPO y siete verificadores filológicos, con el objetivo de mejorar la precisión terminológica, la restauración de glosas y la abstención calibrada ante términos inexistentes.

El problema que aborda es la falta de modelos abiertos capaces de trabajar con tangut, una lengua muerta con escritura logográfica y escasa representación en corpus digitales, en tareas como transcripción fonológica, glosado interlineal, traducción, análisis sintáctico y reconstrucción de textos budísticos. La relevancia actual reside en que ofrece una alternativa abierta (licencia Apache 2.0) para pipelines de investigación filológica que requieren salidas verificables y control de alucinaciones, con resultados medidos en un conjunto propio de evaluaciones.

La información disponible indica que el modelo soporta tangut (txg), chino (zh) e inglés (en), se distribuye en formato safetensors con un tamaño de repositorio de 8,9 GB y fue entrenado con 204 prompts verificables y 4 rollouts por prompt en una NVIDIA A100-SXM4-40GB. No se han publicado datos sobre la longitud de contexto, esquemas de cuantización ni detalles completos del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only), según metadatos del modelo base |
| Parametros totales | 4.441.898.496 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors a precisión completa/bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | txg (tangut), zh (chino), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen3, con 4.441.898.496 parámetros totales, y se obtiene por ajuste fino sobre XiajieGuo/vyutpatti-tangut-4b-sft-v3.1. La etapa más reciente documentada es un refinamiento de RLVR con GRPO y siete verificadores filológicos, con `grpo_loss = 0.003`, 204 prompts verificables y 4 rollouts por prompt, ejecutado en una NVIDIA A100-SXM4-40GB.

No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta del repositorio indica un ajuste fino (`finetune`) del modelo SFT v3.1, pero no se detallan los hiperparámetros ni las etapas previas de entrenamiento.

## Capacidades

- Generación de texto y conversación en tangut (txg), chino (zh) e inglés (en), según la model card y las etiquetas del Hub.
- Tareas filológicas específicas de tangut: transcripción y análisis fonológico (phonology_wenhai), traducción, glosado interlineal estilo Leipzig, análisis sintáctico con dependencias estilo Universal Dependencies y restauración de caracteres en textos con lagunas (cloze restore).
- Uso de recuperación aumentada por generación (RAG) en modo few-shot, según las evaluaciones publicadas.
- Abstención calibrada y control de alucinación: en las 40 pruebas anti-alucinación reportadas se alcanza un 98,25% de acierto, con 100,00% en `catalog_id` y en `calibrated_abstention`, y 0,00% en identificación de identificadores falsos (`fake_u1792d`).
- Manejo de léxico budístico fuera de distribución: 62,03% en el conjunto Held-Out Buddhist Lexicon v2.3 de 60 términos.
- Conservación de glosas válidas y de caracteres en textos multi-género: 100,00% en el conjunto Held-Out Leilin V4 de 30 elementos, con 0,00% de prosa arcaica o etiquetas heredadas de la versión V3 y 97,50% de cumplimiento.
- Soporte de `tool calling` / `function calling`: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio) o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Edición filológica asistida de textos tangut: el modelo puede glosar interlinealmente fragmentos con el estándar de Leipzig (evaluación `leipzig_gloss` de 39,80%) y conservar las glosas válidas y los caracteres en pasajes multi-género (100,00% en Leilin V4), lo que resulta adecuado para revisión preliminar de ediciones.
- Control de calidad terminológica en corpus budísticos: con un 62,03% en el léxico budístico fuera de distribución y un 98,25% en pruebas anti-alucinación, sirve como filtro para detectar términos inventados o catalog_id falsos antes de publicación.
- Restauración de lagunas en manuscritos digitalizados: la tarea `cloze_restore` (12,33%) permite proponer caracteres faltantes en transcripciones incompletas, aunque el rendimiento bajo exige validación humana; es útil como primera pasada en flujos de transcripción masiva.
- Análisis sintáctico dependencial de oraciones tangut: la tarea `ud_parse` (22,48%) puede integrarse en pipelines de anotación semi-automática para generar árboles de dependencias iniciales que un filólogo corrija.
- Enseñanza y divulgación de filología tangut: con soporte en txg, zh y en, el modelo puede generar explicaciones bilingües de gramática y vocabulario para estudiantes, siempre que se verifiquen contra fuentes primarias.
- Asistente de investigación con RAG: las evaluaciones se realizaron con Few-Shot RAG, de modo que el modelo está pensado para operar sobre un índice de textos tangut y responder citando catálogos reales, lo que encaja en herramientas internas de consulta bibliográfica.
- Traducción preliminar al chino o al inglés de pasajes budísticos tangut: la tarea `translation` alcanza 55,21%, una cifra que lo hace apto para borradores que luego revisa un especialista.
- Transcripción fonológica de caracteres tangut: `phonology_wenhai` alcanza 80,67%, por lo que puede emplearse en la construcción de tablas fonológicas y en la normalización de transcripciones existentes.

## Benchmarks y rendimiento

Los únicos resultados publicados provienen de las evaluaciones del propio autor en la model card:

| Evaluacion | Resultado |
|---|---|
| Tangut-Bench, media macro de 5 tareas (Few-Shot RAG + GLB Repair) | 42,09% |
| Tangut-Bench: phonology_wenhai | 80,67% |
| Tangut-Bench: translation | 55,21% |
| Tangut-Bench: leipzig_gloss | 39,80% |
| Tangut-Bench: ud_parse | 22,48% |
| Tangut-Bench: cloze_restore | 12,33% |
| Held-Out Buddhist Lexicon v2.3 (60 términos) | 62,03% |
| 40 pruebas anti-alucinación | 98,25% |
| 40 pruebas anti-alucinación: catalog_id | 100,00% |
| 40 pruebas anti-alucinación: fake_u1792d | 0,00% |
| 40 pruebas anti-alucinación: calibrated_abstention | 100,00% |
| Corpus budístico multi-género (80 elementos, Few-Shot RAG) | 57,29% (0,00% fabricación) |
| Held-Out Leilin V4 (30 elementos) | 100,00% glosa válida y conservación de caracteres; 0,00% prosa arcaica/etiquetas V3 heredadas; 97,50% cumplimiento |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa/bf16: aproximadamente 8,9 GB de pesos más el almacenamiento en caché KV; el repositorio ocupa 8,9 GB en safetensors.
- GPU recomendadas para precisión completa: NVIDIA A100-SXM4-40GB (unidad usada durante el entrenamiento GRPO), H100 o GPUs con 24 GB o más.
- GPU de consumo: cabe en GPUs consumer con 16 GB o más en bf16; con cuantización a 8 bits o 4 bits (no documentada en el repositorio) podría ocupar del orden de 4,5 a 9 GB, pero no se suministran ficheros cuantizados.
- Opciones de despliegue: al estar en formato safetensors compatible con Qwen3, es desplegable mediante vLLM, TGI, Transformers o conversión a GGUF con llama.cpp/Ollama; no se documenta un procedimiento específico ni recetas de cuantización en la model card.
- Latencia y throughput: no disponible; no se publican mediciones de velocidad de generación ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (IA abierta para filología tangut o lenguas sin recursos filológicas minoritarias) con datos verificables en la información proporcionada.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-4B v3.1 | 4.441.898.496 | no disponible | Tangut-Bench 42,09%; 98,25% anti-alucinación | Apache 2.0 | Hugging Face (XiajieGuo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación en tareas de baja precisión: `cloze_restore` (12,33%), `ud_parse` (22,48%) y `leipzig_gloss` (39,80%) son bajos, por lo que las salidas en estas tareas deben revisarse por un filólogo antes de usarse en publicaciones o ediciones.
- Dependencia del modo Few-Shot RAG: las evaluaciones reportadas se obtuvieron con RAG; sin recuperación contextual, el rendimiento en glosado y traducción es previsiblemente inferior, aunque no se documentan cifras sin RAG.
- Sesgos: no se documentan análisis de sesgo, pero el modelo está entrenado en dominios especializados (filología tangut, budismo) con datos de autor propio, lo que limita su cobertura fuera de esos dominios.
- Contexto y longitud: la longitud de contexto no está publicada, lo que impide planificar ventanas para documentos largos.
- Idiomas: la cobertura se limita a txg, zh y en; no se garantiza calidad en otras lenguas.
- Licencia: Apache 2.0 permite uso comercial, aunque los datos de entrenamiento (textos budísticos y léxicos) pueden tener restricciones propias que el autor no detalla.
- Etiquetas internas: la evaluación Leilin V4 menciona etiquetas heredadas de la versión V3 y prosa arcaica; aunque su porcentaje es 0,00% en ese conjunto, conviene vigilar la aparición de formatos no deseados en producciones nuevas.
- Frecuencia de actualización: el modelo se creó el 2026-12-29 y no hay garantías de mantenimiento o soporte continuado.
- Cargas y comunidad: el repositorio presenta 0 descargas y 0 likes, por lo que no existe validación independiente ni retroalimentación de usuarios.

## Enlaces

- [Hugging Face: XiajieGuo/vyutpatti-tangut-4b-rlvr-v3.1](https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr-v3.1)
- [Modelo base: XiajieGuo/vyutpatti-tangut-4b-sft-v3.1](https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v3.1)
- [Repositorio de código y evaluaciones: LeonieGUO/vyutpatti-tangut](https://github.com/LeonieGUO/vyutpatti-tangut)
