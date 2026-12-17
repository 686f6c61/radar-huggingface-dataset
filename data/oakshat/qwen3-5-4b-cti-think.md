# Oakshat/Qwen3.5-4B-CTI-Think

## Resumen

Qwen3.5-4B-CTI-Think es un ajuste fino de Qwen/Qwen3.5-4B, desarrollado por Oakshat, especializado en inteligencia de amenazas (CTI, cyber threat intelligence). El modelo recibe la descripcion de una vulnerabilidad CVE y devuelve, tras un razonamiento breve y legible, su causa raiz en forma de CWE o su vector de severidad CVSS v3.1. Resuelve un problema operativo concreto: la asignacion manual de CWE y CVSS a los CVE publicados en NVD, que es lenta y propensa a inconsistencias.

El ajuste se realizo con Adaption AutoScientist sobre el conjunto Oakshat/cti-nvd-sft, compuesto por 44.406 ejemplos CVE extraidos de NVD, cada uno con su traza de razonamiento. El modelo tiene aproximadamente 4.000 millones de parametros, hereda la arquitectura y los ficheros de Qwen3.5-4B y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que demuestra que un modelo de 4B con un razonamiento acotado (unos 540 tokens por respuesta en mapeo CWE y unos 970 en prediccion CVSS) puede superar a GPT-4o-mini en la tarea CTI-RCM de CTIBench y mantener un rendimiento solido sobre CVE publicados despues de la fecha de corte de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | Aproximadamente 4B (modelo base Qwen3.5-4B; recuento exacto no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; la evaluacion con vLLM se realizo con `max_model_len=6144` |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precision completa; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y conserva su arquitectura y sus ficheros, por lo que es compatible con cualquier runtime que soporte el modelo base. El ajuste fino se realizo con Adaption AutoScientist, un proceso de busqueda automatizada de hiperparametros, sobre el dataset Oakshat/cti-nvd-sft. La configuracion final seleccionada fue LoRA con rango 64, tasa de aprendizaje 2e-4 y 3 epocas sobre 44.406 filas.

El proceso de seleccion se hizo sin tocar los conjuntos de test: se usaron dos conjuntos de desarrollo propios (dev y dev2, con 1.000 + 1.000 CVE de 2023 disjuntos del entrenamiento) y solo se aceptaban cambios que mejorasen en ambos. La ronda 3, con 17.892 filas nuevas de mezcla natural, mejoro las cuatro metricas de desarrollo respecto a la ronda 2 (dev RCM 71,8 frente a 69,6; dev VSP 0,693 frente a 0,806). CTIBench y el conjunto de CVE frescos se evaluaron una sola vez sobre los modelos finales.

La innovacion principal es el formato de razonamiento corto y acotado: el modelo genera una traza de pensamiento de aproximadamente 540 tokens en mapeo CWE y 970 en prediccion CVSS, frente a los 3.619 tokens de media del modelo base con thinking activado (donde 749 de 1.000 respuestas quedaban sin terminar a 4.096 tokens). Los datos de entrenamiento se generaron con Adaption Adaptive Data y se revisaron con Adaption Visualize.

## Capacidades

- Razonamiento con traza visible: genera etiquetas think con un razonamiento breve antes de la respuesta final, lo que permite auditar por que se asigna un CWE o un CVSS concreto.
- Mapeo de causa raiz CVE a CWE (tarea CTI-RCM): clasificacion de la debilidad subyacente a partir de la descripcion del CVE.
- Prediccion de severidad CVE a CVSS v3.1 (tarea CTI-VSP): generacion del vector CVSS y de la puntuacion base.
- Generacion de texto y conversacion multi-turno en el dominio de ciberseguridad.
- Clasificacion de texto en el dominio CTI.
- Capacidad multimodal heredada del modelo base (tag `image-text-to-text`), aunque la evaluacion se hizo con imagen y video desactivados (`limit_mm_per_prompt={"image": 0, "video": 0}`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Triaje automatizado de CVE en NVD: el modelo lee la descripcion de un CVE recien publicado y propone un CWE con una traza de razonamiento auditable. Con 74,4 de accuracy en CTIBench RCM y 62,4 en CVE frescos de octubre-noviembre de 2026, es adecuado para prellenar la clasificacion que despues revisa un analista.
- Priorizacion de parches por severidad: a partir de la descripcion del CVE, el modelo genera el vector CVSS v3.1 y la puntuacion base (MAD de 0,677 en CTIBench VSP), lo que permite ordenar la cola de remediacion sin esperar a la puntuacion oficial.
- Enriquecimiento de inventarios de vulnerabilidades: integrado en un pipeline que consume feeds de NVD, el modelo anota cada CVE con CWE y CVSS antes de almacenarlo en una base de datos de activos, reduciendo el trabajo manual de clasificacion.
- Revision de informes de bug bounty: el modelo puede analizar la descripcion de una vulnerabilidad reportada y proponer la debilidad CWE correspondiente, con la traza de razonamiento como justificacion para el triaje humano.
- Generacion de alertas explicables: al incluir la traza de pensamiento, el modelo permite construir alertas en las que el analista ve el razonamiento (por ejemplo, por que se descarta CWE-287 y se elige CWE-862) en lugar de una etiqueta opaca.
- Analisis de tendencias de debilidades: procesando lotes de CVE con el modelo se pueden agregar las CWE asignadas para detectar patrones de debilidad por producto o por tipo de plugin, algo util para equipos de seguridad de aplicaciones.
- Formacion y documentacion tecnica: la traza de razonamiento sirve como material didactico para explicar a analistas junior como se deduce un CWE a partir de la descripcion de una vulnerabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en CTIBench (NeurIPS 2024), con 1.000 items de RCM y 1.000 de VSP. RCM es accuracy (mayor es mejor); VSP es la diferencia absoluta media entre la puntuacion CVSS base predicha y la real (menor es mejor). Los numeros de GPT-4o-mini son los reportados en la model card de Foundation-Sec-8B.

| Modelo | CTI-RCM | CTI-VSP (MAD) |
|---|---|---|
| GPT-4o-mini (reportado) | 65,5 | 0,79 |
| Qwen3.5-4B base, thinking off | 57,0 | 1,319 |
| Qwen3.5-4B-CTI (sin thinking) | 73,0 | 0,543 |
| Qwen3.5-4B-CTI-Think (este modelo) | 74,4 (strict 74,3; IC 95% 71,5-76,9) | 0,677 (IC 95% 0,615-0,741) |

Conjunto de CVE frescos (1.000 RCM y 550 VSP publicados en octubre y noviembre de 2026, posteriores a todos los datos de entrenamiento):

| Modelo | Fresh RCM | Fresh VSP (MAD) |
|---|---|---|
| Qwen3.5-4B base, thinking off | 30,3 (strict 28,6) | 1,345 (strict 2,053) |
| Qwen3.5-4B-CTI-Think | 62,4 (strict 62,3) | 0,921 |

Todas las mejoras sobre el modelo base son estadisticamente significativas (McNemar emparejado p < 1e-40 para RCM; intervalos de confianza bootstrap del 95% alejados de cero para VSP). El modelo agoto tokens en 1 de los 2.000 items de CTIBench.

Comparacion con el modelo base con thinking activado en el conjunto de desarrollo RCM: el base promedia 3.619 tokens por respuesta, con 749 de 1.000 respuestas sin terminar a 4.096 tokens y una accuracy strict del 20,6%, frente al 71,8% de este modelo. Sobre las 247 respuestas que el base si completo, alcanzo 83,4%, pero se trata de los casos faciles.

Frente a la variante sin thinking (Qwen3.5-4B-CTI), este modelo esta a la par en mapeo CWE (74,4 frente a 73,0; p = 0,25) y es peor en CVSS (0,677 frente a 0,543). El autor recomienda esta variante si se necesita la traza de razonamiento y la variante sin thinking si priman la velocidad y la precision en CVSS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 9,7 GB en safetensors, lo que corresponde a pesos en precision completa (BF16/FP16) de un modelo de unos 4B parametros mas ficheros auxiliares; en BF16 los pesos rondarian los 8 GB y la KV cache depende de la longitud de contexto elegida (la evaluacion uso `max_model_len=6144`).
- GPU recomendadas: no disponibles en la informacion proporcionada. La evaluacion se realizo con vLLM, lo que implica GPUs con soporte CUDA y memoria suficiente para el modelo en BF16.
- Cabe en GPU de consumo: no confirmado en la informacion disponible. Con cuantizacion a 4 bits (no documentada en el repo) un modelo de 4B suele caber en GPUs de 8-12 GB, pero el autor no publica cuantizaciones.
- Opciones de despliegue: vLLM es el runtime documentado en la model card; al compartir arquitectura y ficheros con Qwen3.5-4B, deberia funcionar en cualquier runtime que soporte ese modelo base, aunque no se detallan otras opciones.
- Latencia y throughput estimados: no disponibles. La model card solo cuantifica el coste en tokens de la traza de razonamiento (unos 540 tokens en RCM y unos 970 en VSP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CTI-RCM | CTI-VSP (MAD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-CTI-Think | ~4B | No disponible (evaluado a 6144) | 74,4 | 0,677 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-CTI (sin thinking) | ~4B | No disponible | 73,0 | 0,543 | No disponible | Hugging Face |
| Qwen3.5-4B base (thinking off) | ~4B | No disponible | 57,0 | 1,319 | No disponible | Hugging Face |
| GPT-4o-mini (reportado) | No disponible | No disponible | 65,5 | 0,79 | Propietaria | API |

El modelo supera a GPT-4o-mini en mapeo CWE (74,4 frente a 65,5) y mejora tambien en MAD de CVSS (0,677 frente a 0,79), con la ventaja anadida de ser ejecutable en local bajo licencia Apache 2.0. Frente a su variante sin thinking, gana en RCM, pierde en VSP y anade la traza de razonamiento auditable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada. Al entrenarse solo con datos de NVD en ingles, el rendimiento fuera de ese dominio y de ese idioma no esta caracterizado.
- Riesgo de alucinacion: el modelo genera CWE y vectores CVSS a partir de descripciones de CVE; no se han publicado tasas de error especificas fuera de CTIBench y del conjunto fresco. En CVE frescos el MAD de CVSS sube a 0,921 frente a 0,677 en CTIBench, lo que indica degradacion con datos posteriores al entrenamiento.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se documenta y la evaluacion se hizo con 6.144 tokens. El modelo base con thinking activado agotaba tokens con frecuencia, lo que sugiere que el presupuesto de generacion debe controlarse en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B, que no se detalla en la informacion disponible.
- Caveat para produccion: el autor advierte que este modelo es peor que la variante sin thinking en prediccion CVSS (0,677 frente a 0,543) y que la ganancia en RCM sobre esa variante no es estadisticamente significativa (p = 0,25). Elegir esta variante solo si se necesita la traza de razonamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 14 de diciembre de 2026, por lo que no cuenta con validacion independiente de la comunidad.
- La evaluacion se realizo con imagen y video desactivados; el comportamiento multimodal heredado del modelo base no esta evaluado para tareas CTI.
- El autor indica que las metricas de GPT-4o-mini provienen de la model card de Foundation-Sec-8B y no de una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oakshat/Qwen3.5-4B-CTI-Think
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante sin thinking: https://huggingface.co/Oakshat/Qwen3.5-4B-CTI
- Dataset de entrenamiento: https://huggingface.co/datasets/Oakshat/cti-nvd-sft
- Dataset de evaluacion CTIBench: https://huggingface.co/datasets/AI4Sec/cti-bench
