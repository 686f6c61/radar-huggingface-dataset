# Xylolabs/granite-4.2-8b-GGUF

## Resumen

Xylolabs/granite-4.2-8b-GGUF es un paquete de cuantizaciones GGUF calibradas con imatrix del modelo ibm-granite/granite-4.2-8b, publicado por Xylolabs Inc. para su uso con llama.cpp. El modelo base es un transformer de 8.791.592.960 parámetros (aproximadamente 8,8 mil millones) desarrollado por IBM, y este repositorio ofrece 18 variantes de cuantización que van desde IQ1_S (2,117 GB) hasta Q8_0 (9,346 GB).

El propósito del repositorio es facilitar el despliegue local del modelo en hardware con memoria limitada, ofreciendo un rango granular de cuantizaciones con métricas de degradación medibles (divergencia KL y acuerdo top-1 frente a la referencia BF16/F16). Con 17.716 descargas desde su creación el 3 de diciembre de 2026, es una de las vías prácticas para ejecutar Granite 4.2 en GPUs de consumo, Macs con Apple Silicon y entornos basados en llama.cpp sin necesidad de infraestructura de servidor dedicada.

La relevancia inmediata del repositorio radica en que documenta explícitamente el compromiso entre tamaño de fichero y precisión: las cuantizaciones Q8_0, Q6_K y Q5_K_M mantienen un acuerdo top-1 superior al 93 %, mientras que por debajo de IQ3_XXS la degradación se acelera (por debajo del 75 % en top-1). Bajo licencia Apache 2.0, permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-8b); no disponible el detalle interno en la información proporcionada |
| Parámetros totales | 8.791.592.960 (~8,8 B) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | Hasta 32K en GPUs de 16 GB o más y Apple Silicon (según la model card del repositorio) |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base ibm-granite/granite-4.2-8b; únicamente se indica que es un transformer de 8.791.592.960 parámetros con orientación a text-generation y conversación. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares.

La innovación técnica destacable de este repositorio es el proceso de cuantización: las variantes GGUF están calibradas con imatrix, una matriz de importancias que permite asignar mayor precisión a los pesos más sensibles. La model card publica métricas de fidelidad frente a la referencia BF16/F16 obtenidas con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks de evaluación, 40 chunks held-out), incluyendo divergencia KL media y acuerdo top-1 para cada cuantización.

## Capacidades

- Generación de texto conversacional y no conversacional (pipeline text-generation, etiqueta "conversational").
- Ejecución en llama.cpp mediante el fichero GGUF descargado directamente con `llama-cli -hf`.
- Compatible con endpoints (etiqueta "endpoints_compatible" en el Hub).
- Amplio rango de compromisos memoria/precisión: desde 2,117 GB (IQ1_S) hasta 9,346 GB (Q8_0).
- Capacidad de contexto ampliada hasta 32K en hardware de 16 GB o superior según la model card.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling o modo "thinking" en la información proporcionada.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Ejecución local en portátiles con Apple Silicon: con Q4_K_M (5,348 GB) o Q5_K_M (6,254 GB) el modelo cabe en Macs de 16 GB y permite conversaciones con contexto extendido hasta 32K, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en GPU de consumo: en una RTX 4090 o similar (24 GB VRAM) se puede cargar Q8_0 (9,346 GB) con margen amplio para el contexto KV, obteniendo un acuerdo top-1 del 97,56 % frente a la referencia.
- Despliegue en placas con memoria muy limitada: en entornos con 4 GB disponibles, IQ3_M (4,089 GB) o IQ3_S (3,965 GB) ofrecen un acuerdo top-1 de en torno al 80 %, suficiente para tareas de generación de texto auxiliar.
- Integración en pipelines de agentes de programación: la model card incluye un prompt listo para que un agente de código ejecute el modelo con llama.cpp, lo que facilita la incorporación en flujos automatizados de desarrollo.
- Evaluación comparativa de cuantizaciones: el repositorio publica BENCHMARKS.md y accuracy-by-size.csv con métricas por tamaño, lo que permite a un equipo elegir la cuantización óptima para su presupuesto de memoria sin ejecutar experimentos propios.
- Servidor de inferencia ligero con llama.cpp: al ser GGUF compatible con llama-cli y endpoints, puede exponerse tras una capa HTTP para dar servicio a aplicaciones internas con requisitos moderados de calidad.

## Benchmarks y rendimiento

Métricas de fidelidad de las cuantizaciones frente a BF16/F16 (WikiText-2, 80 chunks de evaluación y 40 held-out, `-ngl 99 -c 512`):

| Cuantización | Tamaño | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,346 GB | 0,0113 | 97,44 % | 0,0038 | 97,56 % |
| Q6_K | 7,216 GB | 0,0234 | 95,43 % | 0,0131 | 95,46 % |
| Q5_K_M | 6,254 GB | 0,0368 | 93,58 % | 0,0227 | 94,11 % |
| Q4_K_M | 5,348 GB | 0,0873 | 89,56 % | 0,0691 | 89,63 % |
| Q4_K_S | 5,091 GB | 0,1018 | 88,75 % | 0,0808 | 89,13 % |
| IQ4_NL | 5,077 GB | 0,1187 | 88,17 % | 0,0954 | 87,78 % |
| IQ4_XS | 4,820 GB | 0,1179 | 87,99 % | 0,0951 | 87,64 % |
| Q3_K_M | 4,347 GB | 0,2477 | 81,93 % | 0,2349 | 81,46 % |
| IQ3_M | 4,089 GB | 0,2655 | 80,54 % | 0,2607 | 80,06 % |
| IQ3_S | 3,965 GB | 0,2764 | 80,30 % | 0,2757 | 79,07 % |
| IQ3_XXS | 3,524 GB | 0,4170 | 75,55 % | 0,4260 | 74,16 % |
| Q2_K | 3,412 GB | 0,5257 | 72,46 % | 0,6405 | 68,30 % |
| IQ2_M | 3,159 GB | 0,6349 | 69,87 % | 0,6882 | 66,23 % |
| IQ2_S | 2,945 GB | 0,8457 | 65,16 % | 0,8909 | 60,73 % |
| IQ2_XS | 2,782 GB | 0,9210 | 63,03 % | 1,0422 | 56,84 % |
| IQ2_XXS | 2,546 GB | 1,1051 | 59,38 % | 1,4157 | 48,99 % |
| IQ1_M | 2,278 GB | 1,5945 | 50,48 % | 2,1241 | 35,49 % |
| IQ1_S | 2,117 GB | 2,1521 | 42,47 % | 2,8250 | 25,77 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden únicamente fidelidad de cuantización frente a la referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización elegida; el fichero ocupa entre 2,117 GB (IQ1_S) y 9,346 GB (Q8_0), a lo que hay que añadir la caché KV para la longitud de contexto deseada.
- GPU recomendadas: la model card indica que cabe en GPUs de 16 GB o más con Q8_0 (9,3 GB) hasta 32K de contexto; una RTX 4090 (24 GB) o superior permite Q8_0 con margen holgado. GPUs de 8 GB pueden alojar cómodamente Q4_K_M (5,348 GB) o Q5_K_M (6,254 GB) con contextos moderados.
- Cabe en GPU de consumo: sí. En 8 GB, Q4_K_M o inferiores; en 6 GB, Q3_K_M (4,347 GB) hacia abajo; en 4 GB, IQ3_M o inferiores con calidad degradada.
- Apple Silicon: compatible con Macs de 16 GB o más según la model card.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/granite-4.2-8b-GGUF:Q4_K_M`), ggml-org/llama.cpp, y compatibilidad con endpoints (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Xylolabs/granite-4.2-8b-GGUF | ibm-granite/granite-4.2-8b (original) | Otras cuantizaciones GGUF de Granite 4.2 |
|---|---|---|---|
| Parámetros | 8.791.592.960 | 8.791.592.960 | Igual (mismo modelo base) |
| Formato | GGUF (18 cuantizaciones, imatrix) | Pesos completos (safetensors, presumiblemente) | GGUF, con o sin calibración imatrix |
| Contexto | Hasta 32K en 16 GB+ | No disponible en esta ficha | Variable según el repositorio |
| Licencia | Apache 2.0 | Apache 2.0 | Depende del publicador |
| Métricas publicadas | KL y top-1 por cuantización frente a BF16 | No disponible en esta ficha | No disponible |
| Disponibilidad | Hub de Hugging Face, 17.716 descargas | Hub de Hugging Face | Varios repositorios |

No se dispone en la información proporcionada de datos sobre modelos comparables de otros desarrolladores con el mismo tamaño y tarea; la comparativa se limita al modelo base y a otras cuantizaciones del mismo.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión pierden calidad de forma marcada: IQ1_S alcanza solo un 25,77 % de acuerdo top-1 en held-out y Q2_K un 68,30 %, por lo que no son adecuadas para tareas que exijan fidelidad al modelo original.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación en idiomas distintos del inglés o el castellano en la información proporcionada.
- No se documenta la longitud de contexto nativa del modelo base; los 32K mencionados corresponden a la capacidad práctica en hardware de 16 GB o más según la model card.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir los términos de atribución y la licencia del modelo base ibm-granite/granite-4.2-8b.
- El aviso de la model card indica que el contenido citado proviene del autor y debe tratarse como material de referencia; conviene verificar el comportamiento del modelo en producción antes de desplegarlo.
- El repositorio ocupa 78,3 GB en total por contener las 18 cuantizaciones; descargar el conjunto completo no es necesario si solo se va a usar una variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/granite-4.2-8b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (según enlaces de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv del repositorio: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF/blob/main/accuracy-by-size.csv
