# sabiyarn/sabiyarn-abl-m5_s100lugT

## Resumen
Sabiyarn `m5_s100lugT` es un modelo de lenguaje GPT de 50,87 millones de parametros entrenado por sabiyarn, un autor independiente, para realizar una comparacion controlada (ablacion) entre texto humano y texto traducido por traductores propios en tres idiomas africanos de bajos recursos: suajili (sw), yoruba (yo) y luganda (lg). Forma parte de un estudio de ablacion de datos de traduccion (`cpt_2026-11/translation_ablation/DESIGN.md`) con semilla fija 0 en inicializacion, orden de datos y evaluacion.

El modelo se entreno durante 1.000 millones de tokens en 7.629 pasos de 131.072 tokens, con un tokenizador BPE a nivel de byte de 24.576 piezas entrenado sobre el texto humano de los tres idiomas. Su relevancia no reside en capacidades de frontera, sino en servir de referencia reproducible y abierta para investigar como afectan los datos traducidos sinteticamente al modelado de idiomas africanos con recursos limitados.

Con 50,87 M de parametros, el modelo es muy pequeno: el propio autor advierte que se espera un rendimiento cercano al azar en la mayoria de las tareas de comprension, y los resultados de Belebele y AfriMMLU lo confirman (en torno a 0,22-0,26 frente a un azar de 0,25). Su utilidad es experimental y metodologica, no de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) |
| Parametros totales | 50.868.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 131.072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | suajili (sw), yoruba (yo), luganda (lg) |
| Licencia | other (sujeta a los terminos de Gemma; revision de redistribucion pendiente) |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento
El modelo es un GPT de 50,87 M de parametros con tokenizador BPE a nivel de byte de 24.576 piezas, entrenado sobre el texto humano combinado de suajili, yoruba y luganda. El entrenamiento cubrio 1.000 M de tokens distribuidos en 7.629 pasos de 131.072 tokens por paso, con semilla 0 para inicializacion, orden de datos y evaluacion.

Los datos de texto humano provienen de FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 y Wikipedia, y fueron descontaminados frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze. Segun la model card, el texto traducido (presente solo en ejecuciones con una proporcion traducida mayor que cero, como sugiere el sufijo `s100lugT`) procede de traductores propios afinados a partir de corpus en ingles (FineWeb, FineWeb-Edu, DCLM, C4, Wikipedia, Cosmopedia y colecciones de relatos), sin traduccion automatica de terceros ni texto generado por LLM. No se menciona RLHF, DPO ni decodificacion especulativa; la innovacion principal es el diseno experimental de ablacion, no la arquitectura.

## Capacidades
- Generacion de texto autoregresiva en suajili, yoruba y luganda.
- Modelado de lenguaje con resultados de bits por byte informados sobre conjuntos humanos y traducidos.
- Clasificacion de temas y noticias con una senal moderada (SIB-200 y MasakhaNEWS por encima del azar en los tres idiomas).
- Razonamiento de sentido comun muy limitado: XCOPA y XStoryCloze en suajili ligeramente por encima del azar (0,506 y 0,564).
- No hay evidencia de soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito.
- Las etiquetas de idioma (`sw`, `yo`, `lg`) estan declaradas en metadatos, pero el modelo no dispone de un sistema de control de idioma documentado.

## Casos de uso
- Investigacion sobre datos sinteticos en idiomas africanos: el modelo permite comparar, con semilla y tokenizador fijos, el efecto de distintas proporciones de texto traducido frente a texto humano en bits por byte, gracias a su diseno de ablacion documentado.
- Linea base de referencia en papers y evaluaciones: al ser pequeno y reproducible, sirve como punto de partida para nuevas arquitecturas o metodos de datos antes de escalar a modelos mayores.
- Validacion de tokenizadores subword para suajili, yoruba y luganda: el BPE de 24.576 piezas entrenado sobre texto humano se puede reutilizar o analizar en estudios de cobertura de vocabulario.
- Clasificacion de texto tematico en suajili: SIB-200 (0,809) y MasakhaNEWS (0,840) sugieren un uso exploratorio para categorizacion de articulos o corpus periodisticos monolingues.
- Experimentos academicos de descontaminacion: las fuentes y los conjuntos de descontaminacion declarados permiten reproducir paradigmas de limpieza de datos en idiomas de bajos recursos.
- Ensenanza y demostracion: el modelo ocupa unos 0,1 GB en el repositorio, por lo que se puede cargar y ejecutar en portatiles o en entornos docentes para ilustrar el ciclo completo de entrenamiento y evaluacion de un LM de 50 M de parametros.
- Exploracion de sesgo y calidad linguistica: los bits por byte por fuente (HPLT frente a Wikipedia en luganda, por ejemplo) permiten analizar la heterogeneidad de dominios en corpus africanos.

## Benchmarks y rendimiento

Bits por byte (menor es mejor):

| Conjunto | swh | yor | lug |
|---|---|---|---|
| Test humano reservado | 1,1602 | 1,3488 | 2,7653 |
| Dev humano reservado | 1,0270 | 1,2728 | 1,9096 |
| Test traducido reservado | 1,1525 | 0,9964 | 0,9741 |

Vistas adicionales de bits por byte: FLORES+ (dev+devtest) da 1,3961 en swahili, 1,8444 en yoruba y 2,3444 en luganda. En luganda, el test humano esta dominado por unos pocos hosts de HPLT: HPLT2 marca 3,0931 frente a 1,7780 en Wikipedia o 1,8218 en FineWeb-2.

Precisiones en tareas de comprension (una semilla):

| Tarea | Precision | Azar | n |
|---|---|---|---|
| belebele_swh | 0,249 | 0,25 | 900 |
| afrimmlu_swh | 0,226 | 0,25 | 500 |
| belebele_yor | 0,217 | 0,25 | 900 |
| afrimmlu_yor | 0,236 | 0,25 | 500 |
| belebele_lug | 0,259 | 0,25 | 900 |
| afrimmlu_lug | 0,236 | 0,25 | 500 |
| xcopa_swh | 0,506 | 0,50 | 500 |
| xstorycloze_swh | 0,564 | 0,50 | 1511 |
| sib200_swh | 0,809 | 0,14 | 204 |
| masakhanews_swh | 0,840 | 0,14 | 476 |
| afrixnli_swh | 0,408 | 0,33 | 600 |
| sib200_yor | 0,623 | 0,14 | 204 |
| masakhanews_yor | 0,905 | 0,20 | 411 |
| afrixnli_yor | 0,388 | 0,33 | 600 |
| sib200_lug | 0,608 | 0,14 | 204 |
| masakhanews_lug | 0,919 | 0,20 | 223 |
| afrixnli_lug | 0,375 | 0,33 | 600 |
| xnli_swh | 0,515 | 0,33 | 5010 |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,1-0,2 GB en FP32 (50,87 M de parametros) y menos de 0,1 GB en cuantizacion de 8 o 4 bits. El repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU es sobrecapacitada; el modelo cabe en CPU y en GPUs de consumo basicas (GTX 1650, RTX 3060 y superiores).
- Cabe sin problemas en GPU de consumo (RTX 2060, RTX 4090, laptops con 4-8 GB de VRAM) y tambien en CPU.
- Opciones de despliegue: al publicarse solo en PyTorch/safetensors, la ruta directa es transformers o PyTorch nativo. No hay versiones GGUF, Ollama ni cuantizaciones publicadas. vLLM y TGI no lo soportan de forma documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano se espera una generacion muy rapida en hardware moderno, pero no hay cifras publicadas.
- Longitud de contexto de inferencia: no documentada, lo que puede limitar la generacion de secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas objetivo | Licencia | Datos/benchmarks publicados |
|---|---|---|---|---|---|
| sabiyarn-abl-m5_s100lugT | 50,87 M | no disponible | sw, yo, lg | other (terminos de Gemma) | bits por byte y tareas de clasificacion |
| Alternativas publicas de 50-150 M para sw/yo/lg | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma escala y los mismos tres idiomas; la comparativa queda abierta y el propio estudio de ablacion actua como referencia interna entre sus ejecuciones.

## Limitaciones y advertencias
- Tamano muy reducido: en Belebele, AfriMMLU y la mayoria de tareas el rendimiento esta en el azar o por debajo para suajili y yoruba; no es apto para tareas de razonamiento.
- Calidad desigual en luganda: bits por byte de 2,7653 en el test humano reservado, con fuerte dependencia de hosts de HPLT (3,0931 en HPLT2), lo que puede introducir sesgos de dominio y ruido en las metricas.
- Una unica semilla: todos los resultados son de una sola ejecucion (semilla 0), sin barras de error.
- Riesgo de alucinacion alto en generacion libre dado el tamano y los datos; ademas, existe riesgo de mezcla de idiomas y salidas incoherentes en prompts largos.
- Restricciones de licencia: los traductores subyacentes derivan de Gemma, por lo que el modelo queda sujeto a los Terminos de Uso de Gemma (`https://ai.google.dev/gemma/terms`). El autor senala que la revision legal sobre redistribucion esta pendiente, por lo que el uso comercial o la redistribucion no estan claros.
- Datos con terminos heterogeneos: MADLAD-400 tiene sus propios terminos, aun no confirmados por el autor.
- No hay contexto maximo documentado ni plantilla de prompt, lo que complica su uso en aplicaciones de produccion.
- El modelo no dispone de pipeline declarado en el Hub ni de cuantizaciones, y es un artefacto experimental no pensado para despliegue.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sabiyarn/sabiyarn-abl-m5_s100lugT
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Documento de diseno citado en la model card (`cpt_2026-11/translation_ablation/DESIGN.md`): no disponible como enlace publico en la informacion proporcionada.
