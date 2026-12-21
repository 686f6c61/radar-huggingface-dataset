# prithivMLmods/microsoft-Sico-GUI-2B-GGUF

## Resumen
microsoft-Sico-GUI-2B es un agente multimodal de interfaz grafica para Android desarrollado por Microsoft Sico, publicado el 4 de diciembre de 2026. Se trata de un modelo de 2.000 millones de parametros (1.942.653.248 segun los metadatos del Hub) afinado a partir de Qwen/Qwen3.5-2B, especializado en computer-use: observa una captura de pantalla del telefono, una tarea en lenguaje natural y los resumenes de pasos previos, y emite un bloque de razonamiento, un resumen de paso y una accion XML estructurada de tipo `<tool_call>` (click, type, scroll, navigate, answer) normalizada a una rejilla de coordenadas `[0, 1000]`.

El modelo se entreno mediante siete rondas de Data-Model Co-Evolution, con LoRA de rango 16 (alfa 32) sobre todas las capas lineales del modelo de lenguaje y con el codificador de vision y el proyector congelados. La ronda final utilizo 153.048 ejemplos (140.413 de trayectorias de emulador y 12.635 de capacidades de interfaz del State Machine Graph) acumulados en unas 3,2 jornadas sobre 8 GPU NVIDIA H20. Su relevancia radica en que eleva la tasa de exito en AndroidWorld de 12,1% (base Qwen3.5-2B) a 41,1%, y forma parte de una familia con hermanos de 0,8B (29,0%), 4B (54,3%) y 9B (61,5%).

Esta ficha concreta corresponde a la distribucion GGUF de prithivMLmods, que anade cuantizaciones con matriz de importancia (imatrix) y soporte de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos, sin necesidad de un modelo borrador separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + codificador de vision y proyector), base Qwen/Qwen3.5-2B; afinado con LoRA rango 16 (alfa 32) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L y siguientes variantes Q_K listadas en el repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (con extension MTP para decodificacion especulativa); el modelo base esta en Transformers |

## Arquitectura y entrenamiento
Sico-GUI-2B parte de Qwen/Qwen3.5-2B y conserva su pila multimodal: un codificador de vision y un proyector congelados durante el ajuste, y un modelo de lenguaje ajustado con LoRA de rango 16 y alfa 32 en todas las capas lineales. El entrenamiento se estructuro en siete rondas de Data-Model Co-Evolution; la ronda final combino 140.413 ejemplos de trayectorias de emulador con 12.635 ejemplos de capacidades de interfaz derivados del State Machine Graph (SMG), lo que suma 153.048 ejemplos procesados en aproximadamente 3,2 dias sobre 8 GPU NVIDIA H20.

La innovacion tecnica principal de esta distribucion GGUF es el soporte de Multi-Token Prediction (MTP) combinado con cuantizacion por matriz de importancia (imatrix). Los ficheros MTP incrustan cabezas de prediccion adicionales en la arquitectura del modelo, de modo que una sola pasada hacia delante predice varios tokens futuros y acelera la inferencia local mediante decodificacion especulativa sin requerir un modelo borrador externo. El modelo emite, en cada paso, un bloque de razonamiento, un resumen de paso y una llamada a herramienta XML con coordenadas normalizadas en el rango `[0, 1000]`.

## Capacidades
- Generacion de texto multimodal: procesa imagen (captura de pantalla) y texto (tarea e historial de pasos) para producir acciones.
- Razonamiento explicito por paso: bloque de razonamiento y resumen de paso antes de la accion.
- Llamada a herramientas estructurada: emite `<tool_call>` en XML con acciones `click`, `type`, `scroll`, `navigate` y `answer`.
- Normalizacion de coordenadas a rejilla `[0, 1000]` para localizacion de elementos de interfaz.
- Agente multi-paso: mantiene el estado de la tarea a traves de resumenes de pasos previos con hasta 262.144 tokens de contexto.
- Computer-use en Android: interaccion con interfaces moviles mediante emulador.
- Decodificacion especulativa integrada via MTP en los ficheros GGUF.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso
- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de interfaz en un emulador emitiendo clicks, escritura y navegacion normalizados, y usarse como oraculo de regresion frente a trayectorias grabadas.
- Agente de asistencia en dispositivo movil: dado un objetivo en lenguaje natural y capturas sucesivas, el modelo planifica y ejecuta la secuencia de acciones; su contexto de 262.144 tokens permite mantener tareas largas con historial de pasos.
- Generacion de trayectorias sinteticas para entrenamiento: al operar sobre el emulador produce datos etiquetados (captura, accion, resumen) utiles para ampliar conjuntos de datos de agentes GUI.
- Evaluacion de interfaces en CI: integrado en un pipeline que arranca un emulador, el modelo ejecuta tareas definidas y se compara la tasa de exito con la linea base, como en el protocolo AndroidWorld de 116 tareas.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones IQ2 e IQ3 (entre 848 MB y 1,1 GB) permiten ejecutar el agente en hardware modesto con llama.cpp u Ollama.
- Inferencia local acelerada: los ficheros MTP con decodificacion especulativa reducen la latencia por paso en estaciones de trabajo sin GPU de datacenter, algo critico en bucles de agente donde cada paso requiere una pasada de vision.
- Investigacion en computer-use: el modelo, su harness y la plantilla de system prompt son abiertos bajo MIT, lo que facilita reproducir y extender los experimentos de Data-Model Co-Evolution.

## Benchmarks y rendimiento

| Modelo | Parametros | AndroidWorld (116 tareas, media de 3 ejecuciones) |
|---|---|---|
| Qwen3.5-2B (base) | 2B | 12,1% |
| Sico-GUI-0.8B | 0,8B | 29,0% |
| Sico-GUI-2B | 2B | 41,1% |
| Sico-GUI-4B | 4B | 54,3% |
| Sico-GUI-9B | 9B | 61,5% |

La mejora de Sico-GUI-2B sobre su base es de +29,0 puntos porcentuales, la mayor ganancia de la familia. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4 GB con pesos BF16 (fichero de 3,9 GB) mas la memoria del codificador de vision y la cache KV; entre 0,85 GB y 1,3 GB con cuantizaciones IQ2/IQ3/IQ4, a lo que hay que sumar la memoria de la imagen y la cache KV.
- GPU recomendadas: NVIDIA H20 (usadas en el entrenamiento), A100 y H100 para evaluacion a gran escala; cualquier GPU consumer con 6-8 GB o mas para BF16.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB (RTX 3060, RTX 4060, RTX 4070) usando cuantizaciones Q4/IQ4; las variantes IQ2/IQ3 pueden ejecutarse incluso en equipos con 2-4 GB de VRAM o en CPU.
- Opciones de despliegue: llama.cpp y llama-cli (etiquetas del repositorio), Ollama, text-generation-inference, vLLM (version 0.24.0 documentada para el modelo base) y Transformers.
- Latencia y throughput: no disponible; el repositorio indica que los ficheros MTP aceleran la inferencia local mediante decodificacion especulativa, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B (esta ficha, GGUF) | 2B | 262.144 | 41,1% | MIT | GGUF en Hugging Face (prithivMLmods) |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0% | MIT | familia Sico-GUI de Microsoft |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | familia Sico-GUI de Microsoft |
| Sico-GUI-9B | 9B | no disponible | 61,5% | MIT | familia Sico-GUI de Microsoft |
| Qwen3.5-2B (base) | 2B | no disponible | 12,1% | no disponible en la informacion proporcionada | Hugging Face (Qwen) |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre trayectorias de emulador Android, el comportamiento puede estar sesgado hacia las aplicaciones y flujos presentes en esos datos.
- Riesgo de alucinacion: el modelo emite razonamiento y acciones estructuradas; en tareas fuera de la distribucion de entrenamiento puede generar acciones plausibles pero incorrectas (coordenadas o tipos de accion invalidos).
- Limitaciones de contexto e idioma: el contexto es amplio (262.144 tokens), pero el soporte linguistico se limita al ingles; las tareas en otros idiomas no estan garantizadas.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificacion con atribucion; el modelo base Qwen3.5-2B y el harness Sico-GUI tienen sus propias condiciones que deben verificarse.
- Caveats para produccion: las cuantizaciones IQ2 e IQ3 introducen perdida de calidad notable (el propio repositorio lo advierte), por lo que para agentes en produccion se recomienda IQ4_NL, IQ4_XS o BF16; los ficheros MTP requieren un runtime de llama.cpp compatible con la extension MTP; el despliegue con vLLM se documento para la version 0.24.0 del modelo base, no necesariamente para estos GGUF.

## Enlaces
- Repositorio GGUF: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Fichero BF16: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF/blob/main/microsoft-Sico-GUI-2B.BF16.gguf
- Fichero IQ4_NL (recomendado): https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF/blob/main/microsoft-Sico-GUI-2B.IQ4_NL.gguf
- Fichero IQ4_XS (recomendado): https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF/blob/main/microsoft-Sico-GUI-2B.IQ4_XS.gguf
- Fichero IQ2_M: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF/blob/main/microsoft-Sico-GUI-2B.IQ2_M.gguf
- Fichero Q3_K_L: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF/blob/main/microsoft-Sico-GUI-2B.Q3_K_L.gguf
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
