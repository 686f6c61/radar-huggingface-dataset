# TheRofli/mneme-1-15B-A2.5B-preview-GGUF

## Resumen

mneme-1 Preview es un ajuste fino (fine-tune) del modelo MiniCPM5-15B-A2.5B de OpenBMB, desarrollado por TheRofli y orientado a un uso local-first para generacion de codigo, llamadas a herramientas (tool calling) y respuestas estructuradas. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que permite un rendimiento de inferencia cercano al de un modelo denso de ~2.5B pese a contar con la capacidad representacional de un modelo de 15B.

El modelo esta disenado explicitamente para flujos agente y function calling, con soporte para salida estructurada, y ademas incorpora un mecanismo denominado "mneme-relay" que le permite preparar un traspaso (handoff) de la tarea a un modelo de mayor tamano cuando la situacion lo requiere. Su entrenamiento combina datos de agentes, ingenieria de software (SWE), matematicas competitivas, instrucciones con multiples restricciones y ciencia, e incluye una fase de aprendizaje por refuerzo con GSPO.

Esta ficha corresponde a la version cuantizada en GGUF, publicada con licencia Apache 2.0 y pensada para ejecutarse con llama.cpp en hardware de consumo. Se ofrece en tres cuantizaciones (Q3_K_M, Q4_K_M y Q8_0) que cubren desde 7,30 GB hasta 15,97 GB de descarga. Es una version "preview", por lo que debe tratarse como un modelo en evaluacion y no como un producto estable de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basado en MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B por token (A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q8_0 (version BF16 en el repo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-15B-A2.5B, un transformer con capas Mixture-of-Experts en el que solo se activan aproximadamente 2.500 millones de parametros por token. Esta configuracion reduce el coste computacional de la inferencia (FLOPs por token) frente a un denso de 15B, manteniendo una capacidad total de 15B. El ajuste fino se ha realizado sobre el modelo base con una fase de aprendizaje por refuerzo que emplea GSPO (Group Sequence Policy Optimization), segun las etiquetas de la model card.

Los datos de entrenamiento combinan varios conjuntos publicos: Agent-Ark/Toucan-1.5M y nvidia/Nemotron-SFT-Agentic-v2 para comportamiento de agente y tool calling; nvidia/Nemotron-SFT-SWE-v2 para ingenieria de software; open-r1/codeforces y newfacade/LeetCodeDataset para resolucion de problemas de codigo; allenai/IF_multi_constraints_upto5 y nvidia/Nemotron-Instruction-Following-Chat-v1 para seguimiento de instrucciones con multiples restricciones; open-r1/OpenR1-Math-220k para matematicas; y nvidia/Nemotron-Science-v1 para contenido cientifico. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta por porcentajes. Como innovacion destacable, la model card menciona el sistema "mneme-relay", un prompt de sistema que permite al modelo estructurar un handoff hacia un modelo mayor.

## Capacidades

- Generacion de texto y razonamiento general, con enfasis en tareas de codigo y matematicas.
- Generacion de codigo y resolucion de problemas de programacion (entrenado con datos de Codeforces y LeetCode).
- Tool calling y function calling, con soporte para salida estructurada.
- Comportamiento de agente y razonamiento multi-paso, entrenado con datasets especificos de agentes.
- Seguimiento de instrucciones con multiples restricciones simultaneas.
- Capacidad de "relay": preparar un traspaso estructurado de la tarea a un modelo de mayor tamano (mneme-relay).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistente de codigo en local: el modelo puede autocompletar y generar funciones integrado en editores o CLIs mediante llama.cpp, aprovechando su especializacion en problemas de programacion (Codeforces, LeetCode) y su bajo numero de parametros activos para mantener latencia baja en hardware de consumo.
- Automatizacion de agentes con tool calling: gracias al entrenamiento con datasets agenticos (Toucan-1.5M, Nemotron-SFT-Agentic-v2), puede orquestar llamadas a funciones y APIs en pipelines de automatizacion, emitiendo JSON estructurado compatible con frameworks de agentes.
- Enrutamiento y escalado a modelos mayores: el mecanismo mneme-relay permite usarlo como primera linea de un sistema jerarquico que resuelve tareas sencillas en local y delega las complejas a un modelo mayor, reduciendo costes de API.
- Generacion de respuestas estructuradas en backend: su soporte de structured output lo hace adecuado para extraer datos, rellenar esquemas JSON o clasificar informacion dentro de servicios que requieren salida validable.
- Asistencia en tareas de ingenieria de software: con datos de SWE, puede ayudar en tareas de comprension y modificacion de repositorios dentro de flujos de CI/CD o revision de codigo, siempre con supervision humana.
- Procesamiento por lotes en CPU o GPU de gama media: al ofrecerse en Q3_K_M (7,30 GB) y Q4_K_M (9,18 GB), puede desplegarse en estaciones de trabajo sin GPU dedicada de gran memoria para tareas de generacion por lotes.
- Educacion y practica de programacion: puede generar explicaciones y soluciones a problemas algoritmicos en un entorno local sin enviar datos a la nube.

## Benchmarks y rendimiento

La model card incluye una grafica comparativa entre MiniCPM5 y mneme-1 Preview en seis benchmarks en BF16, pero los valores numericos no estan disponibles en la informacion proporcionada (la grafica es un SVG cuyo contenido numerico no se ha podido extraer). Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible. Existe una referencia a un documento `docs/BENCHMARK.md` en el repositorio que podria contener los datos completos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 7,30 GB para Q3_K_M, 9,18 GB para Q4_K_M y 15,97 GB para Q8_0 (tamanos de archivo; la memoria necesaria es algo superior por el contexto y los buffers de llama.cpp).
- GPU recomendadas: no se especifican en la model card. Por tamano, una RTX 4090 (24 GB) puede alojar Q8_0 completo; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, etc.) pueden ejecutar Q4_K_M o Q3_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas segun cuantizacion (Q3_K_M en 8 GB, Q4_K_M en 10-12 GB, Q8_0 en 16-24 GB).
- Opciones de despliegue: llama.cpp (libreria declarada), asi como cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores basados en llama.cpp). La model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles. Al activar solo ~2.5B parametros por token, se espera un throughput superior al de un denso de 15B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mneme-1 Preview (este) | 15B / ~2.5B | no disponible | Apache 2.0 | GGUF, BF16 | Fine-tune de MiniCPM5 orientado a agentes y codigo |
| MiniCPM5-15B-A2.5B (base) | 15B / ~2.5B | no disponible | no disponible en la informacion | BF16 | Modelo base de OpenBMB |
| Alternativas de ~15B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre mneme-1 Preview y otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Version "preview": el propio autor la etiqueta como preview, por lo que puede contener comportamientos inestables y no se recomienda como unica dependencia en produccion critica.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificar empiricamente el limite real.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo o respuestas incorrectas con apariencia de validez; requiere validacion, especialmente en codigo ejecutable.
- Sesgos: no se documentan evaluaciones de sesgo; los datasets de entrenamiento (mayoritariamente en ingles y de dominios tecnicos) pueden introducir sesgos de dominio y linguisticos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de MiniCPM5 conviene verificar las condiciones del modelo base y de los datasets empleados.
- Cuantizaciones: las versiones Q3_K_M y Q4_K_M pueden degradar la precision respecto a BF16; los benchmarks publicados corresponden a BF16.
- Sin datos de benchmarks numericos accesibles: la evaluacion de calidad debe hacerse de forma empirica antes de adoptarlo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF
- Modelo base BF16: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview
- Modelo MiniCPM5-15B-A2.5B (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Informe tecnico: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/docs/TECHNICAL_REPORT.md
- Benchmarks: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/docs/BENCHMARK.md
- Limitaciones: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/docs/LIMITATIONS.md
- Prompt de sistema mneme-relay: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/mneme_relay_system_prompt.txt
- Checksums SHA-256: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview-GGUF/blob/main/SHA256SUMS
