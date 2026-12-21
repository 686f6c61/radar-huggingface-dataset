# prithivMLmods/microsoft-Sico-GUI-0.8B-GGUF

## Resumen

Sico-GUI-0.8B es un agente multimodal de interfaz grafica para Android desarrollado por Microsoft Sico, publicado el 4 de diciembre de 2026. Se trata de un modelo de 0,8B parametros obtenido mediante ajuste fino de Qwen/Qwen3.5-0.8B a lo largo de siete rondas de "Data-Model Co-Evolution", con el objetivo de operar telefonos Android observando capturas de pantalla y emitiendo acciones estructuradas. La version aqui descrita es una conversion a GGUF realizada por prithivMLmods con cuantizaciones de 2 a 16 bits y soporte de Multi-Token Prediction (MTP) para decodificacion especulativa local.

El modelo resuelve el problema de la automatizacion de tareas en dispositivos moviles mediante un bucle de razonamiento visual: recibe la captura actual, la tarea en lenguaje natural y resumenes de pasos previos, y produce un bloque de razonamiento, un resumen de paso y una llamada a herramienta XML con acciones como click, type, scroll, navigate o answer, normalizadas sobre una rejilla de coordenadas [0, 1000]. Su relevancia radica en que alcanza un 29,0% de exito en AndroidWorld con solo 0,8B parametros, dentro de una familia escalonada (0.8B, 2B, 4B y 9B) que llega al 61,5% con el modelo de 9B.

La ventana de contexto es de 262.144 tokens, lo que permite mantener historiales largos de interaccion con la pantalla. La distribucion es MIT, acompanada del harness y la plantilla de prompt de sistema de Sico-GUI, y el despliegue previsto es mediante vLLM (version 0.24.0) y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen/Qwen3.5-0.8B, con encoder de vision y proyector congelados durante el ajuste fino |
| Parametros totales | 772.845.888 (~0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L (y otras variantes en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (con cabeceras MTP para decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de ~0,8B parametros, y se ajusta mediante LoRA de rango 16 (alpha=32) con el encoder de vision y el proyector congelados. El entrenamiento se realizo en siete rondas de Data-Model Co-Evolution; la ronda final empleo 149.400 ejemplos, compuestos por 130.718 trayectorias de emulador y 18.682 ejemplos de capacidades de UI generados con State Machine Graph (SMG). El computo total fue de aproximadamente 1,5 dias sobre 8 GPU NVIDIA H20.

La innovacion tecnica destacable es la integracion de Multi-Token Prediction (MTP) en los propios pesos GGUF: en lugar de requerir un modelo borrador separado para decodificacion especulativa, el archivo incluye cabeceras adicionales que predicen varios tokens futuros en una sola pasada. Esto acelera la inferencia local en llama.cpp y llama-cli sin necesidad de gestionar un draft model externo. Las cuantizaciones IQ emplean calibracion por matriz de importancia (imatrix) para preservar mejor la calidad en regimenes de baja precision.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension de la tarea en lenguaje natural.
- Generacion de un bloque de razonamiento y un resumen de paso antes de la accion, lo que facilita la trazabilidad del agente.
- Emision de llamadas a herramienta estructuradas en XML con acciones click, type, scroll, navigate y answer, con coordenadas normalizadas en [0, 1000].
- Razonamiento multi-paso con memoria de pasos previos dentro de una ventana de 262.144 tokens.
- Soporte de decodificacion especulativa nativa via MTP en los GGUF.
- Capacidad conversacional y de generacion de texto en ingles.
- Integracion con ecosistema llama.cpp (llama-cli, llama-cpp) y con vLLM 0.24.0 y Transformers.
- No se documentan capacidades de audio ni de otro tipo de modalidad distinta a imagen y texto.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba sobre un emulador leyendo la captura en cada paso y emitiendo clicks y entradas de texto, reduciendo la necesidad de scripts fragiles basados en IDs de vista.
- Agente de asistencia en dispositivo para tareas cotidianas: un asistente que recibe "reserva una mesa en la app X" y descompone la tarea en navegacion, scroll y pulsaciones, apoyandose en la ventana de 262.144 tokens para recordar el estado de la conversacion.
- RPA movil de bajo coste: gracias a las cuantizaciones IQ2/IQ3 de ~375-470 MB, el modelo puede ejecutarse en dispositivos con RAM limitada o en servidores modestos para automatizar tareas repetitivas de back-office sobre apps Android.
- Evaluacion y benchmarking de agentes GUI: sirve como linea base ligera en AndroidWorld (29,0% de exito) para comparar tecnicas de prompting, harness o entrenamiento sin necesidad de GPU de gran formato.
- Prototipado de agentes computer-use en investigacion: al ser MIT y estar disponible en GGUF, permite experimentar con bucles de razonamiento visual y tool calling en entornos academicos con recursos reducidos.
- Generacion de datos sinteticos de trayectorias: el modelo puede anotar o completar pasos de interaccion sobre capturas para construir datasets de entrenamiento de agentes moviles de mayor tamano.
- Despliegue en produccion con vLLM: para servicios que requieran atender varias sesiones concurrentes de agentes GUI, vLLM 0.24.0 ofrece batching continuo y aprovecha el contexto largo del modelo.

## Benchmarks y rendimiento

| Modelo | AndroidWorld (116 tareas, media de 3 ejecuciones) |
|---|---|
| Qwen3.5-0.8B (base) | 12,4% |
| Sico-GUI-0.8B | 29,0% (+16,7 puntos) |
| Sico-GUI-2B | 41,1% |
| Sico-GUI-4B | 54,3% |
| Sico-GUI-9B | 61,5% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites generales, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,4 GB (IQ2_XXS, 375 MB de pesos) y ~1,6 GB (BF16, 1,56 GB de pesos), mas el overhead de contexto y del encoder de vision.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para las cuantizaciones de 2 a 4 bits; para BF16 se recomienda al menos 4-6 GB. En servidor, A100, H100 o H20 permiten servir varias sesiones concurrentes con vLLM.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs integradas con suficiente RAM compartida para cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp), vLLM 0.24.0, Transformers y text-generation-inference segun las etiquetas del repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El soporte MTP deberia reducir la latencia frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B | 0,8B | 262.144 | 29,0% | MIT | GGUF y pesos base en HF |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | familia Sico-GUI |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | familia Sico-GUI |
| Sico-GUI-9B | 9B | no disponible | 61,5% | MIT | familia Sico-GUI |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 12,4% | no disponible en la informacion | HF |

La comparativa natural es con los hermanos mayores de la propia familia Sico-GUI, que ofrecen mayor tasa de exito a cambio de mas recursos. Frente al modelo base Qwen3.5-0.8B, la ganancia de 16,7 puntos en AndroidWorld justifica el ajuste fino. No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado sobre trayectorias de emulador Android y datos SMG, puede heredar sesgos de esas interfaces y tareas.
- Riesgo de alucinacion: como modelo de 0,8B, la probabilidad de emitir acciones o coordenadas incorrectas es alta; el 29,0% de exito en AndroidWorld implica que aproximadamente 7 de cada 10 tareas fallan.
- Limitaciones de contexto o idioma: solo soporta ingles; el contexto de 262.144 tokens es amplio, pero las cuantizaciones de 2 bits pueden degradar la fidelidad en tareas de razonamiento largo.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y del harness Sico-GUI.
- Caveats para produccion: el modelo esta especializado en GUI Android y no es un asistente general; requiere el prompt de sistema y el harness de Sico-GUI para funcionar correctamente. Las cuantizaciones IQ2_XXS e IQ2_XS tienen perdida de calidad notable segun la propia model card. El repo ocupa 17,5 GB por incluir multiples cuantizaciones, aunque cada archivo individual es pequeno.
- El modelo se publico en diciembre de 2026 y la version GGUF tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-0.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo de partida: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Archivo BF16: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-0.8B-GGUF/blob/main/microsoft-Sico-GUI-0.8B.BF16.gguf
- Archivo IQ4_XS (recomendado): https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-0.8B-GGUF/blob/main/microsoft-Sico-GUI-0.8B.IQ4_XS.gguf
- Archivo IQ4_NL (recomendado): https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-0.8B-GGUF/blob/main/microsoft-Sico-GUI-0.8B.IQ4_NL.gguf
