# WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3

## Resumen
Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3 es un artefacto de cuantización GGUF de Inkling 2 Mini, un modelo de lenguaje de Thinking Machines de arquitectura looped mixture-of-experts (MoE) con 26.4B parámetros totales y 3.4B activos por token, preparado específicamente para el motor NInfer-all, fork de NInfer mantenido por WaveCut. El artefacto empaqueta la cuantización UD-Q2_K_XL de Unsloth, la torre de visión en Q8_0 del release original, el drafter DSpark del release y el drafter DFlash2 de incoai para decodificación especulativa.

Resuelve el problema de ejecutar un MoE multimodal con razonamiento y tool calling en GPUs de consumo: los 24.8 GiB de pesos del original se reducen a un archivo de 10.8 GB. La arquitectura looped transformer ejecuta 24 capas almacenadas como 48 visitas (preludio 0-5, núcleo 6-17 tres veces con los mismos pesos, coda 18-23), con historias independientes de claves, valores y convolución por visita.

Es relevante porque demuestra que un modelo de 26.4B con visión, razonamiento y soporte de agentes puede correr en hardware consumer, aunque con una dependencia estricta: solo funciona en NInfer-all, no en NInfer upstream ni en llama.cpp mainline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas almacenadas, 48 visitas; preludio 0-5, núcleo 6-17 x3, coda 18-23) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B |
| Longitud de contexto | Limitada a 1.024 posiciones en todas las capas salvo 5, 11, 17 y 23, que cubren todas las posiciones; no disponible la longitud máxima total |
| Tipos de cuantizacion | Matrices en GGUF UD-Q2_K_XL (Q8_0, Q6_K); torre de visión en Q8_0; DFlash2 en Q8_G32; DSpark en layout mainline de llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 para NInfer (biblioteca ninfer) |
| Atencion | 24 cabezas de query sobre 8 cabezas KV de 128, sin rotación, tabla aprendida de 1.024 distancias, attention sinks |
| Tamaño del repo | 10.8 GB (10.8 GiB según el autor) |
| Decodificacion especulativa | DSpark por defecto (un request), DFlash2 via --spec dflash2, o por búsqueda de contexto |

## Arquitectura y entrenamiento
Inkling 2 Mini es un looped transformer con mezcla de expertos: 24 capas almacenadas que se recorren como 48 visitas, aplicando tres veces el núcleo (capas 6-17) con los mismos pesos. Cada visita mantiene sus propias historias de claves, valores y convolución, lo que da al modelo profundidad efectiva sin aumentar el número de parámetros almacenados. La atención usa 24 cabezas de query sobre 8 cabezas KV de dimensión 128, sin rotary embedding, con una tabla aprendida de 1.024 distancias y attention sinks; solo las capas 5, 11, 17 y 23 atienden a todas las posiciones, mientras el resto se limita a 1.024.

El artefacto no reentrena ni recuantiza las matrices: conserva los bloques ggml del GGUF de Unsloth byte a byte y el motor multiplica los bloques in situ. Solo el drafter DFlash2 se cuantiza, pasando sus proyecciones de BF16 a filas de 8 bits en grupos de 32 (Q8_G32). No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

## Capacidades
- Generación de texto con modo de razonamiento en bloques dedicados del propio modelo.
- Capacidades multimodales de imagen a texto mediante la torre de visión del release.
- Tool calling: los bloques JSON de llamada a herramientas se devuelven como tool calls en formato OpenAI, con argumentos estrictos y salida estructurada.
- Decodificación especulativa con dos drafters (DSpark y DFlash2) o por búsqueda de contexto.
- Modelo de decisiones tipadas y reranking expuestos por NInfer.
- Carga de expertos enrutados configurable: en GPU, en memoria anfitriona fijada (pinned) o leídos directamente del archivo.
- Concurrencia de 1 a 64 peticiones simultáneas con reutilización de prefijo del prompt.
- Capacidades multilingües: no disponible.

## Casos de uso
- Atención al cliente multidemanda: NInfer-all atiende de 1 a 64 peticiones concurrentes con reutilización de prefijo, ideal para un servicio multi-turno de bajo coste cuando la conversación no supera la ventana de 1.024 tokens en la mayoría de capas.
- Agente con tool calling: los bloques JSON de llamada se traducen a tool calls OpenAI con argumentos estrictos, de modo que un agente multi-paso sobre APIs externas puede integrarse sin capa de parseo propia.
- Análisis de imágenes y documentos: la torre de visión en Q8_0 permite extraer texto o responder preguntas sobre capturas, tablas o formularios dentro del mismo flujo de texto.
- Asistente con razonamiento visible: el modo de razonamiento en bloques propios permite auditar cadenas de pensamiento en tareas de clasificación o decisión con criterios exigentes.
- Sistemas de reranking y decisión tipada: las interfaces de decisiones tipadas y reranking de NInfer cubren ordenación de candidatos o triaje de tickets sin añadir modelo aparte.
- Prototipado y tuning de MoE en GPU de consumo: el archivo de 10.8 GB permite experimentar con un MoE multimodal de 26.4B en una tarjeta de 12-16 GB cargando expertos en memoria fijada o del archivo.
- Servicio de inferencia de bajo coste en GPU consumer: con cuantización de 2 bits y decodificación especulativa DSpark/DFlash2 se obtiene un punto de equilibrio de calidad y latencia para pruebas de producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se ofrece una métrica de fidelidad de la cuantización: Unsloth midió para UD-Q2_K_XL una divergencia KL media de 0.0595 frente a UD-Q8_K_XL y el mismo token de mayor probabilidad en el 91.6 % de las posiciones. UD-Q2_K_XL es la cuantización de 2 bits más grande, 1.1 GB por encima de UD-IQ1_M.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo completo ocupa 10.8 GB; con contexto y búferes de cómputo, se requieren aproximadamente 12-14 GB si todos los expertos residen en GPU. Cargando expertos en memoria fijada o leyéndolos del archivo, el requisito de VRAM baja a la parte activa más pesos no expertos, aunque la latencia crece según la memoria disponible.
- GPU recomendadas: Ampere o superior con 12-24 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, L40S, A6000, H100) usando la imagen Docker cuda13.4 de NInfer-all. Para Pascal y Volta existe la imagen cuda12.9, pero no hay datos de rendimiento publicados en esas arquitecturas.
- ¿Cabe en GPU consumer? Sí, según el tamaño del archivo de 10.8 GB y la gestión por capas de expertos de NInfer y NInfer-all; el autor indica ejecuciones con expertos en GPU, en memoria anfitriona fijada o leídos del archivo.
- Opciones de despliegue: NInfer-all (rama master de iamwavecut/ninfer-all), con binarios de sus releases o la imagen ghcr.io/iamwavecut/ninfer-all:cuda13.4. NInfer upstream no lo soporta. No hay soporte documentado en vLLM, llama.cpp, llama.cpp server ni Ollama.
- Versiones mínimas de motor: release 2026-11-24.1 o posterior para el drafter DSpark (layout mainline de llama.cpp); 2026-11-24.7 o posterior para DFlash2 (--spec dflash2). El release 2026-11-24.6 ejecutó el UD-IQ4_XS convertido igual con DSpark y con --spec none, obteniendo el mismo texto que 2026-11-24.7; releases anteriores no se probaron.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini UD-Q2_K_XL (este) | 26.4B totales, 3.4B activos | 1.024 por capa salvo 4 capas globales | Apache-2.0 | Solo NInfer-all, 10.8 GiB | Multimodal, DSpark y DFlash2; KL 0.0595 vs Q8 |
| Inkling-2-Mini UD-IQ1_M | 26.4B / 3.4B activos | Igual, según modelo base | Apache-2.0 | NInfer-all, 8.9 GiB | 1.1 GB menos, cuantización de 1 bit extremo |
| Inkling-2-Mini UD-Q8_K_XL | 26.4B / 3.4B activos | Igual, según modelo base | Apache-2.0 | NInfer-all, 19.1 GiB | Referencia de fidelidad para la KL |
| Inkling-2-Mini UD-Q3_K_XL | 26.4B / 3.4B activos | Igual, según modelo base | Apache-2.0 | NInfer-all, 14.1 GiB | Compromiso calidad-VRAM |
| Inkling-2-Mini UD-IQ4_XS | 26.4B / 3.4B activos | Igual, según modelo base | Apache-2.0 | NInfer-all, 16.0 GiB | Probado con 2026-11-24.6 y 2026-11-24.7 |
| Inkling-2-Mini GSQ-RCO IQ2_S | 26.4B / 3.4B activos | Igual, según modelo base | Apache-2.0 | NInfer-all, 9.8 GiB | Cuantización alternativa de 2 bits |

No se dispone de comparativa con modelos de otras familias (Llama, Qwen, Mistral) al tratarse de datos no disponibles. Las alternativas mostradas son artefactos del mismo modelo base en distintos niveles de cuantización y motores.

## Limitaciones y advertencias
- Dependencia estricta del motor: stock NInfer rechaza el archivo. La familia Inkling 2 únicamente existe en la línea de NInfer-all (rama master de iamwavecut/ninfer-all). Sin ese motor, el archivo no puede ejecutarse.
- Restricción de versión: DSpark requiere release 2026-11-24.1 o posterior; DFlash2 (--spec dflash2) requiere 2026-11-24.7 o posterior. Versiones anteriores no fueron probadas.
- Ventana de atención: las capas 0-4, 6-10, 12-16 y 18-22 se limitan a 1.024 posiciones; solo las capas 5, 11, 17 y 23 atienden a todas. Contextos largos compuestos por capas locales pueden degradarse.
- Cuantización agresiva de 2 bits: la KL media de 0.0595 frente a Q8 indica una pérdida no trivial; en tareas de precisión (código, matemáticas, argumentos de herramientas) conviene validar contra Q3/Q4 antes de producción.
- Riesgo de alucinación: no disponible información específica; como modelo de lenguaje generativo, aplica el riesgo habitual y debe validarse.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza calidad en castellano.
- Licencia Apache-2.0 del modelo base, permisiva para uso comercial, pero el software NInfer-all y su licencia no se detallan en la información disponible.
- Viabilidad económica del proyecto: el autor declara buscar patrocinadores a largo plazo. El mantenimiento del fork y de las releases puede depender de ese apoyo.
- Advertencia de seguridad: el repositorio incluye enlaces externos; conviene verificar las direcciones antes de ejecutar binarios.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [GGUF de Unsloth](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- [NInfer (upstream)](https://github.com/Neroued/ninfer)
- [NInfer-all](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Contacto de patrocinio del autor](https://selit.ski/#contact)
- Otros artefactos: [UD-IQ1_M](https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all), [GSQ-RCO IQ2_S](https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all), [GSQ-RCO IQ3_S](https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all), [APEX-I MiniPlus V2.1](https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all), [UD-Q3_K_XL](https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all), [UD-IQ4_XS](https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all), [UD-Q8_K_XL](https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all)
