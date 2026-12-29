# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-GGUF es la distribución cuantizada en formato GGUF del modelo instructivo Aion 1.0 Instruct 2.3B, desarrollado originalmente por Microsoft y empaquetado para llama.cpp por Xylolabs. El repositorio reúne 18 variantes de cuantización (desde Q8_0 hasta IQ1_S) junto con un fichero imatrix y un parche de llama.cpp (ECK: 15,20 KB), pensados para ejecutar el modelo en local con distintos presupuestos de memoria.

El modelo base es un instructivo de 2.288.831.488 parámetros (~2,3B) con soporte para ocho idiomas (inglés, alemán, español, portugués, italiano, francés, chino y japonés) y etiquetas orientadas a chat y generación de texto. Su interés práctico radica en que, en Q8_0 (2,44 GB), cabe en una GPU de 8 GB con 32K de contexto, algo relevante para despliegues de borde y entornos sin acceso a aceleradores de gran tamaño.

Las cuantizaciones emplean el método imatrix de llama.cpp y se publican con métricas de fidelidad frente a la referencia BF16 del modelo de Microsoft (divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out), lo que permite al desarrollador elegir el punto de equilibrio exacto entre tamaño, calidad y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base microsoft/Aion-1.0-Instruct-2.3B; el repo solo contiene cuantizaciones GGUF) |
| Parametros totales | 2.288.831.488 (~2,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecucion con `-c 32768`; las metricas KL se midieron a 4096) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); ficheros auxiliares `Aion-1.0-Instruct-2.3B.imatrix.gguf` (4,90 MB) y `aion-llama.cpp.patch` (15,20 KB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, uso de atención lineal, mezcla de expertos, etc.) ni sobre su proceso de entrenamiento (volumen de tokens, composición del dataset, RLHF/DPO). El repositorio de Xylolabs únicamente documenta la conversión y cuantización: los pesos se convirtieron a GGUF a partir de `microsoft/Aion-1.0-Instruct-2.3B` y se cuantizaron con imatrix.

La innovación destacable de este repositorio es la publicación de métricas de fidelidad por cuantización, medidas a contexto 4096 frente a la referencia BF16 en GGUF. Se informa de un hito de mantenimiento el 2026-12-24: se reemplazaron 10 ficheros de pesos y se reconstruyeron las variantes de menor precisión, lo que mejoró la KL de IQ4_NL en WikiText-2 de 0,0309 a 0,0189.

## Capacidades

- Generación de texto conversacional (etiquetas: chat, conversational, text-generation).
- Modelo instructivo, orientado a seguir instrucciones en formato de diálogo.
- Capacidades multilingües en ocho idiomas: inglés, alemán, español, portugués, italiano, francés, chino y japonés.
- Ejecución local con llama.cpp mediante `llama-server --jinja`, lo que permite integración con plantillas de chat Jinja.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento extendido o visión: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátiles: con Q4_K_M (1,57 GB) o Q5_K_M (1,77 GB) el modelo cabe en cualquier GPU de 8 GB o incluso en CPU, permitiendo asistentes offline con 32K de contexto.
- Atención al cliente multilingüe: los ocho idiomas declarados cubren mercados europeos y asiáticos habituales, con una ventana suficiente para conversaciones multi-turno largas.
- Generación de texto en pipelines CI/CD: la licencia MIT y la ausencia de costes de API facilitan el despliegue en entornos de integración continua para tareas de resumen, clasificación o reescritura.
- Prototipado de aplicaciones de chat: la integración con `llama-server` y la compatibilidad con endpoints simplifican montar un backend de chat en desarrollo.
- Despliegue en borde (edge): IQ4_XS (1,28 GB) o Q3_K_M (1,24 GB) permiten ejecutar el modelo en dispositivos con 4-6 GB de memoria, manteniendo un acuerdo top-1 por encima del 90 %.
- Investigación en cuantización: la tabla de KL/top-1 por bit-width hace de este repositorio un caso de estudio útil para evaluar el método imatrix frente a la referencia BF16.
- Evaluación de calidad bajo restricciones de memoria: seleccionar la cuantización según presupuesto (por ejemplo, Q6_K para producción y IQ3_S para experimentación) con datos empíricos publicados.

## Benchmarks y rendimiento

No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Se publican métricas de fidelidad de cuantización frente a la referencia BF16, medidas a contexto 4096:

| Quant | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 2,44 GB | 0,00236 | 97,70 % | 0,00211 | 97,26 % |
| Q6_K | 2,03 GB | 0,00331 | 96,85 % | 0,00344 | 96,22 % |
| Q5_K_M | 1,77 GB | 0,00477 | 96,50 % | 0,00496 | 95,58 % |
| Q4_K_M | 1,57 GB | 0,00783 | 95,13 % | 0,00852 | 94,46 % |
| Q4_K_S | 1,40 GB | 0,01524 | 93,54 % | 0,01745 | 92,20 % |
| IQ4_NL | 1,38 GB | 0,01885 | 92,67 % | 0,02329 | 91,02 % |
| IQ4_XS | 1,28 GB | 0,02294 | 92,20 % | 0,02767 | 90,76 % |
| Q3_K_M | 1,24 GB | 0,03325 | 90,25 % | 0,03831 | 89,40 % |
| IQ3_M | 1,18 GB | 0,04651 | 89,34 % | 0,05640 | 86,48 % |
| IQ3_S | 1,12 GB | 0,06546 | 86,87 % | 0,08237 | 84,29 % |
| IQ3_XXS | 1,02 GB | 0,16194 | 79,71 % | 0,19076 | 77,57 % |
| Q2_K | 1,01 GB | 0,16771 | 80,12 % | 0,20806 | 76,24 % |
| IQ2_M | 0,93 GB | 0,22954 | 76,61 % | 0,28922 | 72,61 % |
| IQ2_S | 0,87 GB | 0,27904 | 74,24 % | 0,40083 | 67,77 % |
| IQ2_XS | 0,83 GB | 0,38747 | 71,14 % | 0,48294 | 65,39 % |
| IQ2_XXS | 0,79 GB | 0,54106 | 67,34 % | 0,70847 | 58,66 % |
| IQ1_M | 0,73 GB | 0,93242 | 58,04 % | 1,33573 | 45,94 % |
| IQ1_S | 0,66 GB | 1,89919 | 41,27 % | 2,52904 | 28,43 % |

## Requisitos de hardware

- Q8_0 (2,44 GB): cabe en GPU de 8 GB con 32K de contexto según el autor.
- Q6_K (2,03 GB) y Q5_K_M (1,77 GB): aptos para GPUs de 6-8 GB con contextos reducidos o moderados.
- Q4_K_M (1,57 GB) y Q4_K_S (1,40 GB): opciones habituales para GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 4070).
- Variantes IQ3/IQ2/IQ1 (entre 1,24 GB y 0,66 GB): ejecutables en CPU o GPUs muy limitadas, con pérdida de fidelidad notable por debajo de 4 bits.
- GPU recomendadas: no se especifican modelos concretos; el autor solo confirma que Q8_0 cabe en 8 GB. Para mayor throughput, A100/H100/L40S son compatibles vía llama.cpp pero no se documentan cifras.
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/Aion-1.0-Instruct-2.3B-GGUF:Q8_0 --jinja -c 32768 -ngl 99`, versión b13433 o superior), etiqueta `endpoints_compatible`. Otras opciones como Ollama, TGI o vLLM no aparecen documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de modelos comparables documentados en la información proporcionada. La comparación más directa disponible es frente a la referencia BF16 del propio modelo base (microsoft/Aion-1.0-Instruct-2.3B), reflejada en la tabla de benchmarks. Comparativa con alternativas de la misma categoría: no disponible.

## Limitaciones y advertencias

- Sesgos: no hay análisis de sesgos publicado; al ser un instructivo multilingüe, previsiblemente hereda sesgos del dataset del modelo base, no documentado aquí.
- Riesgo de alucinación: no evaluado en la información disponible; en cuantizaciones por debajo de 4 bits (IQ2/IQ1) la divergencia KL crece drásticamente (IQ1_S alcanza 1,89919 en WikiText-2), lo que degrada la calidad de forma severa.
- Las cuantizaciones de 2 bits o menos (top-1 por debajo del 80 %) son solo recomendables para experimentación, no para producción.
- Requisito estricto de `--jinja` en `llama-server`; omitirlo puede romper la plantilla de chat.
- Requiere llama.cpp b13433 o superior; existen ficheros reemplazados el 2026-12-24, por lo que descargas anteriores deben repetirse.
- El parche `aion-llama.cpp.patch` sugiere que la ejecución íntegra puede requerir cambios en llama.cpp no presentes en versiones principales; conviene verificarlo antes de desplegar.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el aviso de licencia original del modelo base debería conservarse.
- Los ficheros de modelo del repo no incluyen información de seguridad, moderación ni garantías de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13433: https://github.com/ggml-org/llama.cpp/releases/tag/b13433
- Repositorio Tensix BFP-GPTQ de Xylolabs (mencionado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de KL por cuantización (imagen): https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Tabla de acuerdo top-1 (imagen): https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/accuracy-top1-dark.png
