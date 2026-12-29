# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la version en formato GGUF (para llama.cpp) de Dory2.0-4B, un modelo de lenguaje de 4.116.202.816 parametros desarrollado por NVIDIA Labs bajo la familia Nemotron. Su rasgo diferencial es la arquitectura "looped hybrid gated delta product (GDP)": un bloque compartido de capas que se aplica repetidamente (de 1 a 4 veces, k=1..4) en tiempo de inferencia, de modo que un mismo checkpoint puede escalar su computo por token sin anadir parametros. El modelo fue publicado el 22 de diciembre de 2026 y esta disponible tambien en BF16 y NVFP4.

La propuesta resuelve el compromiso habitual entre tamano del modelo y capacidad de razonamiento: en lugar de recurrir a un modelo mayor, Dory2.0 gasta mas computo por token "pensando" en espacio latente, lo que segun el autor reduce el numero de tokens generados y el coste por tarea resuelta. Soporta hasta 256K tokens de contexto, solo ingles y uso comercial bajo licencia OpenMDW-1.1. En el momento de redactar esta ficha acumula 173.946 descargas y 579 likes en Hugging Face.

Su relevancia practica para desarrolladores es doble: el bucle es configurable por peticion (ajuste de precision frente a coste con un unico checkpoint) y el propio modelo actua como borrador en decodificacion autoespeculativa (un bucle para draft, varios para verificacion), ademas de soportar cache KV de solo ultimo bucle para no multiplicar el consumo de memoria de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion, con recurrencia latente elastica |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | No aplica (no es MoE; el bloque compartido se reutiliza k veces) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF (esta repo, precision de referencia BF16; la model card no detalla las variantes de cuantizacion incluidas en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (openmdw-1.1) |
| Formato de pesos | GGUF para llama.cpp (variantes BF16 y NVFP4 disponibles en otros repos de NVIDIA) |

## Arquitectura y entrenamiento

Dory2.0 combina un bloque de entrada de 14 capas, un bloque recurrente compartido de 24 capas que se ejecuta k veces (k de 1 a 4, elegido por peticion) y un bloque de salida de 14 capas, seguido de la cabeza de lenguaje. En cada bucle se vuelve a sumar la salida del bloque de entrada (h^in) y se inyecta una condicion de bucle c_i que codifica la posicion del bucle y el presupuesto de bucles. La parte recurrente hibrida mecanismos GDP (gated delta product) con atencion, y el modelo admite "last-loop KV caching": un unico cache por capa de atencion recurrente, de modo que la memoria KV de atencion se mantiene en el tamano de un bucle independientemente de k. El entrenamiento emplea "Elastic Latent Recurrence", que segun el autor permite que el modelo aprenda a operar con distintos numeros de bucles sin reentrenar.

El autor cita como conjuntos de datos de entrenamiento nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3 (etiquetados en el Hub), sin detallar numero de tokens, composicion ni fechas de corte (la model card deja esos campos como "TODO"). No hay informacion sobre la fase de post-entrenamiento (RLHF/DPO) en los datos disponibles. Como innovaciones operativas destacan la decodificacion autoespeculativa (el mismo checkpoint genera el borrador con 1 bucle y se verifica con un numero mayor) y el ajuste del bucle por peticion como perilla de precision/computo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de varios pasos mediante computo latente adicional (mas bucles, no mas tokens).
- Resolucion de problemas matematicos y de competicion (AIME25, AIME26, IMO-AnswerBench reportados por el autor).
- Ingenieria de software y reparacion de issues (SWE-bench Verified reportado por el autor).
- Uso de herramientas en escenarios de agentes (tau³-Banking reportado por el autor).
- Contexto largo hasta 256K tokens (AA-LCR reportado por el autor).
- Modo de razonamiento controlable: el numero de bucles k se ajusta por peticion.
- Decodificacion autoespeculativa integrada para acelerar la generacion.
- Soporte de llama.cpp (formato GGUF) y de endpoints compatibles.
- No se documentan capacidades de vision, audio ni salidas estructuradas especificas.
- Multilinguismo: solo ingles.

## Casos de uso

- Agentes de atencion al cliente en banca o servicios financieros: el escenario tau³-Banking sugiere uso en tareas de agente con reglas de negocio; se lanzaria con k=4 para maximizar acierto y con k=1 o 2 cuando el coste por peticion es critico, cambiando solo un parametro de inferencia.
- Reparacion automatica de issues en CI/CD: con SWE-bench Verified reportado entre 47,1 (k=1) y 65,5 (k=4), puede integrarse como generador de parches en un pipeline que ejecute tests; el bucle extra mejora la tasa de exito a cambio de mas computo por token.
- Resolucion de problemas matematicos con presupuesto variable: AIME25 pasa de 74,8 a 94,6 segun el numero de bucles; en un servicio por lotes se podria asignar k=4 a problemas dificiles y k=1 a los triviales.
- Analisis de documentos largos de hasta 256K tokens: actas, contratos o informes tecnicos en ingles; el cache KV de ultimo bucle mantiene la memoria de atencion constante aunque se suba k.
- Despliegue local en portatiles o equipos de sobremesa con llama.cpp: al ser un 4B en GGUF, cabe en GPU de consumo; util para prototipado, asistentes de codigo locales o evaluacion de razonamiento sin servidor.
- Generacion acelerada con autoespeculacion en un unico modelo: en despliegues con latencia sensible se usa k=1 como borrador y k=2..4 como verificador, sin cargar un modelo auxiliar.
- Evaluacion comparativa de razonamiento en investigacion: la perilla de bucles permite estudiar la relacion entre computo latente y precision con un unico checkpoint, reproducible en llama.cpp.

## Benchmarks y rendimiento

Datos publicados por el autor para Dory2.0-4B (el resto de la tabla comparativa de la model card no ha podido recuperarse completo en la informacion disponible; se indican solo los valores citados explicitamente):

| Benchmark | K=1 | K=4 | Comparativa con otros modelos |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | El autor afirma el mejor resultado a k=4 frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B; no se muestran los valores de esos modelos en la informacion disponible |
| SWE-bench Verified | 47,1 | 65,5 | Igual: mejor a k=4 segun el autor, sin valores numericos de los comparadores disponibles |
| tau³-Banking | No disponible | Mejor segun el autor | Sin numeros en la informacion disponible |
| AIME26 | No disponible | Mejor segun el autor | Sin numeros en la informacion disponible |
| IMO-AnswerBench | No disponible | Mejor segun el autor | Sin numeros en la informacion disponible |
| AA-LCR | No disponible | Mejor segun el autor | Sin numeros en la informacion disponible |

No hay datos numericos de MMLU, HumanEval ni GSM8K en la informacion proporcionada. El autor menciona ademas que, con dos bucles, se reduce el coste por tarea resuelta en la mayoria de benchmarks frente a un bucle, sin cifras concretas disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay cifras oficiales en la informacion proporcionada. Como referencia orientativa, un modelo de ~4,1B en GGUF BF16 ronda los 8,2 GB de pesos; en cuantizaciones de 8 bits, ~4,3 GB; en 4 bits, ~2,3 GB, mas la memoria del cache KV por el contexto elegido.
- GPU recomendadas: no se indica una lista oficial. Por tamano de pesos, una RTX 4090 (24 GB) o una A100/H100 son sobradas para BF16; una RTX 3060/4060 con 8 GB es suficiente para cuantizaciones 4-6 bits en contextos moderados.
- Cabe en GPU de consumo: si, con cuantizacion y contextos moderados (dato derivado del tamano, no un requisito publicado).
- Opciones de despliegue: llama.cpp (esta repo GGUF); la model card indica "endpoints_compatible"; los formatos BF16 y NVFP4 de NVIDIA estan en otros repos (p. ej. NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16). No se documentan guias para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible. El autor indica que la autoespeculacion acelera la decodificacion y que el cache KV de ultimo bucle no crece con k, pero sin numeros de tokens/s.

## Comparativa con modelos similares

Los comparadores que el autor incluye en su figura de benchmarks, cuyos valores numericos completos no estan disponibles en la informacion proporcionada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B | 4B | 256K | OpenMDW-1.1 | Hugging Face (BF16, NVFP4, GGUF) | Looped hybrid GDP; computo ajustable con k=1..4 |
| Qwen3.5 4B | No disponible | No disponible | No disponible | No disponible | Comparador de la model card |
| Qwen3.5 9B | No disponible | No disponible | No disponible | No disponible | Comparador de la model card |
| Gemma4 12B | No disponible | No disponible | No disponible | No disponible | Comparador de la model card |
| Gemma4 26B-A4B | No disponible (MoE, 4B activos?) | No disponible | No disponible | No disponible | Comparador de la model card |
| Qwen3.6 35B-A3B | 35B (A3B=3B activos?) | No disponible | No disponible | No disponible | Comparador de la model card |

Segun el autor, a k=4 Dory2.0-4B obtiene la puntuacion mas alta entre estos modelos en tau³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, pero no se dispone de la tabla completa con las cifras para verificarlo en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado solo en ingles, los sesgos y sesgos culturales se limitan al dominio angloparlante.
- Riesgo de alucinacion: inherente a un modelo de 4B; el refuerzo con mas bucles mejora resultados en benchmarks, pero no elimina el riesgo. No se documentan tasas de alucinacion.
- Contexto e idioma: ventana de hasta 256K tokens, pero solo ingles. No se garantiza rendimiento en castellano ni en otros idiomas.
- Licencia: OpenMDW-1.1 permite uso comercial segun la propia model card ("ready for commercial or non-commercial use"); revisar los terminos completos en https://openmdw.ai/license/1-1/ antes de desplegar. El tag de Hugging Face indica "license: other" con license_name openmdw-1.1.
- Datos de entrenamiento no verificables: la model card deja las fechas de corte como "TODO" y solo enlaza los datasets de pre y post-entrenamiento sin composicion.
- Ajuste del bucle: mas bucles cuestan mas computo por token; el beneficio en coste por tarea depende de k y del benchmark, y el autor solo afirma que k=2 es mejor en coste que k=1 en la mayoria de los casos, sin numeros.
- Formato GGUF: la model card no lista las variantes de cuantizacion incluidas ni recomienda configuraciones; para llama.cpp conviene verificar el repo y las notas de uso antes de despliegues con contextos de 256K.
- Benchmarks propios: los datos publicados corresponden al autor del modelo y estan parcialmente expuestos como imagen en la model card; no se han podido recuperar completos.
- Repositorio de 16,5 GB: implica descarga considerable para un modelo de 4B (probablemente por incluir varias variantes); revisar el contenido antes de clonar.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Repositorio BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Blog de NVIDIA Research ("Dory2.0 4B: A Looped Language Model That Teaches Itself"): https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper ("One Model to Loop Them All: Elastic Latent Recurrence for Language Models"): https://arxiv.org/abs/2610.12582
- Pagina para desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1 (GitHub): https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
