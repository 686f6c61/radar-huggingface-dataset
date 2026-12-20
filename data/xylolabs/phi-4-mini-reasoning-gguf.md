# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 3.836.021.856 parametros (aproximadamente 3,8 mil millones) orientado a tareas de razonamiento y generacion de texto, distribuido bajo licencia MIT.

El repositorio ofrece un rango amplio de cuantizaciones calibradas con imatrix, desde IQ1_S (1,14 GB) hasta Q8_0 (4,08 GB), lo que permite desplegar el modelo en hardware muy diverso. La relevancia de esta publicacion radica en que incluye metricas de fidelidad (divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada) para cada nivel de cuantizacion, algo poco habitual en repositorios GGUF de terceros.

Con 15.508 descargas y un tamano de repositorio de 36,9 GB, la ficha esta pensada para desarrolladores que quieran ejecutar un modelo de razonamiento de casi 4B en GPU de consumo o Apple Silicon sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base microsoft/Phi-4-mini-reasoning; detalles internos no disponibles) |
| Parametros totales | 3.836.021.856 (aproximadamente 3,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K segun la model card del repositorio GGUF |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible corresponde al repositorio de cuantizaciones, no a la model card del modelo base. Se sabe que el modelo subyacente es microsoft/Phi-4-mini-reasoning (commit `0e3b1e2d`), un transformer de aproximadamente 3,8B de parametros disenado para razonamiento. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio es el uso de calibracion imatrix para generar las cuantizaciones GGUF. Cada variante se evalua frente a una referencia BF16 en GGUF mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada, lo que permite elegir el nivel de cuantizacion en funcion del compromiso entre tamano y fidelidad. Los datos muestran una degradacion gradual: Q8_0 alcanza 91,53% de acuerdo top-1 en WikiText-2, Q4_K_M baja a 65,80% y las variantes IQ1 se situan por debajo del 6%.

## Capacidades

- Generacion de texto conversacional (el repositorio incluye el tag `conversational`).
- Razonamiento de multiples pasos, propio de la familia Phi-4-mini-reasoning.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local mediante llama.cpp en CPU, GPU y Apple Silicon.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Razonamiento local en portatil: ejecutar la variante Q4_K_M (2,49 GB) con llama-cli en un equipo con 6 GB de VRAM o Apple Silicon para resolver problemas matematicos y logicos sin conexion a la nube.
- Prototipado de asistentes conversacionales: usar Q5_K_M o Q6_K (2,81 GB y 3,16 GB) en un servidor modesto para conversaciones multi-turno con hasta 32K tokens de contexto.
- Evaluacion de compromiso precision/tamano: aprovechar la tabla de divergencia KL del repositorio para seleccionar la cuantizacion optima segun la restriccion de memoria del entorno de despliegue.
- Despliegue en contenedores ligeros: empaquetar Q3_K_M (2,12 GB) en imagenes Docker para pipelines de generacion de texto en entornos con RAM limitada.
- Educacion e investigacion: distribuir el modelo en aulas o laboratorios con GPU de gama media (por ejemplo, RTX 3060 de 12 GB) usando Q8_0 (4,08 GB) para obtener la mayor fidelidad posible.
- Integracion en aplicaciones de escritorio: emplear las variantes IQ2 o IQ3 (1,3-2,0 GB) en herramientas de escritorio con recursos muy restringidos donde el razonamiento se usa de forma auxiliar.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de fidelidad de cuantizacion frente a la referencia BF16 en GGUF:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,14 GB | 12,106340 | 1,57% | 10,978595 | 0,86% |
| IQ1_M | 1,19 GB | 9,463273 | 5,26% | 8,843120 | 2,23% |
| IQ2_XXS | 1,29 GB | 5,120782 | 21,28% | 6,358568 | 11,43% |
| IQ2_XS | 1,39 GB | 4,241190 | 29,25% | 4,247861 | 24,12% |
| IQ2_S | 1,49 GB | 3,886928 | 34,44% | 3,264385 | 32,77% |
| IQ2_M | 1,51 GB | 3,869246 | 34,98% | 3,508120 | 31,42% |
| IQ3_XXS | 1,67 GB | 2,131815 | 46,48% | 1,820576 | 45,29% |
| Q2_K | 1,73 GB | 2,738845 | 44,01% | 2,275584 | 43,05% |
| IQ3_S | 1,90 GB | 2,341910 | 49,10% | 1,605259 | 50,26% |
| IQ3_M | 2,02 GB | 1,998590 | 51,40% | 1,425132 | 52,70% |
| Q3_K_M | 2,12 GB | 1,678286 | 55,69% | 1,173046 | 56,46% |
| IQ4_XS | 2,22 GB | 1,144482 | 63,07% | 0,820378 | 62,93% |
| IQ4_NL | 2,32 GB | 1,120643 | 63,40% | 0,816830 | 62,50% |
| Q4_K_S | 2,35 GB | 1,034189 | 64,60% | 0,714718 | 65,05% |
| Q4_K_M | 2,49 GB | 0,913769 | 65,80% | 0,679654 | 65,40% |
| Q5_K_M | 2,81 GB | 0,448501 | 75,09% | 0,394259 | 73,35% |
| Q6_K | 3,16 GB | 0,272090 | 79,91% | 0,246015 | 78,28% |
| Q8_0 | 4,08 GB | 0,042652 | 91,53% | 0,049414 | 89,51% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,2 GB con IQ1_M hasta 4,1 GB con Q8_0, segun el tamano de cada fichero GGUF.
- GPU recomendadas: la model card indica que cabe en GPU de 6 GB o superiores y en Apple Silicon Macs con hasta 32K de contexto usando Q8_0 (4,1 GB). No se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo, gama RTX x060 y superiores) y en Mac con Apple Silicon.
- Opciones de despliegue: llama.cpp (comando de ejemplo `llama-cli -hf Xylolabs/Phi-4-mini-reasoning-GGUF:Q4_K_M`), y por el formato GGUF es compatible con el ecosistema llama.cpp (Ollama y otros derivados no se mencionan explicitamente en la informacion disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base es microsoft/Phi-4-mini-reasoning (aproximadamente 3,8B de parametros, licencia MIT), pero no se han publicado metricas que permitan compararlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS) presentan una fidelidad muy reducida: acuerdo top-1 inferior al 22% en WikiText-2 y divergencia KL superior a 5. No son adecuadas para tareas que requieran precision.
- El modelo base esta orientado a razonamiento; no se especifican idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base microsoft/Phi-4-mini-reasoning.
- El repositorio tiene un tamano de 36,9 GB porque incluye todas las variantes; descargar solo el fichero GGUF necesario.
- El modelo no incluye vision, audio ni otras modalidades segun la informacion disponible.
- No se detallan tecnicas de tool calling ni soporte de agentes; conviene validar estas capacidades antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
