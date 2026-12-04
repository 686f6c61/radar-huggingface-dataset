# Xylolabs/Qwen3-8B-Base-GGUF

## Resumen

Qwen3-8B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen3-8B-Base, publicada por el usuario Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales en BF16 (desarrollados por el equipo Qwen de Alibaba) a un formato optimizado para inferencia con llama.cpp. El resultado es un fichero único de 5,028 GB en cuantización Q4_K_M que permite ejecutar un transformer denso de 8.190.735.360 parámetros en hardware de consumo.

La relevancia de esta publicación radica en su utilidad práctica: Qwen3-8B-Base es un modelo de lenguaje de gran tamano (LLM) de tipo decoder-only, pensado como base para fine-tuning y para tareas de continuación de texto, y esta versión GGUF lo hace desplegable en GPUs de 24 GB o incluso en sistemas con memoria unificada. La model card documenta de forma explícita la pérdida de precisión de cada nivel de cuantización mediante métricas de divergencia KL y top-1, lo que permite elegir el fichero adecuado con criterio.

El modelo conserva la licencia Apache 2.0 del original y está etiquetado para inglés y coreano, aunque al ser un modelo base no incorpora alineación conversacional ni plantillas de chat. Su contexto operativo documentado es de 32K tokens en todas las configuraciones de hardware listadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q4_K_M (fichero publicado); la tabla de precisión referencia además Q8_0, Q6_K, Q5_K_M y Q3_K_M |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Qwen3-8B-Base-Q4_K_M.gguf`, 5,028 GB); pesos de referencia en BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B-Base original: un transformer decoder-only denso de 8.190 millones de parámetros. Esta publicación no aporta información sobre el proceso de entrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO); la model card se limita a indicar que los pesos de referencia estaban en BF16 y que el trabajo realizado consistió en la conversión a GGUF y la cuantización. Para detalles de entrenamiento debe consultarse el informe técnico de Qwen3 (arXiv:2505.09388) citado por el autor.

La innovación técnica de esta ficha es la cuantización verificada: la model card publica una tabla de precisión comparando cada nivel de cuantización contra los pesos BF16 de referencia, con divergencia KL y precisión top-1 sobre WikiText-2 y sobre un conjunto held-out. Para Q4_K_M, el fichero efectivamente publicado, se reporta una KL de 0,043104 y un top-1 del 89,250% en WikiText-2, y una KL de 0,026242 con top-1 del 91,941% en held-out. El salto de calidad es notable frente a Q3_K_M (KL 0,157874, top-1 80,181%), lo que justifica la elección de Q4_K_M como compromiso tamano/precisión.

## Capacidades

- Generación de texto y continuación de secuencias: es un modelo base, por lo que su uso natural es completar prefijos de texto (`llama-completion` con `-no-cnv`), no mantener diálogos.
- Razonamiento y conocimiento general heredados de Qwen3-8B-Base, sin las capacidades de modo thinking de las variantes instruct.
- Capacidades multilingües limitadas a inglés y coreano según las etiquetas del autor.
- No soporta tool calling ni function calling de forma nativa: al no estar alineado para instrucciones, no dispone de plantilla de chat ni de formato de herramientas.
- No está diseñado para razonamiento agéntico multi-paso ni para uso conversacional directo.
- Sin capacidades de visión ni audio.
- Adecuado como punto de partida para fine-tuning supervisado o para tareas de modelado de lenguaje.

## Casos de uso

- Fine-tuning específico de dominio: el modelo base en GGUF sirve para evaluar rápidamente el comportamiento de Qwen3-8B antes de invertir en un entrenamiento completo; se puede probar la calidad de las continuaciones en el dominio objetivo con llama.cpp antes de lanzar el fine-tuning sobre los pesos BF16.
- Generación de texto a gran escala en local: con 5,028 GB en Q4_K_M cabe en una RTX 4090 y permite procesar lotes de documentos para tareas de completado, resumen extractivo o normalización de texto sin depender de APIs externas.
- Experimentación académica con presupuesto reducido: investigadores que necesitan un LLM de 8B parámetros para estudiar comportamiento lingüístico o evaluar técnicas de prompting pueden desplegarlo en una sola GPU de consumo con 32K de contexto.
- Prototipado de pipelines de NLP: al ejecutarse con llama.cpp, se integra en scripts de Python o en servicios ligeros para tareas de etiquetado, expansión de consultas o generación de datos sintéticos de entrenamiento.
- Evaluación comparativa de cuantizaciones: la tabla de precisión publicada permite reproducir el estudio de degradación por cuantización y validar qué nivel (Q4_K_M, Q5_K_M, Q6_K) es aceptable para una tarea concreta antes de desplegar en producción.
- Base para modelos instruct propios: equipos que quieran construir un asistente conversacional en inglés o coreano pueden partir de este base, aplicar SFT con su propia plantilla de chat y volver a cuantizar a GGUF para despliegue en edge.
- Inferencia en hardware con memoria unificada: la model card lista Mac Studio M5 Max/Ultra y DGX Spark, lo que habilita ejecutar el modelo en estaciones de trabajo sin GPU dedicada para tareas de generación por lotes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización. Sí incluye métricas de fidelidad de cuantización frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 8,710 GB | 0,003454 | 96,485% | 0,001139 | 98,294% |
| llama.cpp Q6_K | 6,726 GB | 0,012212 | 93,142% | 0,004367 | 96,529% |
| llama.cpp Q5_K_M | 5,851 GB | 0,018080 | 92,098% | 0,008769 | 95,176% |
| Q4_K_M (publicado) | 5,028 GB | 0,043104 | 89,250% | 0,026242 | 91,941% |
| llama.cpp Q3_K_M | 4,124 GB | 0,157874 | 80,181% | 0,101343 | 85,196% |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB para los pesos en Q4_K_M, más overhead de contexto KV; la model card asigna 32K de contexto a todas las configuraciones listadas.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB) y RTX 6000 Ada (48 GB).
- GPU de datacenter: H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) listadas por el autor, todas con el mismo fichero Q4_K_M y 32K de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8, o posterior). El formato GGUF también es compatible con otros runners basados en llama.cpp, pero la model card solo valida explícitamente ese build.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-GGUF | 8,19B | 32K | GGUF Q4_K_M (5,03 GB) | Apache 2.0 | Esta ficha; cuantización verificada con KL y top-1 |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible en esta ficha | BF16 safetensors | Apache 2.0 | Modelo original; mayor precisión, requiere ~16 GB |
| Otras cuantizaciones GGUF de Qwen3-8B-Base | 8,19B | 32K | GGUF (varios niveles) | Apache 2.0 | La model card menciona ficheros añadidos de mradermacher el 2026-11-30 |

No se dispone de datos de benchmarks comparativos de calidad entre estas variantes en la información proporcionada; la comparación se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- Es un modelo base sin alineación: no sigue instrucciones ni mantiene conversaciones; usarlo como asistente sin fine-tuning produce salidas incoherentes con el formato esperado.
- Riesgo de alucinación inherente a los LLM; al no haber pasado por RLHF, la model card no documenta mitigaciones.
- Idiomas limitados a inglés y coreano según las etiquetas; el rendimiento en castellano no está validado.
- La cuantización Q4_K_M introduce una degradación medible: top-1 del 89,250% frente a los pesos BF16 en WikiText-2, con KL de 0,043104. Para tareas sensibles a la precisión tóxica conviene evaluar Q5_K_M o Q6_K.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los pesos convertidos; se recomienda citar también la release original de Qwen.
- El build de llama.cpp validado es un commit concreto; versiones anteriores pueden no cargar el fichero correctamente.
- No hay información sobre latencia, throughput ni comportamiento en producción a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-8B-Base
- Informe técnico Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia en el repo: https://huggingface.co/Xylolabs/Qwen3-8B-Base-GGUF/blob/main/LICENSE
