# opencsg/Agentic-27B-V2-W4A16

## Resumen

OpenCSG Agentic-27B-V2-W4A16 es la variante cuantizada a INT4 (W4A16) del modelo Agentic-27B-V2, desarrollado por OpenCSG, una iniciativa china de código abierto fundada en 2023 centrada en infraestructura y modelos para el ecosistema de LLM. El modelo está especializado en flujos agénticos: uso de herramientas, function calling y razonamiento multi-paso, con soporte declarado de entrada imagen-texto (pipeline image-text-to-text). Esta variante concreta aplica cuantización de pesos GPTQ de 4 bits con grupos de 128 y activaciones en 16 bits, reduciendo el peso del repositorio a 19,5 GB frente a los aproximadamente 62 GB del modelo base en BF16.

La relevancia de esta versión reside en el argumento que plantea el autor: los modelos agénticos leen salidas de herramientas (ficheros locales, correos, consultas a bases de datos, respuestas de APIs internas) que a menudo no pueden salir de la máquina o de la red corporativa, por lo que la despliegue local resulta determinante. La cuantización permite ejecutar un modelo de 27.781.427.952 parámetros en GPUs de 16-32 GB, con una tasa de coincidencia top-1 del 96,4% respecto a BF16 según la model card.

El modelo declara una ventana de contexto de hasta 262.144 tokens cuando la VRAM lo permite, soporta decodificación especulativa mediante MTP (multi-token prediction) y se distribuye con una licencia propia de OpenCSG que requiere autorización comercial específica. Los idiomas declarados son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5 segun tags; sin detalle de capas en la informacion disponible) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (sujeto a VRAM; 32K con 25 GB, 128K con 32 GB) |
| Tipos de cuantizacion | W4A16 (INT4 pesos GPTQ, group 128, activaciones 16 bits); la familia incluye FP8, INT8, NVFP4, W4AFP8, EXL3 2.5/3.0 bpw y GGUF Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M |
| Idiomas soportados | zh, en |
| Licencia | opencsg-model-and-dataset-license (licencia propia, uso comercial con autorizacion) |
| Formato de pesos | safetensors (compressed-tensors); la familia incluye GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni la composicion del dataset de entrenamiento. Los tags indican la familia `qwen3_5` y el pipeline `image-text-to-text`, lo que sugiere una arquitectura transformer multimodal con torre de vision, aunque no se especifica el numero de capas, dimensiones ocultas ni el numero de tokens de preentrenamiento. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento.

La innovacion tecnica destacable de esta variante es el pipeline de cuantizacion: pesos INT4 con GPTQ y group size 128 sobre activaciones de 16 bits, compatible con vLLM y SGLang en GPUs NVIDIA Ampere o superiores. La model card reporta una coincidencia top-1 del 96,4% frente a BF16 y sostiene que el rendimiento en AutomationBench y SWE-bench Pro es aproximadamente equivalente al del modelo sin cuantizar. Ademas, el autor publica un script `select_quant.py` que detecta el hardware y recomienda la variante adecuada, y la configuracion de despliegue de vLLM incluye decodificacion especulativa con MTP (`num_speculative_tokens: 3`) y parsers especificos para razonamiento y tool calling (`qwen3`, `qwen3_xml`).

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento agéntico multi-paso: la model card cita tareas que requieren decenas de llamadas a herramientas por problema (unas 40 en AutomationBench, con unos 400.000 tokens leidos acumulados).
- Tool calling y function calling nativos, con parser dedicado en vLLM (`qwen3_xml`) y soporte de `--enable-auto-tool-choice`.
- Modo de razonamiento con etiquetas think, gestionado por el `reasoning-parser qwen3` de vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la model card no detalla tareas de vision concretas.
- Generacion y edicion de codigo en contextos de repositorio (mencion explicita a SWE-bench Pro).
- Capacidad de operar con contexto largo de hasta 262.144 tokens cuando la VRAM lo permite.

## Casos de uso

- Agentes de automatizacion de oficina: el modelo puede encadenar decenas de llamadas a herramientas sobre correo, calendario y ficheros locales; su ventana de contexto larga permite mantener el estado de la tarea a lo largo de toda la sesion sin truncar las salidas de las herramientas.
- Asistentes de codigo sobre repositorios privados: con 128K de contexto y soporte de tool calling, puede leer ficheros, ejecutar busquedas y proponer parches dentro de un pipeline de CI/CD, manteniendo el codigo fuente en la red corporativa.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante W4A16 ocupa 25 GB con 32K de contexto, por lo que cabe en una RTX 4090 de 24 GB ajustando la ventana o en GPUs de 32 GB, lo que habilita prototipos agénticos sin infraestructura de datacenter.
- Atencion al cliente con acceso a sistemas internos: el modelo puede invocar APIs de consulta de pedidos o cuentas y razonar sobre las respuestas, con la ventaja de que los datos del cliente no abandonan la infraestructura propia.
- Procesamiento de documentos con imagen y texto: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, formularios escaneados o diagramas y continuar el flujo con llamadas a herramientas.
- Investigacion sobre cuantizacion y agentes: el ecosistema de 21 builds del mismo modelo permite comparar la degradacion de tareas agénticas entre precisiones (de IQ2_M a BF16), util para estudiar como se acumulan los errores en cadenas largas de decisiones.
- Automatizacion de back-office en entornos con hardware heterogeneo: la disponibilidad de builds para Ascend 910B/910C, Apple Silicon y CPU permite desplegar el mismo modelo en flotas mixtas sin reentrenar.

## Benchmarks y rendimiento

La model card no publica cifras absolutas de MMLU, HumanEval, GSM8K ni similares. Solo reporta metricas relativas de fidelidad de cuantizacion y menciona que el rendimiento en AutomationBench y SWE-bench Pro es aproximadamente igual al de BF16.

| Metrica | Valor |
|---|---|
| Coincidencia top-1 W4A16 vs BF16 | 96,4% |
| Coincidencia top-1 FP8 vs BF16 | 97,5% |
| Coincidencia top-1 Q8_0 vs BF16 | 99,3% |
| Coincidencia top-1 EXL3 3.0 bpw | 95,9% |
| Coincidencia top-1 EXL3 2.5 bpw | 93,8% |
| Coincidencia top-1 GGUF Q5_K_M | 98,4% |
| Coincidencia top-1 GGUF Q4_K_M | 97,3% |
| Coincidencia top-1 GGUF IQ4_XS | 97,0% |
| Coincidencia top-1 GGUF Q3_K_M | 94,5% |
| Coincidencia top-1 GGUF IQ3_XXS | 93,0% |
| Coincidencia top-1 GGUF IQ2_M | 90,3% |
| AutomationBench (V2, BF16) | no disponible el valor absoluto; ~40 llamadas a herramientas y ~400.000 tokens leidos por problema |
| SWE-bench Pro (V2, BF16) | no disponible el valor absoluto; ~35.000 tokens generados por problema |

No se han publicado resultados absolutos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para esta variante W4A16: 25 GB con contexto de 32K y 32 GB con contexto de 128K.
- GPUs recomendadas: NVIDIA Ampere o superiores para vLLM/SGLang; la familia completa cubre A100, H100, Blackwell, L40S, H20 y Ascend 910B/910C.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con ventana reducida o en GPUs de 32 GB; las variantes GGUF IQ2_M (10,8 GB de pesos, ~13,1 GB de VRAM) y EXL3 2.5 bpw (12 GB de pesos, ~14,2 GB) amplian el rango a equipos de 16 GB.
- Opciones de despliegue: vLLM y SGLang para W4A16; llama.cpp, Ollama y LM Studio para los builds GGUF; ExLlamaV3/TabbyAPI para EXL3; vLLM-Ascend para hardware Huawei.
- Aceleracion: decodificacion especulativa MTP con 3 tokens especulativos configurable en vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de sus competidores en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| OpenCSG Agentic-27B-V2-W4A16 | 27,8B | hasta 262.144 | W4A16, FP8, GGUF, EXL3 | opencsg-model-and-dataset-license | Enfoque agéntico, multimodal, 21 builds |
| OpenCSG Agentic-27B-V2 (BF16) | 27,8B | hasta 262.144 | BF16 | opencsg-model-and-dataset-license | Modelo base, requiere ~62 GB |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Degradacion por cuantizacion: la coincidencia top-1 del 96,4% implica que aproximadamente 3-4 de cada 100 tokens difieren de BF16; en cadenas de 40-100 decisiones agénticas el efecto acumulado puede reducir la tasa de exito de la tarea, como ilustra la propia model card.
- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Licencia restrictiva: la opencsg-model-and-dataset-license no es una licencia de codigo abierto estandar; el uso comercial requiere solicitud explicita por correo al autor.
- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad o alineamiento en la informacion disponible.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de veracidad; en tareas agénticas, una llamada a herramienta con parametros inventados puede provocar efectos secundarios reales.
- Capacidades multimodales: aunque el pipeline es image-text-to-text, la model card no detalla el alcance real de la comprension de imagen ni su fidelidad tras la cuantizacion.
- Dependencia de hardware: esta variante W4A16 requiere NVIDIA Ampere o superior; para Ascend, Apple Silicon o CPU hay que usar otros builds de la familia.
- Contexto largo: los 262.144 tokens solo son alcanzables con VRAM suficiente; en configuraciones ajustadas hay que reducir `--max-model-len`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-W4A16
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG: https://huggingface.co/opencsg
- Licencia: https://huggingface.co/opencsg/Agentic-27B-V2-W4A16/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Coleccion en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion en OpenCSG: https://opencsg.com/collections/599
- Contacto para licencia comercial: mailto:lorraineg@opencsg.com
- Sitio de OpenCSG: https://opencsg.com/
- Organizacion en GitHub: https://github.com/OpenCSGs
