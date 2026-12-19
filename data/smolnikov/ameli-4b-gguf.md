# smolnikov/Ameli-4B-GGUF

## Resumen

Ameli-4B es un modelo multimodal y orientado a agentes desarrollado por Kirill Smolnikov (CapyAgent), con prioridad declarada para el idioma ruso y licencia Apache-2.0. Esta ficha corresponde a la distribucion cuantizada en GGUF (`smolnikov/Ameli-4B-GGUF`), que empaqueta la version v0.6-flagship junto con variantes v0.7 Edge en un unico repositorio de 14,2 GB, con pesos de 4.326.350.848 parametros totales.

El modelo resuelve dos problemas concretos: por un lado, ofrece un asistente conversacional y de razonamiento con soporte nativo de vision (pipeline `image-text-to-text`), tool calling y ejecucion de agentes en entornos con recursos limitados; por otro, cubre matematicas y codigo en ruso con calidad competitiva para su tamano. Su relevancia actual radica en la combinacion de contexto largo (262.144 tokens declarados en el formato GGUF), un proyector de vision separado (`mmproj`) y soporte de decodificacion especulativa mediante Native MTP, lo que permite acelerar la inferencia en GPU de gama media.

El entrenamiento se realizo mediante LoRA SFT (1.800 pasos) seguido de GRPO (150 pasos) con fusion de adaptadores, orientado a razonamiento en ruso, seleccion y llamada de herramientas, recuperacion tras errores y resistencia a inyeccion indirecta de prompts. La distribucion incluye variantes de cuantizacion Q4_K_M, Q8_0 e IQ4_XS, con proyectores de vision en BF16 y Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyector de vision y Native MTP (multi-token prediction); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun el formato GGUF) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ4_XS (imatrix v7); proyector de vision en BF16 y Q8_0 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (no se especifica si es un transformer denso convencional ni el numero de capas o cabezas de atencion). Si se documenta que el paquete GGUF incorpora un proyector de vision independiente (`mmproj-Ameli-4B-BF16.gguf` de 676 MB y `mmproj-Ameli-4B-Q8_0.gguf` de 367 MB) y Native MTP con 15 tensores (`mtp.layers.0`, `nextn_predict_layers=1`), lo que habilita decodificacion especulativa con `--spec-type draft-mtp`.

El entrenamiento consistio en LoRA SFT de 1.800 pasos seguido de GRPO de 150 pasos con fusion de adaptadores. Los objetivos declarados del entrenamiento son el razonamiento en ruso mediante etiquetas think, la seleccion e invocacion de herramientas, la recuperacion tras errores y la robustez frente a inyeccion indirecta de prompts. Existe una variante `v0.7.1-IF` con un ajuste adicional descrito como SAPO+GDPO suave, orientado a codigo, IFEval y ruso.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con modo de razonamiento explicito mediante etiquetas think y un modo `Fast (no-think)` activable con `--reasoning-budget 0`.
- Razonamiento matematico: 85,82% en GSM8K y 73,20% en MGSM en ruso.
- Generacion y resolucion de codigo: HumanEval 78,7% pass@1 y MBPP 64,3% pass@1.
- Soporte de tool calling y function calling, evaluado en BFCL v3 Non-Live con 80,93% macro y 82,10% micro.
- Comportamiento agentico multi-paso: seleccion de herramientas, decisiones de no invocar herramienta, recuperacion de errores y ejecucion en sandbox (test interno Agent80 con 75/80).
- Capacidades multimodales de vision: entrada de imagen y texto, con verificacion declarada de 5/5 en pruebas de vision.
- Resistencia a inyeccion indirecta de prompts, segun los objetivos de entrenamiento declarados.
- Decodificacion especulativa nativa via Native MTP, con incrementos de rendimiento declarados del 52,9% en L4 y del 19,9% en T4 al combinarse con Flash Attention y KV cache q8_0.
- Multilingue limitado a ruso e ingles.

## Casos de uso

- Atencion al cliente en ruso: el modelo mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite adjuntar historiales extensos, politicas de empresa y documentacion de producto sin truncar. Su entrenamiento con prioridad en ruso reduce la degradacion tipica de modelos anglocentricos en este idioma.
- Agentes de automatizacion con herramientas: gracias al 80,93% macro en BFCL v3 Non-Live, puede integrarse como planificador que selecciona funciones, construye argumentos JSON y decide cuando no debe invocar ninguna herramienta, con recuperacion tras errores de ejecucion.
- Ejecucion de codigo en sandbox: el test interno Agent80 incluye 18/20 en `sandbox_exec`; el modelo puede generar scripts, ejecutarlos en un entorno aislado y corregir fallos a partir del stderr devuelto.
- Asistentes de vision en el borde: con el proyector `mmproj-Q8_0` (367 MB) y el modelo en IQ4_XS (2,72 GB), el conjunto completo ocupa 3,08 GB, lo que permite desplegar descripcion de imagenes y respuesta a preguntas visuales en portatiles con GPU consumer.
- Tutoria matematica en ruso: con 73,20% en MGSM-ru y 85,82% en GSM8K, es adecuado para resolver problemas aritmeticos paso a paso en ruso, con el modo think activado para mostrar el razonamiento.
- Generacion de codigo asistida en pipelines de CI: HumanEval 78,7% pass@1 y HumanEval+ 72,6% permiten usarlo como generador de parches o tests en integracion continua, con el modo `Fast` (TTFT de 137 ms) para tareas rutinarias donde no se requiere razonamiento extendido.
- Despliegue en servidores sin GPU de gama alta: con 108,6 tok/s en L4 y 60,5 tok/s en T4 usando MTP y Flash Attention, es viable para servicios de inferencia en hardware de centro de datos modesto.
- Clasificacion y extraccion de informacion estructurada: IFEval con 59,70% prompt strict y 69,54% inst strict indica que cumple instrucciones de formato razonablemente bien, util para extraccion a JSON o plantillas.

## Benchmarks y rendimiento

Resultados declarados por el autor para `Ameli-4B v0.7` en cuantizacion `Q4_K_M`, con `temperature=0.0` y splits oficiales completos. Los datos no estan verificados de forma independiente (`verified: false` en el model-index).

| Benchmark | Metrica | Resultado |
|---|---|---|
| BFCL v3 Non-Live (1.240 tareas) | Macro / Micro | 80,93% / 82,10% |
| GSM8K (1.319 tareas) | Accuracy | 85,82% (1132/1319) |
| MGSM-ru (250 tareas) | Accuracy | 73,20% (183/250) |
| HumanEval / HumanEval+ (164) | pass@1 | 78,7% / 72,6% |
| MBPP / MBPP+ (378) | pass@1 | 64,3% / 55,8% |
| IFEval (541) | Prompt / Inst Strict | 59,70% / 69,54% |
| MATH-500 (500 tareas) | Accuracy | 52,80% (264/500) |
| IFBench (300) | Prompt / Inst Strict | 19,00% / 21,51% |

Pruebas internas declaradas:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Agent80 | Q4_K_M | 75/80 (93,8%) |
| Agent80 | IQ4_XS + mmproj Q8_0 | 74/80 (92,5%) |
| Identidad | Q4_K_M | 20/20, 0 fugas, 0 CJK |
| Vision + Native MTP | 5/5 en modo normal y con draft-mtp | 5/5 |
| Modo Fast (no-think) | `--reasoning-budget 0` | 6/6 (100%), TTFT 137 ms |
| Throughput en L4 | MTP + Flash Attention + KV q8_0 | 71,0 -> 108,6 tok/s (+52,9%) |
| Throughput en T4 | MTP + Flash Attention + KV q8_0 | 50,5 -> 60,5 tok/s (+19,9%) |

El autor declara un tercer puesto en una comparativa A100 Head-to-Head de modelos rusos, con 169,1 tok/s y Agent80 de 75/80 frente a 68/80 de T-pro-it-2.1 (32B) y 48/80 de GigaChat3.1. Estos datos no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB para IQ4_XS con proyector Q8_0 (3,08 GB en disco), 2,88 GB para Q4_K_M y 4,61 GB para Q8_0, mas el margen de KV cache segun la longitud de contexto configurada.
- GPU recomendadas: NVIDIA L4 y T4 para despliegue en servidor; A100 para comparativas de alto rendimiento; cualquier GPU consumer con 6-8 GB de VRAM es suficiente para las cuantizaciones Q4_K_M e IQ4_XS.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas para Q4_K_M e IQ4_XS; Q8_0 requiere 8 GB o mas.
- Opciones de despliegue: llama.cpp y `llama-server` (el autor documenta pruebas con `llama-server` y `--spec-type draft-mtp`), Ollama y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de 137 ms en modo Fast; 996 ms para respuesta completa en modo Fast; 108,6 tok/s en L4 y 60,5 tok/s en T4 con Native MTP, Flash Attention y KV cache q8_0; 169,1 tok/s declarados en A100.
- Aceleracion opcional: Native MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) requiere los 15 tensores MTP incluidos en los GGUF Q4_K_M y Q8_0.

## Comparativa con modelos similares

Los unicos modelos comparables mencionados en la informacion proporcionada son los citados por el autor en su comparativa A100. No se dispone de datos verificados de parametros, contexto o licencia de esas alternativas.

| Modelo | Parametros | Agent80 (declarado) | Throughput A100 (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-4B v0.7 | 4,3B | 75/80 (93,8%) | 169,1 tok/s | Apache-2.0 | GGUF en Hugging Face |
| T-pro-it-2.1 | 32B (segun el autor) | 68/80 | No disponible | No disponible | No disponible |
| GigaChat3.1 | No disponible | 48/80 | No disponible | No disponible | No disponible |

La comparativa procede del propio autor del modelo y no ha sido verificada de forma independiente. No se dispone de comparaciones con modelos de la misma categoria (4B multimodales con soporte de agentes) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. El entrenamiento con prioridad en ruso puede degradar el rendimiento en otros idiomas distintos de ruso e ingles.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion. El resultado de IFBench (19,00% prompt strict, 21,51% inst strict) indica un cumplimiento bajo en instrucciones complejas y de multiples restricciones, lo que debe tenerse en cuenta en tareas de formato estricto.
- Limitaciones de contexto e idioma: el contexto de 262.144 tokens corresponde al formato GGUF, pero el consumo de KV cache crece con la longitud efectiva; no se especifica el contexto de entrenamiento real. Solo se declaran ruso e ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion. No se documentan restricciones adicionales en la informacion disponible.
- Caveats para produccion: todos los benchmarks estan marcados como no verificados (`verified: false`) y proceden del autor. Las pruebas Agent80, de identidad y de vision son evaluaciones internas sin especificacion publica del conjunto de evaluacion. La comparativa con T-pro-it-2.1 y GigaChat3.1 es una afirmacion del autor.
- El repositorio mezcla versiones (v0.6-flagship y v0.7 Edge) y una variante adicional `v0.7.1-IF`; es necesario verificar que archivo concreto se despliega para reproducir los resultados declarados.
- La cuantizacion IQ4_XS usa `imatrix v7`; resultados con otras cuantizaciones pueden diferir de los publicados para Q4_K_M.
- No se documenta el comportamiento del modelo en tareas sin vision ni el rendimiento del proyector Q8_0 frente al BF16 en escenarios distintos de los 5/5 declarados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Coleccion de la familia Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub de la familia Ameli: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
