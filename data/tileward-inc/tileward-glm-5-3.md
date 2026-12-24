# Tileward-Inc/Tileward-GLM-5.3

## Resumen

Tileward-GLM-5.3 es una version cuantizada y comprimida del modelo GLM-5.3 de Z.ai (753.000 millones de parametros, arquitectura MoE), desarrollada por Tileward mediante su esquema propietario TWFP4. El objetivo es reducir drasticamente la huella en disco y en memoria del modelo original sin degradar su calidad: pasa de 1.506,7 GB en 16 bits a 464,8 GB, lo que supone un 38 % menos que la release FP8 de Z.ai (755,6 GB) y un 69 % menos que el original de 16 bits.

La relevancia de esta ficha radica en que demuestra que es posible comprimir un modelo frontera de mas de 700.000 millones de parametros a un formato de 4 bits manteniendo, segun sus mediciones, un MMLU equivalente (86,2 frente a 86,3 del original y 86,1 del FP8). El modelo esta pensado para despliegues en infraestructura de ocho GPU, donde la reduccion de peso por tarjeta (55,3 GiB frente a 89,4 GiB del FP8) multiplica la capacidad de cache KV y el numero de tokens en contexto que caben en cada tarjeta.

Un caveat critico: los pesos no estan publicados en Hugging Face. El repositorio actua como ficha tecnica y solo ofrece acceso bajo solicitud (reunion previa con un ingeniero). Ademas, los datos de benchmark son declarados por el autor y estan marcados como no verificados (`verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun el tag `moe` del repositorio |
| Parametros totales | 753.000 millones (modelo base GLM-5.3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documenta una prueba con prompt de 130.063 tokens; la cache KV permite 4.047.872 tokens al 90 % de cada tarjeta en el formato TWFP4) |
| Tipos de cuantizacion | TWFP4 (formato propietario de Tileward, 4 bits); el modelo base tiene versiones 16-bit y FP8 |
| Idiomas soportados | ingles (`language: en`, segun la model card) |
| Licencia | `glm-5.3` (Other), heredada del modelo base; enlace en `zai-org/GLM-5.3/blob/main/LICENSE` |
| Formato de pesos | no publicado (pesos no disponibles en el repositorio; acceso bajo solicitud) |

## Arquitectura y entrenamiento

Tileward-GLM-5.3 no es un modelo entrenado desde cero, sino una cuantizacion del GLM-5.3 de Z.ai. El modelo base es un transformer de mezcla de expertos (MoE) con 753.000 millones de parametros, del que no se detallan en la informacion disponible ni el numero de expertos activos por token ni el volumen de datos de entrenamiento original. La innovacion de Tileward consiste en un esquema de compresion cuantizado que denomina TWFP4: reduce el peso a 4 bits por parametro y comprime el resultado hasta dejar los pesos del modelo en 464,8 GB en disco.

Segun las mediciones del autor, la compresion preserva el comportamiento del original: el acuerdo en la siguiente palabra respecto al modelo de 16 bits es del 91,9 %, identico al que obtiene la release FP8 de Z.ai; la tasa de hechos inventados al redactar un documento baja al 1,4 % (frente a 1,7 % del original y 2,2 % del FP8); y las 1.200 llamadas a herramientas de su test se resuelven correctamente. El coste de la compresion aparece en tareas de terminal: Terminal-Bench 2.0 cae a 56 tareas resueltas de 77 frente a 58 del FP8, mientras que en DeepSWE mejora (86 de 113 frente a 74 del FP8). El despliegue se plantea en ocho tarjetas, con 55,3 GiB cargados por tarjeta y una cache que admite 4.047.872 tokens al 90 % de cada GPU, frente a 3.267.776 tokens en FP8 y 1.307.648 en el original de 16 bits.

No se han publicado en la informacion disponible detalles sobre el proceso de optimizacion del cuantizador (algoritmo, calibracion, datos de cuantizacion) ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles con calidad comparable al GLM-5.3 original segun las metricas declaradas.
- Razonamiento y conocimiento general: MMLU 5-shot de 86,2 %.
- Generacion y resolucion de tareas de ingenieria de software: DeepSWE con 76,1 % de tareas resueltas (86 de 113).
- Uso de terminal y agentes ejecutivos: Terminal-Bench 2.0 con 72,7 % de tareas resueltas (56 de 77).
- Tool calling / function calling: 1.200 de 1.200 llamadas correctas en el test propio de Tileward.
- Manejo de prompts largos: recupera 10 de 10 passkeys ocultos en un prompt de 130.063 tokens.
- Reduccion de fabricacion de hechos en tareas de redaccion documental: 1,4 % de tasa de error frente al 2,2 % del FP8.
- Capacidad de ejecucion en contexto largo con gran volumen de cache: 4.047.872 tokens al 90 % de cada GPU en ocho tarjetas.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni otros idiomas distintos del ingles.

## Casos de uso

- Agentes de programacion autonoma: con 76,1 % de tareas resueltas en DeepSWE, el modelo es adecuado para pipelines que resuelven issues de repositorios de forma autonoma; la cuantizacion TWFP4 reduce el coste de servir un modelo de 753.000 millones de parametros en cluster.
- Automatizacion de operaciones y terminal: Terminal-Bench 2.0 con 72,7 % de tareas resueltas lo hace viable para agentes que ejecutan comandos de shell, diagnostican entornos o reparan configuraciones, aunque su rendimiento en esa tarea es ligeramente inferior al FP8 de Z.ai (75,3 %).
- Orquestacion de herramientas en produccion: el 100 % de acierto en 1.200 llamadas a herramientas permite integrarlo como cerebro de un agente con APIs externas, sin el coste de un modelo de 16 bits.
- Analisis de documentos muy largos: la ventana de cache de 4.047.872 tokens en ocho tarjetas y el resultado del test de passkeys (10 de 10 en 130.063 tokens) lo hacen idoneo para revision de contratos, analisis de codigo completo o busqueda sobre corpus extensos.
- Redaccion tecnica con baja tasa de alucinacion: con un 1,4 % de hechos inventados en el test de Tileward, es adecuado para generar resumenes o documentacion donde la fidelidad factual es critica.
- Despliegue en infraestructura limitada: al ocupar 55,3 GiB por tarjeta en ocho GPU, permite servir un modelo frontera en un nodo de 8x80 GB donde la version de 16 bits (176,5 GiB por tarjeta) no cabria.
- Entrenamiento o evaluacion automatizada de prompts: como modelo base comprimido, sirve para generar datos sinteticos y evaluar prompts sin pagar el coste de una release de 1,5 TB.

## Benchmarks y rendimiento

Datos declarados por el autor (marcados como no verificados en el model-index).

| Benchmark | Tileward TWFP4 | FP8 de Z.ai | 16-bit original |
|---|---|---|---|
| MMLU 5-shot (14.042 preguntas), accuracy % | 86,2 | 86,1 | 86,3 |
| DeepSWE (113 tareas), tareas resueltas % | 76,1 | 65,5 (74 de 113) | no disponible |
| Terminal-Bench 2.0 (77 tareas), tareas resueltas % | 72,7 | 75,3 (58 de 77) | no disponible |
| Tool calls (Tileward, 1.200 llamadas), acierto % | 100 | 100 | 100 |
| Hechos inventados (Tileward), tasa de error % | 1,4 | 2,2 | 1,7 |
| Acuerdo de siguiente palabra con el original 16-bit % | 91,9 | 91,9 | — |
| Passkeys en prompt de 130.063 tokens, acierto % | 100 (10 de 10) | 100 (10 de 10) | 100 (10 de 10) |

| Metrica de despliegue | 16-bit original | FP8 de Z.ai | TWFP4 |
|---|---|---|---|
| Peso en disco (GB) | 1.506,7 | 755,6 | 464,8 |
| Cargado por tarjeta (GiB, en 8 GPU) | 176,5 | 89,4 | 55,3 |
| Tokens en cache al 90 % por tarjeta | 1.307.648 | 3.267.776 | 4.047.872 |

## Requisitos de hardware

- El autor reporta el despliegue sobre ocho tarjetas, con 55,3 GiB cargados por tarjeta en TWFP4. Esto implica un nodo de 8 GPU con al menos 80 GB de VRAM por tarjeta (A100 80GB, H100 80GB, H200).
- La release FP8 de Z.ai ocupa 89,4 GiB por tarjeta en la misma configuracion de ocho GPU, mientras que el original de 16 bits ocupa 176,5 GiB por tarjeta.
- No cabe en GPU de consumo (RTX 4090, 24 GB): los 464,8 GB de pesos requieren agregar memoria de multiples aceleradores.
- Opciones de despliegue: no disponible. La model card no indica servidores compatibles; dado que los pesos no se publican y TWFP4 es un formato propietario, no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se publican metricas de capacidad de cache KV (4.047.872 tokens al 90 % por tarjeta).
- El acceso a los pesos es bajo solicitud, mediante reunion previa con un ingeniero de Tileward.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-GLM-5.3 (TWFP4) | 753.000 M | no disponible (cache de 4.047.872 tokens en 8 GPU) | 86,2 | glm-5.3 (Other) | Bajo solicitud; pesos no publicados |
| GLM-5.3 de Z.ai (FP8) | 753.000 M | no disponible | 86,1 | glm-5.3 | Publicado en Hugging Face (755,6 GB) |
| GLM-5.3 de Z.ai (16-bit) | 753.000 M | no disponible | 86,3 | glm-5.3 | Publicado en Hugging Face (1.506,7 GB) |

En la informacion disponible no se han facilitado datos de modelos alternativos de otros autores (mismo tamano o misma tarea), por lo que la comparativa se limita a las tres variantes de GLM-5.3.

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face: el repositorio solo documenta la compresion y remite a una reunion con un ingeniero para obtener acceso.
- Todos los resultados de benchmarks estan marcados con `verified: false` en el model-index: son datos declarados por Tileward, no verificados de forma independiente.
- En Terminal-Bench 2.0 el modelo empeora respecto al FP8 de Z.ai: 72,7 % (56 de 77) frente a 75,3 % (58 de 77).
- En MMLU y en acuerdo de siguiente palabra las cifras son practicamente identicas al FP8, pero ligeramente inferiores al original de 16 bits en MMLU (86,2 frente a 86,3).
- Idioma: la model card declara unicamente ingles (`language: en`). El comportamiento en castellano u otros idiomas no esta documentado.
- La licencia es heredada del modelo base (`glm-5.3`, Other) y debe consultarse el fichero LICENSE de `zai-org/GLM-5.3` antes de cualquier uso comercial.
- El formato TWFP4 es propietario de Tileward, lo que genera dependencia de proveedor y limita las opciones de despliegue estandar.
- Riesgo de alucinacion: la prueba propia de Tileward reporta un 1,4 % de hechos inventados en una tarea de redaccion; no hay datos de evaluacion independiente.
- No se documentan sesgos, datos de entrenamiento ni detalles de alineacion del modelo base en la informacion disponible.
- La ventana de contexto nominal no esta publicada; la cifra de 4.047.872 tokens corresponde a la capacidad agregada de cache KV en ocho tarjetas, no a una longitud de contexto declarada por Z.ai.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-GLM-5.3
- Modelo base GLM-5.3: https://huggingface.co/zai-org/GLM-5.3
- Licencia GLM-5.3: https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE
- Informe de investigacion (a smaller GLM-5.3): https://tileward.com/research/a-smaller-glm-5-3/
- Model library de Tileward: https://tileward.com/model-library/#model-glm53twfp4
- Investigacion de Tileward: https://tileward.com/research/
- Solicitud de acceso (reunion con un ingeniero): https://calendar.app.google/hg2DzFTxKJgwFWm19
- Dataset MMLU (cais/mmlu): https://huggingface.co/datasets/cais/mmlu
- Dataset DeepSWE (datacurve/deep-swe): https://huggingface.co/datasets/datacurve/deep-swe
- Dataset Terminal-Bench 2.0 (harborframework/terminal-bench-2.0): https://huggingface.co/datasets/harborframework/terminal-bench-2.0
