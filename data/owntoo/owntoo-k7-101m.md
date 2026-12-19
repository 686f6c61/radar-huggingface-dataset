# owntoo/owntoo-k7-101m

## Resumen

`owntoo-k7-101m` es un modelo neuronal de traduccion automatica bidireccional ingles-aleman (EN ↔ DE) desarrollado por el usuario owntoo. Con 100,7 millones de parametros (aproximadamente 200 MB en BF16), el modelo esta disenado para ejecutarse en CPU sin necesidad de GPU, lo que lo convierte en una opcion orientada a entornos con recursos limitados o despliegues offline.

El modelo fue entrenado exclusivamente en hardware de consumo local, sin clusters en la nube, utilizando aproximadamente 4,5 millones de pares de frases EN ↔ DE. Su relevancia radica en que, segun los datos publicados por el autor, compite en calidad con modelos mucho mas grandes como NLLB-200-1.3B o las variantes de Helsinki-NLP opus-mt, superandolos en metricas como COMET, chrF++ y BLEU sobre un conjunto de evaluacion de 10.118 lineas repartidas en siete test sets estandar (WMT24, WMT23, WMT22 y NTREX-128).

La arquitectura concreta no se detalla en la informacion disponible. El modelo se distribuye como un traductor compacto enfocado exclusivamente al par de idiomas ingles-aleman, con inferencia en CPU a velocidades de aproximadamente 0,28-0,53 segundos por frase en BF16 usando dos nucleos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal de traduccion; detalles no especificados) |
| Parametros totales | 100,7M (85,3M en el backbone segun la comparativa publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~200 MB), FP32 (~400 MB) |
| Idiomas soportados | Ingles (en) y aleman (de), bidireccional |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos no estan disponibles para descarga segun la model card) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones de atencion, etc.). Se trata de un modelo neuronal de traduccion con 100,7M de parametros totales, de los cuales 85,3M corresponden al backbone segun los datos de la comparativa publicada. El entrenamiento se realizo exclusivamente en hardware de consumo local, sin uso de clusters en la nube ni centros de datos.

El conjunto de entrenamiento consistio en aproximadamente 4,5 millones de pares de frases EN ↔ DE. No se proporciona informacion sobre la composicion del dataset, si hubo tecnicas de RLHF, DPO u otras estrategias de alineacion, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Traduccion automatica bidireccional ingles-aleman (EN → DE y DE → EN).
- Ejecucion en CPU sin necesidad de GPU, con velocidades de aproximadamente 0,28-0,53 segundos por frase en BF16 usando dos nucleos.
- Modo rapido y modo calidad segun la model card (diferenciados en las mediciones de velocidad).
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se mencionan capacidades multilingues mas alla del par ingles-aleman.
- No se menciona modo de pensamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Traduccion de documentacion tecnica offline: el modelo puede traducir manuales, guias y documentacion entre ingles y aleman en entornos sin conexion a internet ni GPU, gracias a su tamano reducido (~200 MB en BF16) y su capacidad de ejecucion en CPU.
- Localizacion de contenido web en servidores de bajos recursos: al requerir solo CPU y aproximadamente 200 MB de memoria, puede integrarse en servidores modestos o contenedores ligeros para traducir paginas o articulos de forma continua.
- Traduccion en tiempo real de correos y mensajes: con latencias de 0,28-0,53 segundos por frase en BF16, es adecuado para traducir correos electronicos o mensajes de chat de forma interactiva en aplicaciones de escritorio.
- Procesamiento por lotes de corpus bilingues: puede utilizarse para traducir grandes volumenes de frases en pipelines de procesamiento de datos, aprovechando su bajo consumo de recursos para ejecutar en paralelo en multiples nucleos.
- Integracion en herramientas de escritorio y aplicaciones locales: su licencia no disponible y su naturaleza compacta permiten considerar su integracion en aplicaciones de escritorio que necesiten traduccion EN ↔ DE sin depender de servicios en la nube.
- Traduccion de subtitulos y contenido audiovisual: para frases cortas y medianas, el modelo puede traducir subtitulos o transcripciones entre ingles y aleman en entornos de produccion con recursos limitados.
- Evaluacion comparativa de modelos de traduccion: al publicar el autor resultados detallados en siete test sets estandar, el modelo sirve como referencia para investigaciones sobre eficiencia en traduccion automatica con modelos compactos.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una evaluacion sobre 10.118 lineas oficiales de benchmark en siete test sets estandar (WMT24, WMT23, WMT22 y NTREX-128), con 5.588 lineas para EN → DE y 4.530 lineas para DE → EN.

### COMET (wmt22-comet-da, mayor es mejor)

| Rango | Modelo | Overall (7 sets) | EN → DE | DE → EN |
|---:|---|---:|---:|---:|
| 1 | MADLAD-400-3B | 0,8475 | 0,8403 | 0,8572 |
| 2 | facebook/wmt19 | 0,8409 | 0,8313 | 0,8536 |
| 3 | owntoo-k7-101m | 0,8311 | 0,8234 | 0,8413 |
| 4 | NLLB-200-1.3B | 0,8265 | 0,8169 | 0,8394 |
| 5 | opus-mt-tc-big-gmw | 0,8085 | 0,7895 | 0,8339 |
| 6 | opus-mt-tc-big-ende | 0,8029 | 0,8029 | - |
| 7 | Helsinki-NLP/opus-mt | 0,7981 | 0,7694 | 0,8363 |

### chrF++ (mayor es mejor)

| Rango | Modelo | Overall (7 sets) | EN → DE | DE → EN |
|---:|---|---:|---:|---:|
| 1 | MADLAD-400-3B | 60,70 | 60,56 | 60,88 |
| 2 | facebook/wmt19 | 60,27 | 58,97 | 62,01 |
| 3 | owntoo-k7-101m | 58,72 | 58,65 | 58,81 |
| 4 | NLLB-200-1.3B | 57,51 | 56,81 | 58,43 |
| 5 | Helsinki-NLP/opus-mt | 57,28 | 55,87 | 59,16 |
| 6 | opus-mt-tc-big-ende | 55,80 | 55,80 | - |
| 7 | opus-mt-tc-big-gmw | 55,41 | 54,72 | 56,33 |

### BLEU (mayor es mejor)

| Rango | Modelo | Overall (7 sets) | EN → DE | DE → EN |
|---:|---|---:|---:|---:|
| 1 | MADLAD-400-3B | 36,68 | 36,01 | 37,56 |
| 2 | facebook/wmt19 | 36,36 | 33,88 | 39,67 |
| 3 | owntoo-k7-101m | 34,15 | 33,63 | 34,84 |
| 4 | NLLB-200-1.3B | 33,62 | 32,21 | 35,50 |
| 5 | Helsinki-NLP/opus-mt | 32,25 | 30,08 | 35,14 |
| 6 | opus-mt-tc-big-ende | 31,31 | 31,31 | - |
| 7 | opus-mt-tc-big-gmw | 30,90 | 29,75 | no disponible |

### Outliers severos (COMET < 0,50, menor es mejor)

| Rango | Modelo | Total | Porcentaje | EN → DE | DE → EN | >= 0,80 |
|---:|---|---:|---:|---:|---:|---:|
| 1 | MADLAD-400-3B | 45 | 0,44% | 36 | 9 | 80,3% |
| 2 | facebook/wmt19 | 52 | 0,51% | 41 | 11 | 78,4% |
| 3 | owntoo-k7-101m | 84 | 0,83% | 70 | 14 | 73,2% |
| 4 | NLLB-200-1.3B | 102 | 1,01% | 78 | 24 | 74,5% |
| 5 | opus-mt-tc-big-gmw | 164 | 1,62% | 152 | 12 | 68,1% |
| 6 | opus-mt-tc-big-ende | 153 | 2,74% | 153 | - | 66,4% |
| 7 | Helsinki-NLP/opus-mt | 285 | 2,82% | 266 | 19 | 64,9% |

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En CPU, el modelo ocupa aproximadamente 200 MB en BF16 y 400 MB en FP32.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecutarse en CPU.
- Cabe en cualquier CPU moderna: las mediciones del autor se realizaron en un AMD Ryzen 7 9800X3D usando dos nucleos, con velocidades de 0,28-0,53 segundos por frase en BF16 y 0,69-1,30 segundos en FP32.
- Throughput estimado: aproximadamente 49-93 tokens por segundo en BF16 y 20-38 tokens por segundo en FP32, con dos nucleos de CPU.
- Opciones de despliegue: no se especifican frameworks de despliegue (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible. Existe una demo en vivo en un Space de CPU.
- Nota importante: los pesos del modelo no estan disponibles para descarga segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | COMET (overall) | chrF++ (overall) | BLEU (overall) | Licencia | Disponibilidad de pesos |
|---|---:|---|---|---:|---:|---:|---|---|
| owntoo-k7-101m | 100,7M | EN ↔ DE | No disponible | 0,8311 | 58,72 | 34,15 | No disponible | No disponible |
| NLLB-200-1.3B | 1,37B | 200 | No disponible | 0,8265 | 57,51 | 33,62 | No disponible | No disponible en esta ficha |
| Helsinki-NLP/opus-mt | 2 × 74M | EN ↔ DE | No disponible | 0,7981 | 57,28 | 32,25 | No disponible | No disponible en esta ficha |
| opus-mt-tc-big-gmw | ~230M | Germanic | No disponible | 0,8085 | 55,41 | 30,90 | No disponible | No disponible en esta ficha |
| facebook/wmt19 | 2 × 271,9M | EN ↔ DE | No disponible | 0,8409 | 60,27 | 36,36 | No disponible | No disponible en esta ficha |
| MADLAD-400-3B | 2,94B (2,42B backbone) | 400+ | No disponible | 0,8475 | 60,70 | 36,68 | No disponible | No disponible en esta ficha |

## Limitaciones y advertencias

- Los pesos del modelo no estan disponibles para descarga segun la model card; solo existe una demo en vivo en un Space de CPU.
- La licencia no esta especificada, lo que impide determinar las condiciones de uso comercial.
- El modelo solo soporta el par de idiomas ingles-aleman; no cubre otros idiomas.
- La arquitectura interna, la longitud de contexto y el formato de pesos no se detallan en la informacion disponible.
- Los benchmarks publicados han sido generados por el propio autor; no se dispone de evaluaciones independientes.
- El modelo presenta un 0,83% de outliers severos (COMET < 0,50) en el conjunto de evaluacion, lo que indica que puede producir traducciones gravemente erroneas en una pequena fraccion de casos.
- La tasa de traducciones de alta calidad (COMET >= 0,80) es del 73,2%, inferior a la de MADLAD-400-3B (80,3%) y facebook/wmt19 (78,4%).
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion en traduccion ni limitaciones especificas de contexto.
- El entrenamiento se realizo en hardware de consumo local con 4,5 millones de pares de frases, un volumen considerablemente menor que el de modelos como NLLB-200 o MADLAD-400, lo que puede afectar la cobertura en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owntoo/owntoo-k7-101m
- Demo en vivo (CPU Space): https://huggingface.co/spaces/devo111/owntoo-translator
- README en aleman: https://huggingface.co/owntoo/owntoo-k7-101m/blob/main/README_DE.md
