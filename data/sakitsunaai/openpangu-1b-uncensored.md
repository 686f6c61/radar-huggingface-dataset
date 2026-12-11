# SakitsunaAI/OpenPangu-1B-Uncensored

## Resumen

OpenPangu-1B-Uncensored es una variante "decensored" del modelo openPangu-Embedded-1B-V1.1, desarrollado originalmente por Huawei a partir de cero sobre la plataforma Ascend NPU. Esta version concreta ha sido publicada por el usuario SakitsunaAI y aplica una ablation de rango arbitrario (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic v2.1.0 para eliminar los comportamientos de rechazo del modelo base.

El modelo original es un transformer denso de aproximadamente 1.155 millones de parametros (1B sin contar el embedding del vocabulario), con 26 capas, atencion GQA y una ventana de contexto nativa de 32k tokens. Fue entrenado con unos 10 billones de tokens y disenado especificamente para ejecucion en dispositivos de borde, incluyendo el Ascend Atlas 200I A2.

La relevancia de esta publicacion radica en que combina un modelo compacto y eficiente para entornos con recursos limitados con una modificacion que reduce drasticamente las tasas de rechazo (de 92/100 a 4/100 segun la model card), lo que lo hace atractivo para aplicaciones donde el modelo base resulta excesivamente restrictivo. No obstante, la licencia del modelo derivado no esta declarada y el modelo base esta sujeto a la OpenPangu Model License Agreement V1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Dense), GQA |
| Parametros totales | 1.155.912.192 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32k tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | no disponible para el derivado; el modelo base usa OpenPangu Model License Agreement V1.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 26 capas con dimension oculta de 1536, atencion con query grouping (GQA) de 12 cabezas para Q y 6 para KV, y un vocabulario de 153k tokens. Fue entrenado desde cero sobre Ascend NPU con aproximadamente 10 billones de tokens. En la fase de post-entrenamiento se aplicaron destilacion on-policy offline y aprendizaje por refuerzo con recompensas multi-fuente para reforzar capacidades matematicas, de codigo y generales.

Sobre esta base, la version Uncensored aplica una Arbitrary-Rank Ablation con Heretic v2.1.0 entre las capas 5 y 26, con pesos de preservacion de comportamiento correcto de 0.4558, de direccionamiento de comportamiento indeseado de 0.0001 y de sobrecorreccion relativa de 0.2822, usando 6 vecinos. Esta tecnica modifica las representaciones internas para suprimir las respuestas de rechazo manteniendo una divergencia KL baja (0.0161) respecto al modelo original, lo que indica que la distribucion de salida se preserva en gran medida fuera de los comportamientos ablacionados.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento general, matematicas y codigo, reforzados mediante RL en el modelo base.
- Capacidad de "pensamiento rapido" (fast thinking) orientada a dispositivos de borde.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a chino e ingles.
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Asistencia conversacional en dispositivos de borde: el modelo cabe en hardware de bajo consumo como el Ascend Atlas 200I A2 (OrangePi AIpro) y su contexto de 32k permite conversaciones multi-turno con historial extenso sin salir del dispositivo.
- Generacion de codigo en entornos con recursos limitados: con HumanEval de 66,66 Pass@1 en el base, puede asistir en autocompletado y generacion de funciones dentro de IDEs ligeros o herramientas locales.
- Resolucion de problemas matematicos paso a paso: el modelo base alcanza 82,76 en GSM8K, lo que lo hace util para tutoria automatica o verificacion de calculos en aplicaciones educativas.
- Procesamiento de documentos en chino: su vocabulario de 153k y contexto de 32k lo hacen adecuado para resumen y extraccion de informacion de textos largos en chino.
- Filtrado y clasificacion de contenido sin restricciones de rechazo: la reduccion de rechazos (4/100) permite usarlo en tareas de moderacion o analisis donde el modelo base se negaria a responder.
- Prototipado rapido y experimentacion en investigacion: al ser un modelo de 1B con pesos safetensors, es facil de desplegar en pipelines de investigacion sobre sesgos, alineacion o tecnicas de ablacion.
- Aplicaciones de rol y escritura creativa sin filtros: la eliminacion de comportamientos de rechazo permite generar narrativa y dialogos que el modelo original bloquearia.

## Benchmarks y rendimiento

Resultados del modelo base openPangu-Embedded-1B-V1.1 (la model card no reporta benchmarks propios del derivado Uncensored):

| Evaluacion | Metrica | V1 | V1.1 |
|---|---|---|---|
| MMLU | Acc | 60,72 | 65,08 |
| CMMLU | Acc | 51,99 | 55,65 |
| C-Eval | Acc | 60,98 | 63,02 |
| IF-Eval | Prompt Strict | 56,56 | 55,51 |
| CLUEWSC | Acc | 68,55 | 78,55 |
| GSM8K | Acc | 66,72 | 82,76 |
| MATH-500 | Acc | 52,00 | 81,83 |
| DROP | F1 | 50,31 | 52,82 |
| GPQA-Diamond | Pass@1 | 33,84 | 41,70 |
| MBPP | Pass@1 | 54,09 | 59,31 |
| HumanEval | Pass@1 | 56,71 | 66,66 |

Metricas de la ablacion del derivado:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos | 4/100 | 92/100 |
| Divergencia KL | 0,0161 | 0 (por definicion) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.155 millones de parametros, en fp16 requiere aproximadamente 2,3 GB de pesos, y en cuantizaciones de 8 o 4 bits alrededor de 1,2 GB o 0,6 GB respectivamente (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: el modelo base esta validado para Ascend Atlas 800T A2 (64 GB) y Atlas 200I A2 (OrangePi AIpro); no se especifican GPU NVIDIA en la informacion.
- Cabe en GPU de consumo: por tamano, si, aunque no hay confirmacion oficial para NVIDIA consumer en la informacion proporcionada.
- Opciones de despliegue: transformers (con custom_code), vllm_ascend, MindIE 2.2.T10 sobre Ascend; llama.cpp, Ollama o TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenPangu-1B-Uncensored | 1,15B | 32k | no disponible | Derivado ablacionado de openPangu-Embedded-1B-V1.1 |
| openPangu-Embedded-1B-V1.1 | 1B (sin embedding) | 32k | OpenPangu Model License V1.0 | Modelo base de Huawei, con rechazos |
| Alternativas de ~1B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- La licencia del modelo derivado no esta declarada; el modelo base se rige por la OpenPangu Model License Agreement V1.0, cuyos terminos pueden condicionar el uso comercial del derivado.
- La ablation elimina los rechazos, lo que implica que el modelo puede generar contenido inapropiado, ofensivo o peligroso sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a un modelo de 1B, con GPQA-Diamond de 41,70 Pass@1 en el base.
- Soporte limitado a chino e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- El contexto de 32k puede degradarse en usos muy largos aunque sea nativo.
- La tecnica de ablacion puede alterar sutilmente capacidades no relacionadas con el rechazo; la divergencia KL de 0,0161 sugiere cambios acotados pero no nulos.
- El modelo esta disenado y validado principalmente para Ascend; el soporte en ecosistemas NVIDIA no esta documentado.
- No hay datos de benchmarks del derivado mas alla de la tasa de rechazos y la divergencia KL.

## Enlaces

- Hugging Face: https://huggingface.co/SakitsunaAI/OpenPangu-1B-Uncensored
- Heretic: https://heretic-project.org
- Documentacion CANN: https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/82RC1alpha002/softwareinst/instg/instg_0001.html
- Firmware y drivers Atlas 800T A2: https://www.hiascend.com/hardware/firmware-drivers/community
- MindIE (Huawei): https://support.huawei.com/enterprise/zh/ascend-computing/mindie-pid-261803968/software/266130647
- ModelZoo Ascend (OrangePi AIpro): https://gitee.com/ascend/ModelZoo-PyTorch/blob/master/MindIE/LLM/Pangu/openPangu-Embedded-1B-OrangePi/README.md
- Contacto del modelo base: openPangu@huawei.com
