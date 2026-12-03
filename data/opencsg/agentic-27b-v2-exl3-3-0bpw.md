# opencsg/Agentic-27B-V2-EXL3-3.0bpw

## Resumen

Agentic-27B-V2-EXL3-3.0bpw es una cuantización de 3 bits del modelo OpenCSG Agentic-27B-V2, desarrollado por la comunidad OpenCSG (开放传神), una iniciativa fundada en 2023 orientada a construir un ecosistema abierto de modelos de lenguaje con plataforma propia (CSGHub). El modelo base está especializado en tareas de agente: uso de herramientas, function calling y razonamiento multi-paso con contexto largo. Esta variante concreta emplea el formato EXL3 a 3.0 bits por peso y está pensada para ejecutarse en una única GPU de consumo NVIDIA Ampere o superior mediante ExLlamaV3 o TabbyAPI.

El problema que aborda es la brecha entre el tamaño del modelo base (62 GB en BF16) y el hardware disponible en estaciones de trabajo y equipos de desarrollo (16-32 GB de VRAM). La cuantización reduce el peso a 13,5 GB, lo que permite ejecutar el modelo con 16 GB de VRAM a 32K de contexto y 22 GB a 128K. La model card insiste en que, en modelos de agente, la fidelidad de las decisiones paso a paso importa más que la perplejidad: un error del 0,5 % por paso se amplifica hasta dejar la tasa de éxito en el 60 % tras 50 pasos.

La relevancia actual radica en que el modelo se distribuye junto a un ecosistema de 21 builds (GGUF, FP8, INT8, NVFP4, W4A16, EXL3, versiones para Ascend y Apple Silicon) y una herramienta `select_quant.py` que detecta el hardware y recomienda la variante adecuada. Esta build EXL3 alcanza un 95,9 % de coincidencia top-1 con BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun tags); detalles de capas y atencion no disponibles |
| Parametros totales | 6.734.157.184 (segun safetensors); la nomenclatura comercial indica 27B, dato no verificado en los pesos publicados |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por defecto; hasta 131.072 y 262.144 con memoria suficiente |
| Tipos de cuantizacion | EXL3 3.0 bpw (esta build); la familia incluye FP8, INT8, NVFP4, W4A16, W4AFP8, GGUF Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M y EXL3 2.5 bpw |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | OpenCSG Model and Dataset License (licencia propia, no estandar OSI) |
| Formato de pesos | safetensors (EXL3); la familia ofrece tambien GGUF |
| Tamano del repositorio | 13,5 GB |
| Motor de inferencia | ExLlamaV3 / TabbyAPI |
| VRAM estimada | 16 GB a 32K de contexto; 22 GB a 128K |
| Coincidencia top-1 con BF16 | 95,9 % |
| Modalidad | image-text-to-text (pipeline declarado) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia qwen3_5 y su condicion de transformer para tareas de agente. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni si emplea decodificacion especulativa nativa, aunque la receta de despliegue con vLLM incluye `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, lo que sugiere soporte de multi-token prediction en el modelo base.

Tampoco se publican el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Lo que si documenta la model card es la metodologia de cuantizacion: la calibracion y la validacion se disenaron especificamente para preservar las decisiones criticas del agente (seleccion de herramienta, argumentos, edicion de codigo) en lugar de optimizar solo perplejidad o bancos de preguntas genericos. La card afirma que la version de 4 bits iguala el rendimiento end-to-end de BF16 en AutomationBench y SWE-bench Pro, y que esta build EXL3 de 3.0 bpw conserva el 95,9 % de coincidencia top-1.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento multi-paso orientado a agentes, con cadenas de decenas de llamadas a herramientas por tarea.
- Tool calling y function calling, con parsers dedicados en vLLM (`qwen3_xml`) y soporte de `--jinja` en llama.cpp.
- Ejecucion de tareas de automatizacion de flujos (AutomationBench) y resolucion de issues de software (SWE-bench Pro).
- Procesamiento image-text-to-text segun el pipeline declarado, con soporte de proyector multimodal (`mmproj`) en el ecosistema GGUF.
- Modo de razonamiento con etiquetas think, con parser `qwen3` en vLLM.
- Contexto largo efectivo: la card reporta lecturas acumuladas de unos 400.000 tokens por tarea en AutomationBench, lo que implica gestion de contexto extendido.
- Despliegue como servicio compatible con la API de OpenAI mediante TabbyAPI, vLLM o llama-server.

## Casos de uso

- Agentes de automatizacion empresarial: el modelo puede encadenar decenas de llamadas a herramientas sobre sistemas internos (correo, bases de datos, APIs) en un flujo de trabajo completo; su ventana de contexto y su tolerancia a errores acumulados lo hacen apto para pipelines donde un fallo a mitad de tarea invalida el resultado.
- Resolucion automatica de incidencias de software: con SWE-bench Pro como referencia, puede leer un repositorio, localizar el fallo y generar un parche; la cuantizacion a 13,5 GB permite ejecutarlo en la misma maquina de desarrollo donde reside el codigo.
- Despliegue en estaciones de trabajo con RTX 4090 o 5090: 16 GB de VRAM a 32K de contexto permiten mantener un agente local con acceso a ficheros y terminal sin enviar datos a la nube.
- Asistentes sobre datos privados: al ejecutarse en local, las salidas de herramientas (ficheros, respuestas de API, consultas SQL) no salen de la maquina, lo que encaja con requisitos de confidencialidad empresarial.
- Automatizacion de atencion al cliente con acceso a herramientas: el soporte de function calling permite consultar pedidos, modificar reservas o escalar incidencias dentro de una conversacion multi-turno.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text habilita la extraccion de informacion de capturas, formularios o documentos escaneados dentro de un flujo agentico.
- Backend de agentes en produccion con vLLM: la configuracion documentada con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml` y decodificacion especulativa MTP permite servir el modelo con throughput mejorado en GPUs Ampere, Hopper o Blackwell.

## Benchmarks y rendimiento

La model card no publica puntuaciones numericas absolutas de MMLU, HumanEval o GSM8K. Los datos disponibles son comparativos entre cuantizaciones:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 con BF16 (esta build EXL3 3.0 bpw) | 95,9 % |
| Coincidencia top-1 con BF16 (FP8) | 97,5 % |
| Coincidencia top-1 con BF16 (Q8_0) | 99,3 % |
| Rendimiento W4A16 en AutomationBench y SWE-bench Pro | aproximadamente igual a BF16 (segun la card) |
| Llamadas a herramienta por tarea en AutomationBench | ~40 |
| Tokens leidos por tarea en AutomationBench | ~400.000 |
| Tokens generados por tarea en SWE-bench Pro | ~35.000 |

No se han publicado resultados absolutos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB a 32K de contexto y 22 GB a 128K para esta build EXL3 de 13,5 GB de pesos.
- GPU compatibles: NVIDIA Ampere o superior en una sola tarjeta; la card cita RTX 3090, 4090 y 5090 como objetivos.
- Cabe en GPU de consumo: si, en RTX 3090/4090/5090 (24 GB) y en tarjetas de 16 GB con contexto reducido.
- Alternativas de menor huella en la familia: GGUF IQ2_M con 10,8 GB de pesos y 13,1 GB estimados de VRAM, con un 90,3 % de coincidencia top-1.
- Motores de despliegue: ExLlamaV3 y TabbyAPI para EXL3; llama.cpp, Ollama y LM Studio para GGUF; vLLM para FP8, INT8, NVFP4, W4A16 y W4AFP8; vLLM-Ascend para hardware Ascend.
- Latencia y throughput: no disponibles. La configuracion con vLLM incluye decodificacion especulativa MTP con 3 tokens, lo que la card presenta como mejora de rendimiento sin cuantificar.
- Herramienta de seleccion: `select_quant.py` detecta VRAM o memoria unificada y lista las builds que caben, con opcion de descarga y arranque automatico de un servicio compatible con OpenAI en el puerto 8000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Agentic-27B-V2-EXL3-3.0bpw | 6,73 B (pesos publicados) | 32K-262K | EXL3 3.0 bpw | OpenCSG propia | Objetivo: agentes y tool use en GPU de consumo |
| Agentic-27B-V2 (base) | no disponible | no disponible | BF16 | OpenCSG propia | Requiere al menos una GPU de 80 GB |
| Agentic-27B-V2-GGUF Q4_K_M | mismo modelo base | 32K+ | GGUF 4 bits | OpenCSG propia | 17,2 GB de pesos, 97,3 % top-1, compatible con Ollama y LM Studio |
| Agentic-27B-V2-FP8 | mismo modelo base | 32K+ | FP8 | OpenCSG propia | 97,5 % top-1, requiere GPU con soporte FP8 |

No se dispone de datos para comparar con modelos de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declaran chino e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La cuantizacion a 3 bits introduce una perdida de fidelidad del 4,1 % en coincidencia top-1 respecto a BF16, que puede acumularse en tareas agenticas de muchos pasos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en tareas de agente, una herramienta o argumento inventado puede provocar acciones erroneas sobre sistemas reales.
- La licencia es propia (OpenCSG Model and Dataset License), no una licencia open source estandar; el uso comercial requiere revision del texto y posible autorizacion por correo a la direccion indicada en la card.
- El dato de parametros de safetensors (6,73 B) no concuerda con la denominacion comercial de 27B; conviene verificar el modelo base antes de dimensionar infraestructura.
- Existe una discrepancia menor entre la ficha de Hugging Face (idiomas zh, en) y algunos tags de la card; no se declaran otros idiomas.
- La build EXL3 solo funciona con ExLlamaV3 y TabbyAPI; no es compatible con llama.cpp ni con vLLM.
- El modelo esta fechado en 2026 y su ecosistema depende de versiones concretas de vLLM, ExLlamaV3 y llama.cpp con parsers `qwen3` y `qwen3_xml`; la compatibilidad con versiones futuras no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-EXL3-3.0bpw
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG: https://huggingface.co/opencsg
- Licencia: https://huggingface.co/opencsg/Agentic-27B-V2-EXL3-3.0bpw/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Coleccion en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion en OpenCSG: https://opencsg.com/collections/599
- Sitio de OpenCSG: https://opencsg.com/
- Organizacion en GitHub: https://github.com/OpenCSGs
- Contacto para licencia comercial: lorraineg@opencsg.com
