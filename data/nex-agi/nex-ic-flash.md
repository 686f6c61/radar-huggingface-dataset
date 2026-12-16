# nex-agi/Nex-IC-Flash

## Resumen

Nex-IC-Flash es un modelo multimodal agéntico desarrollado por Nex-AGI, especializado en la industria de semiconductores y construido como un ajuste fino de Qwen3.8-Flash-Next. Su propósito es operar herramientas EDA y simuladores de circuitos en flujos de trabajo de largo horizonte, cubriendo diseño analógico, diseño y verificación digital, diseño físico, litografía computacional (OPC) y test de chips. Con aproximadamente 180.000 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 360 GB, se distribuye en formato safetensors bajo la librería transformers.

El modelo resulta relevante porque aborda una tarea de nicho donde los modelos generalistas rinden de forma notablemente inferior: frente a su modelo base, mejora de 36,0 a 81,3 en Analog Design Bench y de 71,0 a 92,8 en PostEDA-Bench. Soporta una longitud de contexto de 256K tokens (262.144) y un modo de razonamiento configurable mediante el parámetro `reasoning_effort` con valores `low`, `medium` y `xhigh`, siendo `xhigh` el valor por defecto. Está disponible en inglés y chino bajo la licencia Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-Flash-Next, etiqueta `qwen4_exp`) |
| Parametros totales | 179.999.981.459 (~180B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (262.144) |
| Tipos de cuantizacion | no disponible (mencionado `bfloat16` en el ejemplo de despliegue) |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text (multimodal) |
| Tamano del repositorio | 360,0 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next |

## Arquitectura y entrenamiento

No se han publicado detalles específicos sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información disponible. Los metadatos indican que el modelo se construye sobre Qwen/Qwen3.8-Flash-Next mediante ajuste fino (tag `base_model:finetune`), con la etiqueta de arquitectura `qwen4_exp` y pipeline `image-text-to-text`, lo que confirma su naturaleza multimodal (entrada de imagen y texto). El tamaño de 180B parámetros y el repositorio de 360 GB son coherentes con pesos en precisión bfloat16.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el modelo utiliza modo de razonamiento (thinking mode) por defecto, con etiquetas think, y que `reasoning_effort` admite `low`, `medium` y `xhigh`. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto multimodal: procesa entradas de imagen y texto (pipeline `image-text-to-text`).
- Diseño de circuitos analógicos: resolución de problemas de diseño analógico con puntuaciones de 81,3 en Analog Design Bench y 35,2 en AnalogPortBench.
- Diseño y verificación digital: generación y verificación de RTL, con 90,2 en HWE-Bench v1.1 y 85,4 en CVDP Verified.
- Diseño físico: 92,8 en PostEDA-Bench y 93,8 en PDAgent-Bench QA.
- Flujos agénticos de largo horizonte: la evaluación de PostEDA-Bench contempla hasta 200 turnos, lo que indica capacidad para tareas multi-paso prolongadas.
- Control de herramientas EDA y simuladores de circuitos (el modelo está diseñado para "drive circuit simulators and EDA tools").
- Modo de razonamiento configurable (`low`, `medium`, `xhigh`) con etiquetas think por defecto.
- Soporte de tool calling: el ejemplo de despliegue configura `--tool-call-parser qwen3_coder`.
- Capacidades multilingües limitadas a inglés y chino.
- Litografía computacional (OPC) y test de chips, según la descripción del modelo.

## Casos de uso

- Diseño de circuitos analógicos asistido: el modelo puede generar y revisar topologías de circuitos analógicos y ejecutar simulaciones con ngspice y el PDK SKY130, ámbito en el que obtiene 81,3 en Analog Design Bench frente a 36,0 del modelo base.
- Generación y verificación de RTL: puede producir código RTL y verificar su corrección en pipelines de diseño digital, con 85,4 en CVDP Verified y 90,2 en HWE-Bench v1.1, integrándose en flujos de CI para validación de hardware.
- Automatización de diseño físico: con 92,8 en PostEDA-Bench, es adecuado para tareas de place-and-route y análisis post-EDA en flujos de hasta 200 turnos y 256K tokens de contexto.
- Agente de herramientas EDA: gracias al soporte de tool calling (`qwen3_coder`) y a la ventana de 256K tokens, puede orquestar llamadas a simuladores y herramientas EDA en cadenas multi-paso.
- Litografía computacional (OPC): el modelo está orientado a tareas de corrección óptica de proximidad, donde el razonamiento prolongado y el contexto largo permiten manejar descripciones de layout extensas.
- Test de chips y análisis de resultados: puede interpretar informes de test y datos de simulación para diagnosticar fallos, aprovechando la entrada multimodal (imágenes de layout, diagramas y texto).
- Asistencia técnica especializada en semiconductores: conversaciones multi-turno con contexto de 256K tokens para consultas sobre flujos de diseño, PDKs y verificación.

## Benchmarks y rendimiento

| Dominio | Benchmark | Nex-IC | Nex-IC-Flash | Qwen3.8-Flash-Next | GLM-5.3 | DeepSeek-V4.1-Flash-1017 | Kimi-K3.1-Pro | GPT-6.1 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|---|---|---|
| Analog IC | Analog Design Bench | 90,0 | 81,3 | 36,0 | 32,7 | 77,3 | 88,0 | 90,0 | 97,3 |
| Analog IC | AnalogPortBench | 53,7 | 35,2 | 18,5 | 18,5 | 25,9 | 50,0 | 53,7 | 53,7 |
| Digital IC | CVDP Verified | 88,1 | 85,4 | 82,8 | 83,3 | 86,9 | 87,4 | 89,3 | — |
| Digital IC | HWE-Bench v1.1 | 93,5 | 90,2 | 89,5 | 90,4 | 92,6 | 92,6 | 97,1 | 99,0 |
| Physical design | PostEDA-Bench | 92,7 | 92,8 | 71,0 | — (text-only) | 86,8 | 91,7 | 89,7 | — |
| Physical design | PDAgent-Bench QA | 96,7 | 93,8 | 89,5 | — (text-only) | 93,7 | 95,9 | 96,8 | — |

Condiciones de evaluación según la model card: Analog Design Bench con Codex harness, límite de 4 horas por intento, 32K tokens de salida y 200K de contexto, temperatura 1,0 y top_p 0,95; AnalogPortBench sobre 54 problemas con ngspice-47 y PDK SKY130; CVDP Verified con Codex harness; HWE-Bench v1.1 con límite de 2 horas, 256K de contexto y 128K de salida; PostEDA-Bench hasta 200 turnos, 96K de salida y 256K de contexto; PDAgent-Bench QA sobre un subconjunto curado de 133 preguntas juzgado por gpt-6.1-sol.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona un dato explícito. Con ~180B parámetros en bfloat16, los pesos ocupan aproximadamente 360 GB, por lo que la inferencia requiere múltiples GPU de alta capacidad de memoria.
- GPU recomendadas: el ejemplo de despliegue utiliza un nodo único con 8 GPU y tensor parallelism de 8 (`--tp-size 8`, `--attn-dp-size 8`), lo que apunta a GPUs de centro de datos como H100 o A100 de 80 GB.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del modelo hace inviable su ejecución en GPU de consumo sin cuantización agresiva, dato no documentado.
- Opciones de despliegue: el autor proporciona un ejemplo con SGLang (`sglang.launch_server`) con `--context-length 262144`, `--dtype bfloat16`, `--mem-fraction-static 0.80`, `--chunked-prefill-size 8192`, `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Analog Design Bench | PostEDA-Bench | Licencia |
|---|---|---|---|---|---|
| Nex-IC-Flash | ~180B | 256K | 81,3 | 92,8 | Qwen Community 1.0 |
| Nex-IC | no disponible | no disponible | 90,0 | 92,7 | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | 36,0 | 71,0 | no disponible |
| Kimi-K3.1-Pro | no disponible | no disponible | 88,0 | 91,7 | no disponible |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 77,3 | 86,8 | no disponible |

Nex-IC-Flash se posiciona por encima de su modelo base en todos los dominios evaluados y compite con modelos propietarios como GPT-6.1 Sol y Claude Opus 5.5 en diseño físico, donde obtiene la puntuación más alta de la comparativa en PostEDA-Bench (92,8). En diseño analógico, sin embargo, queda por debajo de Nex-IC (90,0) y de Kimi-K3.1-Pro (88,0).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no se reporta una evaluación específica; como modelo de razonamiento con modo thinking, puede generar explicaciones plausibles pero incorrectas en dominios técnicos.
- Limitaciones de idioma: solo inglés y chino; no se declara soporte para español.
- Restricciones de licencia: Qwen Community License 1.0, que puede imponer condiciones específicas para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- Especialización estrecha: el ajuste está orientado a semiconductores y EDA, por lo que su rendimiento en tareas generales fuera de ese dominio no está evaluado.
- Requisitos de hardware elevados: ~180B parámetros y 360 GB de pesos exigen infraestructura multi-GPU; no hay datos de cuantizaciones alternativas.
- Evaluaciones dependientes del harness: los resultados de benchmarks se obtuvieron con Codex harness y configuraciones concretas (temperatura 1,0, top_p 0,95, `reasoning_effort` xhigh), por lo que pueden no reproducirse con otros ajustes.
- El modelo base y varios comparadores carecen de datos públicos de parámetros y contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nex-agi/Nex-IC-Flash
- GitHub: https://github.com/sii-nex/Nex-IC-Flash
- ModelScope: https://modelscope.cn/models/nex-agi/Nex-IC-Flash
- Web oficial: https://nex-agi.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Nex-IC (modelo hermano): https://huggingface.co/nex-agi/Nex-IC
- Benchmarks RTL abiertos de ChipAgents: https://chipagents.ai/research/open-rtl-benchmarks
