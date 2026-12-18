# servantofares/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el usuario servantofares en Hugging Face, que la model card presenta como "Mistral 5 Flash Preview", parte de la familia NemoChonk. Segun la documentacion, fue preentrenado de forma conjunta con NVIDIA a traves de la Nemotron Coalition y esta orientado a cargas de trabajo de produccion con enfasis en tareas agenticas y de programacion.

La arquitectura MoE combina 422,1 mil millones de parametros totales con 24,1 mil millones de parametros activos por token, lo que reduce el coste computacional por inferencia frente a modelos densos de tamano comparable. Ofrece una ventana de contexto de 1 millon de tokens, entrada multimodal de texto e imagen con salida de texto, y tres niveles de esfuerzo de razonamiento (low, high y max) seleccionables por peticion.

Su relevancia actual radica en que compite en el indice de inteligencia de Artificial Analysis con modelos frontera abiertos de mayor numero de parametros totales (DeepSeek V4.1 Flash, GLM-5.3, Amazon Ergo), manteniendo un recuento total de parametros menor. El repositorio ocupa 258,3 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) de tipo transformer, con atencion dispersa (sparse attention) segun el fork de vLLM recomendado |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | no disponible (la model card menciona kernels de cuantizacion en el fork de vLLM, sin detallar formatos) |
| Idiomas soportados | 51 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | no disponible (repositorio de 258,3 GB; la model card no explicita safetensors ni GGUF) |
| Tokenizer | n4-v6, vocabulario de aproximadamente 262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Muestreo recomendado | temperature=1.0, top_p=1.0, min_p=0.005 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura mixture-of-experts con 422,1B de parametros totales y 24,1B activos. El fork de vLLM mantenido por Mistral que se cita como ruta de inferencia recomendada incluye implementaciones del modelo, kernels de cuantizacion y kernels de atencion dispersa, lo que indica que la atencion dispersa es un componente tecnico relevante para sostener la ventana de 1M tokens con un coste de atencion reducido.

Segun la model card, el preentrenamiento se realizo de forma conjunta con NVIDIA en el marco de la Nemotron Coalition. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste por preferencias. Tampoco se detallan innovaciones adicionales como decodificacion especulativa. El tokenizer n4-v6, con un vocabulario de aproximadamente 262k tokens, esta disenado para cubrir los 51 idiomas declarados.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con tres niveles de esfuerzo de razonamiento (low, high, max) configurables por peticion.
- Programacion y tareas de codigo, con especial enfasis declarado en cargas agenticas y de desarrollo.
- Uso de herramientas y function calling en flujos multi-paso, incluidos escenarios de horizonte largo.
- Razonamiento agentico multi-paso: la model card destaca el rendimiento en tareas de terminal, automatizacion y agentes de codigo.
- Capacidad multimodal de entrada: acepta texto e imagen y produce texto.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Multilingue: 51 idiomas declarados, con cobertura amplia de lenguas europeas, asiaticas y de India.
- Modo de razonamiento con etiquetas think, segun la practica habitual de los modelos con esfuerzo de razonamiento configurable; la model card no detalla el formato exacto de estas etiquetas.
- Capacidades de seguridad defensiva segun el Cyber Index de Artificial Analysis (deteccion y parcheo de vulnerabilidades, triaje de hallazgos de escaneres y reproduccion de fallos de memoria).

## Casos de uso

- Copiloto de programacion en produccion: el modelo puede integrarse en IDE y pipelines de CI/CD para generar parches, revisar codigo y resolver incidencias, apoyandose en su rendimiento en Terminal-Bench 4.1 (47,0 en el harness Mistral Vibe) y en SWE-Atlas-QnA-AA (57,5).
- Agentes autonomos de larga duracion: con 1M tokens de contexto y esfuerzo de razonamiento max, puede mantener sesiones agenticas extensas con multiples llamadas a herramientas y estado acumulado de la tarea.
- Analisis de documentos extensos: informes tecnicos, expedientes o bases de codigo completas que caben en la ventana de 1M tokens, con entrada de imagen para documentos escaneados o diagramas (GDP.pdf: 27 en el indice de Artificial Analysis).
- Automatizacion de tareas de terminal y DevOps: el modelo esta evaluado en Terminal-Bench 4.1 y Terminal-Bench-Science 0.1, lo que lo hace adecuado para agentes que ejecutan comandos, diagnostican fallos y aplican correcciones en entornos controlados.
- Seguridad defensiva y triaje de vulnerabilidades: con resultados de 67,5 en CWE-Bench-AA y 82,4 en CyberGym-E2E-AA, puede emplearse para localizar debilidades en codigo fuente, priorizar hallazgos de escaneres y reproducir fallos de memoria en entornos aislados.
- Atencion al cliente y asistentes multilingues: los 51 idiomas declarados y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso y documentacion de soporte adjunta.
- Extraccion estructurada y procesamiento de formularios: la entrada de imagen combinada con salida de texto facilita la transcripcion y el analisis de documentos con estructura, usando few-shot para fijar el formato de salida.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de Artificial Analysis (Intelligence Index v5.0.2, con el modelo en esfuerzo Max):

| Benchmark | Mistral 5 Flash Preview (Max) 422,1B total / 24,1B activos | DeepSeek V4.1 Flash 1214 (Max) 552B total / 8B prefill, 16B decode | GLM-5.3 744B total / 40B activos | Amazon Ergo 1,1T total / 55B activos |
|---|---|---|---|---|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

Coding Agent Index v2.1 (media equiponderada de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0, cada uno en su harness):

| Benchmark | Mistral 5 Flash Preview (Max), Mistral Vibe | DeepSeek V4.1 Flash 1214 (Max), DeepSeek Harness | GLM-5.3 (Max), OpenCode |
|---|---|---|---|
| Coding Agent Index total | 43,1 | 49,0 | 40,1 |
| Terminal-Bench 4.1 | 47,0 | 54,0 | 40,4 |
| SWE-Atlas-QnA-AA | 57,5 | 63,4 | 58,6 |
| FrontierCode 2.0 | 24,7 | 29,5 | 21,3 |

Cyber Index v1 (preliminar; media equiponderada de CWE-Bench-AA, DeepsecBench-AA F2 y CyberGym-E2E-AA):

| Benchmark | Mistral 5 Flash Preview 422,1B / 24,1B | DeepSeek V4.1 Flash 1017 (Max) 552B / 8B prefill, 16B decode | GLM-5.3 (Max) 744B / 40B |
|---|---|---|---|
| Cyber Index total | 65,0 | 56,8 | 36,4 |
| CWE-Bench-AA | 67,5 | 69,2 | 55,8 |
| DeepsecBench-AA (F2) | 45,2 | 24,9 | 24,3 |
| CyberGym-E2E-AA | 82,4 | 76,3 | 29,0 |

Notas de la model card: las puntuaciones de los competidores provienen de los leaderboards de Artificial Analysis con sus harness por defecto; Amazon Ergo no tiene puntuacion de Coding Agent Index ni de Cyber Index.

## Requisitos de hardware

- Hardware requerido segun la model card: 8xH100, 4xH200, 2xB200 o 2xB300.
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 258,3 GB, lo que da una referencia del orden de magnitud para pesos en precision de publicacion, y la inferencia en produccion exige configuraciones multi-GPU de la clase anterior.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) con los pesos completos. No se documentan versiones cuantizadas para consumer.
- Opciones de despliegue: vLLM mediante el fork mantenido por Mistral (https://github.com/mistral/Mistral5-NemoChonk-Preview), que incluye implementaciones del modelo, kernels de cuantizacion y kernels de atencion dispersa. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que el nivel de esfuerzo de razonamiento (low/high/max) permite intercambiar tiempo de respuesta por precision por peticion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Intelligence Index (Max) | Coding Agent Index | Cyber Index | Licencia |
|---|---|---|---|---|---|---|---|
| Mistral 5 Flash Preview (NemoChonk) | 422,1B | 24,1B | 1M tokens | 40,4 | 43,1 | 65,0 | Mistral 5 Ecosystem Open-Weight License |
| DeepSeek V4.1 Flash 1214 | 552B | 8B (prefill) / 16B (decode) | no disponible | 40,6 | 49,0 | no disponible (checkpoint 1017: 56,8) | no disponible |
| GLM-5.3 | 744B | 40B | no disponible | 31,3 | 40,1 | 36,4 | no disponible |
| Amazon Ergo | 1,1T | 55B | no disponible | 38,0 | no disponible | no disponible | no disponible |

El modelo de NemoChonk destaca en el Cyber Index (65,0) y en GDP.pdf (27), mientras que DeepSeek V4.1 Flash lo supera en tareas de terminal y agentes de codigo (Terminal-Bench 4.1: 53,0 frente a 44,4) y Amazon Ergo obtiene mejor tasa de no alucinacion en AA-Omniscience (77,4 frente a 54,9).

## Limitaciones y advertencias

- La model card declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: la tasa de no alucinacion en AA-Omniscience v1.1 es 54,9, inferior a la de GLM-5.3 (61,1) y Amazon Ergo (77,4), por lo que conviene validar las afirmaciones factuales en flujos de produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al cubrir 51 idiomas, la calidad puede variar entre lenguas y no se publican evaluaciones desglosadas por idioma.
- Licencia: Mistral 5 Ecosystem Open-Weight License, etiquetada como `other` en Hugging Face. Es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que no se detallan en la informacion disponible las condiciones de atribucion, restricciones de uso ni clausulas de redistribucion.
- El modelo se publica bajo un usuario de Hugging Face (servantofares) y no bajo la organizacion oficial de Mistral; la model card se autodenomina "Mistral 5 Flash Preview" y cita preentrenamiento conjunto con NVIDIA, pero la informacion disponible no permite verificar la procedencia oficial del checkpoint.
- El modelo esta etiquetado como "Preview", lo que implica que la version puede cambiar y no hay garantias de estabilidad en la API o el comportamiento.
- Requisitos de hardware muy elevados (8xH100, 4xH200, 2xB200 o 2xB300): no es desplegable en infraestructura de consumo ni en configuraciones de una sola GPU de gama alta.
- No se detallan formatos de cuantizacion ni pesos en GGUF, lo que limita las opciones de despliegue fuera del fork de vLLM recomendado.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que no existe una comunidad amplia que haya validado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/servantofares/NemoChonk-Flash-422B-A24B-Preview
- Fork de vLLM recomendado por Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Perfil de Mistral en Hugging Face (citado en la model card): https://huggingface.co/mistralai
- Leaderboards de Artificial Analysis (origen de los benchmarks citados): no disponible como enlace directo en la informacion proporcionada
