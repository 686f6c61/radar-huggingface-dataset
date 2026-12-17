# Soulfate24/Nanbeige4.3-3B-DFlash2-Paretrix-GGUF

## Resumen

Nanbeige4.3-3B-DFlash2-Paretrix-GGUF es un paquete de cuantizaciones GGUF publicadas por Soulfate24 sobre el modelo base Nanbeige/Nanbeige4.3-3B (3B parametros, orientado a agentes y conversacion en ingles y chino) junto con una version cuantizada del borrador DFlash2 (Nanbeige/Nanbeige4.3-3B-Dflash2) para decodificacion especulativa. La publicacion aplica la metodologia Paretrix, un esquema de cuantizacion hibrida guiado por activaciones que mueve cada clase de tensor a distintos tipos numericos y selecciona, mediante programacion entera (knapsack), la combinacion que maximiza la fidelidad para un presupuesto de memoria dado.

El resultado es una escalera de 13 rungs (desde Q8_0 stock hasta IQ2_M-imx stock, pasando por variantes Paretrix como Quality-36pc o Compact-33pc) con metricas de perplejidad, KLD, RMS de diferencia de probabilidad y top-p frente a los logits BF16. El rung recomendado, Quality-36pc, ocupa 2552 MiB en GPU (3073 MiB de fichero) y mantiene un top-p del 91,2 % con KLD 0,0806. Segun el autor, con el borrador DFlash2 cuantizado se alcanzan 86,2 t/s (x2,70 de speedup) con KV q8_0 en una RTX 4060 de 8 GB.

La relevancia practica es doble: por un lado ofrece variantes de un modelo de 3B que caben en GPUs de consumo con calidad controlada y medida; por otro, documenta un flujo de decodificacion especulativa con borrador cuantizado, algo poco habitual en el ecosistema GGUF. El repositorio completo ocupa 92,7 GB e incluye todos los rungs y el borrador, por lo que en produccion conviene descargar solo el rung y el draft necesarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); el autor indica que es un modelo "looped" de 22 capas que se ejecutan dos veces, con una cache KV por pasada. Detalles finos (atencion, MoE, etc.) no disponibles |
| Parametros totales | 4.169.800.704 segun metadatos del Hub (el nombre del modelo indica 3B; la discrepancia no se aclara en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card. Las mediciones se hicieron con ctx 4096x8 para KLD y con `-c 16384` (prefijo de 16.000 tokens) para el benchmark de decodificacion especulativa |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx (stock) y rungs Paretrix hibridos: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc. Borrador DFlash2 en Paretrix-Balanced |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien aparece `transformers` como libreria en los metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-3B, un modelo de generacion de texto orientado a agentes y conversacion. La model card de esta publicacion no describe la arquitectura del base ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la ficha del modelo base. El unico detalle arquitectonico aportado es que se trata de un modelo "looped": sus 22 capas se ejecutan dos veces, con una cache KV independiente por pasada, lo que explica la advertencia del autor de usar KV q8_0 (un KV q5_1 duplica el KLD de un rung y ademas es mas lento).

La innovacion tecnica de esta publicacion es el esquema Paretrix: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo numerico y se mide frente a los logits BF16; un knapsack exacto planifica cada rung a partir de esas celdas y un duelo en el regimen de veredicto (ctx 4096x8 sobre `wiki.test.raw`, build 13145 de llama.cpp) decide si el plan sustituye al campeon. El autor afirma que lo medido en un modelo se hereda en el siguiente de la familia. Ademas se incluye un borrador DFlash2 cuantizado para decodificacion especulativa con `llama-server --spec-type draft-dflash`.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con plantilla de chat (el benchmark usa la plantilla en cada prueba).
- Orientado a agentes segun los tags del repositorio (`agent`, `conversational`), aunque la model card no detalla capacidades concretas de tool calling o multi-step reasoning.
- Decodificacion especulativa con borrador DFlash2: el paquete incluye el draft cuantizado y los parametros de ejecucion (`--spec-draft-n-max 5`).
- Ejecucion en llama.cpp/llama-server con cache KV cuantizada (q8_0 recomendado; q5_1 desaconsejado por el autor).
- No se mencionan capacidades de vision, audio, modo thinking ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: el rung Quality-36pc cabe en 2552 MiB de VRAM, por lo que puede ejecutarse en tarjetas de 4-8 GB junto con el sistema operativo y otras aplicaciones, atendiendo conversaciones en ingles o chino con la plantilla de chat del modelo.
- Despliegue en portatiles o equipos con poca VRAM: los rungs Compact-33pc (2345 MiB), Mini-30pc (2179 MiB) y Nano-27pc (1968 MiB) permiten servir el modelo en GPUs de 2-3 GB o en modo hibrido GPU/CPU, con una perdida de fidelidad medida (KLD entre 0,11 y 0,19) que el desarrollador puede evaluar antes de elegir.
- Generacion acelerada con decodificacion especulativa: usar Quality-36pc como target y el borrador DFlash2 Paretrix-Balanced con `--spec-type draft-dflash --spec-draft-n-max 5` y KV q8_0 para multiplicar por 2,70 el throughput (86,2 t/s en RTX 4060 8 GB) en tareas de generacion larga o de baja latencia.
- Servicio de inferencia en servidor con llama.cpp: `llama-server` expone una API compatible con endpoints, y el autor documenta el comando exacto; util para integrar el modelo en backends internos sin depender de frameworks pesados.
- Evaluacion comparativa de cuantizaciones: la tabla de PPL, KLD, RMS y top-p permite a un equipo elegir el rung segun su presupuesto de VRAM sin rehacer benchmarks, usando las metricas publicadas como referencia.
- Prototipado de agentes en entornos con RAM limitada: con 16 de las capas del borrador en GPU y el resto en RAM, el par target+draft mantiene un speedup de x2,26 (7,55 frente a 3,33 t/s), lo que hace viable probar flujos de agente en equipos modestos.
- Aplicaciones en chino: el soporte declarado de zh permite usar el modelo en tareas de generacion de texto y conversacion en ese idioma, aunque no hay benchmarks por idioma en la informacion disponible.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (KLD frente a logits BF16 con KV q8_0, ctx 4096x8 sobre `wiki.test.raw`, build 13145):

| Modelo | GPU MiB | Fichero MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 3708 | 4229 | 53,8109 | +2,1497 | 0,0414 | 3,25 % | 94,7 % |
| Fidelity-48pc | 3301 | 3822 | 53,3886 | +1,7273 | 0,0442 | 3,38 % | 93,9 % |
| Precision-42pc | 2954 | 3475 | 53,1055 | +1,4442 | 0,0562 | 4,00 % | 92,7 % |
| Q6_K-imx (stock) | 2863 | 3266 | 53,5718 | +1,9105 | 0,0799 | 4,27 % | 92,2 % |
| Quality-36pc (recomendado) | 2552 | 3073 | 52,5141 | +0,8528 | 0,0806 | 4,75 % | 91,2 % |
| Q5_K_M-imx (stock) | 2510 | 2849 | 52,9126 | +1,2514 | 0,1092 | 5,67 % | 90,2 % |
| Compact-33pc | 2345 | 2866 | 52,0400 | +0,3788 | 0,1100 | 5,87 % | 89,4 % |
| Mini-30pc | 2179 | 2700 | 52,6273 | +0,9660 | 0,1410 | 6,58 % | 87,7 % |
| IQ4_XS-imx (stock) | 2005 | 2268 | 53,5575 | +1,8962 | 0,2447 | 9,24 % | 83,5 % |
| Nano-27pc | 1968 | 2489 | 54,2526 | +2,5914 | 0,1866 | 7,91 % | 84,5 % |
| IQ3_M-imx (stock) | 1772 | 1985 | 46,0128† | −5,6485 | 0,5251 | 14,57 % | 72,7 % |
| Pico-24pc | 1758 | 2279 | 53,6768 | +2,0155 | 0,3197 | 11,14 % | 77,0 % |
| IQ2_M-imx (stock) | 1374 | 1587 | 73,1021 | +21,4409 | 0,9379 | 18,96 % | 62,2 % |

Notas del autor: el valor marcado con † se considera anomalo; el Q8_0 ya parte de 0,0414 KLD frente a una mediana de catalogo de 0,003, y el rung recomendado se elige como el mas cercano a top-p 91,5 % entre los que tienen KLD inferior a 0,045.

Rendimiento de decodificacion especulativa (target Quality-36pc, draft DFlash2 Paretrix-Balanced con KV q8_0, build 13145, prefijo de 16.000 tokens, RTX 4060 8 GB, una pasada por celda):

| Target | Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Quality-36pc | DFlash2 oficial | 576 MiB | 86,2 t/s · x2,70 | 54,0 t/s · x3,17 |

Con 16 capas del borrador en GPU y el resto en RAM el par alcanza x2,26 (7,55 frente a 3,33 t/s). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (offload completo, segun tabla del autor): 3708 MiB (Q8_0), 3301 MiB (Fidelity-48pc), 2954 MiB (Precision-42pc), 2863 MiB (Q6_K-imx), 2552 MiB (Quality-36pc), 2510 MiB (Q5_K_M-imx), 2345 MiB (Compact-33pc), 2179 MiB (Mini-30pc), 2005 MiB (IQ4_XS-imx), 1968 MiB (Nano-27pc), 1772 MiB (IQ3_M-imx), 1758 MiB (Pico-24pc), 1374 MiB (IQ2_M-imx).
- Borrador DFlash2: 576 MiB adicionales en GPU.
- GPU recomendadas: el autor valida en RTX 4060 8 GB; por tamano, cualquier GPU con 4-8 GB (RTX 3050/3060/4060, RTX 2070, etc.) puede ejecutar los rungs intermedios. Las A100/H100 son compatibles pero sobredimensionadas para un modelo de 3B; no hay mediciones publicadas en ellas.
- Cabe en GPU de consumo: si, desde GPUs de 2 GB con los rungs mas agresivos (Nano-27pc, Pico-24pc) hasta 4 GB con Quality-36pc. El rung Q8_0 requiere cerca de 4 GB libres.
- Opciones de despliegue: llama.cpp / llama-server (build 13145 o posterior con los PR #31372 y #31802), gguf-py; tambien aparece `transformers` como libreria en los metadatos. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 86,2 t/s con decodificacion especulativa y KV q8_0 en RTX 4060 8 GB (x2,70 frente al target solo); 54,0 t/s con KV q5_1 (x3,17). Con el borrador parcialmente en RAM: 7,55 frente a 3,33 t/s (x2,26). No hay t/s del target solo ni de otros rungs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base, BF16) | 3B (nombre) / 4,17B (metadatos) | No disponible | Referencia BF16 de las metricas Paretrix | Apache-2.0 | Hugging Face |
| Nanbeige4.3-3B-DFlash2 (borrador oficial) | No disponible | No disponible | Usado como draft; el autor publica una version Paretrix-Balanced | Apache-2.0 | Hugging Face |
| Este paquete (Paretrix GGUF) | 4,17B segun metadatos | No disponible | KLD 0,0806 y top-p 91,2 % en Quality-36pc; 86,2 t/s con draft | Apache-2.0 | Hugging Face (3842 descargas) |
| Alternativas de 3B en GGUF (p. ej. Llama-3.2-3B, Qwen2.5-3B) | 3B | No disponible en esta busqueda | No comparadas en la model card | Variable | No disponible |

La model card no incluye comparativas con otros modelos de la misma categoria; la unica referencia externa es la mediana de KLD de catalogo (0,003) que el autor cita para contextualizar el Q8_0. No se dispone de datos para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- El Q8_0 de partida ya tiene un KLD de 0,0414 frente a una mediana de catalogo de 0,003; el autor atribuye la divergencia a las colas de las distribuciones y senala que todos los rungs la arrastran. La fidelidad al BF16 es, por tanto, inferior a la de cuantizaciones Q8_0 de otros modelos.
- El rung IQ3_M-imx stock muestra una PPL anomala (46,0128, marcada con † por el autor); no debe usarse sin verificacion propia.
- Los rungs por debajo de Nano-27pc (Pico-24pc, IQ2_M-imx) tienen KLD de 0,32 y 0,94 y top-p de 77,0 % y 62,2 %, con degradacion notable; no son adecuados para produccion sin evaluacion adicional.
- El modelo es "looped" (22 capas ejecutadas dos veces con cache por pasada): el autor advierte de que un KV q5_1 duplica el KLD (Precision-42pc pasa de 0,0655 a 0,1263) y ademas es mas lento; debe usarse KV q8_0.
- Idiomas limitados a ingles y chino; no hay evaluacion por idioma publicada.
- No hay benchmarks academicos (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- El repositorio ocupa 92,7 GB porque incluye todos los rungs y el borrador; descargar solo los ficheros necesarios.
- Las mediciones se hicieron en una unica configuracion (RTX 4060 8 GB, build 13145, una pasada por celda); el rendimiento en otras GPUs o builds puede variar.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse tambien la licencia y condiciones del modelo base Nanbeige4.3-3B y del borrador DFlash2.
- Los datos de parametros (3B en el nombre frente a 4,17B en metadatos) no se aclaran en la model card; conviene confirmar el tamano real antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Nanbeige4.3-3B-DFlash2-Paretrix-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Borrador DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
