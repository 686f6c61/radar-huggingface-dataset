# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen

Qwen3-4B-SafeRL-GGUF es un paquete de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen3-4B-SafeRL, publicadas por Xylolabs para su uso con llama.cpp y el resto del ecosistema GGUF. El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4,02 mil millones) derivado de la familia Qwen3 de Alibaba, ajustado con aprendizaje por refuerzo orientado a seguridad. La contribucion de este repositorio no es un modelo nuevo, sino un conjunto de 18 variantes de cuantizacion que van de IQ1_S (1,06 GB) a Q8_0 (4,28 GB), con metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16.

Es relevante ahora porque permite ejecutar un modelo de ~4B con alineamiento de seguridad en hardware de consumo, incluidos equipos con 8-12 GB de VRAM, manteniendo una fidelidad medible respecto al original. El repositorio se actualizo el 31 de diciembre de 2026, acumula 23.554 descargas y esta publicado bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales. La disponibilidad de metricas de accuracy por cuantizacion es inusual en el ecosistema GGUF y permite elegir el nivel de compresion con criterio cuantitativo en lugar de a ciegas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun la nota de hardware del autor para Q8_0; el modelo base Qwen3-4B es de 32K nativo) |
| Tipos de cuantizacion | 18 variantes GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible en los metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

Tabla de tamanos y fidelidad de cada cuantizacion (divergencia KL y coincidencia top-1 frente a la referencia BF16 GGUF, sobre WikiText-2 y texto held-out):

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 3,765380 | 24,10% | 4,410475 | 14,97% |
| IQ1_M | 1,13 GB | 2,353876 | 40,74% | 2,593967 | 32,42% |
| IQ2_XXS | 1,25 GB | 1,368741 | 54,40% | 1,489227 | 50,60% |
| IQ2_XS | 1,35 GB | 0,846842 | 64,58% | 0,907136 | 61,88% |
| IQ2_S | 1,42 GB | 0,715388 | 67,15% | 0,776633 | 64,58% |
| IQ2_M | 1,51 GB | 0,559070 | 70,52% | 0,576838 | 69,90% |
| Q2_K | 1,67 GB | 0,435808 | 74,65% | 0,465768 | 72,79% |
| IQ3_XXS | 1,67 GB | 0,316589 | 78,16% | 0,310687 | 77,64% |
| IQ3_S | 1,90 GB | 0,167408 | 84,22% | 0,161384 | 83,98% |
| IQ3_M | 1,96 GB | 0,161624 | 84,22% | 0,157055 | 84,12% |
| Q3_K_M | 2,08 GB | 0,149285 | 84,81% | 0,157652 | 84,25% |
| IQ4_XS | 2,27 GB | 0,058376 | 90,56% | 0,056032 | 90,75% |
| IQ4_NL | 2,38 GB | 0,056921 | 90,70% | 0,054298 | 91,12% |
| Q4_K_S | 2,38 GB | 0,052518 | 91,17% | 0,053659 | 90,61% |
| Q4_K_M | 2,50 GB | 0,046543 | 91,75% | 0,046023 | 90,77% |
| Q5_K_M | 2,89 GB | 0,015944 | 94,67% | 0,017414 | 94,78% |
| Q6_K | 3,31 GB | 0,005922 | 96,77% | 0,007880 | 96,28% |
| Q8_0 | 4,28 GB | 0,001609 | 98,18% | 0,001653 | 98,11% |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-4B-SafeRL, un transformer denso de 4,02B de parametros de la familia Qwen3. El sufijo SafeRL indica que ha pasado por un ajuste adicional de aprendizaje por refuerzo orientado a comportamiento seguro sobre la version instructiva base. El repositorio de Xylolabs no documenta detalles del proceso de RLHF/DPO, los datos de entrenamiento ni el numero de tokens; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada. Qwen3-4B soporta por defecto el modo de pensamiento mediante etiquetas think, que puede desactivarse en plantillas y prompts.

La innovacion tecnica de este repositorio es la calibracion con imatrix (importance matrix) para todos los niveles de cuantizacion, incluidos los formatos I-quant muy agresivos. La imatrix pondera que pesos son mas sensibles a la cuantizacion, lo que explica resultados como que IQ3_XXS (1,67 GB) alcance un 78,16% de coincidencia top-1 frente al 74,65% de Q2_K con el mismo tamano. El autor recomienda explicitamente IQ3_XXS sobre Q2_K por esta razon. El repositorio tambien esta marcado como endpoints_compatible y conversational, lo que sugiere compatibilidad con plantillas de chat estandar en plataformas de inferencia gestionada.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de conversacion.
- Razonamiento con modo de pensamiento (etiquetas think), heredado del modelo base Qwen3, desactivable en la plantilla para reducir latencia.
- Generacion de codigo y asistencia en programacion y depuracion.
- Resolucion de problemas matematicos y de logica moderados, acorde a un modelo de 4B.
- Comportamiento alineado con seguridad gracias al ajuste SafeRL, orientado a reducir respuestas nocivas o inseguras.
- Capacidad de seguir instrucciones y ejecutar tareas multi-turno con contexto de hasta 32K tokens.
- Compatibilidad con el ecosistema llama.cpp, que incluye servidor compatible con la API de OpenAI y soporte de grammars y JSON mode.
- Uso orientado a agentes: la model card incluye un prompt de arranque para agentes de programacion, lo que indica uso previsto en tareas automatizadas.

## Casos de uso

- Chatbot de atencion al cliente en local: desplegado con llama-server y una cuantizacion Q4_K_M o Q5_K_M, sostiene conversaciones multi-turno con plantilla de chat y hasta 32K tokens de contexto, lo que permite adjuntar el historial de varios tickets sin truncar.
- Asistente de codigo para desarrolladores individuales: con Q5_K_M o Q6_K en una GPU de 8-12 GB, se integra en editores con endpoint compatible con OpenAI y tareas de explicacion, refactorizacion o generacion de tests unitarios.
- Moderacion o filtrado de contenidos: el ajuste SafeRL es util como primera capa para clasificar o responder con rechazo ante peticiones sensibles, ejecutable en CPU con IQ3_XXS o IQ4_XS si no hay GPU.
- Despliegue embebido en estaciones de trabajo sin GPU dedicada: las variantes IQ2_XXS a IQ3_M (1,25-1,96 GB) caben en un portatil modesto y permiten prototipado offline.
- Prototipos de agentes con tool calling: via llama-server y grammars, se pueden definir herramientas en formato JSON y validar salidas estructuradas sin conexion a servicios externos.
- Evaluacion comparativa y benchmarking de cuantizaciones: la tabla de KL por variante permite a otros autores usar este repo como referencia metodologica para calibrar imatrix en modelos Qwen3.
- Investigacion sobre alineamiento: el modelo SafeRL en cuantizacion Q8_0 o Q6_K conserva mas del 98% o 96% de coincidencia top-1 con BF16, lo que lo hace apto para experimentos donde la fidelidad al original importa.

## Benchmarks y rendimiento

El repositorio publica unicamente metricas de fidelidad de cuantizacion (KL y top-1 contra la referencia BF16), no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

| Modelo | Metrica | Resultado |
|---|---|---|
| Qwen3-4B-SafeRL-GGUF Q8_0 | KL WikiText-2 / top-1 | 0,001609 / 98,18% |
| Qwen3-4B-SafeRL-GGUF Q4_K_M | KL WikiText-2 / top-1 | 0,046543 / 91,75% |
| Qwen3-4B-SafeRL-GGUF IQ3_XXS | KL WikiText-2 / top-1 | 0,316589 / 78,16% |
| Qwen3-4B-SafeRL-GGUF IQ1_S | KL WikiText-2 / top-1 | 3,765380 / 24,10% |

## Requisitos de hardware

- Q8_0 (4,28 GB): el autor indica que cabe en una GPU de 12 GB con contexto de 32K. Referencia practica como minimo para maxima fidelidad.
- Q6_K (3,31 GB) y Q5_K_M (2,89 GB): aptos para GPUs de 8-10 GB con contexto moderado y para GPUs de 12 GB con contexto amplio.
- Q4_K_M (2,50 GB): opcion recomendada para GPUs de 6-8 GB; es el cuantizacion que aparece en el ejemplo de inicio rapido del autor (llama-cli -hf Xylolabs/Qwen3-4B-SafeRL-GGUF:Q4_K_M).
- IQ4_XS (2,27 GB) e IQ3_XXS (1,67 GB): asequibles para GPUs de 4-6 GB y para CPU con suficiente RAM.
- IQ2 y IQ1 (1,06-1,51 GB): pensadas para entornos muy restringidos; la perdida de fidelidad es considerable (top-1 por debajo del 71% y del 41% en los extremos), por lo que no se recomiendan para produccion sensible.
- GPUs compatibles: no hay modelos especificos listados por el autor; por tamano, caben en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 sobrado para Q8_0. No se recomiendan GPUs de menos de 6 GB salvo cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama mediante importacion de GGUF, y cualquier runtime GGUF compatible (llamafile, koboldcpp, LM Studio). El repo esta marcado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia general para un modelo denso de 4B en Q4_K_M, la latencia sera mas baja que en Q8_0 pero no hay cifras oficiales aqui.

## Comparativa con modelos similares

No hay datos de benchmarks de tareas que permitan comparar calidad con otros modelos. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Fidelidad publicada |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-GGUF (este) | 4,02B | 32K | Apache 2.0 | GGUF (18 quant) | KL/top-1 por variante |
| Qwen/Qwen3-4B-SafeRL (base) | 4,02B | 32K | Apache 2.0 | Safetensors | N/A |
| Qwen3-4B (instruct, oficial) | 4,02B | 32K | Apache 2.0 | Safetensors / GGUF oficiales | N/A |
| Otras cuantizaciones GGUF de Qwen3-4B | 4,02B | 32K | Apache 2.0 (heredada) | GGUF | Depende del autor |

El diferencial frente a otras cuantizaciones GGUF de Qwen3-4B es la publicacion de la tabla KL y top-1 por variante y el uso de imatrix en todos los niveles, no un rendimiento superior en tareas demostrado con benchmarks.

## Limitaciones y advertencias

- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que la calidad en razonamiento, codigo o matematicas del modelo base SafeRL no esta verificada en la informacion disponible.
- Los idiomas soportados no estan declarados en los metadatos; la calidad multilingue no esta garantizada oficialmente en este repositorio.
- Las cuantizaciones IQ1_S, IQ1_M, IQ2_XXS y IQ2_XS incurren en perdidas muy altas de fidelidad (top-1 entre 15% y 62% en held-out); su uso en produccion puede degradar la alineacion de seguridad que aporta el ajuste SafeRL.
- El modelo base Qwen3-4B es denso y genera texto autoregresivo; puede alucinar hechos, codigo y referencias, especialmente en contextos largos o dominios poco representados.
- Aunque el ajuste es SafeRL, ninguna alineacion elimina el riesgo de jailbreaks ni de alucinaciones en contexto sensible; debe combinarse con moderacion adicional en produccion.
- Licencia Apache 2.0 permite uso comercial con atribucion y aviso de licencia; no hay clausulas de uso de seguridad especificas en la informacion disponible.
- El repositorio ocupa 37 GB por incluir las 18 variantes; descargar una sola cuantizacion con el mecanismo de archivos especificos (por ejemplo, Q4_K_M) es recomendable.
- El contexto de 32K se menciona para Q8_0 en una GPU de 12 GB; en cuantizaciones menores o GPUs con menos VRAM habra que reducir el contexto para evitar desbordar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
