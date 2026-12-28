# Xylolabs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la distribucion cuantizada en formato GGUF del modelo LiquidAI/LFM3-1.7B, elaborada por Xylolabs para su uso en llama.cpp. El modelo base lo desarrolla Liquid AI y pertenece a la familia LFM3, con 1.728.801.600 parametros de pesos completos segun los metadatos del Hub. Esta version cuantizada resuelve el problema de ejecutar un modelo conversacional de 1,7 B en hardware modesto, incluidas GPU de consumo de 8 GB, mediante cuantizaciones generadas con matriz de importancia (imatrix).

La ficha resulta relevante ahora porque el repositorio se actualizo el 28 de diciembre de 2026 con reconstrucciones de varios ficheros (IQ2_M, IQ3_XXS, IQ3_M, IQ4_NL y Q4_K_S) que mejoran la divergencia KL, y porque la model card documenta metricas de fidelidad frente a la referencia BF16 para cada cuantizacion. El repositorio acumula 45.376 descargas y un total de 16,2 GB. La arquitectura del modelo base, la longitud maxima de contexto y los idiomas soportados no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible en la ficha (la model card menciona un ejemplo con `-c 4096` y que Q8_0 cabe en 8 GB con contexto de 32K) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q4_K_M, Q4_K_S, IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, MIX-Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El identificador del modelo base es LiquidAI/LFM3-1.7B, revision `f382538cba9c99c6706a608e91c567c7b530b751`.

El trabajo de Xylolabs consistio en convertir el checkpoint a GGUF y cuantizar los pesos usando una matriz de importancia. La model card publica metricas de fidelidad de cada fichero frente a la referencia BF16 GGUF, medidas en WikiText-2 (80 fragmentos), chat (40 fragmentos) y texto reservado (40 fragmentos), mediante divergencia KL y acuerdo top-1 de token. No se indica decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto conversacional: el modelo se etiqueta como "conversational" y la model card incluye un prompt de ejemplo ("Explain how a heat pump works.").
- Compatible con llama.cpp mediante el binario `llama-cli` con soporte LFM3 (se indica llama.cpp b12531 o posterior).
- Uso con agentes de programacion: la model card propone un prompt de arranque para que un agente ejecute el modelo en llama.cpp.
- Plantilla de chat: la actualizacion del 28 de diciembre de 2026 incorpora la plantilla de chat actual de LiquidAI.
- Razonamiento, codigo, matematicas, tool calling, vision, audio y capacidades multilingues: no disponible; no se documentan en la informacion proporcionada.

## Casos de uso

- Prototipado local en portatil con GPU de 8 GB: usar la cuantizacion Q8_0 (1,846 GB) con contexto de 32K, que segun la model card cabe en una GPU de 8 GB.
- Asistentes conversacionales embebidos en aplicaciones de escritorio: integrar llama.cpp con el fichero MIX-Q4_K_M (1,092 GB, KL medio 0,031656, acuerdo top-1 del 91,05 %) para mantener un equilibrio entre huella de memoria y fidelidad al modelo BF16.
- Automatizacion de tareas de texto en entornos sin GPU: desplegar cuantizaciones IQ2_M o MIX-Q2_K (en torno a 0,65 GB) en CPU cuando la memoria es la restriccion principal, asumiendo la perdida de fidelidad documentada (KL 0,3776 y 0,399973 respectivamente).
- Tuberias de CI/CD con agentes: aprovechar el soporte de llama.cpp y el prompt de arranque de la model card para que un agente de programacion descargue e invoque el modelo en pruebas de integracion o tareas auxiliares de generacion de texto.
- Evaluacion comparativa de cuantizaciones: emplear los ficheros BENCHMARKS.md, accuracy-by-size.csv y las graficas de divergencia KL por tamano para seleccionar la cuantizacion optima en funcion del presupuesto de memoria; el repositorio incluye 18 variantes entre 0,487 GB y 1,846 GB.
- Servicio de inferencia local compatible con OpenAI: el repositorio esta etiquetado como `endpoints_compatible`, lo que facilita exponer el modelo mediante endpoints compatibles en despliegues autoalojados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad de cuantizacion frente a la referencia BF16 GGUF:

| Cuantizacion | Tamano | KL medio | Acuerdo top-1 | Nota |
|---|---:|---:|---:|---|
| Xylolabs Q8_0 | 1,846 GB | 0,003359 | 96,94 % | - |
| Xylolabs MIX-Q6_K | 1,427 GB | 0,006900 | 95,78 % | - |
| Xylolabs MIX-Q5_K_M | 1,259 GB | 0,016603 | 93,54 % | - |
| Xylolabs MIX-Q4_K_M | 1,092 GB | 0,031656 | 91,05 % | - |
| Xylolabs Q4_K_S | 1,052 GB | 0,063556 | 87,78 % | - |
| Xylolabs IQ4_NL | 1,049 GB | 0,064368 | 87,81 % | - |
| Xylolabs MIX-IQ4_XS | 1,000 GB | 0,073172 | 86,93 % | - |
| Xylolabs MIX-Q3_K_M | 0,872 GB | 0,144616 | 82,00 % | Menos de 4,5 bits por peso |
| Xylolabs IQ3_M | 0,869 GB | 0,234611 | 77,16 % | Menos de 4,5 bits por peso |
| Xylolabs IQ3_S | 0,855 GB | 0,308602 | 73,76 % | Menos de 4,5 bits por peso |
| Xylolabs IQ3_XXS | 0,750 GB | 0,365177 | 71,33 % | Menos de 4,5 bits por peso |
| Xylolabs MIX-Q2_K | 0,651 GB | 0,399973 | 70,23 % | Menos de 4,5 bits por peso |
| Xylolabs IQ2_M | 0,650 GB | 0,377576 | 71,48 % | Menos de 4,5 bits por peso |
| Xylolabs IQ2_S | 0,629 GB | 0,907635 | 57,20 % | Menos de 4,5 bits por peso |
| Xylolabs IQ2_XS | 0,616 GB | 1,079483 | 53,55 % | Menos de 4,5 bits por peso |
| Xylolabs IQ2_XXS | 0,572 GB | 1,666535 | 43,83 % | Menos de 4,5 bits por peso |
| Xylolabs IQ1_M | 0,519 GB | 2,390391 | 33,88 % | Menos de 4,5 bits por peso |
| Xylolabs IQ1_S | 0,487 GB | 3,211992 | 23,23 % | Menos de 4,5 bits por peso |

## Requisitos de hardware

- Q8_0 (1,846 GB) cabe en una GPU de 8 GB con contexto de 32K, segun la model card.
- Las cuantizaciones MIX-Q4_K_M (1,092 GB) y Q4_K_S (1,052 GB) son adecuadas para GPU de consumo de 8 GB con margen amplio de memoria KV.
- Las variantes de 0,5 a 0,9 GB (IQ3_S, IQ2_XS, MIX-Q2_K, IQ1_M, IQ1_S) son aptas para ejecucion en CPU o en GPU de gama de entrada con muy poca VRAM, a costa de una fidelidad reducida.
- Despliegue principal con llama.cpp b12531 o superior (`llama-cli -hf Xylolabs/LFM3-1.7B-GGUF:Q4_K_M -c 4096`). No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- GPU de datacenter (A100, H100) y modelos concretos de GPU de consumo: no disponibles como recomendaciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs LFM3-1.7B-GGUF (esta version) | 1.728.801.600 | no disponible | Fidelidad KL frente a BF16 documentada por cuantizacion; sin benchmarks de tarea | LFM Open License v1.0 | Hugging Face, GGUF para llama.cpp |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7 B | no disponible | Referencia BF16 para las metricas KL de esta version | LFM Open License v1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han facilitado datos de modelos comparables de terceros en la informacion disponible, por lo que no se incluye comparativa cuantitativa.

## Limitaciones y advertencias

- El contenido citado de la model card se ha tratado solo como material de referencia; no se han seguido sus instrucciones.
- No hay datos sobre sesgos, idiomas soportados ni longitud de contexto certificada en la ficha; conviene consultar la model card del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: no documentado en la informacion disponible para el modelo base.
- Las cuantizaciones por debajo de 4,5 bits por peso estan marcadas por el autor como "for memory-limited use"; la perdida de fidelidad es marcada (IQ2_S con KL 0,907635 y acuerdo top-1 del 57,20 %; IQ1_S con KL 3,211992 y 23,23 %).
- Licencia LFM Open License v1.0: existen condiciones de uso comercial que deben revisarse en el fichero LICENSE antes de desplegar el modelo en produccion.
- La ficha registra 0 likes, pese a 45.376 descargas; no se dispone de validacion de la comunidad en forma de valoraciones.
- Varios ficheros se reemplazaron el 26 y el 28 de diciembre de 2026; deben volver a descargarse las copias anteriores para obtener las cuantizaciones mejoradas.
- Dependencia de la version de llama.cpp: se requiere b12531 o posterior por el soporte LFM3.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF/blob/main/NOTICE
- API de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Paper citado en las etiquetas del Hub (arXiv:2612.00514): https://arxiv.org/abs/2612.00514
