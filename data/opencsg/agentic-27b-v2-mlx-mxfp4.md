# opencsg/Agentic-27B-V2-MLX-MXFP4

## Resumen

OpenCSG Agentic-27B-V2-MLX-MXFP4 es una cuantizacion en formato MLX MXFP4 de 4 bits del modelo Agentic-27B-V2 de OpenCSG, un modelo de lenguaje orientado a tareas de agente, uso de herramientas y function calling. El modelo base cuenta con 27.356.728.560 parametros y esta disenado para ejecutar flujos de trabajo multi-paso en los que el modelo lee resultados de herramientas (archivos locales, correo, consultas a bases de datos, repositorios de codigo, respuestas de APIs internas) y decide la siguiente accion. Esta version concreta esta pensada para Apple Silicon (M1-M5) y se ejecuta con mlx-lm, mlx-vlm o LM Studio.

La relevancia de esta variante es practica: el modelo original en BF16 requiere al menos una GPU de 80 GB, mientras que esta cuantizacion ocupa 15,2 GB de pesos y estima 17 GB de VRAM con contexto de 32K y 23 GB con 128K. Segun la model card, el objetivo del proceso de cuantizacion es preservar la fidelidad en los puntos de decision del agente, no solo la perplejidad, ya que un error de milesimas por paso se acumula a lo largo de decenas o cientos de llamadas a herramientas.

El modelo soporta modalidad image-text-to-text (pipeline declarado), lo que amplia su uso a tareas que combinan capturas de pantalla o imagenes con razonamiento agentico. Los idiomas declarados son chino (zh) e ingles (en); no se declara soporte de castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como qwen3_5; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (referencia de la model card); hasta 262.144 en despliegues con VRAM suficiente; 128K como opcion documentada |
| Tipos de cuantizacion | MLX MXFP4 (4 bits) en este repo; la familia incluye FP8, INT8, NVFP4, W4A16, W4AFP8, EXL3 (3.0 y 2.5 bpw) y GGUF (Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) |
| Idiomas soportados | zh, en |
| Licencia | opencsg-model-and-dataset-license (licencia propia, no estandar OSI) |
| Formato de pesos | safetensors (MLX), 4-bit |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, posible uso de Mixture of Experts, numero de tokens de entrenamiento ni composicion del dataset). La etiqueta qwen3_5 en los tags sugiere una base derivada de la familia Qwen, pero no se confirma en la model card. Tampoco se documentan fases de RLHF, DPO u otras etapas de alineamiento.

Lo que si se describe con detalle es el proceso de cuantizacion de esta version. OpenCSG publica 14 repositorios y 21 builds que cubren NVIDIA (Ampere, Hopper, Blackwell, RTX 30/40/50), Huawei Ascend (Atlas A2/A3, 910B y 910C), Apple Silicon (M1-M5) y el ecosistema llama.cpp (Ollama, LM Studio, CPU y GPUs AMD/Intel). La calibracion y la validacion se han disenado especificamente para tareas agenticas: se mide la coincidencia top-1 de las acciones del modelo cuantizado frente al BF16 en puntos de decision clave, no solo la perplejidad. La model card reporta una fidelidad top-1 del 97,5 % para FP8 y del 99,3 % para Q8_0, y afirma que la version W4A16 iguala aproximadamente al BF16 en AutomationBench y SWE-bench Pro. Para esta variante MLX MXFP4 no se publica una cifra de fidelidad especifica.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a agentes.
- Uso de herramientas y function calling (tags tool-use y function-calling; el ejemplo de despliegue con vLLM usa `--enable-auto-tool-choice` y `--tool-call-parser qwen3_xml`).
- Ejecucion de tareas agenticas prolongadas: la model card cita unas 40 llamadas a herramientas y unos 400.000 tokens leidos por tarea en AutomationBench, y unos 35.000 tokens generados por tarea en SWE-bench Pro.
- Razonamiento con modo thinking (el despliegue con vLLM emplea `--reasoning-parser qwen3`).
- Modalidad image-text-to-text segun el pipeline declarado, lo que permite entrada de imagenes junto con texto.
- Decodificacion especulativa mediante MTP (multi-token prediction) con 3 tokens especulativos, segun el ejemplo de vLLM de la model card.
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Agentes de codigo en local: el modelo puede resolver tareas de tipo SWE-bench Pro (edicion de repositorios, generacion de parches) ejecutandose en un Mac con Apple Silicon gracias a los 15,2 GB de pesos en MXFP4, sin enviar el codigo a servicios externos.
- Automatizacion de flujos con herramientas internas: con unas 40 llamadas a herramientas por tarea y contexto de 32K a 128K, encaja en agentes que consultan bases de datos, APIs internas o sistemas de ticketing y encadenan decisiones.
- Asistentes de escritorio con acceso a archivos y correo: al ejecutarse en local con mlx-lm o LM Studio, los resultados de herramientas (documentos, correos) no salen del dispositivo, lo que satisface requisitos de privacidad.
- Atencion al cliente con agentes que consultan sistemas de backoffice: el soporte de function calling y el contexto largo permiten mantener conversaciones multi-turno con historial y llamadas a APIs de pedidos o cuentas.
- Procesamiento de capturas de pantalla y documentos escaneados: la modalidad image-text-to-text permite extraer informacion de imagenes y actuar sobre ella en un pipeline agentico (por ejemplo, rellenar formularios o verificar estados).
- Prototipado y evaluacion de agentes en estaciones de trabajo: con `select_quant.py` y el servidor compatible con OpenAI en el puerto 8000, un equipo puede levantar un endpoint local para probar prompts, herramientas y trazas antes de desplegar en produccion.
- Despliegue en entornos con GPU de gama media: las variantes GGUF (Q4_K_M, IQ4_XS) caben en tarjetas de 16-24 GB, lo que permite usar el mismo modelo en un RTX 4090 o en un portatil con GPU discreta.

## Benchmarks y rendimiento

La model card menciona AutomationBench y SWE-bench Pro como referencias de evaluacion, pero no incluye cifras numericas de resultados para este modelo en la informacion proporcionada. Tampoco se publican resultados de MMLU, HumanEval o GSM8K.

| Benchmark | Resultado |
|---|---|
| AutomationBench | no disponible (citado como criterio de validacion, sin cifra) |
| SWE-bench Pro | no disponible (citado como criterio de validacion, sin cifra) |
| MMLU / HumanEval / GSM8K | no disponible |

Datos de fidelidad de cuantizacion reportados por la model card (no son benchmarks de capacidad, sino de coincidencia con el modelo original):

| Formato | Coincidencia top-1 |
|---|---|
| FP8 | 97,5 % |
| Q8_0 | 99,3 % |
| W4A16 | aproximadamente igual a BF16 en AutomationBench y SWE-bench Pro |
| MLX MXFP4 (este repo) | no disponible |

## Requisitos de hardware

- VRAM estimada para esta variante MLX MXFP4: 17 GB con contexto de 32K y 23 GB con 128K, segun la model card.
- Hardware objetivo: Apple Silicon M1-M5 (memoria unificada). No esta pensada para GPUs NVIDIA o Ascend; para esas plataformas existen otras variantes de la familia (FP8, INT8, NVFP4, W4A16, GGUF).
- Cabe en Mac con 24 GB o mas de memoria unificada para 32K de contexto; para 128K se recomienda 32 GB o mas.
- Motores de inferencia: mlx-lm, mlx-vlm y LM Studio. El resto de la familia soporta vLLM (con decodificacion especulativa MTP), llama.cpp, Ollama, ExLlamaV3/TabbyAPI y vLLM-Ascend.
- Para el modelo base en BF16 se necesita al menos una GPU de 80 GB; las variantes GGUF de la familia bajan hasta 10,8 GB (IQ2_M) y las EXL3 hasta 12,0 GB (2,5 bpw).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de sus alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Cuantizacion de esta ficha | Licencia | Plataforma |
|---|---|---|---|---|---|
| OpenCSG Agentic-27B-V2-MLX-MXFP4 | 27,36 B | 32K-262K | MXFP4 4-bit (15,2 GB) | opencsg-model-and-dataset-license | Apple Silicon (MLX) |
| OpenCSG Agentic-27B-V2 (base) | 27,36 B | 32K-262K | BF16 | opencsg-model-and-dataset-license | GPU de 80 GB |
| Otras variantes de la familia (GGUF, EXL3, FP8, W4A16) | 27,36 B | 32K-128K | 2-8 bits | opencsg-model-and-dataset-license | NVIDIA, Ascend, CPU, AMD/Intel |

No se han identificado en la informacion disponible modelos de terceros directamente comparables en parametros, contexto y orientacion agentica con datos verificables.

## Limitaciones y advertencias

- La licencia es propia (opencsg-model-and-dataset-license), no una licencia de codigo abierto estandar; el uso comercial requiere revisar el acuerdo y, segun la model card, contactar con OpenCSG para autorizacion comercial.
- Solo se declaran chino e ingles; no hay soporte declarado de castellano, lo que limita su uso en produccion en espanol.
- No se publican resultados de benchmarks de capacidad para el modelo base ni para esta cuantizacion, por lo que la calidad real en tareas concretas debe validarse con evaluaciones propias.
- La cuantizacion a 4 bits introduce degradacion respecto al BF16; aunque la familia reporta buena fidelidad en tareas agenticas, esta variante MLX MXFP4 no tiene cifra de fidelidad publicada.
- Riesgo de alucinacion y de errores en la seleccion de herramientas o parametros: en tareas agenticas un fallo en un paso invalida el resto de la cadena, y la model card ilustra que con un 99,5 % de acierto por paso la probabilidad de acertar 100 pasos seguidos baja al 60,6 %.
- El contexto efectivo depende de la memoria disponible; con 128K o 262K el consumo crece y puede provocar intercambio a disco en equipos con poca memoria unificada.
- Esta variante esta atada al ecosistema MLX y a Apple Silicon; no es portable a CUDA sin usar otra build de la familia.
- No se documentan sesgos conocidos ni datos de composicion del entrenamiento, lo que impide evaluar riesgos especificos por dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-MLX-MXFP4
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos de OpenCSG en Hugging Face: https://huggingface.co/opencsg
- Acuerdo de licencia: https://huggingface.co/opencsg/Agentic-27B-V2-MLX-MXFP4/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: mailto:lorraineg@opencsg.com
- Coleccion de la familia en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion en OpenCSG: https://opencsg.com/collections/599
- Sitio de OpenCSG: https://opencsg.com/
- Organizacion OpenCSG en GitHub: https://github.com/OpenCSGs
