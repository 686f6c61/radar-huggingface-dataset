# Xylolabs/ETA0-27B-GGUF

## Resumen

ETA0-27B-GGUF es la version cuantizada en formato GGUF de ETA0-27B, un modelo multimodal de tipo image-text-to-text de 26.896 millones de parametros (~27B) desarrollado originalmente por el equipo OpenETA (Shanghai Innovation Institute) y derivado mediante fine-tuning de Qwen3.8-27B. La cuantizacion la publica Xylolabs, que distribuye un abanico de 13 ficheros desde Q8_0 hasta IQ1_S junto con un proyector multimodal (mmproj) en Q8_0 y BF16, calibrados con una matriz de importancia (imatrix) propia.

La relevancia de este modelo radica en que esta especializado en agentes embodied: lee varias vistas de camara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que OpenETA ejecuta para devolver observaciones. Es, por tanto, un modelo orientado a control de robots y simuladores (LIBERO, LIBERO-Pro, RoboCasa Cosmos) y no un asistente de texto generalista.

La ficha describe tanto las especificaciones del artefacto GGUF publicado por Xylolabs como la arquitectura y los resultados declarados del checkpoint base OpenMOSS-Team/ETA0-27B, indicando con claridad aquello que no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (clase `Qwen3_5ForConditionalGeneration`, derivado de Qwen3.8-27B) con modulo de prediccion multi-token (MTP) entrenado |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se documenta si es MoE) |
| Longitud de contexto | Maximo 262.144 tokens (256K) segun configuracion; el contexto usable depende del runtime y de la memoria disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_XXS, IQ1_S (imatrix); proyector mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto publicado); el checkpoint base usa 18 shards de Safetensors numerados mas `model-mtp.safetensors` |

## Arquitectura y entrenamiento

ETA0-27B es un fine-tuning de Qwen3.8-27B con configuracion `Qwen3_5ForConditionalGeneration`, orientada a generacion condicionada por imagen. El checkpoint base se distribuye en BF16 con 18 shards de Safetensors numerados y un fichero adicional `model-mtp.safetensors` que contiene los pesos entrenados de prediccion multi-token; ambos deben mantenerse juntos para cargar el modelo. La configuracion declara un contexto maximo de 262.144 tokens.

El entrenamiento especifico de ETA0-27B (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta documentado en la informacion disponible. Si se menciona el procedimiento de evaluacion: 1.640 episodios en simulacion CPU con inferencia TP2 y decodificacion especulativa DFlash2 con K=7. El repositorio publicado por Xylolabs anade cuantizacion con calibracion imatrix (`imatrix-ETA0-27B.gguf`) y una version de proyector multimodal en Q8_0 y BF16.

## Capacidades

- Razonamiento multimodal sobre varias vistas de camara combinadas con estado del robot.
- Generacion de llamadas a herramientas estructuradas (tool calling) que un orquestador externo ejecuta antes de devolver observaciones al modelo.
- Bucle de agentes de varios pasos: el modelo comprueba el resultado de cada accion y ajusta la siguiente.
- Capacidades de conversacion multi-turno (tag `conversational`).
- Comprension de imagen y texto (pipeline `image-text-to-text`).
- Decodificacion especulativa compatible mediante pesos borrador y MTP, con soporte declarado en llama.cpp.
- Compatibilidad con endpoints de inferencia estandar (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Control de robots en simulacion: servir ETA0-27B-GGUF en llama.cpp y conectar el bucle de OpenETA para que el modelo interprete vistas de camara y estado del robot, emita la accion y valide el resultado. El formato cuantizado reduce el coste de memoria frente al BF16.
- Evaluacion de politicas en LIBERO y LIBERO-Pro: ejecutar episodios completos con un cuantizado Q4_K_M o Q5_K_M y medir la tasa de exito declarada del checkpoint base (89,75% en LIBERO y 82,38% en LIBERO-Pro), teniendo en cuenta que los numeros son del modelo BF16.
- Prototipado en estaciones de trabajo de gama alta: con un Q8_0 de 28,6 GB y una GPU de 48 GB o superior se puede usar el contexto maximo de 256K para trayectorias largas con muchas observaciones intermedias.
- Despliegue en equipos con memoria limitada: las cuantizaciones IQ2_XXS (7,3 GB) o IQ3_S (12,0 GB) permiten 32K de contexto en tarjetas de 12 y 16 GB respectivamente, utiles para entornos de laboratorio donde no hay acceso a aceleradores de mayor memoria.
- Desarrollo de agentes de manipulacion en RoboCasa Cosmos: el modelo puede gestionar tareas con horizonte largo (media de 19 min 20 s por episodio exitoso en la evaluacion del equipo) gracias a su ventana de contexto extendida.
- Integracion en pipelines de investigacion con llama.cpp: usar `llama-server -hf Xylolabs/ETA0-27B-GGUF:Q4_K_M -ngl 99 --jinja` para exponer el modelo como servicio local compatible con herramientas de agentes, facilitando experimentos reproducibles sin dependencias de nube.
- Analisis comparativo de cuantizaciones: aprovechar la tabla de divergencia KL y acuerdo top-1 publicada por Xylolabs para elegir el compromiso entre tamano y fidelidad segun el presupuesto de memoria del entorno.

## Benchmarks y rendimiento

Resultados de simulacion del checkpoint base OpenMOSS-Team/ETA0-27B (1.640 episodios, inferencia TP2 con DFlash2 K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Global | 1.307 / 1.638 | 79,79% | no disponible |

Desglose de LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10.

Fidelidad de las cuantizaciones GGUF frente a BF16 (medida en NVIDIA H200 con llama.cpp b12973, `-ngl 99`):

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL chat | top-1 | KL held-out | top-1 | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 28,60 GB | 0,000767 | 99,00% | 0,029965 | 98,02% | 0,000885 | 98,80% | 0,010539 |
| Q6_K | 21,77 GB | 0,001712 | 98,28% | 0,050997 | 97,18% | 0,002995 | 98,21% | 0,018568 |
| Q5_K_M | 19,70 GB | 0,003076 | 97,72% | 0,058843 | 96,95% | 0,005651 | 97,46% | 0,022523 |
| Q4_K_M | 16,30 GB | 0,009758 | 95,37% | 0,107512 | 94,67% | 0,018343 | 95,08% | 0,045204 |
| Q4_K_S | 15,25 GB | 0,012316 | 95,18% | 0,127915 | 94,06% | 0,024201 | 95,16% | 0,054811 |
| IQ4_XS | 14,07 GB | 0,017091 | 94,36% | 0,158258 | 93,40% | 0,031674 | 94,16% | 0,069008 |
| Q3_K_M | 12,94 GB | 0,035436 | 91,50% | 0,203889 | 91,44% | 0,063045 | 91,72% | 0,100790 |
| IQ3_S | 12,00 GB | 0,047791 | 90,30% | 0,325821 | 89,18% | 0,083048 | 90,03% | 0,152220 |
| IQ3_XXS | 11,47 GB | 0,068247 | 88,56% | 0,426601 | 86,51% | 0,113606 | 88,55% | 0,202818 |
| Q2_K | 9,68 GB | 0,110507 | 85,18% | 0,444262 | 85,04% | 0,180393 | 84,82% | 0,245054 |
| IQ2_XS | 9,52 GB | 0,172757 | 82,22% | 0,818224 | 78,37% | 0,261935 | 81,54% | 0,417639 |
| IQ2_XXS | 7,34 GB | 0,284173 | 76,45% | 0,776469 | 76,37% | 0,410765 | 75,25% | 0,490469 |
| IQ1_S | 6,23 GB | 0,658222 | 65,27% | 1,296433 | 65,83% | 0,756456 | 66,25% | 0,903704 |

Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) estan pensadas para entornos con memoria limitada.

## Requisitos de hardware

- Memoria recomendada por Xylolabs (fichero de menor KL medio que cabe con su cache KV, el proyector de imagen y 1 GB de buffers):

| Memoria | Fichero | Contexto |
|---|---|---:|
| 12 GB | IQ2_XXS (7,3 GB) | 32K |
| 16 GB | IQ3_S (12,0 GB) | 32K |
| 24 GB | Q5_K_M (19,7 GB) | 32K |
| 32 GB | Q6_K (21,8 GB) | 128K |
| 48 GB o mas | Q8_0 (28,6 GB) | 256K |

- GPU consumer: las configuraciones de 12, 16, 24 y 32 GB entran en tarjetas de gama consumer con esa VRAM (por ejemplo, 24 GB en una RTX 4090 con Q5_K_M a 32K). Para 48 GB o mas hace falta hardware de gama profesional o datacenter.
- GPU recomendadas: los datos de fidelidad se midieron en NVIDIA H200; el equipo del modelo base uso inferencia TP2. Para BF16 completo se necesita bastante mas memoria que para los GGUF.
- Despliegue: llama.cpp (build b12973 o posterior), con `llama-server` para texto y `llama-mtmd-cli` para entrada de imagen. vLLM, Ollama o TGI no aparecen mencionados en la informacion disponible para este artefacto.
- Latencia y throughput: no se publican cifras de latencia ni de tokens por segundo. El tiempo medio por episodio de simulacion (6 min 13 s en LIBERO, 19 min 20 s en RoboCasa Cosmos) incluye simulacion e inferencia con DFlash2 y TP2, no es una medida directa del modelo cuantizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-GGUF (Xylolabs) | 26,9B | Hasta 262.144 tokens (256K) | Agente embodied multimodal con tool calling | Apache 2.0 | GGUF en Hugging Face |
| OpenMOSS-Team/ETA0-27B | 26,9B | 262.144 tokens | Mismo modelo en BF16, 19 ficheros | Apache 2.0 | Safetensors en Hugging Face |
| Qwen3.8-27B (modelo precursor) | no disponible en la informacion | no disponible | LLM generalista | no disponible | no disponible |
| Otros agentes embodied de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se ofrece una tabla de rendimiento cruzado.

## Limitaciones y advertencias

- Los resultados de simulacion (79,79% global) corresponden al checkpoint BF16 bajo la configuracion de evaluacion del equipo; la model card advierte explicitamente de que no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Las cuantizaciones por debajo de 4,5 bpw degradan la fidelidad de forma notable: IQ1_S cae a un 65-66% de acuerdo top-1 y un KL medio de 0,90, lo que puede comprometer tareas de control que requieren decisiones precisas.
- El contexto usable depende del runtime y de la memoria disponible; el maximo de 256K rara vez sera alcanzable en configuraciones de menos de 48 GB.
- El consumo del modelo esta ligado a un bucle externo (OpenETA); sin el entorno que ejecuta las llamadas y devuelve observaciones, la utilidad del modelo se reduce drasticamente.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar un comportamiento multilingue.
- Licencia Apache 2.0: permisiva para uso comercial, pero la model card recuerda que los pesos provienen de OpenMOSS-Team/ETA0-27B, cuyas condiciones de uso y avisos deben respetarse.
- Riesgo de alucinacion: no se han publicado evaluaciones de tendencia a alucinar; en un contexto de control robotico, una llamada a herramienta mal formada o alucinada puede traducirse en acciones invalidas.
- No hay informacion sobre sesgos del modelo.
- Se excluyeron del computo dos fallos de compresion de contexto clasificados como errores de infraestructura, lo que introduce una pequena incertidumbre en las metricas.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/ETA0-27B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Repositorio OpenETA (codigo del bucle de control): https://github.com/OpenMOSS/OpenETA
- Proyecto y demos: https://openmoss.ai/OpenETA/
- Coleccion del modelo: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Tabla completa de benchmarks del GGUF: https://huggingface.co/Xylolabs/ETA0-27B-GGUF/blob/main/BENCHMARKS.md
- Matriz de calibracion: https://huggingface.co/Xylolabs/ETA0-27B-GGUF/blob/main/imatrix-ETA0-27B.gguf
