# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicadas por Xylolabs para su uso con llama.cpp. Se trata de una familia de pesos cuantizados con calibración mediante matriz de importancia (imatrix) que cubre el rango completo de tipos de cuantización, desde IQ1_S hasta Q8_0, permitiendo ejecutar el modelo desde entornos muy limitados de memoria (1,16 GB) hasta configuraciones de casi máxima fidelidad (4,08 GB).

El modelo base tiene 3.836.021.856 parámetros (aproximadamente 3,8 miles de millones) y está orientado a generación de texto conversacional. Su relevancia práctica radica en que permite desplegar un modelo de 3,8B en GPUs de consumo, portátiles y Apple Silicon, con hasta 32K tokens de contexto según la documentación del autor, gracias a las cuantizaciones Q8_0 de 4,1 GB.

La ficha del autor incluye métricas de fidelidad detalladas (divergencia KL media y acuerdo top-1 frente a la referencia BF16) sobre WikiText-2 y texto mantenido fuera de entrenamiento, lo que facilita elegir el compromiso entre tamaño y pérdida de calidad. La licencia MIT y el repositorio de 37,1 GB hacen que el conjunto sea directamente utilizable en producción y experimentación local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalle no indicado en la ficha) |
| Parametros totales | 3.836.021.856 (aproximadamente 3,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32K tokens segun la ficha del autor, usando Q8_0 con 6 GB+ de VRAM o Apple Silicon |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), calibracion con imatrix |

## Arquitectura y entrenamiento

No se proporciona en la ficha información detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo base microsoft/Phi-4-mini-instruct. La contribución de Xylolabs se centra en la cuantización: convertir los pesos de microsoft/Phi-4-mini-instruct (commit `cfbefacb`) a GGUF con distintos niveles de precisión y calibrar las cuantizaciones con una matriz de importancia (imatrix). Según el changelog, el Q4_K_M se reconstruyó el 2026-12-09 con una nueva matriz de importancia.

La calidad de cada cuantización se evalúa mediante divergencia KL media y acuerdo top-1 frente a una referencia GGUF en BF16, usando WikiText-2 y texto mantenido fuera de entrenamiento. Los resultados muestran que los formatos más agresivos (IQ1_S e IQ1_M) degradan mucho la fidelidad (KL de 2,89 y 2,37, acuerdo top-1 de 30,98% y 33,90%), mientras que a partir de IQ3_M y Q3_K_M el acuerdo supera el 78-82%, y Q8_0 alcanza un 96,18% en WikiText-2 y un 97,36% en texto mantenido, con KL de 0,0035 y 0,0024 respectivamente.

## Capacidades

- Generación de texto y conversación multirrol (tag conversacional en la ficha).
- Razonamiento y respuesta a instrucciones, heredados del modelo instruct base.
- Compatibilidad con endpoints (tag endpoints_compatible), apto para servidores de inferencia compatibles con la API de OpenAI.
- Ejecución mediante llama.cpp y herramientas asociadas (llama-cli, llama-server).
- Integración con agentes de programación mediante un flujo de arranque rápido documentado.
- No se documentan capacidades de visión, audio, tool calling, agentes multi-paso, ni lista explícita de idiomas en la información disponible.

## Casos de uso

- Asistente local de bajo consumo: usar IQ3_M (2,02 GB) o Q3_K_M (2,12 GB) en portátiles con GPU de 4-6 GB para chat local aceptando un compromiso moderado de fidelidad (acuerdo top-1 del 78-82%).
- Generación de texto en Raspberry Pi o mini-PC sin GPU: las variantes IQ2_XS/IQ2_M (1,39-1,51 GB) caben en memoria RAM limitada, aunque con acuerdo top-1 de alrededor del 55-59%.
- Desarrollo y pruebas sin conexión: entorno de pruebas en llama-cli para iterar prompt engineering y plantillas de chat sin depender de APIs externas.
- Prototipado de agentes de código: el flujo documentado indica que un agente puede descargar y ejecutar el modelo en llama.cpp con un prompt corto, útil para automatizar tareas de scripting de bajo riesgo.
- Servicio de inferencia compatible con OpenAI: mediante endpoints_compatible, el modelo puede sustituir a APIs comerciales en aplicaciones internas con requisitos de privacidad y latencia moderados.
- Contexto medio-largo: con Q8_0 (4,1 GB) en una GPU de 6 GB o Mac Apple Silicon se puede usar hasta 32K tokens para resumir documentos, extraer información o mantener conversaciones con memoria extensa.
- Evaluación de trade-offs de cuantización: el catálogo de 18 cuantizaciones con métricas KL/top-1 permite a investigadores medir el impacto de la compresión en tareas concretas, desde el extremo de 1,16 GB hasta 4,08 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de las cuantizaciones frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,16 GB | 2,889930 | 30,98% | 3,557996 | 21,48% |
| IQ1_M | 1,21 GB | 2,374895 | 33,90% | 2,679157 | 28,90% |
| IQ2_XXS | 1,30 GB | 1,285499 | 49,41% | 1,539358 | 43,38% |
| IQ2_XS | 1,39 GB | 0,947987 | 54,69% | 1,057597 | 51,78% |
| IQ2_S | 1,49 GB | 0,793634 | 56,48% | 0,725191 | 59,50% |
| IQ2_M | 1,51 GB | 0,657211 | 59,02% | 0,714306 | 59,12% |
| IQ3_XXS | 1,68 GB | 0,383615 | 68,38% | 0,358735 | 69,98% |
| Q2_K | 1,73 GB | 0,569702 | 62,98% | 0,597137 | 63,81% |
| IQ3_S | 1,90 GB | 0,186840 | 76,90% | 0,190669 | 77,93% |
| IQ3_M | 2,02 GB | 0,159748 | 78,46% | 0,146835 | 80,48% |
| Q3_K_M | 2,12 GB | 0,113649 | 82,03% | 0,114701 | 82,20% |
| IQ4_XS | 2,22 GB | 0,069340 | 85,73% | 0,061631 | 86,32% |
| IQ4_NL | 2,33 GB | 0,068407 | 86,00% | 0,060924 | 86,47% |
| Q4_K_S | 2,35 GB | 0,059689 | 86,34% | 0,048213 | 87,89% |
| Q4_K_M | 2,67 GB | 0,063527 | 84,31% | 0,037154 | 89,72% |
| Q5_K_M | 2,81 GB | 0,050209 | 86,20% | 0,025609 | 91,22% |
| Q6_K | 3,16 GB | 0,045848 | 86,25% | 0,020520 | 92,51% |
| Q8_0 | 4,08 GB | 0,003487 | 96,18% | 0,002397 | 97,36% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,2 GB (IQ1_S/M) hasta 4,1 GB (Q8_0), mas el espacio para KV cache. El autor indica que Q8_0 cabe en GPUs de 6 GB o más y en Apple Silicon Mac con hasta 32K de contexto.
- GPUs recomendadas: RTX 3060 6 GB o superiores para Q4_K_M/Q5_K_M; GPUs de 8-12 GB (RTX 4060 Ti, RTX 4070, RTX 3090) permiten usar Q8_0 con margen amplio de contexto; A100, H100 o L40S no son necesarias para un modelo de 3,8B, pero pueden alojar múltiples instancias concurrentes.
- Cabe en GPU de consumo: sí. Con Q4_K_M (2,67 GB) entra en GPUs de 4-6 GB (GTX 1650, RTX 3050, RTX 3060); con Q8_0 (4,08 GB) en RTX 3060/4060 de 8 GB o más. También funciona en Apple Silicon (M1 en adelante).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), wrappers basados en llama.cpp como Ollama o LM Studio, y cualquier servidor compatible con endpoints por el tag endpoints_compatible. No se mencionan vLLM ni TGI en la documentación.
- Latencia y throughput estimados: no disponible (no se han publicado cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-GGUF | 3,8B | hasta 32K (segun autor, con Q8_0 en 6 GB+) | GGUF (18 cuantizaciones, imatrix) | MIT | Hugging Face, 26.588 descargas |
| microsoft/Phi-4-mini-instruct (original) | 3,8B | no disponible en esta ficha | safetensors (presumible) | MIT | Hugging Face |
| No disponible (no se aportan datos de otros modelos comparables) | - | - | - | - | - |

La ventaja diferencial de esta versión frente al modelo original es la disponibilidad de cuantizaciones GGUF calibradas con imatrix y las métricas de fidelidad publicadas que permiten elegir nivel de compresión con conocimiento del error introducido.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la ficha; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente en cualquier modelo de 3,8B de esta clase; las cuantizaciones más agresivas (IQ1_x, IQ2_x) aumentan el riesgo al degradar el acuerdo top-1 hasta el 21-59%, lo que puede producir texto incoherente o incorrecto.
- Idiomas soportados: no especificados. No asumir cobertura multilingüe amplia sin validar; el material de evaluación se centra en inglés (WikiText-2).
- Restricciones de licencia: licencia MIT, sin restricciones documentadas para uso comercial; conviene mantener la atribución y el aviso de licencia del modelo base.
- Caveats para producción: la longitud de contexto de 32K proviene de la ficha del autor para Q8_0 y hardware concreto; con cuantizaciones pequeñas o en configuraciones de poca memoria el contexto efectivo puede ser menor. El Q4_K_M se reemplazó el 2026-12-09 con una nueva imatrix, por lo que los resultados pueden variar respecto a versiones anteriores. El repositorio pesa 37,1 GB, por lo que la descarga completa del conjunto de cuantizaciones es costosa.
- No se han validado en la información disponible capacidades de tool calling, ni rendimiento en tareas de código, matemáticas o agentes; conviene evaluarlas antes de integrarlo en pipelines automatizados.

## Enlaces

- [Hugging Face: Xylolabs/Phi-4-mini-instruct-GGUF](https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF)
- [Modelo base: microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct)
- [Guia del modelo en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-gguf/)
- [Repositorio ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Repositorio de Xylolabs en GitHub](https://github.com/XylolabsInc/tensix-bfp-gptq)
