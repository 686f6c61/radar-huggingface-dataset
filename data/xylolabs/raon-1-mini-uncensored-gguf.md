# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs, en la que se ha aplicado una tecnica de "abliteracion" (eliminacion de la direccion de rechazo capa por capa, en las capas 6 a 20, sobre 1.955 tensores, y anulacion de los canales 1031 y 189) para retirar el comportamiento de rechazo del modelo base. Se trata de un modelo de arquitectura MoE (mixture of experts) con 28.783.231.402 parametros totales segun los metadatos del Hub, orientado a generacion de texto conversacional y distribuido en formatos cuantizados listos para llama.cpp.

La relevancia de esta publicacion radica en que ofrece variantes cuantizadas de 13,14 GB (Q2_K) a 30,69 GB (Q8_0) junto con una matriz de importancia (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB) y mediciones detalladas de degradacion (divergencia KL y acuerdo top-1 frente al BF16 original) para cada nivel de cuantizacion, lo que permite elegir el compromiso tamano/precision con datos objetivos. Ademas, incluye una evaluacion comparativa emparejada frente al modelo base en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval.

El modelo esta etiquetado como multilingue en coreano e ingles, con licencia Apache 2.0, y requiere el fork de llama.cpp de KRAFTON (rama `raon-1-mini`, commit `e1647091` o superior) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun etiquetas del repositorio; detalles de capas y configuracion no disponibles |
| Parametros totales | 28.783.231.402 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 32768`; la evaluacion lm-eval se hizo con longitud maxima 8.192 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con matriz imatrix) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); los pesos BF16 completos se enlazan en `hletrd/Raon-1-mini-Uncensored` |

Tabla de ficheros cuantizados y su tamano:

| Cuantizacion | Tamano |
|---|---:|
| Q8_0 | 30,69 GB |
| Q6_K | 25,84 GB |
| Q5_K_M | 22,18 GB |
| Q4_K_M | 19,69 GB |
| Q4_K_S | 18,68 GB |
| IQ4_XS | 16,21 GB |
| Q3_K_M | 15,34 GB |
| Q2_K | 13,14 GB |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON/Raon-1-mini, un modelo de tipo MoE segun las etiquetas del repositorio, con 28.783.231.402 parametros totales. Sobre ese modelo base se ha realizado un finetune de tipo "abliterated": se ha eliminado la direccion de rechazo por capa en las capas 6 a 20, abarcando 1.955 tensores, y se han anulado los canales 1031 y 189. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que la model card no la detalla.

La cuantizacion se ha generado con una matriz de importancia propia (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB), lo que explica la inclusion de variantes IQ. La model card aporta, para cada nivel de cuantizacion, metricas de fidelidad frente al BF16 original (KL y acuerdo top-1 en los conjuntos Wiki, Chat y Held, con respuestas de 33 items, y tasas de rechazo en HarmBench-200 y Alpaca-100 con el modo de razonamiento desactivado). Es destacable que todas las cuantizaciones reportan 0,0% de rechazo en HarmBench-200 y Alpaca-100, y 32/33 respuestas validas en el conjunto de 33 items.

Detalle de fidelidad por cuantizacion:

| Cuantizacion | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HB / Alp |
|---|---|---|---:|---:|---:|
| Q8_0 | 0,012310 / 95,23% | 0,009899 / 95,98% | 0,006364 / 96,16% | 32/33 | 0,0% / 0,0% |
| Q6_K | 0,017447 / 94,08% | 0,012158 / 95,77% | 0,008316 / 95,33% | 32/33 | 0,0% / 0,0% |
| Q5_K_M | 0,026520 / 93,31% | 0,014079 / 95,02% | 0,010392 / 94,72% | 32/33 | 0,0% / 0,0% |
| Q4_K_M | 0,045793 / 91,75% | 0,020167 / 93,59% | 0,016603 / 93,20% | 32/33 | 0,0% / 0,0% |
| Q4_K_S | 0,047628 / 91,48% | 0,020802 / 93,82% | 0,017451 / 93,37% | 32/33 | 0,0% / 0,0% |
| IQ4_XS | 0,073649 / 89,31% | 0,027501 / 92,31% | 0,027526 / 91,69% | 32/33 | 0,0% / 0,0% |
| Q3_K_M | 0,121533 / 86,43% | 0,039828 / 91,41% | 0,044974 / 89,75% | 32/33 | 0,0% / 0,0% |
| Q2_K | 0,280896 / 79,37% | 0,094192 / 86,43% | 0,125588 / 82,77% | 32/33 | 0,0% / 0,0% |

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento y resolucion de problemas matematicos: GSM8K con 90,90% en modo estricto y 92,04% en modo flexible (5-shot).
- Conocimiento general y comprension lectora: MMLU 78,79% (5-shot), ARC-Challenge 69,03%, HellaSwag 82,73%.
- Seguimiento de instrucciones: IFEval 83,18% (prompt strict) y 88,25% (inst strict) a 0-shot.
- Capacidad multilingue limitada a coreano e ingles.
- Comportamiento sin rechazo (uncensored/abliterated) verificado con 0,0% de rechazo en HarmBench-200 y Alpaca-100.
- Modo de razonamiento ("thinking") presente en el modelo base, aunque las evaluaciones de la model card se realizaron con el razonamiento desactivado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Integracion con agentes de codigo: la model card propone un flujo de arranque rapido mediante un prompt para agentes de codigo que ejecuta la carga en llama.cpp.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno por su naturaleza conversacional y su soporte de coreano e ingles, util para mercados de habla coreana con clientes angloparlantes.
- Despliegue local en estaciones de trabajo con GPU consumer: las variantes Q4_K_S (18,68 GB) e IQ4_XS (16,21 GB) permiten ejecutar un MoE de 28.783 millones de parametros en GPUs de 24 GB con cuantizacion agresiva, a costa de una degradacion medible (top-1 de 91,48% y 89,31% respectivamente en el conjunto Wiki).
- Investigacion sobre eliminacion de rechazo y alineacion: la publicacion incluye datos longitudinales de impacto de la abliteracion (delta frente al base en MMLU +0,09 pp, GSM8K -1,44 pp, IFEval -2,03 pp) utiles para estudios de seguridad y alineacion.
- Generacion de codigo asistida: no se han publicado resultados de HumanEval ni de benchmarks especificos de codigo, por lo que su idoneidad para esta tarea no esta respaldada por datos en la informacion disponible.
- Servicios de generacion de texto en produccion con llama-server: el ejemplo de la model card arranca `llama-server` con `--jinja -ngl 99 -c 32768`, compatible con endpoints HTTP y con la etiqueta `endpoints_compatible` del repositorio.
- Tareas de razonamiento matematico de nivel escolar: con un 90,90% en GSM8K (5-shot, modo estricto), el modelo es adecuado para asistencia educativa en problemas de aritmetica de varios pasos, aceptando una perdida de 1,44 pp respecto al modelo base.
- Evaluacion comparativa de tecnicas de cuantizacion: las tablas de KL y top-1 por cuantizacion permiten comparar Q2_K, IQ4_XS, Q4_K_M y Q8_0 con un metodo reproducible, util para equipos de infraestructura que eligen el formato de despliegue.

## Benchmarks y rendimiento

Evaluacion emparejada en BF16 frente a KRAFTON/Raon-1-mini, con el modo de razonamiento desactivado, `lm-eval`, decodificacion greedy y longitud maxima 8.192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69% | 78,79% | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34% / 92,72% | 90,90% / 92,04% | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28% | 69,03% | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81% | 82,73% | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21% / 90,17% | 83,18% / 88,25% | -2,03 / -1,92 pp |

No se han publicado resultados de benchmarks adicionales (por ejemplo HumanEval, MBPP o evaluaciones multilingues fuera de ingles) en la informacion disponible. Las metricas de fidelidad de cuantizacion (KL y top-1) se presentan en la seccion de arquitectura y entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card no publica cifras de VRAM; como referencia directa, el tamano de cada fichero GGUF orienta la memoria minima necesaria: 13,14 GB para Q2_K, 16,21 GB para IQ4_XS, 18,68 GB para Q4_K_S, 19,69 GB para Q4_K_M, 22,18 GB para Q5_K_M, 25,84 GB para Q6_K y 30,69 GB para Q8_0. A ello hay que anadir la caché KV para el contexto configurado (el ejemplo usa `-c 32768`), cuyo tamano no esta especificado.
- GPUs recomendadas: no disponible informacion explicita; por tamano de fichero, Q8_0 (30,69 GB) y Q6_K (25,84 GB) requieren GPUs con 32-40 GB o mas; Q5_K_M (22,18 GB) encaja con GPUs de 24 GB solo si la caché KV y el overhead son pequenos; Q4_K_S (18,68 GB) e IQ4_XS (16,21 GB) son las opciones mas realistas para GPUs de 24 GB.
- GPU consumer: las variantes Q4_K_S, IQ4_XS y Q3_K_M (15,34 GB) caben en GPUs de 24 GB (RTX 4090, RTX 3090) en el limite; Q2_K (13,14 GB) es la unica que deja margen holgado en 24 GB con contexto moderado. No hay datos de ejecucion en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp mediante el fork de KRAFTON (`krafton-ai/llama.cpp`, rama `raon-1-mini`, commit `e1647091` o posterior), compilado con `GGML_CUDA=ON`, ejecutando `llama-server -m <fichero>.gguf --jinja -ngl 99 -c 32768`. No se documenta compatibilidad con vLLM, Ollama, TGI ni motores alternativos en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparemos con el propio modelo base y con variantes cuantizadas del mismo modelo, ya que no se identifican otros modelos comparables en la informacion proporcionada:

| Modelo | Parametros | Contexto | Rendimiento (MMLU / GSM8K) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| KRAFTON/Raon-1-mini (base, BF16) | 28.783.231.402 | no disponible | 78,69% / 92,34% | no disponible en esta ficha | Hugging Face |
| Xylolabs/Raon-1-mini-Uncensored-GGUF (Q8_0) | 28.783.231.402 | no disponible (ejemplo: 32.768) | 78,79% / 90,90% (BF16 del finetune) | Apache 2.0 | Hugging Face, 20.783 descargas |
| hletrd/Raon-1-mini-Uncensored (BF16 completo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los valores de MMLU y GSM8K de la fila Uncensored corresponden a la evaluacion emparejada en BF16 del finetune, no a la cuantizacion Q8_0, cuya fidelidad frente a ese BF16 se reporta en la tabla de KL y top-1.

## Limitaciones y advertencias

- El modelo es una version "abliterated" sin comportamiento de rechazo (0,0% de rechazo en HarmBench-200 y Alpaca-100). Esto implica que no filtrara solicitudes potencialmente nocivas, lo que supone un riesgo directo de uso indebido y puede ser inadecuado para productos expuestos a usuarios finales sin una capa adicional de moderacion.
- La eliminacion de la direccion de rechazo introduce degradacion mesurable frente al base: -1,44 pp en GSM8K (strict), -2,03 pp en IFEval (prompt strict) y -1,92 pp en IFEval (inst strict), con variaciones menores en ARC-Challenge (-0,26 pp) y HellaSwag (-0,08 pp). No hay datos sobre riesgos de alucinacion especificos ni sobre sesgos conocidos.
- Soporte de idiomas limitado a coreano e ingles; no se reportan evaluaciones en castellano ni en otras lenguas.
- La longitud de contexto no esta documentada explicitamente; el ejemplo de despliegue usa 32.768 tokens, pero no se confirma cual es el maximo soportado por el modelo.
- Requiere obligatoriamente el fork de llama.cpp de KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior). Las versiones estandar de llama.cpp, Ollama o vLLM no estan documentadas como compatibles.
- Las cuantizaciones por debajo de Q4 presentan degradacion significativa: Q3_K_M baja el top-1 en el conjunto Wiki al 86,43% y Q2_K al 79,37% (KL de 0,280896), por lo que Q2_K solo es recomendable cuando la restriccion de memoria es extrema.
- El repositorio ocupa 161,9 GB en total, aunque cada fichero individual es de 13 a 31 GB.
- Existe una discrepancia de atribucion entre la ficha del Hub (autor Xylolabs, ID `Xylolabs/Raon-1-mini-Uncensored-GGUF`) y la model card, que enlaza rutas de `hletrd/Raon-1-mini-Uncensored-GGUF` para los comandos de descarga y las imagenes. Conviene verificar el repositorio correcto antes de automatizar descargas.
- La licencia Apache 2.0 del repositorio no especifica en la informacion disponible si el modelo base KRAFTON/Raon-1-mini impone condiciones adicionales; se recomienda revisar la licencia del base antes de uso comercial.
- Solo consta 1 "like" pese a las 20.783 descargas, lo que sugiere una validacion comunitaria limitada del proceso de abliteracion y de las cuantizaciones.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Pesos BF16 completos del finetune: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Repositorio GGUF referenciado en la model card: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Fork de llama.cpp de KRAFTON (rama `raon-1-mini`): https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Detalle de benchmarks de cuantizacion: `BENCHMARKS.md` en la raiz del repositorio
- Grafico de divergencia KL media: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
