# ProspectiveAI/SCAI-2.0-Horizon

## Resumen

SCAI 2.0 Horizon es un modelo de generación de texto desarrollado por la laboratorio independiente ProspectiveAI (Prospective Labs), presentado como la segunda generación de su familia de "arquitecturas cognitivas" tras SCAI Inception. El modelo se distribuye principalmente en formato GGUF y se etiqueta como una evolución de la arquitectura BitNet con cuantización de 1 bit (1.58-bit), orientada a inferencia 100 % local y privada en hardware de consumo. Cuenta con 2.412.820.480 parámetros totales según los pesos en safetensors, y un tamaño de repositorio de 0,9 GB, lo que es coherente con un empaquetado de muy baja precisión.

La propuesta de valor del modelo se centra en tres ejes: privacidad (sin envío de datos a la nube), eficiencia energética derivada de la cuantización extrema y una ventana de contexto ampliada respecto a la generación anterior, pensada para conversaciones largas y documentos extensos. Declara soporte únicamente para inglés y ruso.

Es relevante ahora por su enfoque en BitNet/1-bit LLM para despliegue local, una línea de investigación activa para reducir requisitos de memoria y cómputo. No obstante, la información pública es escasa: no se publican benchmarks, no se detalla la composición del dataset de entrenamiento y la licencia es propietaria con permiso solo para uso personal, lo que limita seriamente su adopción en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evolución de BitNet (transformer con pesos de 1.58-bit, según model card) |
| Parametros totales | 2.412.820.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | "ventana de atención ampliada"; valor numérico no disponible |
| Tipos de cuantizacion | 1-bit / 1.58-bit (BitNet); GGUF |
| Idiomas soportados | en, ru |
| Licencia | other (propietaria, solo uso personal; comercial bajo contrato) |
| Formato de pesos | GGUF, safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como una "evolución de BitNet", es decir, un transformer con pesos cuantizados a 1.58-bit (ternarios: -1, 0, +1), una línea derivada de los trabajos de BitNet b1.58 que busca reducir el coste de memoria y cómputo manteniendo calidad cercana a modelos de mayor precisión. El modelo se presenta como compatible con los endpoints de Hugging Face y con pipeline de text-generation conversacional, y recomienda su ejecución mediante forks especializados de `transformers` o `llama.cpp` con soporte de cuantización 1.58-bit.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal más allá de la mención genérica a una "ventana de atención ampliada". Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en diálogos largos gracias a la ventana de contexto ampliada.
- Procesamiento de documentos extensos en inglés y ruso.
- Inferencia 100 % local, sin dependencia de servicios en la nube (privacidad por diseño).
- Ejecución eficiente en hardware de consumo gracias a la cuantización 1.58-bit.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta visión, audio ni entrada de archivos multimodales: la model card lo indica explícitamente ("пока модель умеет только читать текст").
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico; los agentes autónomos se reservan para una generación posterior ("Apex").
- No se documenta modo de razonamiento explícito (thinking mode) ni etiquetas think.

## Casos de uso

- Asistente conversacional local y privado: el modelo puede gestionar diálogos multi-turno sin salir del dispositivo del usuario, adecuado para entornos donde la confidencialidad es crítica (sanidad, legal, investigación sensible).
- Procesamiento de documentos largos en ruso e inglés: resumen y extracción de información de contratos, informes o artículos, aprovechando la ventana de contexto ampliada.
- Prototipado y experimentación personal: investigadores pueden probar arquitecturas BitNet/1-bit en su propio hardware sin coste de API.
- Educación y demos offline: despliegue en aulas o entornos sin conectividad para demostrar generación de texto en local.
- Herramientas de escritorio con IA integrada: dado su reducido tamaño (0,9 GB de repo) y bajo consumo, puede embeberse en aplicaciones de escritorio de código abierto para uso personal.
- Investigación sobre cuantización extrema: sirve como referencia práctica para estudiar el comportamiento de modelos 1.58-bit en tareas de generación y conversación.
- Filtrado y clasificación de texto en pipelines locales: generación de resúmenes o reescritura de contenido en flujos batch que no requieran conexión externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~2,4 mil millones de parámetros con cuantización 1.58-bit, la huella de pesos ronda los 0,5-0,9 GB; con overhead de activaciones y contexto, se estima un consumo de 2-4 GB de VRAM/RAM, aunque no se confirma oficialmente.
- GPU recomendadas: no disponible de forma oficial; por tamaño, debería ejecutarse en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, así como en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs con 4 GB o más de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: forks de `llama.cpp` con soporte 1.58-bit, `transformers` con `trust_remote_code=True` y forks especializados; compatible con endpoints de Hugging Face. No se confirma soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SCAI 2.0 Horizon | 2,41 B | ampliado (valor no disponible) | Propietaria, solo uso personal | Hugging Face (GGUF/safetensors) |
| BitNet b1.58 (Microsoft Research) | 0,7 B / 1,3 B / 3,9 B (variantes publicadas) | 2K-4K en versiones publicadas | MIT (código y pesos de referencia) | GitHub / Hugging Face |
| Modelos pequeños tipo Llama 3.2 1B / 3B | 1,2 B / 3,2 B | 128K | Llama 3.2 Community License | Hugging Face, Ollama, vLLM |
| Qwen2.5 1.5B / 3B | 1,5 B / 3,1 B | 32K-128K | Apache 2.0 | Hugging Face, Ollama, vLLM |

La comparación es aproximada: no hay datos de rendimiento publicados para SCAI 2.0 Horizon, por lo que no puede establecerse una comparación cuantitativa fiable con las alternativas.

## Limitaciones y advertencias

- Licencia propietaria restringida a uso personal: prohibido uso comercial, integración en SaaS o APIs de pago, fine-tuning para modelos comerciales y redistribución de pesos sin contrato escrito con Prospective Labs.
- Ausencia total de benchmarks publicados: no es posible evaluar su calidad objetivamente frente a alternativas.
- Idiomas limitados a inglés y ruso; no se declara soporte de castellano ni de otros idiomas.
- Solo texto: sin capacidades multimodales (imagen, audio, archivos).
- Sin soporte documentado de tool calling, function calling ni razonamiento agéntico.
- Riesgo de alucinación: inherente a modelos generativos de este tamaño; no se documentan mitigaciones.
- Sesgos: no se documenta la composición del dataset ni evaluaciones de sesgo, por lo que se desconocen los sesgos potenciales.
- Información técnica incompleta: no se especifican tokens de entrenamiento, contexto exacto, ni detalles de alineación (RLHF/DPO).
- Fecha de creación futura (2026-12-13) y ausencia de descargas o likes: señales que sugieren un modelo recién publicado o de procedencia poco contrastada; conviene verificar la autenticidad y calidad antes de cualquier uso.
- La model card incluye lenguaje informal y afirmaciones no verificables; debe tratarse con cautela como fuente técnica.

## Enlaces

- Hugging Face: https://huggingface.co/ProspectiveAI/SCAI-2.0-Horizon
- Contacto comercial indicado en la model card: prospective.ai.labs@gmail.com
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
