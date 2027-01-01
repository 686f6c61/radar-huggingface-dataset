# raihan-js/oblik

## Resumen
Oblik es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE), disenado para generacion de texto en bengali e ingles, desarrollado por el usuario raihan-js y publicado bajo licencia Apache 2.0. Se trata de un modelo base entrenado desde cero, no instruido, que nace con un objetivo claro: ofrecer un modelo de pesos abiertos con el bengali como prioridad de diseno, especialmente en el tokenizador, en lugar de tratarlo como un idioma secundario. El modelo se publica en 2026-12-22 y se ha actualizado el 2026-12-31; la model card indica que es la version final v1 con las 12 tareas de evaluacion completadas.

El modelo combina 1.081M de parametros totales con unos 417M activos por token, empleando una arquitectura MoE con 8 expertos enrutados, top-2 seleccionados mas un experto compartido, a lo largo de 16 capas con d_model 2048 y GQA 16q/4kv. La longitud de contexto es de 4.096 tokens y la ventana de vocabulario del tokenizador BPE es de 65.536 tokens, calibrado con una bateria de calidad que exige como maximo 2,2 tokens por palabra en bengali y 1,5 en ingles. Segun la model card, el entrenamiento se ha realizado con un presupuesto reducido de aproximadamente 50 dolares y alrededor de 0,603B de tokens (2.300 pasos x 262.144 tokens por paso), muy por debajo del plan de 6B tokenas que aparece en la hoja de ruta.

La relevancia de Oblik es doble: por un lado, aporta pesos MoE bengali+ingles abiertos y un tokenizador diseinado para una lengua con mas de 230 millones de hablantes, historas larga de retrospectiva. Por otro lado, acompana los pesos con una receta reproducible completa: pipeline de datos, entrenador de tokenizador, bucle de entrenamiento, evaluacion y guia de fine-tuning, todo bajo Apache 2.0. La model card reconoce con honestidad que, con 0,6B tokenas de entrenamiento, es un modelo fundacional y no un producto terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts causal LM (top-2 de 8 expertos enrutados + 1 experto compartido) |
| Parametros totales | 1.081M |
| Parametros activos | 417M (convencion de bloque: expertos top-2 sobre 8 + experto compartido; embeddings y cabeza excluidos) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | bf16 (pesos publicados en bf16); no se documentan otras cuantizaciones en la model card |
| Idiomas soportados | bengali (bn) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codigo personalizado (requiere `trust_remote_code`) |
| Capas | 16 (d_model 2048, GQA 16q/4kv) |
| Tokenizador | BPE, vocabulario 65.536; puerta de calidad: bengali <=2,2 tokens/palabra, ingles <=1,5 |
| Tokens de entrenamiento | 0,603B (2.300 pasos x 262.144 tokens/paso) |
| Precision | bf16 |

## Arquitectura y entrenamiento
Oblik es un transformer causal con arquitectura Mixture-of-Experts de 16 capas, dimension de modelo 2.048 y atencion con GQA de 16 cabezas de consulta y 4 de clave/valor. La capa MoE enruta cada token a los 2 mejores expertos de un total de 8, mas un experto compartido, lo que da 1.081M de parametros totales y 417M activos por token. El diseno busca capacidad total barata a cambio de un coste computacional reducido por token, algo especialmente relevante cuando el presupuesto de entrenamiento es de aproximadamente 50 dolares y la inferencia se plantea sobre CPU.

El entrenamiento se realizo con 0,603B de tokens (2.300 pasos de 262.144 tokens), con una mezcla documentada de 40% bengali, 50% ingles y 10% codigo y matematicas, e imponiendo un suelo del 25% de bengali. Las fuentes incluyen Common Crawl WET (bengali e ingles), Wikipedia en bengali, corpus publicos de noticias en bengali procedentes de Hugging Face y una porcion de codigo y matematicas con licencias permisivas. La model card indica explicitamente que no se han utilizado datos ciudadanos con PII ni datos de NID, y que el borrador basado en la PDPA de Bangladesh de 2026 (si se llega a construir) sera un derivado separado con RAG que no introducira datos crudos de NID en los pesos. No se menciona RLHF, DPO ni entrenamiento por instrucciones: es un modelo base puro.

La innovacion principal es la combinacion de un tokenizador BPE entrenado con una mezcla del 40% de bengali y una puerta de calidad duro (<=2,2 tokens por palabra en bengali), junto con la arquitectura MoE para reducir costes de inferencia. El repositorio incluye el codigo propio del modelo (`model/oblik_model.py`), por lo que la carga requiere `trust_remote_code`.

## Capacidades
- Generacion de texto continuo en bengali e ingles; el modelo completa prompts y produce sintaxis bengali fluida segun los ejemplos de la model card.
- Modelo base (no instruido): no mantiene conversaciones multi-turno ni sigue instrucciones complejas de forma fiable.
- Capacidad de razonamiento y respuesta a preguntas limitada: en Belebele-Bangla obtiene 25,6% de precision (azar 25%) y en QA propio en bengali 6,3% de "contains".
- Capacidad de traduccion no entrenada: en FLORES-200 en->bn el chrF es 0,0014 (casi cero).
- Codigo y matematicas: el 10% del mix de entrenamiento procede de fuentes de codigo y matematicas, pero no hay evaluaciones publicadas especificas.
- Sin tool calling, sin function calling y sin modo agente documentados.
- Sin capacidades de vision ni audio.
- Multilingue limitado a bengali e ingles.
- No usa etiquetas think ni modos de razonamiento especiales.

## Casos de uso
- Generacion de texto en bengali en aplicaciones editoriales: el modelo puede autocompletar parrafos y articulos en bengali con sintaxis fluida y un tokenizador eficiente (<=2,2 tokens por palabra). Es adecuado como pieza base para herramientas de redaccion asistida, siempre que se revise la coherencia factual.
- Punto de partida para fine-tuning en bengali: al ser Apache 2.0 y contar con una receta reproducible (pipeline de datos, bucle de entrenamiento y guia de ajuste), es util como modelo inicial para derivados en tareas concretas de bengali como clasificacion, resumen o QA extractivo.
- Investigacion sobre MoE de bajo coste: la combinacion de 1.081M total / 417M activos, tokenizador calibrado y presupuesto de entrenamiento de ~50 dolares lo convierte en una referencia practica para estudiar el compromiso entre capacidad, enrutamiento y coste computacional.
- Inferencia en CPU y entornos con recursos limitados: la model card subraya el objetivo de servir en CPU; el modelo puede desplegarse en un portatil o contenedor sin GPU mediante `transformers` y el codigo personalizado, aunque el rendimiento real no esta documentado.
- Evaluacion comparativa de tokenizadores para lenguas de bajos recursos: el tokenizador BPE con puerta de calidad bengali sirve como caso de estudio frente a tokenizadores orientados al ingles que fragmentan el bengali.
- Docencia y aprendizaje del ciclo completo de LLM: el repositorio incluye entrenamiento, evaluacion y fine-tuning bajo Apache 2.0, por lo que puede emplearse como material didactico para ensenar a entrenar y evaluar un modelo MoE desde cero.
- Experimentos de destilacion o expansion a partir de un modelo bengali: los pesos MoE bengali+ingles y la hoja de ruta hacia un entrenamiento de 6B de tokens permiten usarlo como semilla para ampliaciones posteriores.

## Benchmarks y rendimiento
Los resultados provienen de `eval/results/2026-12-25-<model>-<task>.json`, en CPU, decodificacion voraz, semilla fija 42 y un arnes y plantilla de prompt identicos para los tres modelos. Belebele con k=5 few-shot y puntuacion por token de respuesta (azar = 25% en 4 opciones); FLORES-200 bn split completo (997 registros) con k=3 en->bn y chrF; QA personalizado con n=237; val-loss sobre los primeros 1.000.000 tokens de cada idioma.

| Benchmark | Oblik | SmolLM2-360M | Qwen3-0.6B |
|---|---|---|---|
| Held-out val loss (bengali) | 3,956 (ppl 52,3) | 0,994 (ppl 2,7) | 1,418 (ppl 4,1) |
| Held-out val loss (ingles) | 3,732 (ppl 41,7) | 2,085 (ppl 8,0) | 2,427 (ppl 11,3) |
| Belebele-Bangla accuracy (n=900) | 25,6% | 23,2% | 27,9% |
| FLORES-200 bn chrF (n=997) | 0,0014 | 0,0029 | 0,0102 |
| QA bengali personalizado (n=237) "contains" | 6,3% | 3,4% | 10,1% |

Advertencias de la propia model card sobre estos numeros: la per-token cross-entropy no es comparable entre tokenizadores distintos, ya que el tokenizador con fallback a bytes de SmolLM2 hace que el bengali sea muy predecible por token; para QA, el exact-match es 0,0 en todos los modelos y el LLM judge es bajo en todo el conjunto (Oblik 0,0%, SmolLM2 0,4%, Qwen3 4,2%), y la metrica discriminante es "contains"; en FLORES-200 todos los modelos base obtienen valores casi nulos y degeneran en bucles de repeticion o cadenas vacias.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: en torno a 2,2 GB de pesos (el tamano del repo es de 2,2 GB), mas estado de la KV cache para 4.096 tokens; no se publican cifras exactas de VRAM pico.
- GPU recomendadas: no hay recomendaciones explicitas en la model card. Con 1.081M de parametros totales y 417M activos, cabe en GPUs de consumo como RTX 3060/4060/4090 sin problema en bf16; para produccion se podria usar A100 o H100, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: si, con margen amplio (pesos en bf16 de ~2,2 GB).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. La model card menciona GGUF y Ollama en la hoja de ruta, no como disponibles en v1. No se documenta integracion con vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion se ejecuto en CPU con decodificacion voraz, lo que sugiere que la inferencia en CPU es viable, pero no se publican numeros de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblik | 1.081M totales / 417M activos (MoE) | 4.096 | bn, en | Apache 2.0 | Hugging Face (69 descargas, 0 likes) |
| SmolLM2-360M | ~360M denso (arquitectura no detallada) | no disponible en la informacion | ingles (tokenizador con fallback a bytes) | no disponible en la informacion | Hugging Face |
| Qwen3-0.6B | ~600M denso (arquitectura no detallada) | no disponible en la informacion | multilingue (no detallado) | no disponible en la informacion | Hugging Face |

En rendimiento, con el arnes y plantilla compartidos, Qwen3-0.6B obtiene mejores resultados que Oblik en Belebele-Bangla (27,9% frente a 25,6%), FLORES-200 bn chrF (0,0102 frente a 0,0014) y QA personalizado (10,1% frente a 6,3%). Oblik supera a SmolLM2-360M en Belebele-Bangla (25,6% frente a 23,2%) y en QA personalizado (6,3% frente a 3,4%), pero queda por debajo en FLORES-200. Las comparativas de val-loss entre modelos son enganosas por la diferencia de tokenizadores, segun advierte la propia model card.

## Limitaciones y advertencias
- Modelo base, no instruido: no sigue instrucciones de chat, no maneja bien prompts conversacionales ni produce respuestas canonicas cortas.
- Sesgos conocidos: no se documentan analisis de sesgos; al entrenarse principalmente con Common Crawl, Wikipedia y noticias en bengali, cabe esperar los sesgos propios de esas fuentes.
- Riesgo de alucinacion alto: la model card lo indica de forma literal ("drifting off-topic and weak on facts") y los resultados en QA (6,3% contains) y FLORES-200 (chrF 0,0014) apuntan a un modelo con debilidades facticas y de traduccion.
- Limitaciones de contexto e idioma: la ventana es de 4.096 tokens, menor que la de muchos modelos contemporaneos; los idiomas documentados son bengali e ingles, y el ingles ha recibido mas tokens del mix (50% frente a 40% bengali).
- Presupuesto de entrenamiento limitado: 0,603B de tokens frente al plan de 6B de la hoja de ruta; es un modelo fundacional con margen de mejora.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor deja claro que la distribucion es una cuenta personal, sin organizacion que respalde el modelo, y que las fuentes de datos como las noticias en bengali conservan sus licencias propias.
- Requiere `trust_remote_code=True` por llevar codigo personalizado en el repo, lo que implica revisar el codigo antes de ejecutarlo en produccion.
- Cuantizaciones GGUF y Ollama estan en la hoja de ruta, no disponibles en la version v1.
- La documentacion de datos advierte sobre derechos de reutilizacion variables en Common Crawl y que no se han usado datos de PII ni NID; cualquier derivado con estos datos debera hacerse como derivado separado con RAG.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/raihan-js/oblik
- Repositorio GitHub: https://github.com/raihan-js/oblik
- Notebook de demostracion en Colab: https://colab.research.google.com/github/raihan-js/oblik/blob/main/notebooks/oblik_demo.ipynb
- Hoja de ruta: https://github.com/raihan-js/oblik/blob/main/ROADMAP.md
- Evaluaciones: `eval/results/2026-12-25-<model>-<task>.json` dentro del repositorio
- Provenance de datos: `data/mixed/provenance.jsonl` dentro del repositorio
