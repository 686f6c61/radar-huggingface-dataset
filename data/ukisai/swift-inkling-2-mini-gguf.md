# ukisai/Swift-Inkling-2-Mini-GGUF

## Resumen

Swift Inkling 2 Mini es un modelo de lenguaje multimodal (texto e imagen) desarrollado por UkisAI como derivado de Inkling 2 Mini, el modelo base de Thinking Machines. Su propuesta central es el "razonamiento eficiente": mediante una etapa de post-entrenamiento que penaliza los tokens asociados a sobrepensamiento patológico (bucles de razonamiento sin salida), el modelo reduce el consumo de tokens de pensamiento en un 58,6 % manteniendo una pérdida de rendimiento inferior al 1 % respecto al modelo original, lo que se traduce en una aceleración de hasta 2,4x en varias tareas.

La arquitectura es de tipo Mixture of Experts (MoE), según las etiquetas del repositorio, con 26.070 millones de parámetros totales. El modelo está orientado a tareas agénticas y de razonamiento, con soporte declarado para terminal-bench, tool calling y flujos multi-paso, además de entrada image-text-to-text. La licencia es Apache 2.0, lo que facilita su uso comercial.

Esta ficha corresponde específicamente a la variante cuantizada en formato GGUF publicada por el propio autor, derivada directamente del modelo en safetensors mediante llama.cpp. Está pensada para ejecutarse con runtimes compatibles como `llama-server`, lo que permite desplegar el modelo en hardware más modesto que el requerido por los pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de safetensors via llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura Mixture of Experts, tal como indican las etiquetas del repositorio, con 26,07 mil millones de parámetros totales. La variante Swift se obtiene mediante una etapa de post-entrenamiento específica: el equipo de UkisAI identificó qué tokens estaban vinculados al sobrepensamiento patológico y los penalizó sin recompensar directamente una menor longitud de razonamiento. El modelo resultante se usó después como profesor en un proceso de destilación on-policy contextual, lo que produjo trazas de razonamiento más comprimidas manteniendo la precisión.

El resultado son trazas de pensamiento más cortas y, según el autor, menos errores de sobrepensamiento (bucles de razonamiento sin salida). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de alineación (RLHF/DPO) más allá de la descripción de la destilación. La variante GGUF se genera directamente desde los pesos del modelo base con llama.cpp, sin cambios adicionales en los pesos más allá de la cuantización.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (thinking mode) comprimido.
- Razonamiento eficiente en tokens: trazas más cortas con pérdida de precisión inferior al 1 % frente al modelo base.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, orientado a flujos agénticos.
- Capacidades agénticas evaluadas en terminal-bench, incluyendo tareas de terminal y ejecución de comandos.
- Reducción de bucles de razonamiento sin salida gracias al post-entrenamiento específico.
- Conversacional multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo está evaluado en terminal-bench y soporta tool calling, por lo que puede integrarse en agentes que ejecutan comandos, inspeccionan salidas y corrigen errores en un bucle multi-paso con menor coste de tokens por tarea.
- Asistentes de código en producción: con razonamiento comprimido y soporte de function calling, encaja en pipelines de CI/CD donde el modelo analiza fallos de build, propone parches y consulta herramientas externas sin generar trazas de pensamiento excesivamente largas.
- Atención al cliente automatizada: la etiqueta conversacional y el soporte multi-turno permiten gestionar diálogos con historial; la reducción de tokens de pensamiento baja la latencia y el coste por interacción en comparación con el modelo base.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede extraer información de capturas, formularios escaneados o diagramas y responder preguntas sobre ellos en un mismo flujo.
- Razonamiento sobre datos con presupuesto de latencia ajustado: en tareas donde el modelo base generaba trazas largas, la variante Swift ofrece hasta 2,4x de aceleración con pérdida menor al 1 %, adecuado para sistemas interactivos.
- Despliegue en hardware de gama media: la distribución en GGUF permite ejecutar el modelo con llama.cpp en equipos sin GPUs de datacenter, útil para prototipado local, entornos de desarrollo y demos.
- Evaluación comparativa de eficiencia de razonamiento: investigadores pueden usar la variante GGUF para estudiar el efecto de la compresión de trazas sobre precisión y latencia en sus propios benchmarks.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre Inkling 2 Mini (base) y Swift Inkling 2 Mini con métricas de score, tokens medios y tokens medianos por benchmark, promediadas sobre cinco semillas (0–4), con resultados en BF16 y una sección aparte para modelos cuantizados. Sin embargo, en la información proporcionada la tabla aparece truncada antes de mostrar los valores numéricos de los benchmarks y las filas de resultados. Por tanto, no es posible reproducir aquí las puntuaciones concretas.

Datos cualitativos sí disponibles en la información:

| Metrica | Valor declarado |
|---|---|
| Reduccion de tokens de pensamiento | 58,6 % menos que Inkling 2 Mini |
| Perdida de rendimiento | inferior al 1 % |
| Aceleracion en varias tareas | hasta 2,4x |
| Seeds de evaluacion | 5 (0–4) por modelo |

No se han publicado en la información disponible los valores numéricos por benchmark (MMLU, HumanEval, GSM8K, LiveCodeBench, terminal-bench, etc.), por lo que no se incluyen cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras concretas; con 26,07 mil millones de parámetros, los pesos en BF16 ocuparían aproximadamente 52 GB, mientras que las cuantizaciones GGUF de 4 bits rondarían los 13–15 GB, aunque el autor no publica la tabla de tamaños por nivel de cuantización.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un modelo de 26B en cuantización de 4 bits puede caber en GPUs consumer de 16–24 GB (RTX 4080/4090) y en GPUs de datacenter (A100, H100) para los niveles de mayor precisión.
- Cabe en GPU consumer: probablemente sí en cuantizaciones bajas, pero el dato no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extensión runtimes compatibles con GGUF como Ollama o LM Studio; no se mencionan vLLM ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles; el autor reporta una aceleración de hasta 2,4x frente al modelo base atribuida a la reducción de tokens de razonamiento, no a mejoras del runtime.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Swift Inkling 2 Mini (GGUF) | 26,07 mil millones | no disponible | MoE multimodal con razonamiento eficiente | Apache 2.0 | GGUF |
| Inkling 2 Mini (modelo base) | no disponible en la informacion (mismo tamano segun el autor) | no disponible | MoE multimodal con razonamiento estandar | no disponible | safetensors |
| Swift Inkling 2 GSQ-RCO | no disponible | no disponible | Variante cuantizada GSQ-RCO del mismo modelo | Apache 2.0 (segun repositorio enlazado) | GSQ-RCO |

La comparación principal es con su modelo base: Swift Inkling 2 Mini reduce tokens de pensamiento un 58,6 % con pérdida inferior al 1 % y hasta 2,4x de aceleración. No se dispone de datos de benchmarks numéricos ni de comparaciones con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos, pero el autor no los detalla.
- Riesgo de alucinación: no cuantificado en la model card; la reducción de trazas de razonamiento podría afectar a la verificación interna en tareas de alta complejidad, aunque el autor afirma que la pérdida de precisión es inferior al 1 % en sus evaluaciones.
- Idiomas soportados: no declarados; no se puede garantizar un rendimiento multilingüe fuera del inglés sin evaluación propia.
- Longitud de contexto: no especificada, lo que impide planificar despliegues con documentos largos o historiales extensos.
- Parámetros activos: al ser MoE, el coste de cómputo real depende de los expertos activados, dato no publicado; las estimaciones de VRAM basadas solo en parámetros totales pueden ser conservadoras.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base de Thinking Machines.
- Madurez: el repositorio tiene 12 descargas y 11 likes en el momento de la consulta, con creación en noviembre de 2026; es un modelo reciente con poca validación externa.
- La model card está en gran parte en HTML con estilos embebidos y la tabla de benchmarks aparece truncada en la información disponible; conviene consultar la página original para ver los números completos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Variante GSQ-RCO: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original Inkling 2 Mini (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF/blob/main/LICENSE
- Demo en vídeo: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/resolve/main/swift-inkling-2-demo.mp4
