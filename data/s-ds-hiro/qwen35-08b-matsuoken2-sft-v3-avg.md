# s-ds-hiro/qwen35-08b-matsuoken2-sft-v3-avg

## Resumen

El modelo `s-ds-hiro/qwen35-08b-matsuoken2-sft-v3-avg` es un ajuste fino por supervisión (SFT) del modelo base `Qwen/Qwen3.5-0.8B` de Alibaba, desarrollado por el usuario s-ds-hiro en el contexto del curso de LLM "Matsuo Lab LLM Lecture 2 2026". Se trata de una fusión de pesos (weight averaging) de dos ejecuciones del mismo entrenamiento LoRA con semillas distintas (`sft_v3_s42_e2` y `sft_v3_s43_e2`), promediadas tensor a tensor en float32 y reconvertidas a F16, manteniendo la arquitectura original del modelo base.

El modelo está especializado en tareas de question answering sobre contexto recuperado (RAG), en japonés, y su pipeline declarado es `image-text-to-text`, heredado de la arquitectura multimodal del Qwen3.5-0.8B. Con 852.985.920 parámetros totales (aproximadamente 0,85 mil millones), es un modelo pequeño orientado a despliegues con recursos limitados.

Su relevancia es acotada: se trata de un artefacto académico con 27 descargas y 0 likes, sin benchmarks publicados ni model card detallada sobre capacidades generales. Es útil como referencia de técnicas de merging de LoRAs y como base para experimentación en QA japonés con contexto, pero no está pensado como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B), multimodal image-text-to-text |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en F16 tras el merge) |
| Idiomas soportados | no disponible (los datos de entrenamiento son en japones) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.4 GB |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Metodo de fusion | media aritmetica simple de pesos en float32, tensor a tensor |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text. El modelo resultante no modifica la arquitectura: se parte de dos checkpoints obtenidos mediante LoRA SFT sobre el modelo base (mismo dataset y configuracion, semillas 42 y 43, epoca 2) y se promedian sus pesos tensor a tensor en float32, devolviendo el resultado a F16. Esta tecnica de model averaging busca reducir la varianza entre ejecuciones y producir un checkpoint mas estable que cualquiera de los dos individuales.

El entrenamiento SFT se realizo sobre un conjunto de datos en japones orientado a QA con contexto recuperado, compuesto por cuatro fuentes: `cl-nagoya/auto-wiki-qa` (con problemas de dos articulos construidos mecanicamente), JEMHopQA (preguntas constructivas no Yes/No, excluyendo cross-validation), JSQuAD/JGLUE (train, excluyendo CV) y NIILC QA (dev y test, excluyendo CV). Todos los datasets tienen licencia CC BY-SA 4.0 y fueron transformados mecanicamente a un formato de QA con contexto de recuperacion, sin uso de LLM en la generacion de los pares. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas en japones sobre contexto recuperado (RAG).
- Question answering multi-hop a partir de la inclusion de JEMHopQA en el entrenamiento.
- Respuesta a preguntas extractivas y constructivas sobre articulos de Wikipedia en japones.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque no se documenta su calidad tras el SFT.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no documentadas; el entrenamiento es exclusivamente en japones.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- **QA sobre documentacion interna en japones**: el modelo puede recibir un contexto recuperado (por ejemplo, fragmentos de manuales o wikis corporativas) y responder preguntas extractivas o constructivas, aprovechando el entrenamiento especifico en JSQuAD y NIILC QA.
- **Sistemas RAG de bajo coste**: con menos de 1.000 millones de parametros, puede desplegarse en una unica GPU consumer para pipelines de recuperacion-aumentada en japones donde el coste por inferencia es critico.
- **Prototipado de asistentes conversacionales en japones**: util para validar flujos de dialogo multi-turno antes de escalar a modelos mayores, dado su tamano reducido y licencia Apache 2.0.
- **Investigacion sobre model merging**: sirve como referencia reproducible de la tecnica de promediado de pesos de LoRAs con distintas semillas, comparando su comportamiento frente a los checkpoints individuales.
- **Evaluacion de QA multi-hop**: al haberse entrenado con JEMHopQA, es adecuado para experimentos academicos sobre razonamiento multi-salto en japones con contexto.
- **Fine-tuning posterior como base**: su licencia Apache 2.0 y su tamano permiten usarlo como punto de partida para nuevos ajustes en dominios especificos en japones sin restricciones de uso comercial.
- **Despliegue en entornos con VRAM limitada**: al ocupar 3.4 GB en F16, cabe en GPUs de 8 GB o menos, lo que lo hace apto para pruebas en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada en F16**: aproximadamente 1,7 GB para los pesos (852 millones de parametros × 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto y batch.
- **VRAM estimada en cuantizacion 8 bits**: alrededor de 0,9 GB para pesos; en 4 bits, alrededor de 0,5 GB.
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en A100/H100 con holgura para batches grandes.
- **Cabe en GPU consumer**: si, practicamente en cualquier GPU consumer moderna con 6-8 GB o mas.
- **Opciones de despliegue**: transformers (libreria declarada), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo), TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v3-avg | 852.985.920 | no disponible | apache-2.0 | QA japones con contexto (RAG) | Hugging Face, 27 descargas |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible en la informacion | no disponible | apache-2.0 | Multimodal generalista | Hugging Face, ampliamente distribuido |
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v3 (checkpoints individuales) | ~852 M | no disponible | apache-2.0 | QA japones con contexto | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo frente al modelo base ni frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- **Especializacion estrecha**: el SFT se limita a QA en japones sobre contexto recuperado; el rendimiento en otras tareas o idiomas no esta documentado y probablemente sea inferior al del modelo base.
- **Riesgo de alucinacion**: como todo modelo de ~0,85 mil millones de parametros, tiende a generar respuestas plausibles pero incorrectas cuando el contexto es insuficiente o ambiguo.
- **Sesgos**: no se documentan analisis de sesgo; los datasets de origen (Wikipedia japonesa, JGLUE, NIILC) pueden introducir sesgos propios de esas fuentes.
- **Idioma**: aunque no se declaran idiomas soportados, el entrenamiento es exclusivamente en japones; el rendimiento en castellano u otros idiomas no esta garantizado.
- **Licencia y datos**: los pesos son Apache 2.0, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual si se redistribuyen derivados que incorporen esos datos; conviene revisar la compatibilidad antes de uso comercial.
- **Falta de documentacion**: no hay model card detallada sobre contexto maximo, cuantizaciones probadas ni evaluaciones; el uso en produccion requiere validacion propia.
- **Artefacto academico**: con 27 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion comunitaria.
- **Pipeline declarado**: `image-text-to-text` heredado del base, pero no se documenta la calidad de las capacidades de vision tras el SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v3-avg
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoints originales del SFT: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v3
- Dataset de chunks: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
