# Xylolabs/Agent-Venus-35BA3B-EXL3-4.0bpw

## Resumen
Agent-Venus-35BA3B es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por el Venus Team de Ant Group, disenado especificamente para tareas agénticas: uso de herramientas, manejo de archivos, navegacion web y control de aplicaciones de escritorio. La ruta que aqui se documenta, Xylolabs/Agent-Venus-35BA3B-EXL3-4.0bpw, es una cuantizacion de 4.0 bits por peso en formato EXL3 (exllamav3) del modelo base inclusionAI/Agent-Venus-35BA3B, orientada a su despliegue con TabbyAPI.

Con 35B parametros totales y 3B activos por token, el modelo combina razonamiento multimodal (imagen-texto) con un modo de pensamiento desactivable, lo que permite ajustar latencia y calidad en produccion. La cuantizacion EXL3 de 4.0 bpw ocupa unos 20,55 GB en GPU y permite servir上下文 de hasta 32.768 tokens en una tarjeta de 24 GB, un ratio relevante para equipos sin acceso a GPUs de datacenter.

El modelo base se publica bajo licencia Apache-2.0, con soporte para ingles y chino, y esta pensado para despliegues donde el coste por token, el control de alcance de las acciones y la eficiencia importan mas que el rendimiento bruto en benchmarks aislados. La cuantizacion de Xylolabs es relevante ahora porque baja el requisito de memoria de ~70 GB en BF16 a ~21 GB sin perder un porcentaje alto de fidelidad frente al modelo original (KL media de 0,0937).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (tag: qwen4_moe) |
| Parametros totales | 35B (metadatos del repo: 10.265.124.480 elementos de peso) |
| Parametros activos | 3B (por nombre del modelo: 35BA3B) |
| Longitud de contexto | 32.768 tokens recomendados en 24 GB |
| Tipos de cuantizacion | EXL3 4.0 bpw (este repo); el autor ofrece tambien GGUF Q3_K_M a IQ2_M y EXL3 3.0/5.0 bpw |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento
El modelo base es un mixture-of-experts multimodal con 35B parametros totales y 3B activos por token, orientado a tareas agénticas y computer-use. El repositorio de cuantizacion conserva la torre de vision y la cabeza MTP (multi-token prediction) del modelo original, y aplica cuantizacion EXL3 a 4.0 bits por peso con una tabla n-gram de 20,8 GB que se lee de disco y no consume VRAM. El formato EXL3 esta implementado en exllamav3 y se sirve con TabbyAPI.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El articulo tecnico referenciado en la model card (arxiv:2612.39625) es la fuente indicada para esos datos. Si se confirma que el autor publica una tabla de KL frente al modelo en BF16 (de 8 textos), donde esta cuantizacion obtiene una KL media de 0,0937, un 91,32% de top-1 y errores de tool calling del 0,3593; esas metricas permiten comparar la perdida de fidelidad frente al original.

## Capacidades
- Generacion de texto en ingles y chino, con razonamiento y modo de pensamiento activable o desactivable mediante `enable_thinking`.
- Entrada multimodal imagen-texto, gracias a la torre de vision conservada en el repo.
- Uso de herramientas y function calling, con una tasa de acierto en tool calling del 0,3593 (error) segun la tabla de fidelidad de la cuantizacion.
- Control de aplicaciones de escritorio y navegacion web (computer-use), documentado en la CUA Skill de Agent-Venus.
- Ejecucion de tareas agénticas multi-paso con respeto explicito al alcance de la peticion del usuario.
- Manejo de archivos y flujos de trabajo sobre el sistema local como parte de las tareas agénticas.
- Cabeza MTP (multi-token prediction) que puede aprovecharse para decodificacion especulativa en exllamav3.

## Casos de uso
- Automatizacion de tareas de escritorio: el modelo puede recibir capturas de pantalla y decidir clics y teclado sobre aplicaciones nativas, integrandose en un bucle agéntico que respeta el alcance definido por el usuario.
- Agente de navegacion web: con la torre de vision, puede operar formularios, leer paginas y completar flujos de varios pasos en un navegador, util para tareas de back-office replicables.
- Asistente de herramientas en un IDE o CLI: el soporte de function calling permite conectar el modelo a comandos de shell, APIs internas y editores, con la ventana de 32.768 tokens suficiente para retener el contexto de una sesion de trabajo.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno en ingles o chino, incluyendo imagenes enviadas por el usuario, y derivar a herramientas internas para consultar pedidos o incidencias.
- Orquestacion de agentes en pipelines de CI/CD: el modelo puede actuar como planificador que invoca scripts y comprueba resultados, sirviendose de la cabeza MTP y de EXL3 para mantener latencias bajas en entornos con GPU de 24 GB.
- Procesamiento de documentos con imagen: extraer informacion de capturas, PDF escaneados o tablas es posible gracias a la entrada imagen-texto; el modelo base ya integra la torre de vision en la cuantizacion.
- Despliegue en estaciones de trabajo con una sola RTX 4090 o similar: el consumo de 20,55 GB en GPU a 32k de contexto lo hace viable para prototipado y uso interno sin cluster.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del repositorio de cuantizacion incluye, sin embargo, una tabla de fidelidad frente al modelo en BF16 (KL media sobre 8 textos), que se reproduce a continuacion para contextualizar la perdida de calidad de esta cuantizacion:

| Cuantizacion | En GPU (GB) | Tamano repo (GB) | KL media | Error en tool calls | Respuestas propias | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 5.0 bpw | 24,75 | 45,55 | 0,0665 | 0,2891 | 0,0341 | 92,95% |
| Xylolabs Q4_K_M (GGUF) | 23,29 | 35,76 | 0,1066 | 0,4239 | 0,0529 | 90,94% |
| Xylolabs EXL3 4.0 bpw | 20,55 | 41,35 | 0,0937 | 0,3593 | 0,0519 | 91,32% |
| Xylolabs IQ4_XS (GGUF) | 20,07 | 32,54 | 0,1313 | 0,4867 | 0,0678 | 89,65% |
| Xylolabs EXL3 3.0 bpw | 16,34 | 37,14 | 0,1623 | 0,4853 | 0,0999 | 88,11% |

## Requisitos de hardware
- VRAM estimada para inferencia: 20,55 GB a 32.768 tokens de contexto segun la model card; 16,34 GB en la variante EXL3 3.0 bpw.
- GPU recomendadas: NVIDIA H200 (referencia de 159 tokens/s con 32.768 tokens de contexto); cabe en tarjetas de 24 GB como la RTX 4090 o la RTX 3090.
- Almacenamiento: SSD recomendado por la tabla n-gram de 20,8 GB que se lee de disco y no ocupa VRAM.
- Opciones de despliegue: TabbyAPI con exllamav3 (procedimiento indicado en la model card); no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI para esta ruta EXL3 con vision y MTP.
- Latencia y throughput: 159 tokens por segundo escribiendo en una NVIDIA H200 a 32.768 tokens de contexto, segun la model card; no hay cifras para otras GPUs.

## Comparativa con modelos similares
No se ha proporcionado informacion sobre modelos comparables de la misma categoria (agentes multimodales MoE de ~35B con cuantizacion EXL3). Las unicas comparaciones disponibles en la informacion son entre cuantizaciones del mismo modelo base, resumidas en la tabla de fidelidad anterior. Para comparar con alternativas externas habria que consultar el informe tecnico de Agent-Venus y su pagina de resultados.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles y chino, es probable que el rendimiento en otros idiomas sea inferior.
- Riesgo de alucinacion: no se han publicado tasas especificas; como en cualquier modelo agéntico, las acciones sobre herramientas y escritorio requieren supervision y sandboxing.
- Cobertura linguistica limitada a ingles y chino; el resto de idiomas, incluido el castellano, no esta declarado en las etiquetas.
- Licencia Apache-2.0, permisiva para uso comercial, siempre que se respete el aviso NOTICE y la atribucion correspondiente.
- La cuantizacion EXL3 4.0 bpw introduce una KL media de 0,0937 y un 91,32% de top-1 frente al modelo en BF16; si la precision de tool calling es critica, la variante de 5.0 bpw reduce el error de tool calls de 0,3593 a 0,2891.
- La biblioteca exllamav3 y TabbyAPI tienen requisitos concretos de version (la model card cita el commit 263a74089a418e02405573278d215287511dbe5d); desplegar con versiones distintas puede fallar.
- El modelo esta disenado con un objetivo explicito de seguridad y control de alcance; en tareas agénticas de escritorio y navegador hay que revisar los prompts de sistema para evitar acciones fuera del permiso del usuario.
- La tabla n-gram de 20,8 GB debe residir en disco; en almacenamiento lento la inferencia se degrada de forma sensible.

## Enlaces
- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF
- Variante de mayor tamano del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Tarjeta de model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/agent-venus-35ba3b-exl3-4.0bpw/
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Repositorio TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio del proyecto Agent-Venus: https://github.com/inclusionAI/Agent-Venus/
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
