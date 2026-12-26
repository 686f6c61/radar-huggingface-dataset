# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF calibradas con imatrix del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, publicadas por Xylolabs para su uso con `llama.cpp`. El modelo subyacente es un transformer denso de 8.170.835.968 parámetros (aproximadamente 8,17 mil millones), orientado a generación de texto en su variante base, sin ajuste instructivo. La cuantización permite ejecutar el modelo en hardware de consumo con requisitos de memoria muy reducidos respecto al peso original en BF16.

El interés práctico de esta publicación reside en la disponibilidad de 18 niveles de cuantización, desde `IQ1_S` (1,836 GB) hasta `Q8_0` (8,684 GB), con métricas de divergencia KL y coincidencia top-1 frente a la referencia BF16/F16 medidas sobre WikiText-2. Esto permite elegir el compromiso entre tamaño en disco, calidad de reconstrucción y VRAM disponible de forma cuantificada, algo poco habitual en repositorios GGUF de terceros.

La licencia Apache 2.0 del modelo base se mantiene en las cuantizaciones, lo que facilita su uso comercial. El repositorio acumula 15.033 descargas y está etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `ibm-granite/granite-3.0-8b-base`; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.170.835.968 (~8,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card del repositorio GGUF |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`); el modelo base original no se distribuye aqui en safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo que sí se especifica es que se trata de cuantizaciones GGUF calibradas con un fichero imatrix (`granite-3.0-8b-base-imat.imatrix`, 12,05 MB) generado a partir de `ibm-granite/granite-3.0-8b-base`. La calibración con imatrix ajusta los factores de cuantización por capa según la importancia observada en un corpus de calibración, lo que mejora la reconstrucción en niveles bajos (IQ2, IQ3) respecto a cuantizaciones sin calibrar.

No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas del modelo original. Al ser una variante `base` (no instruct), no se ha aplicado ajuste de instrucciones ni alineamiento conversacional en el modelo de origen.

## Capacidades

- Generación de texto autoregresiva en modo completion (modelo base, sin plantilla de chat ni ajuste instruct).
- Razonamiento y generación de código y matemáticas en la medida en que el modelo base los haya adquirido durante su preentrenamiento; no hay datos verificados en la información proporcionada.
- Soporte de tool calling / function calling: no disponible (los modelos base no suelen incluir ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requiere envoltorio externo.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidad especial destacable: ventana de contexto de hasta 32K según la model card, útil para completar documentos largos o continuar texto con contexto extenso.
- Ejecución en `llama.cpp` con cuantizaciones desde ~1,8 GB hasta ~8,7 GB, lo que habilita despliegue en GPUs de consumo y Apple Silicon.

## Casos de uso

- Autocompletado de documentos técnicos: el modelo, al ser base, es adecuado para tareas de continuación de texto (`llama-completion -p "..."`) sobre informes, artículos o documentación, aprovechando la ventana de hasta 32K tokens para mantener coherencia en pasajes largos.
- Generación de borradores en pipelines de contenido: integrado en un script que alimenta prefijos y recupera continuaciones, con la cuantización `Q4_K_M` (4,943 GB) como compromiso entre calidad (93,59 % top-1 en WikiText-2) y huella de memoria.
- Prototipado de aplicaciones de NLP en local: investigadores que necesitan un modelo de ~8B en una estación de trabajo sin GPU de datacenter pueden usar `Q5_K_M` o `Q6_K` en una GPU de 12 GB o en Apple Silicon, evitando costes de API.
- Evaluación de técnicas de cuantización: el repositorio publica métricas KL y top-1 por nivel, por lo que sirve como banco de pruebas para estudiar el impacto de IQ1–Q8 sobre un transformer de 8B concreto.
- Generación de datos sintéticos de preentrenamiento: el modelo base puede producir continuaciones diversas para aumentar corpus de texto, ejecutándose en paralelo en varias instancias con cuantizaciones pequeñas (`IQ3_M`, 3,739 GB) en GPUs modestas.
- Fine-tuning ligero sobre representaciones cuantizadas: aunque el ajuste completo requiere pesos en mayor precisión, el modelo puede servir como punto de partida para destilación o para generar datos que alimenten un ajuste posterior del modelo base original.
- Servicio de completion en entornos air-gapped: al ser Apache 2.0 y ejecutable con `llama.cpp`, puede desplegarse en infraestructura aislada sin dependencias de red, usando `Q8_0` (8,684 GB) para máxima fidelidad.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL y coincidencia top-1 frente a BF16/F16, con `-ngl 99 -c 512`, 80 chunks de WikiText-2 y 40 chunks held-out). No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,684 GB | 0,0011 | 98,15 % | 0,0014 | 97,88 % |
| Q6_K | 6,705 GB | 0,0030 | 97,26 % | 0,0032 | 96,87 % |
| Q5_K_M | 5,797 GB | 0,0061 | 96,16 % | 0,0062 | 95,93 % |
| Q4_K_M | 4,943 GB | 0,0193 | 93,59 % | 0,0188 | 92,95 % |
| Q4_K_S | 4,686 GB | 0,0226 | 93,39 % | 0,0226 | 92,10 % |
| IQ4_NL | 4,672 GB | 0,0263 | 93,01 % | 0,0269 | 91,54 % |
| IQ4_XS | 4,428 GB | 0,0274 | 92,83 % | 0,0278 | 91,33 % |
| Q3_K_M | 3,997 GB | 0,0677 | 89,00 % | 0,0813 | 86,37 % |
| IQ3_M | 3,739 GB | 0,0824 | 88,09 % | 0,0939 | 84,73 % |
| IQ3_S | 3,615 GB | 0,0848 | 87,70 % | 0,0996 | 84,46 % |
| IQ3_XXS | 3,201 GB | 0,1393 | 84,16 % | 0,1744 | 79,60 % |
| Q2_K | 3,104 GB | 0,1997 | 81,50 % | 0,3034 | 73,53 % |
| IQ2_M | 2,837 GB | 0,3235 | 76,95 % | 0,3928 | 70,10 % |
| IQ2_S | 2,622 GB | 0,3981 | 74,26 % | 0,5514 | 64,69 % |
| IQ2_XS | 2,501 GB | 0,4861 | 72,17 % | 0,7748 | 59,41 % |
| IQ2_XXS | 2,266 GB | 0,5668 | 69,50 % | 1,1332 | 50,73 % |
| IQ1_M | 1,997 GB | 0,9059 | 61,49 % | 1,7731 | 38,89 % |
| IQ1_S | 1,836 GB | 1,3450 | 53,94 % | 2,3741 | 29,62 % |

## Requisitos de hardware

- VRAM estimada: desde ~2 GB para `IQ1_S` hasta ~9 GB para `Q8_0`, más overhead del runtime de `llama.cpp` y de la caché KV (dependiente del contexto).
- GPU recomendadas: la model card indica que cabe en GPUs de 12 GB o más y en Apple Silicon Macs hasta 32K de contexto usando `Q8_0` (8,7 GB). GPUs como RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 pueden ejecutar cualquier cuantización; para contextos de 32K conviene margen adicional de VRAM por la caché KV.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores con `Q8_0`; con `Q4_K_M` (4,943 GB) o `Q5_K_M` (5,797 GB) cabe en GPUs de 8 GB.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), `llama-completion` para completions, y servidores compatibles con endpoints según las etiquetas del Hub. No hay datos sobre soporte en vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en benchmarks |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-base-GGUF` (esta ficha) | 8,17 B | hasta 32K | Apache 2.0 | GGUF en Hub, 18 cuantizaciones | Solo métricas de fidelidad de cuantización (KL/top-1) |
| `ibm-granite/granite-3.0-8b-base` (origen) | 8,17 B | no disponible en esta ficha | Apache 2.0 | Pesos originales en Hub | no disponible |
| `meta-llama/Llama-3.1-8B` | 8,03 B | 128K (según su model card) | Llama 3.1 Community License | Pesos y GGUF de terceros | no disponible en esta ficha |
| `Qwen/Qwen2.5-7B` | ~7,6 B | 128K (según su model card) | Apache 2.0 (variantes) | Pesos y GGUF | no disponible en esta ficha |

La comparativa se limita a parámetros, contexto, licencia y disponibilidad porque la información proporcionada no incluye resultados de benchmarks de tarea para ninguno de los modelos. La ventaja diferencial de este repositorio es la matriz completa de cuantizaciones con métricas de fidelidad publicadas.

## Limitaciones y advertencias

- Es un modelo `base`: no está ajustado para instrucciones ni para formato conversacional; usarlo como asistente requiere prompts de continuación o un ajuste posterior.
- Riesgo de alucinación: inherente a un modelo de 8B sin alineamiento; no hay datos de evaluación de factualidad en la información disponible.
- Idiomas soportados: no disponibles; el Hub no declara lista de idiomas, por lo que el rendimiento multilingüe no está garantizado.
- Las cuantizaciones por debajo de `Q3_K_M` muestran caídas notables de fidelidad (por ejemplo, `IQ2_XXS` baja al 50,73 % de top-1 en held-out e `IQ1_S` al 29,62 %), por lo que no son recomendables para tareas sensibles a la calidad.
- La ventana de 32K declarada en la model card debe validarse en la práctica: no se especifica en la información proporcionada si el modelo base fue entrenado con esa longitud o si requiere ajuste posicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el copyright de las cuantizaciones corresponde a Jiyong Youn (hletrd) y Xylolabs Inc.
- Los pesos GGUF no son aptos para fine-tuning completo; para ajuste se debe partir del modelo base original en mayor precisión.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; la adopción comunitaria es limitada, por lo que conviene verificar la integridad de los ficheros antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-gguf/
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF/blob/main/accuracy-by-size.csv
- Fichero imatrix: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF/blob/main/granite-3.0-8b-base-imat.imatrix
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
