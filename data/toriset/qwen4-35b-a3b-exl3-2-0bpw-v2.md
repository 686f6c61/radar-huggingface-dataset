# toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2

## Resumen

Esta ficha describe una cuantizacion EXL3 de 2.0 bits por peso (bpw) del modelo Qwen4-35B-A3B, publicada por el usuario toriset bajo el identificador `toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2`. No se trata de un modelo entrenado desde cero, sino de una version comprimida del modelo base multimodal `Qwen/Qwen4-35B-A3B` (arquitectura MoE con capacidades de imagen y texto), empaquetada en formato ExLlamaV3 para su uso con la libreria exllamav3. El objetivo declarado es que el modelo quepa comodamente en GPUs de 16 GB manteniendo una fidelidad respecto a BF16 superior a la de otras cuantizaciones de tamano similar.

La version v2 corrige debilidades de la v1, en particular en aritmetica (la coincidencia exacta en modo teacher-forced sube del 48,8% al 73,6%, frente al 79,1% de BF16) y en la divergencia KL respecto a BF16 (0,0948 frente a 0,1118), ademas de reducir un 25% los tokens consumidos por tarea resuelta. El autor presenta mediciones comparativas detalladas frente a otras cuantizaciones de la misma clase (~12 GB), lo que la convierte en una referencia util para quien quiera desplegar el modelo base en hardware de consumo.

Es relevante ahora porque demuestra que las cuantizaciones de muy baja precision (2 bpw) en formato EXL3 pueden acercarse al comportamiento de BF16 en tareas de codigo, matematicas y sesiones largas de hasta 64k tokens, algo historicamente problematico en este rango de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), multimodal imagen-texto |
| Parametros totales | 6.056.425.088 (segun safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | hasta 64k tokens en las pruebas del autor (ventana soportada por el modelo base: no disponible) |
| Tipos de cuantizacion | EXL3 a 2.0 bpw; torre de vision incluida a 6 bits; cache K/V de 4 bits |
| Idiomas soportados | no disponible (las pruebas cubren ingles, chino, rumano, japones y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / exllamav3), con tabla n-gram memory-mapped |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts (MoE) con capacidad multimodal (pipeline `image-text-to-text`), segun las etiquetas del repositorio. Esta publicacion concreta no entrena el modelo: aplica cuantizacion EXL3 a 2.0 bpw sobre los pesos del modelo base, anade una torre de vision cuantizada a 6 bits y empaqueta una tabla n-gram de 10,56 GB que se mapea en memoria. El resultado son 11,57 GB de pesos de texto (12,13 GB con vision) y 22,69 GB de descarga total.

El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponderian a la model card oficial de Qwen. La innovacion tecnica de esta publicacion es la propia receta de cuantizacion: el autor reporta mejoras medibles frente a v1 y frente a otras cuantizaciones equivalentes en divergencia KL, coincidencia top-1 y margen de confianza, ademas de un modo de razonamiento mas contenido (un 37% menos de tokens de razonamiento que v1, acercandose al esfuerzo `low` de BF16).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de sesiones de hasta 64k tokens segun las pruebas del autor.
- Razonamiento con modo thinking configurable (el autor prueba con thinking en `low`); las etiquetas think se usan internamente en el modelo base.
- Generacion de codigo en Python, C++, JavaScript/TypeScript, Go, Rust, Elixir y Ruby, con compilacion y ejecucion real en las pruebas.
- Aritmetica y tareas de conocimiento (MMLU) evaluadas mediante sondas forzadas frente a BF16.
- Capacidades multilingues: las pruebas cubren ingles, chino, rumano y japones, ademas de role-play restringido.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision cuantizada a 6 bits.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por las pruebas de "short agentic turns" y tareas de codigo, pero sin detalle de API.

## Casos de uso

- Despliegue local en GPU de 16 GB: el modelo ocupa 11,35 GiB de VRAM pico con cache K/V de 4 bits a 64k, por lo que cabe en tarjetas como RTX 4080, RTX 4060 Ti de 16 GB o RTX 4090 sin necesidad de offloading.
- Asistente de codigo en IDE o CLI: las pruebas de compilacion y ejecucion en siete lenguajes (Python, C++, JS/TS, Go, Rust, Elixir, Ruby) respaldan su uso para autocompletado y generacion de funciones con verificacion posterior.
- Analisis de documentos largos: la ventana de 64k tokens y la tabla n-gram memory-mapped permiten procesar contratos, informes o transcripciones extensas en una sola pasada.
- Atencion al cliente multi-turno: el modo conversacional y el contexto largo permiten mantener historiales extensos sin truncar; el autor reporta sesiones reales de hasta 64k en sus evaluaciones.
- Tareas multimodales ligeras: al incluir torre de vision, puede describir imagenes o responder preguntas sobre capturas y diagramas, aunque la cuantizacion a 6 bits de la vision puede degradar detalles finos.
- Prototipado de agentes con razonamiento controlado: el modo thinking en `low` y la reduccion de tokens por tarea (1.889 frente a 2.515 en v1) abaratan el coste por paso en pipelines agenticos.
- Evaluacion comparativa de cuantizaciones: util como referencia para investigadores que quieran medir el impacto de la compresion a 2 bpw frente a BF16 en tareas de codigo y matematicas.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de las mediciones del autor frente a BF16 y otras cuantizaciones de ~12 GB. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

Divergencia KL respecto a BF16 (160.566 tokens, 8 dominios):

| Cuantizacion | Pesos texto | Macro KL | Top-1 | Chat (en) | Codigo | Matematicas | Sesiones (64k) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Esta (v2) | 11,57 GB | 0,0948 | 91,93% | 0,1578 | 0,0383 | 0,0504 | 0,0349 |
| Unsloth UD-IQ2_XXS | 11,88 GB | 0,0987 | 91,29% | 0,1599 | 0,0450 | 0,0615 | 0,0440 |
| Mia-AiLab EXL3 2.0bpw | 11,36 GB | 0,1097 | 91,12% | 0,1765 | 0,0446 | 0,0636 | 0,0440 |
| v1 (toriset) | 11,58 GB | 0,1118 | 91,23% | 0,1855 | 0,0438 | 0,0623 | 0,0490 |
| GSQ-RCO IQ2_S | 13,39 GB | 0,1143 | 90,87% | 0,1686 | 0,0658 | 0,0819 | 0,0449 |
| turboderp EXL3 2.17bpw | 10,91 GB | 0,1185 | 90,53% | 0,1791 | 0,0607 | 0,0693 | 0,0545 |

Tareas de codigo y multilingues (27 tareas, 8 semillas):

| Cuantizacion | Tareas resueltas / 27 | Tokens por tarea resuelta | Tope 16k alcanzado |
|---|---:|---:|---:|
| Esta (v2) | 18,8 ± 2,6 (greedy 20/27) | 1.889 | 1/216 |
| v1 | 20,0 ± 2,0 | 2.515 | 0/108 |
| turboderp 2.17bpw | 19,5 ± 3,3 | 2.825 | 1/108 |
| GSQ-RCO IQ2_S | 17,8 ± 1,7 | 3.014 | 2/108 |
| LookAtMyQuant 11.4GB | 17,0 ± 1,4 | 4.941 | 4/108 |
| Unsloth UD-IQ2_XXS | 16,0 ± 2,0 | 3.557 | 1/108 |

Sondas forzadas frente a BF16 (1.288 items):

| Cuantizacion | Concordancia | Margen delta | Exact match | Aritmetica exacta |
|---|---:|---:|---:|---:|
| BF16 referencia | 100% | 0,00 | 81,7% | 79,1% |
| Esta (v2) | 91,5% | +0,04 | 85,7% | 73,6% |
| Mia-AiLab 2.0bpw | 91,4% | −0,18 | 76,6% | 56,2% |
| v1 | 91,0% | −0,26 | 69,7% | 48,8% |
| turboderp 2.17bpw | 91,4% | −0,88 | 60,3% | 35,8% |
| GSQ-RCO IQ2_S | 89,5% | −1,18 | 39,9% | 49,3% |
| Unsloth UD-IQ2_XXS | 91,8% | −1,60 | 71,9% | 70,6% |

## Requisitos de hardware

- VRAM pico: 11,35 GiB con ExLlamaV3 1.7.0 y cache K/V de 4 bits a 64k tokens (dato del autor).
- Pesos de texto: 11,57 GB; con vision a 6 bits, 12,13 GB; descarga total 22,69 GB (incluye tabla n-gram de 10,56 GB mapeada en memoria).
- GPU recomendadas: cualquier GPU con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A100, H100). En GPUs de 24 GB o mas cabe con cache K/V en FP16 y mayor contexto.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM.
- Opciones de despliegue: exllamav3 (libreria nativa de este formato). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que requieren otros formatos (GGUF, safetensors nativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Esta (Qwen4-35B-A3B EXL3 2.0bpw v2) | 6,06B (repo cuantizado) | 64k en pruebas | Apache 2.0 | safetensors EXL3 | Mejor KL de la clase ~12 GB segun el autor |
| Mia-AiLab Qwen4-35B-A3B EXL3 2.0bpw | no disponible | no disponible | Apache 2.0 (heredada) | EXL3 | KL 0,1097; peor aritmetica (56,2%) |
| turboderp Qwen4-35B-A3B EXL3 2.17bpw | no disponible | no disponible | Apache 2.0 (heredada) | EXL3 | Menor tamano (10,91 GB), KL 0,1185 |
| Unsloth Qwen4-35B-A3B UD-IQ2_XXS | no disponible | no disponible | Apache 2.0 (heredada) | GGUF | Compatible con llama.cpp; KL 0,0987 |
| GSQ-RCO Qwen4-35B-A3B IQ2_S | no disponible | no disponible | Apache 2.0 (heredada) | GGUF | Mayor tamano (13,39 GB), KL 0,1143 |

## Limitaciones y advertencias

- Es una cuantizacion a 2 bpw: la divergencia respecto a BF16 es real (KL 0,0948, top-1 91,93%), por lo que no sustituye a BF16 en tareas de alta precision.
- La aritmetica sigue por debajo de BF16 (73,6% frente a 79,1% en exact match teacher-forced), aunque mejor que v1.
- Las tareas resueltas en la suite de 27 (18,8 ± 2,6) son inferiores a v1 (20,0 ± 2,0) en media, aunque el autor las situa en el mismo nivel estadistico por la varianza entre semillas (±2 tareas).
- La torre de vision esta cuantizada a 6 bits, lo que puede degradar la precision en imagenes con detalles finos.
- Solo es utilizable con exllamav3; no hay version GGUF ni compatibilidad con vLLM, TGI, llama.cpp u Ollama en este repo.
- La tabla n-gram de 10,56 GB se mapea en memoria; en sistemas con poca RAM o almacenamiento lento puede afectar a la latencia de carga.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada (habria que consultar la model card de Qwen).
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion agresiva puede incrementarlo en dominios poco representados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2
- Version v1: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-2.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3 (GitHub): https://github.com/turboderp-org/exllamav3
- Cuantizacion Mia-AiLab: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Cuantizacion turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.17bpw_h3_ng8
- Cuantizacion Unsloth GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizacion LookAtMyQuant: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
