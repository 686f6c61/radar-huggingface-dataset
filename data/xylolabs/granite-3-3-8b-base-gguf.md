# Xylolabs/granite-3.3-8b-base-GGUF

## Resumen

Xylolabs/granite-3.3-8b-base-GGUF es una familia de cuantizaciones GGUF del modelo base IBM Granite 3.3 8B, publicada por Xylolabs para su uso con llama.cpp. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización del checkpoint oficial ibm-granite/granite-3.3-8b-base (revisión cfb7adb4), calibrada con matrices de importancia (imatrix) para minimizar la pérdida de calidad respecto al original en BF16.

El paquete cubre la escala completa de cuantizaciones, desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), con variantes intermedias IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M y Q6_K. Esto permite desplegar un modelo de 8.170.835.968 parámetros en hardware muy diverso, desde GPUs de consumo con 24 GB hasta estaciones de trabajo con 96 GB o Mac Studio con memoria unificada.

Su relevancia radica en que facilita la inferencia local y en entornos con recursos limitados de un modelo base de IBM con licencia Apache 2.0, sin necesidad de infraestructura propietaria. La model card documenta métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir la cuantización con criterio cuantitativo en lugar de por intuición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base IBM Granite 3.3, transformer denso; la model card de la cuantización no detalla la arquitectura interna) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura del modelo base ni su proceso de entrenamiento; se limita a indicar que se trata de una conversión de ibm-granite/granite-3.3-8b-base en la revisión cfb7adb4. El trabajo técnico de este repositorio es la cuantización: se han generado ocho variantes GGUF con calibración mediante imatrix, una técnica que pondera la importancia de cada peso durante la cuantización para preservar mejor las activaciones relevantes.

La evaluación de fidelidad se realizó comparando cada cuantización contra la referencia BF16 en dos conjuntos: WikiText-2 y prosa reservada (held-out). Se reportan divergencia KL media y acuerdo top-1, lo que constituye una validación cuantitativa del proceso de cuantización, no del entrenamiento del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Generación de texto: el modelo es un modelo base (no instruido), por lo que completa texto y continúa secuencias sin un formato conversacional predefinido.
- Razonamiento y conocimiento general: hereda las capacidades del checkpoint IBM Granite 3.3 8B base; no se detallan en la model card de la cuantización.
- Código y matemáticas: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible; al ser un modelo base, no incorpora de serie el formato de llamadas a herramientas de las variantes instruct.
- Soporte de agentes y razonamiento multi-paso: no disponible para esta variante base.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Fine-tuning local sobre GGUF: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo base en una RTX 4090 (24 GB) para tareas de adaptación con LoRA o generación de datos sintéticos, aprovechando la licencia Apache 2.0.
- Generación de texto y autocompletado en local: con Q8_0 (8,68 GB) cabe holgadamente en GPUs de 24 GB y permite completar documentos o código sin conexión, manteniendo un 98,68 % de acuerdo top-1 con la referencia BF16 en WikiText-2.
- Prototipado de pipelines de NLP: usar Q4_K_M (4,94 GB) como base para clasificación, resumen o extracción de información mediante prompts de continuación, con un coste de memoria bajo y una fidelidad del 93,83 % top-1.
- Despliegue en hardware con memoria unificada: en Mac Studio M5 Max (128 GB) se puede ejecutar Q8_0 con contexto de 32K, útil para entornos de desarrollo sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de distintas cuantizaciones (Q2_K a Q8_0) en tareas downstream, gracias a las métricas KL y top-1 publicadas.
- Servicio de inferencia en CPU o GPU modesta: Q2_K (3,10 GB) o Q3_K_M (4,00 GB) permiten ejecutar el modelo en equipos con poca VRAM, aceptando una pérdida de fidelidad mayor (80,48 % y 88,48 % top-1 respectivamente) para tareas no críticas.
- Base para destilación o generación de corpus: el modelo base en Q6_K (6,71 GB, 97,56 % top-1) puede emplearse para generar grandes volúmenes de texto de entrenamiento con una fidelidad cercana al original.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,221830 | 80,48 % | 0,352184 | 72,08 % |
| Q3_K_M | 4,00 GB | 0,076613 | 88,48 % | 0,087755 | 85,02 % |
| IQ4_XS | 4,43 GB | 0,027557 | 93,09 % | 0,029445 | 90,87 % |
| Q4_K_S | 4,69 GB | 0,026113 | 93,17 % | 0,026606 | 91,51 % |
| Q4_K_M | 4,94 GB | 0,021326 | 93,83 % | 0,021222 | 92,57 % |
| Q5_K_M | 5,80 GB | 0,008197 | 95,75 % | 0,008204 | 95,20 % |
| Q6_K | 6,71 GB | 0,002839 | 97,56 % | 0,003299 | 97,06 % |
| Q8_0 | 8,68 GB | 0,000843 | 98,68 % | 0,001109 | 98,14 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,10 GB (Q2_K) y 8,68 GB (Q8_0) solo para los pesos; hay que añadir la memoria para el contexto KV, que con 32K de contexto puede ser significativa.
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí; Q8_0 (8,68 GB) entra en GPUs de 12-16 GB, y las variantes Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB) funcionan en GPUs de 8 GB.
- Memoria unificada: Mac Studio M5 Max (128 GB) con Q8_0 y 32K de contexto según la model card.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; el repositorio está marcado como endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar el rendimiento con alternativas. A continuación se comparan características estructurales con otras cuantizaciones del mismo modelo base y con el checkpoint original:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.3-8b-base-GGUF | 8,17 B | 32K | GGUF (Q2_K–Q8_0) | Apache 2.0 | Cuantización imatrix con métricas KL publicadas |
| ibm-granite/granite-3.3-8b-base | 8,17 B | no disponible en la información | safetensors (BF16) | Apache 2.0 | Checkpoint original de referencia |
| Otras cuantizaciones GGUF del mismo base | 8,17 B | 32K | GGUF | Apache 2.0 | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones de forma fiable ni mantiene un formato conversacional; para tareas de asistente conviene usar la variante instruct del mismo modelo.
- La cuantización introduce degradación: Q2_K pierde aproximadamente un 20 % de acuerdo top-1 en WikiText-2 y un 28 % en held-out frente a BF16; no es recomendable para tareas sensibles a la fidelidad.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; el modelo base puede reflejar sesgos de su corpus de entrenamiento original.
- Idiomas: no se especifican los idiomas soportados en la model card de la cuantización.
- Contexto: la model card indica 32K en la tabla de hardware, pero no se detalla si ese límite es el nativo del modelo base o una configuración de despliegue.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de IBM antes de desplegarlo en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio de la herramienta de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
