# Xylolabs/Ling-3.3-flash-EXL3-3.0bpw

## Resumen

Ling-3.3-flash-EXL3-3.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 3,0 bits por peso del modelo inclusionAI/Ling-3.3-flash, publicada por Xylolabs el 26 de diciembre de 2026. El modelo base es un MoE multimodal nativo con 560.000 millones de parametros totales y 25.000 millones activos por token, desarrollado por inclusionAI (grupo Ant/Alipay) y capacitado para texto, imagen y video en una ventana de contexto de 1 millon de tokens.

Esta version cuantizada es solo de texto y reduce el peso del repositorio a 225,3 GB, unos 52 GB menos que el GGUF Q3_K_M del mismo autor, con una divergencia KL inferior en chat (0,082 frente a 0,095) y un 91,0% de coincidencia top-1 con el modelo original. La ficha tecnica de Xylolabs la orienta a TabbyAPI y a despliegues con mas de 235 GB de memoria de GPU NVIDIA, lo que la situa en el terreno de servidores H200 o configuraciones de multiples GPUs.

Su relevancia actual radica en que permite ejecutar un modelo de 560B de parametros con calidad cercana al original usando pesos de 3 bits, algo impensable con cuantizaciones de 4 o 8 bits a ese tamano. Incluye ademas soporte opcional de decodificacion especulativa mediante el drafter DSpark de inclusionAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (tag `bailing_hybrid`), multimodal nativo en el modelo original; esta cuantizacion es solo de texto |
| Parametros totales | 560.000 millones (modelo base) |
| Parametros activos | 25.000 millones por token |
| Longitud de contexto | 1 millon de tokens en el modelo base; ejemplo de despliegue con 32.768 tokens |
| Tipos de cuantizacion | EXL3 a 3,0 bpw (3 bits por peso) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors con cuantizacion EXL3 (libreria `exllamav3`) |
| Tamano del repositorio | 228,8 GB (pesos principales de 225,3 GB) |
| Modelo base | inclusionAI/Ling-3.3-flash |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash es un MoE multimodal nativo con 560B de parametros totales y 25B activos por token, disenado para aceptar entradas de texto, imagen y video en una ventana de contexto de 1M de tokens. La arquitectura se etiqueta como `bailing_hybrid`, lo que indica un diseno hibrido del que no se detallan componentes concretos en la informacion disponible. La cuantizacion EXL3 de Xylolabs mantiene la estructura del modelo pero elimina las capacidades multimodales, dejando un modelo estrictamente de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineamiento como RLHF o DPO. Si se conoce que el modelo base incluye un mecanismo de razonamiento controlable mediante la clave `enable_thinking` en los kwargs de la plantilla de chat, y que existe un drafter especulativo DSpark de inclusionAI (a 4 bpw, 4 GB) que Xylolabs empaqueta como opcion para TabbyAPI.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y resolucion de problemas complejos, con la mejora en HLE Diamond (de 18,5 a 37,1) y Terminal-Bench-Science 0.1 (de 19,1% a 39,0%) respecto a Ling-3.2-flash.
- Automatizacion de flujos de trabajo de multiples pasos, con AutomationBench-AA subiendo de 64,4 a 78,7.
- Comprension de documentos profesionales (GDP.pdf: 38,0% de tareas completamente resueltas).
- Modo de razonamiento activable o desactivable mediante `chat_template_kwargs` con `enable_thinking`.
- Decodificacion especulativa opcional con el drafter DSpark (`--draft-mode mtp`), que pasa de 27 a 62 tokens por segundo en una peticion individual.
- Fiabilidad factual mejorada: en AA-Omniscience reduce la tasa de alucinacion un 40%, de 34,7% a 20,8%, y sube la precision de 31,8% a 34,0%.
- Capacidades multimodales (texto, imagen y video) solo presentes en el modelo base, no en esta cuantizacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M de tokens de contexto en el original (32.768 configurados en el ejemplo de despliegue), lo que permite mantener historial extenso y documentacion de producto sin truncar.
- Automatizacion de flujos de trabajo agente: gracias a su puntuacion de 78,7 en AutomationBench-AA y a la etiqueta de modelo de razonamiento, puede encadenar pasos secuenciales con planificacion intermedia desactivable cuando no se necesita.
- Analisis de documentos profesionales: el modelo resuelve completamente el 38% de las tareas de GDP.pdf, util para extraccion estructurada, resumenes y verificacion de requisitos sobre PDFs extensos.
- Revision de codigo y resolucion de incidencias: con el incremento a 39,0% en Terminal-Bench-Science, puede emplearse en tareas de terminal y depuracion, aunque no se documentan resultados de HumanEval en la informacion disponible.
- Generacion de texto de calidad con cuantizacion de 3 bits en produccion: la KL de 0,082 frente al original permite servir un 560B con 225 GB en dos H200, reduciendo coste de memoria frente a cuantizaciones de 4-8 bits.
- Razonamiento cientifico y tecnico: las mejoras en HLE Diamond lo hacen util para tareas analiticas de dominio, donde la tasa de alucinacion reducida (20,8% en AA-Omniscience) resulta critica.

## Benchmarks y rendimiento

La informacion disponible no incluye benchmarks clasicos como MMLU, HumanEval o GSM8K. Se presentan los indices publicados para el modelo base y las metricas de fidelidad de cuantizacion.

### Indices del modelo base (Ling-3.3-flash)

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 (%) | 19,1 | 39,0 |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (% tareas completas) | 24,8 | 38,0 |
| AA-Omniscience, tasa de alucinacion (%) | 34,7 | 20,8 |
| AA-Omniscience, precision (%) | 31,8 | 34,0 |

### Fidelidad de la cuantizacion EXL3 frente al original

| Cuantizacion | Tamano | KL chat | KL WikiText-2 | KL held-out | KL 32K | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q3_K_M | 277,7 GB | 0,0950 | 0,0670 | 0,0460 | 0,0608 | 90,8% |
| Xylolabs MLX 3-bit | 257,2 GB | 0,0974 | 0,0926 | 0,0614 | 0,0837 | 90,1% |
| Xylolabs IQ3_M | 255,2 GB | 0,1247 | 0,0903 | 0,0639 | 0,0991 | 89,5% |
| **Xylolabs EXL3 3.0 bpw** | **225,3 GB** | **0,0823** | **0,0634** | **0,0439** | **0,0563** | **91,0%** |
| Xylolabs IQ2_M | 194,4 GB | 0,2112 | 0,2223 | 0,1361 | 0,1899 | 85,7% |
| Xylolabs EXL3 2.25 bpw | 168,4 GB | 0,1423 | 0,1639 | 0,0979 | 0,1452 | 88,3% |

La divergencia KL se mide respecto al original en el codigo de inclusionAI (menor es mejor) y Top-1 indica con que frecuencia ambos modelos eligen el mismo token de chat.

## Requisitos de hardware

- Memoria de GPU: mas de 235 GB de memoria NVIDIA para el ejemplo de despliegue a 32.768 tokens de contexto; el repo pesa 228,8 GB.
- GPU recomendadas: dos NVIDIA H200 en el ejemplo oficial de TabbyAPI a 32K de contexto.
- Cabe en consumer GPU: no; los 225 GB de pesos quedan muy por encima de cualquier GPU consumer (24 GB en RTX 4090).
- Opciones de despliegue: TabbyAPI con el branch de Xylolabs de ExLlamaV3 (commit `3adcc568...`); ExLlamaV3 1.7.6 no puede cargar este modelo.
- Decodificacion especulativa: `--draft-mode mtp` con el drafter DSpark a 4 bpw (4 GB).
- Latencia y throughput: 27 tokens/s con un prompt y 62 tokens/s con el drafter en una peticion; con ocho peticiones simultaneas el drafter no aporta ganancia.
- Requisitos de entorno: git, Python 3.10 a 3.14.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / Tamano | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-EXL3-3.0bpw (esta ficha) | 560B totales / 25B activos | 32K configurado (1M base) | MIT | EXL3, 225,3 GB | Hugging Face |
| Ling-3.3-flash (original) | 560B / 25B activos | 1M | MIT | pesos originales, no disponible el tamano | Hugging Face, ModelScope |
| Xylolabs Ling-3.3-flash Q3_K_M | 560B / 25B activos | 32K | MIT | GGUF, 277,7 GB | Hugging Face |
| Xylolabs Ling-3.3-flash IQ2_M | 560B / 25B activos | 32K | MIT | GGUF, 194,4 GB | Hugging Face |
| Ling-3.2-flash | mismo orden (no especificado) | no disponible | MIT | pesos originales | Hugging Face |

La comparativa con modelos de otros desarrolladores del mismo rango no esta disponible en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la cuantizacion elimina las capacidades multimodales (imagen y video) presentes en el modelo base.
- Idiomas: limitado a ingles y chino; no se documenta soporte de espanol.
- Tamano y coste: mas de 235 GB de VRAM NVIDIA en el ejemplo oficial, infactible en GPUs consumer.
- Requiere el branch especifico de Xylolabs de ExLlamaV3; ExLlamaV3 1.7.6 no es compatible.
- La decodificacion especulativa con DSpark solo aporta con peticiones individuales; con ocho concurrentes no hay ganancia.
- Riesgo de alucinacion: aunque reducido a 20,8% en AA-Omniscience frente al 34,7% de Ling-3.2-flash, sigue siendo un caveat relevante en produccion.
- Contexto practico: el modelo base soporta 1M de tokens, pero el ejemplo de despliegue configura 32.768; no se documenta el rendimiento con contextos mayores en esta cuantizacion.
- Licencia MIT: permite uso comercial sin restricciones relevantes adicionales.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-EXL3-3.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Variante Strata: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Guia de despliegue de Xylolabs: https://modelzoo.xylolabs.com/m/ling-3.3-flash-exl3-3.0bpw/
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Branch de ExLlamaV3 de Xylolabs: https://github.com/XylolabsInc/exllamav3
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- ModelScope de inclusionAI: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Metodologia de benchmarks: BENCHMARKS.md dentro del repositorio
- Licencia: NOTICE dentro del repositorio
