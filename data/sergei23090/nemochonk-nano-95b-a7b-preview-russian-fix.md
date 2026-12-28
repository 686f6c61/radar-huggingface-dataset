# sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix

## Resumen

NemoChonk-Nano-95B-A7B-Preview-russian-fix es un ajuste (fine-tune) del modelo multimodal Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) desarrollado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. El modelo original cuenta con 95.2B parametros totales y 6.7B parametros activos, lo que permite servir inferencia en una sola GPU de gama alta como una H100 o una H200 manteniendo un rendimiento de nivel frontera.

Este repositorio concreto, publicado por el usuario sergei23090 el 25 de diciembre de 2026, aplica una modificacion sobre la matriz de salida (`output.weight`) del checkpoint original para reducir las filtraciones de otros idiomas (scripts no rusos y palabras con caracteres mixtos cirilicos-latinos) en las respuestas generadas en ruso. El modelo acepta texto e imagen como entrada y produce texto, con una ventana de contexto de un millon de tokens.

El ajuste es relevante porque documenta una evaluacion rigurosa con pruebas McNemar pareadas sobre 26.248 preguntas en seis benchmarks (HumanEval, GSM8K, MATH-500, MMLU-Pro, ruMMLU-pro y MGSM-RU) para verificar que la edicion de pesos no degrada capacidades. Los resultados muestran diferencias por debajo de un punto porcentual en todas las suites, con una unica diferencia estadisticamente significativa de -0.54 pp en ruMMLU-pro, compensada por una reduccion de las filtraciones de idioma del 8.8% al 0.6% en textos rusos libres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer; multimodal texto e imagen a texto |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | No disponible (el repo contiene pesos de 66.6 GB; el autor menciona despliegue con vLLM, sin listar formatos cuantizados) |
| Idiomas soportados | 49 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur y or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", con LICENSE.md) |
| Formato de pesos | No disponible explicitamente; repositorio de 66.6 GB compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. Utiliza una arquitectura de mezcla de expertos con 95.2B parametros totales y solo 6.7B activos por token, lo que reduce el coste de inferencia en volumen alto. Es multimodal (texto e imagen como entrada, texto como salida) y soporta un modo de razonamiento con esfuerzo configurable (low, high, max) que permite intercambiar tiempo de respuesta por precision por peticion.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el entrenamiento del modelo base. El detalle especifico de este repositorio es una edicion de la matriz `output.weight` orientada a eliminar filtraciones de scripts no rusos en respuestas en ruso. Segun la evaluacion del autor, la edicion apenas afecta al rendimiento general, aunque el modelo modificado tiende a razonar ligeramente mas largo (990 tokens por respuesta de media frente a 956 del original), lo que provoca que agote el limite de tokens con mayor frecuencia en respuestas de razonamiento extensas.

## Capacidades

- Generacion de texto y razonamiento en modo ajustable (low, high, max) con etiquetas think para razonamiento intermedio.
- Entrada multimodal: texto e imagen, con salida solo de texto.
- Generacion de codigo en multiples lenguajes (HumanEval con 97% de acierto en el checkpoint original).
- Matematicas y resolucion de problemas numericos de varios pasos (GSM8K, MATH-500).
- Comprension y generacion en 49 idiomas, con especial refuerzo en ruso en esta variante.
- Contexto muy largo de hasta 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Capacidad de razonamiento multietapa y modo de esfuerzo de razonamiento configurable por peticion.
- Compatibilidad declarada con vLLM para despliegue servicios.
- La model card no menciona explicitamente tool calling ni function calling, aunque se asocia al pipeline image-text-to-text y a despliegue con vLLM.

## Casos de uso

- Atencion al cliente automatizada en ruso: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, y esta variante reduce significativamente las filtraciones de otros idiomas en las respuestas (del 8.8% al 0.6% en pruebas internas), lo que mejora la naturalidad linguisticа en productos dirigidos a usuarios rusos.
- Procesamiento de documentos extensos con imagenes: analisis de informes, manuales o expedientes que combinan texto e imagenes, aprovechando la ventana de 1M tokens y el bajo coste por token de los 6.7B parametros activos.
- Generacion y revision de codigo: el modelo alcanza el 96.95% en HumanEval en esta variante, lo que lo hace adecuado para asistentes de programacion en entornos con soporte vLLM.
- Resolucion de problemas matematicos y cuantitativos: con 97.42% en GSM8K y 87.20% en MATH-500, puede emplearse en tutoria o automatizacion de calculos academicos.
- Tareas multilingues empresariales: cobertura de 49 idiomas con calidad verificada en MMLU-Pro (85.90%), adecuado para clasificacion, resumen y extraccion de informacion en corpora multilingues.
- Sesiones agenticas prolongadas: el contexto de 1M tokens permite mantener el estado de agentes de larga duracion sin compresion de memoria agresiva.
- Traduccion y localizacion controlada: la reduccion de fugas linguisticas en ruso lo hace apto para generacion de contenido ruso de cara al cliente, evitando artefactos con arábigo, CJK o cirilico-latino mezclado.

## Benchmarks y rendimiento

Datos proporcionados por el autor del repositorio, evaluados con temperature=0 y reasoning_effort=high sobre 26.248 preguntas (52.496 respuestas, 0 fallos de peticion), usando pruebas McNemar pareadas:

| Suite | Preguntas | Original | Russian-Fix | Delta pp | p McNemar |
|---|---:|---:|---:|---:|---:|
| GSM8K (EN) | 1.319 | 97.19 | 97.42 | +0.23 | 0.629 |
| HumanEval (EN) | 164 | 97.56 | 96.95 | -0.61 | 1.000 |
| MATH-500 (EN) | 500 | 87.80 | 87.20 | -0.60 | 0.508 |
| MGSM-RU (RU) | 250 | 94.80 | 95.20 | +0.40 | 1.000 |
| MMLU-Pro (EN) | 12.032 | 85.79 | 85.90 | +0.11 | 0.611 |
| ruMMLU-pro (RU) | 11.983 | 83.31 | 82.77 | -0.54 | 0.013 |

Metodologia de puntuacion: HumanEval ejecutando sus tests en proceso aislado; GSM8K y MGSM-RU por el numero final de la respuesta; MATH-500 por el ultimo `\boxed{}`; MMLU-Pro y ruMMLU-pro por la letra de opcion. Las respuestas sin terminar se contaron inicialmente como incorrectas; se repitieron con limite de 32.768 tokens y la tabla usa esas segundas respuestas. Bajo tres criterios de conteo distintos, la diferencia en ruMMLU-pro oscila entre -0.79 pp (p=0.001) y -0.43 pp (p=0.041), con -0.54 pp (p=0.013) en el criterio principal.

Filtraciones de idioma en textos rusos libres (96 prompts, 1.536 respuestas por modelo, temperature 1.0, top_p 1.0, min_p 0.005):

| Grupo | Respuestas | Original | Russian-Fix | Prompts con fuga (orig.) | Prompts con fuga (fix) |
|---|---:|---:|---:|---:|---:|
| Textos laborales | 512 | 29 (5.7%) | 4 (0.8%) | 16/32 | 3/32 |
| Cotidiano y creativo | 512 | 36 (7.0%) | 3 (0.6%) | 17/32 | 3/32 |
| Explicaciones tecnicas | 512 | 70 (13.7%) | 2 (0.4%) | 26/32 | 2/32 |
| Total | 1.536 | 135 (8.8%) | 9 (0.6%) | 59/96 | 8/96 |

La model card no reporta comparativas con otros modelos externos en benchmarks propios.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 190 GB (95.2B parametros); el tamaño del repositorio es de 66.6 GB, consistente con almacenamiento cuantizado.
- El modelo original declara que cabe en una sola H100 o H200 (80 GB / 141 GB respectivamente) gracias a los 6.7B parametros activos.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en precision completa; no se han publicado resultados de cuantizaciones compatibles con consumo.
- Despliegue declarado: vLLM (etiqueta `vLLM` en la model card). Otros frameworks como llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Se recomienda planificar en funcion de los 6.7B parametros activos para estimar throughput, aunque el estado completo (cache KV y expertos) ocupa mas memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original, mistralai) | 95.2B | 6.7B | 1M | Si (texto e imagen) | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI) |
| NemoChonk-Nano-95B-A7B-Preview-russian-fix (este) | 95.2B | 6.7B | 1M | Si (texto e imagen) | mistral-5-ecosystem-open-weight-license | Hugging Face (sergei23090) |
| Otros modelos MoE abiertos de ~100B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo documenta el modelo original como referencia directa. No se dispone de datos comparativos de benchmarks con modelos equivalentes de otros proveedores.

## Limitaciones y advertencias

- La diferencia en ruMMLU-pro (-0.54 pp, p=0.013) indica una ligera perdida de rendimiento en ruso tras la edicion de pesos; el autor la califica como pequena y estadisticamente fragil, pero es significativa en el criterio principal.
- El modelo modificado razona mas largo (990 tokens por respuesta frente a 956), lo que aumenta el riesgo de respuestas sin terminar en tareas de razonamiento extenso; con 8.192 tokens de limite, el 4.4% de las respuestas no terminaron, y aun con 32.768 tokens, el 0.9% quedaron sin completar.
- No se ha investigado por que algunas respuestas no terminan ni siquiera con 32.768 tokens de limite.
- No se documentan sesgos conocidos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan estudios especificos; deben aplicarse las precauciones habituales en modelos de razonamiento con contexto muy largo.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): los terminos exactos no estan detallados en la informacion, por lo que el uso comercial requiere revisar LICENSE.md.
- Repositorio con 45 descargas y 0 likes en el momento de la consulta; se trata de una publicacion de terceros (sergei23090), no oficial de Mistral AI, lo que implica menor soporte y trazabilidad.
- Etiqueta `region:us` en los metadatos de Hugging Face; verificar requisitos de region para el despliegue.
- El modelo original tiene una ventana de contexto de 1M tokens, pero no se han publicado resultados de rendimiento verificados a longitudes cercanas a ese limite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset ruMMLU-pro: https://huggingface.co/datasets/t-tech/ruMMLU-pro
- Dataset MGSM: https://huggingface.co/datasets/juletxara/mgsm
