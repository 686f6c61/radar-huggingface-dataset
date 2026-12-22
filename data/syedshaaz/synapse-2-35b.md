# SYEDSHAAZ/Synapse-2-35B

## Resumen

Synapse-2-35B es un modelo de generacion de texto de 35.000 millones de parametros publicado por el usuario SYEDSHAAZ en Hugging Face, construido sobre una arquitectura propia denominada Synapse. Su propuesta central es sustituir la cache KV de atencion completa, que crece de forma lineal con la longitud de la secuencia, por un estado de trabajo de memoria constante (`O(1)`) de 32,57 MB, junto con un mecanismo de streaming de expertos desde bloques cuantizados a 4 bits almacenados en SSD. El autor afirma que esto permite ejecutar el modelo en un envelope de 16 GB de RAM, frente a los 106 GB que atribuye a una implementacion MoE de referencia de 35B.

El modelo se presenta como una variante MoE con 10.240 expertos y un sistema de "cartuchos" `.synapse` modulares (709 MB) que se pueden acoplar para mejorar dominios concretos sin degradar las capacidades base. Los tags del repositorio incluyen `moe`, `vllm`, `zero-kv`, `constant-memory` y `edge-ai`, y la licencia es Apache 2.0. El repositorio ocupa 0,8 GB y registra 122 descargas y 0 likes en el momento de la consulta.

La relevancia del modelo radica en el problema que ataca: el coste de memoria de la atencion en contextos largos, que es el principal cuello de botella para desplegar modelos de decenas de miles de millones de parametros en hardware de consumo o en el borde. No obstante, buena parte de las cifras de rendimiento proceden de evaluaciones internas del autor con conjuntos y metricas propios, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Synapse (variante MoE con atencion de estado constante, QSA) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M+ tokens segun el autor (evaluado en 4K, 16K, 32K, 128K y 1M) |
| Tipos de cuantizacion | 4 bits para los bloques `.synapse` de expertos; el resto no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y bloques propietarios `.synapse`; tag `vllm` |

## Arquitectura y entrenamiento

La arquitectura Synapse combina una capa de atencion con estado dinamico constante (denominada QSA en la model card) y una capa MoE de 10.240 expertos que no se cargan completos en memoria, sino que se transmiten bajo demanda desde bloques `.synapse` cuantizados a 4 bits y alineados a pagina en SSD. El autor reporta una latencia de recuperacion de 2,82 ms por bloque y un estado de atencion fijo de 32,57 MB independiente de la longitud de la secuencia, con un tiempo de recuperacion exacta desde SSD de 0,56 ms. Adicionalmente, el modelo admite "organos" o cartuchos `.synapse` de 709 MB que se acoplan para reforzar dominios especificos (codigo, ejecucion en terminal, datos estructurados, matematicas, seguimiento de instrucciones multi-restriccion) sin reentrenar el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card menciona un parametro `enable_thinking` en la configuracion de decodificacion, lo que sugiere la existencia de un modo de razonamiento explicito con etiquetas think, pero no se detalla su funcionamiento ni si se entreno especificamente para ello. Tampoco se documenta el proceso de destilacion o construccion de los cartuchos ni el origen de los datos usados para las evaluaciones.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto declarada de hasta 1M+ tokens.
- Razonamiento y matematicas: el autor reporta 80,6% en MATH-500 en su evaluacion de perplexidad por token y 50,00% pass@1 en la suite publica emparejada.
- Generacion de codigo: 83,33% pass@1 en HumanEval y 100,0% pass@1 en una tarea de correccion de bugs de SWE segun la evaluacion del autor.
- Seguimiento de instrucciones: 53,33% de cumplimiento estricto de prompt y 57,89% de instrucciones en IFEval (configuracion con cartuchos).
- Tool calling / function calling: el autor cita 95,5% en BFCL como guardrail de no olvido.
- Razonamiento cientifico: 86,9% en GPQA Diamond como guardrail de no olvido.
- Capacidades agenticas y de ejecucion en terminal: se mencionan resultados en Terminal-Bench y SWE-bench, aunque solo como metricas de perplexidad por token en la tabla principal.
- Modo de razonamiento opcional mediante el parametro `enable_thinking` (etiquetas think).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles; el pipeline declarado es unicamente `text-generation`.

## Casos de uso

- Asistente de codigo en estaciones de trabajo con poca memoria: el modelo puede ejecutarse en un equipo con 16 GB de RAM y SSD NVMe gracias al streaming de expertos, lo que permite ofrecer autocompletado y generacion de funciones en entornos donde no cabe un modelo de 35B convencional.
- Procesamiento de documentos largos en el borde: con un estado de atencion constante de 32,57 MB, es adecuado para resumir o extraer informacion de contratos, informes o expedientes de cientos de miles de tokens en dispositivos con memoria limitada.
- Agentes de automatizacion de terminal y CI/CD: los cartuchos orientados a Terminal-Bench y SWE permiten acoplar capacidades de ejecucion de comandos y parcheo de codigo sin modificar el modelo base, integrándose en pipelines de revision automatica.
- Analisis de datos tabulares y generacion de graficos: el dominio Chartography del autor sugiere uso en tareas de interpretacion de tablas y generacion de estructuras de datos, con 75,9% de precision por token reportada.
- Atencion al cliente con contexto largo: la ventana de hasta 1M tokens y la memoria constante permiten mantener historiales de conversacion muy extensos sin que el consumo de RAM crezca con el numero de turnos.
- Razonamiento matematico asistido en entornos educativos o de investigacion: el rendimiento reportado en MATH-500 y GPQA Diamond lo hace apto para tutoria y resolucion de problemas paso a paso, especialmente con el modo de razonamiento activado.
- Despliegue en servidores de inferencia con vLLM: el tag `vllm` y la compatibilidad con endpoints indican que puede servirse mediante APIs compatibles con OpenAI para aplicaciones multi-cliente.

## Benchmarks y rendimiento

Los datos disponibles proceden exclusivamente de la model card del autor y comparan con un modelo denominado `Qwen4-35B-A3B`, cuyas caracteristicas no se detallan. La primera tabla usa metricas de perplexidad y precision por token sobre dominios propios; la segunda usa conjuntos publicos emparejados en modo zero-shot con `enable_thinking=False`.

Tabla 1: comparativa de dominio y memoria (datos del autor)

| Metrica | Qwen4-35B-A3B (106 GB) | Synapse-2-35B (16 GB RAM) |
|---|---|---|
| RAM requerida | 106 GB | 16 GB RAM + SSD NVMe |
| Memoria de atencion a 32K / 1M | 454,44 MB / 20,60 GB | 32,57 MB constante |
| Recuperacion exacta en contexto largo (2K/8K/32K) | 100,0% | 100,0% (0,56 ms SSD) |
| Compuesto de 6 dominios (precision por token) | 63,0 (PPL 1,874) | 73,8 (PPL 1,382) |
| Work360 | 42,9% (PPL 2,330) | 89,9% (PPL 1,113) |
| FrontierCode | 63,0% (PPL 1,587) | 88,8% (PPL 1,126) |
| Terminal-Bench y SWE | 42,4% (PPL 2,358) | 56,0% (PPL 1,787) |
| Chartography | 57,9% (PPL 1,728) | 75,9% (PPL 1,317) |
| MATH-500 conciso | 65,0% (PPL 1,539) | 80,6% (PPL 1,240) |
| GPQA Diamond y BFCL (guardrail) | PPL 1,704 | PPL 1,708 |

Tabla 2: suite publica emparejada, zero-shot, `enable_thinking=False` (datos del autor)

| Configuracion | HumanEval pass@1 | IFEval (prompt / inst.) | SWE Bug-Fix pass@1 | MATH-500 pass@1 | MMLU-Pro | RULER 4K/16K/32K | MT-Bench | RAM QSA 32K | Compuesto 7 suites |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B stock | 83,33% | 46,67% / 52,63% | 100,0% | 50,00% | 45,83% | 66,67% | 98,67% | 454,44 MB | 71,02% |
| + Synapse QSA solo | 83,33% | 46,67% / 52,63% | 100,0% | 50,00% | 45,83% | 0,00% (sin SSD) | 98,67% | 34,45 MB | 61,49% |
| + 24 expertos quirurgicos | 83,33% | 53,33% / 57,89% | 100,0% | 50,00% | 41,67% | 0,00% (sin SSD) | 98,65% | 34,45 MB | 61,65% |
| Synapse-2-35B completo | 83,33% | 53,33% / 57,89% | 100,0% | 50,00% | 45,83% | 66,67% | 98,65% | 34,45 MB | 71,77% |
| 240 expertos + 400 cartuchos | 83,33% | 53,33% / 57,89% | 100,0% | 41,67% | 33,33% | 66,67% | 98,65% | 34,45 MB | 68,79% |

Advertencia: no se han publicado resultados independientes ni reproducibles fuera del repositorio del autor. Las metricas de la tabla 1 mezclan precision por token con perplexidad y no son directamente comparables con benchmarks estandar; el compuesto de 7 suites de la tabla 2 no detalla la ponderacion.

## Requisitos de hardware

- VRAM/RAM estimada: 16 GB de RAM segun el autor, con almacenamiento SSD NVMe para los bloques `.synapse` de expertos; el modelo completo en el repositorio ocupa 0,8 GB de pesos safetensors mas los cartuchos de 709 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor menciona ejecucion en Linux CUDA, Apple Silicon y CPU para la verificacion de hardware.
- Cabe en GPU de consumo: no confirmado; el diseno apunta a ejecucion en CPU con 16 GB de RAM mas SSD, no a carga completa en VRAM.
- Opciones de despliegue: `vllm` (tag explicito), `transformers`, y scripts de verificacion con `safetensors`, `torch`, `numpy` y `huggingface_hub`.
- Latencia y throughput: latencia de recuperacion de bloque `.synapse` de 2,82 ms y recuperacion exacta desde SSD de 0,56 ms; no se reportan tokens por segundo ni latencia de generacion extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de atencion a 32K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synapse-2-35B | 35B (MoE, 10.240 expertos) | 1M+ tokens | 32,57 MB constante | Apache 2.0 | Hugging Face, 122 descargas |
| Qwen4-35B-A3B (referencia del autor) | 35B | no disponible | 454,44 MB | no disponible | no disponible |
| Alternativas abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible es la que el propio autor establece contra `Qwen4-35B-A3B`, un modelo que no aparece identificado con su repositorio ni con su licencia en la informacion proporcionada. No se dispone de comparativas con otros modelos MoE abiertos de tamano equivalente.

## Limitaciones y advertencias

- Todos los resultados de rendimiento proceden del autor y no han sido verificados de forma independiente; las metricas de la tabla 1 usan perplexidad y precision por token en lugar de exactitud estandar, lo que dificulta la comparacion con benchmarks convencionales.
- El modelo de referencia contra el que se compara, `Qwen4-35B-A3B`, no esta identificado ni documentado en la informacion disponible, por lo que la comparativa no es auditable.
- En la tabla de ablacion, la configuracion con QSA pero sin SSD obtiene 0,00% en RULER, lo que indica que el mecanismo de recuperacion de contexto largo depende criticamente del almacenamiento SSD y no funciona en memoria pura.
- La configuracion con 240 expertos y 400 cartuchos degrada el rendimiento respecto al modelo completo (68,79% frente a 71,77%), lo que sugiere sensibilidad al sobredimensionado de los cartuchos.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- No se especifican los idiomas soportados; se desconoce si el modelo tiene un rendimiento aceptable en castellano u otros idiomas distintos del ingles.
- El consumo de memoria constante depende de la latencia de acceso al SSD; en entornos sin NVMe o con almacenamiento lento, el rendimiento puede degradarse de forma significativa.
- La licencia Apache 2.0 permite uso comercial, pero el uso de bloques `.synapse` propietarios y de los cartuchos puede introducir dependencias de implementacion no documentadas.
- No se detalla el procedimiento de cuantizacion a 4 bits ni si existen variantes en otros formatos como GGUF para llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SYEDSHAAZ/Synapse-2-35B
- Video de demostracion: https://huggingface.co/SYEDSHAAZ/Synapse-2-35B/resolve/main/synapse2_demo_18s.mp4
- Resultados de ablacion: https://huggingface.co/SYEDSHAAZ/Synapse-2-35B/blob/main/blind_7suite_ablation_results.json
- Tarjeta grafica de benchmarks: https://huggingface.co/SYEDSHAAZ/Synapse-2-35B/blob/main/synapse2_hero_card.png
