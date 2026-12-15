# oreriano/qwen3.5-9b-terminalbench-rsi-round1

## Resumen

`oreriano/qwen3.5-9b-terminalbench-rsi-round1` es un checkpoint de investigación derivado de Qwen/Qwen3.5-9B, afinado por el usuario oreriano para tareas de agente en terminal dentro del benchmark Terminal-Bench 2.1. El repositorio empaqueta dos piezas: un modelo fusionado en BF16 (`m1_terminal`) y una extensión de cliente llamada H1 (`harness/h1_terminal.mjs`) que se carga en el cliente Pi 1.4.0, no en el servidor de inferencia. El modelo base es multimodal (pipeline image-text-to-text) y el checkpoint conserva esa arquitectura con 9.409.813.744 parámetros.

El ajuste se realizó durante dos épocas sobre 352 ejemplos de entrenamiento procedentes de 39 tareas del split de evolución de 59 tareas, manteniendo fuera de las actualizaciones el split de validación de 30 tareas. Se trata, por tanto, de un experimento de investigación con evaluación in-sample sobre las tareas de evolución, no de un modelo listo para producción. Su relevancia radica en documentar un flujo completo de agente terminal (servidor SGLang con parsers de razonamiento y tool calling de Qwen, más extensión de cliente) y en servir como referencia reproducible para experimentos de búsqueda arquitectónica o de prompts en entornos de terminal.

La licencia es Apache 2.0, el formato de pesos es safetensors y el tamaño del repositorio es de 18,8 GB. No se publican idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (valor usado en la configuración de servicio SGLang del autor) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado está en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers 5.9.0 para recarga tras el merge) |

## Arquitectura y entrenamiento

El checkpoint es un merge en BF16 de un ajuste fino sobre Qwen/Qwen3.5-9B. La model card no describe la arquitectura interna más allá de la pertenencia a la familia Qwen3.5 y del pipeline image-text-to-text declarado en el Hub; no se detallan capas, mecanismos de atención ni si existe mezcla de expertos. El checkpoint no incluye los tensores MTP opcionales del modelo base y debe usarse con decodificación estándar.

El entrenamiento consistió en dos épocas sobre 352 ejemplos extraídos de 39 tareas del split de evolución (59 tareas en total), con un split de validación de 30 tareas excluido de las actualizaciones. No se documentan el número de tokens vistos, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. La evaluación sobre las tareas de evolución es in-sample, lo que limita la interpretación de cualquier métrica reportada. El merge se recargó con Transformers 5.9.0.

La innovación operativa del repositorio no está en el modelo sino en el par M1 + H1: el servidor expone el modelo con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`, y el cliente Pi carga la extensión `h1_terminal.mjs` por prueba. La model card insiste en que los servidores de modelo no activan H1 automáticamente.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat de Qwen y modo de razonamiento activable mediante `chat_template_kwargs.enable_thinking=true`.
- Razonamiento de varios pasos con presupuesto de tokens de pensamiento (la evaluación original fija un máximo de 32.768 tokens generados por petición).
- Tool calling / function calling mediante el parser `qwen3_coder` en SGLang.
- Comportamiento de agente en terminal: la extensión H1 y el prompt de sistema recomendado (`Identify the requested deliverable and a direct way to check it.`) orientan al modelo a identificar el entregable y una forma directa de verificarlo.
- Capacidad multimodal de entrada (image-text-to-text) heredada del modelo base, aunque el uso documentado es textual y de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio ni de visión específicas más allá del pipeline declarado.

## Casos de uso

- Automatización de tareas de administración de sistemas en terminal: el modelo, servido con SGLang y la extensión H1, puede recibir una tarea de shell, planificar pasos y ejecutar comandos en un entorno desechable, verificando el entregable antes de responder. Es adecuado porque el ajuste se hizo específicamente sobre tareas de Terminal-Bench.
- Evaluación reproducible de agentes: el repositorio incluye `files.sha256` y una configuración de servicio con parámetros fijos (temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5), lo que permite comparar brazos experimentales con el mismo backend y presupuesto de tiempo.
- Investigación sobre búsqueda de prompts y arquitecturas de agente: al separar modelo (M1) y extensión de cliente (H1), se pueden variar las instrucciones del cliente sin reentrenar el modelo, útil para experimentos de ablación.
- Generación de código y scripts de shell con razonamiento explícito: el modo thinking y el parser `qwen3_coder` permiten obtener trazas de razonamiento y llamadas a herramientas estructuradas en pipelines de CI/CD donde se necesite ejecutar comandos y comprobar resultados.
- Asistente de depuración de entornos Linux: con 262.144 tokens de contexto, el modelo puede mantener el historial completo de una sesión de terminal, incluidas salidas largas de comandos, y razonar sobre errores acumulados.
- Prototipado de agentes multimodales: al conservar el pipeline image-text-to-text del base, puede usarse para tareas donde se adjunten capturas de terminal o diagramas junto con instrucciones textuales, aunque el autor no documenta este uso.
- Banco de pruebas de seguridad de agentes: la model card recomienda ejecutar Pi solo en entornos desechables sin credenciales; el checkpoint sirve para estudiar comportamiento de agentes en entornos aislados antes de llevar un modelo similar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la evaluación sobre las tareas de evolución es in-sample, pero no incluye cifras de Terminal-Bench, MMLU, HumanEval ni de ningún otro conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo de pesos (9,41 mil millones de parámetros a 2 bytes), más memoria para KV cache y activaciones; con contexto de 262.144 tokens el KV cache puede dominar el consumo.
- Configuración de referencia del autor: SGLang 0.5.9 con TP2 sobre dos RTX 3090 (24 GB cada una) para la evaluación original.
- Configuración TP1 de ejemplo: pensada para una única GPU de alta memoria; el autor indica ajustar la concurrencia (`--max-running-requests 4` en el ejemplo) según la VRAM disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares para TP1 con contexto largo; dos RTX 3090 para TP2 como en la evaluación original. No se documenta funcionamiento en GPU de consumo de 24 GB o menos con una sola tarjeta y contexto completo.
- Opciones de despliegue: SGLang es el servidor documentado (`python -m sglang.launch_server` con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al no haber cuantizaciones publicadas, llama.cpp y Ollama no son viables sin convertir pesos.
- Latencia y throughput: no disponibles. La model card solo fija el límite de 32.768 tokens generados por petición y la concurrencia de ejemplo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| oreriano/qwen3.5-9b-terminalbench-rsi-round1 | 9,41 mil millones | 262.144 tokens (configuración de servicio) | Apache 2.0 | Checkpoint de investigación para Terminal-Bench; requiere extensión H1 en cliente Pi |
| Qwen/Qwen3.5-9B | 9,41 mil millones (según checkpoint derivado) | no disponible en la información proporcionada | no disponible en la información proporcionada | Modelo base del que deriva el checkpoint; sin ajuste específico de terminal |
| Otros modelos de agente terminal de ~9B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La única comparación documentada es con el modelo base Qwen/Qwen3.5-9B, del que este checkpoint es un ajuste fino. No se han encontrado en la información proporcionada modelos alternativos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Checkpoint de investigación: la evaluación sobre las 39 tareas de evolución es in-sample, por lo que las métricas que se obtengan sobre ese split no son una medida válida de generalización.
- El modelo no incluye los tensores MTP opcionales del base; debe usarse decodificación estándar y no se puede aprovechar decodificación especulativa basada en MTP.
- La extensión H1 no se activa automáticamente en el servidor: hay que cargarla en el cliente Pi para cada prueba; un servidor SGLang por sí solo no reproduce el comportamiento evaluado.
- Riesgo de seguridad en agentes: la model card advierte de ejecutar Pi solo en entornos desechables sin credenciales ni archivos sensibles, y de no exponer públicamente un servidor de inferencia sin autenticación.
- El repositorio solo incluye modelo, tokenizador, extensión y ejemplos de configuración; los entornos de benchmark, datos de tareas, trayectorias, tests de evaluación, datos de entrenamiento y el runtime de Pi son piezas separadas no incluidas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; al ser un modelo de razonamiento con modo thinking y agente, conviene verificar los comandos antes de ejecutarlos.
- Idiomas soportados: no disponibles; no se puede asumir un rendimiento multilingüe más allá del comportamiento del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el checkpoint deriva de Qwen/Qwen3.5-9B y conviene revisar la licencia del modelo base antes de redistribuir o comercializar.
- El prompt de sistema recomendado (`Identify the requested deliverable and a direct way to check it.`) debe verificarse en las peticiones efectivas; los clientes pueden omitir parámetros específicos del proveedor.
- Los parámetros de evaluación (temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5) deben confirmarse en las peticiones reales al servidor para reproducir la configuración original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-terminalbench-rsi-round1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Extensión H1 incluida en el repositorio: `harness/h1_terminal.mjs`
- Ejemplo de configuración de proveedor: `harness/models.example.json`
- Cliente Pi (paquete npm): `@earendil-works/pi-coding-agent@1.4.0`
