# reah74/Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt-16GB

## Resumen

Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt-16GB es un empaquetado cuantizado no oficial, publicado por el usuario reah74, del checkpoint Blackfrost-Research/Hy4.1-flash-DERISKED, que a su vez deriva de tencent/Hy4.1-flash. El modelo es un transformer MoE multimodal de arquitectura `hy4flash` (`HYV4FlashForConditionalGeneration`) con 42 capas (1 densa y 41 MoE), 512 expertos enrutados con top-16 más 1 compartido, anchura latente de 1536, 12 capas de atención MLA dispersa y 30 de SWA, 4 capas de Engram y una torre de visión SigLIP2. El checkpoint de origen declara 220,26B de parámetros en BF16 (410,29 GiB).

La relevancia de este paquete concreto es la cuantización selectiva: solo los expertos enrutados se comprimen con STQ-Trellis `PAIR1` a una media efectiva de 2,504573 bits por peso, mientras el tronco denso, el Engram, la visión y el drafter DFly2.1 se mantienen en Q8_0/BF16. El resultado es un empaquetado único de 113,3433 GiB (121,701 GB) que el autor ha verificado en una RTX 5080 de 16 GB con una compilación estándar de Basalt v0.11.0.

El modelo está orientado a tareas de image-text-to-text con contexto declarado de 1M tokens y soporte multilingüe (inglés, coreano, chino), y se distribuye bajo Tencent Hy License 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `hy4flash` (`HYV4FlashForConditionalGeneration`): 42 capas (1 densa + 41 MoE), 12 MLA dispersas + 30 SWA, 4 capas Engram, torre de visión SigLIP2 |
| Parámetros totales | 220,26B (checkpoint BF16 de origen) |
| Parámetros activos | No disponible (512 expertos enrutados top-16 + 1 compartido; cifra de activos no publicada) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | Expertos enrutados: STQ-Trellis `PAIR1` W16, `experts.layout` v8 por experto, IDs de tipo 192..212 (n=34..52, 2,125–3,25 bpw); tronco denso y atención: Q8_0/BF16; embeddings: Q8_0 en fichero; cabeza de salida: BF16 en fichero, Q8_0 al cargar; Engram: F8_E4M3_RAW; Routers/norms/hyper-connections/biases: F32/BF16; visión: BF16; drafter DFly2.1: BF16 en disco, redondeado a Q4_0/Q8_0 al cargar |
| Idiomas soportados | Inglés, coreano, chino, multilingüe |
| Licencia | Tencent Hy License, Version 1.0 (`LICENSE`) |
| Formato de pesos | Basalt v2 STQ-Trellis (sección `stq`, fichero único); secciones `vision/mmproj` y `dfly`; no es GGUF ni safetensors |
| Biblioteca | basalt (v0.11.0, commit `b561e055e8`) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 121,7 GB (empaquetado final: 113,3433 GiB, 121.701.391.187 bytes) |
| SHA-256 del paquete | `e4dac2eaad0797d7506df7c9c71f6ecd28d0062e65b459a9f6aaeacf3a0a4f95` |
| Modelo base | Blackfrost-Research/Hy4.1-flash-DERISKED, revisión `7b551c3bd6fea8db2df37846b3c4be3c26a1dd17` |

## Arquitectura y entrenamiento

La arquitectura `hy4flash` combina un bloque denso (capa 0) con 41 capas de mezcla de expertos que enrutan cada token hacia 16 expertos de los 512 disponibles más un experto compartido. La atención alterna 12 capas de MLA dispersa con 30 capas de SWA, y el modelo integra una tabla Engram de 4 capas en las posiciones 1, 11, 21 y 31 con 59,009 GiB en formato `F8_E4M3_RAW`. La torre de visión es SigLIP2 más un proyector multimodal de 0,973 GiB en BF16, y se incluye un drafter DFly2.1 de 1,587 GiB en BF16 pensado para decodificación especulativa.

El entrenamiento original del modelo base no se detalla en la información disponible: no se publican número de tokens, composición del dataset ni si se emplearon RLHF o DPO. Lo que sí documenta esta ficha es el proceso de cuantización. Los 41 × 512 expertos enrutados se cuantizaron directamente desde los safetensors BF16 de DERISKED, usando como señal de importancia relativa las tablas de asignación por capa de GSQ-RCO de ISTA-DASLab. El mapa monótono `m = clip(0,75 × score + 0,7035, 2,125, 3,25)` se redondea a la rejilla de 0,125 bpw con n par entre 34 y 52, calibrado para que la media ponderada real sobre 20.992 expertos (incluidas las vectores FP16 `suh`/`svh`) sea de 2,504573 bpw. Dentro de cada capa, el 25% de expertos más calientes según el perfil `hy4flash-42x512.prof` sube a n+2 y el 25% más fríos baja a n−2, siempre que la tasa base no esté en el límite de 34. El autor declara explícitamente que esto no es una reimplementación de GSQ ni de RCO, que no contiene pesos GGUF de ISTA-DASLab ni pesos STQ de florian862-art, y que la refinación por experto es una mejora neutra en presupuesto solo para STQ.

La sección STQ ocupa 43,3213 GiB (46.515.879.936 bytes) con 20.992 expertos y 62.976 matrices. El bpw efectivo del paquete completo es 4,4203, inflado por los 59,01 GiB del Engram y por el tronco denso en Q8_0/BF16. La preservación de DERISKED se apoya en que solo 50 de 1.968 tensores (16 de 132 shards) fueron modificados respecto a upstream; como la lista exacta de esas 50 claves no se publica, el paquete protege toda la clase de residual-writers manteniendo el tronco denso fuera de STQ.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 220,26B con 1M tokens de contexto.
- Comprensión de imágenes a través de la torre SigLIP2 y el proyector multimodal; el pipeline es image-text-to-text.
- Entrada solo de imagen: Basalt Hy4.1 no soporta entrada de vídeo.
- Decodificación especulativa mediante el drafter DFly2.1 incluido en el paquete, verificada por el autor.
- Multilingüe con foco en inglés, coreano y chino.
- Memoria de contexto extendida mediante las 4 capas Engram en las posiciones 1, 11, 21 y 31.
- Enrutamiento fino por token con top-16 sobre 512 expertos, lo que permite activar una fracción pequeña del total de parámetros en cada paso.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos largos con imágenes intercaladas: el contexto de 1M tokens permite procesar manuales, informes o expedientes completos junto con sus figuras, y la torre SigLIP2 resuelve gráficos y tablas escaneadas en la misma pasada.
- Atención al cliente multilingüe: el soporte de inglés, coreano y chino cubre mercados asiáticos y globales con un único modelo, manteniendo conversaciones multi-turno largas gracias al contexto de 1M.
- Generación de código asistida por capturas de pantalla: la combinación de visión y contexto largo permite pasar una captura de un error de compilación o de una interfaz y obtener una explicación y un parche, aunque el soporte de tool calling no está documentado.
- Extracción estructurada de información de formularios y facturas: el pipeline image-text-to-text admite enviar la imagen y pedir un JSON con los campos relevantes; el tamaño del contexto permite procesar lotes de documentos en una sola ventana.
- Investigación y resumen técnico: con 1M de contexto se pueden resumir artículos completos, patentes o libros técnicos acompañados de diagramas, usando la torre de visión para las figuras.
- Despliegue en estación de trabajo con GPU de consumo: el empaquetado cabe en 16 GB de VRAM según la verificación del autor en una RTX 5080, lo que habilita prototipos locales de un MoE de 220B sin clúster.
- Evaluación comparativa de cuantizaciones: el paquete incluye un plan de control con tasa uniforme por capa, útil para medir el impacto de la refinación por experto en tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente una medida de fidelidad de la cuantización sobre una muestra de 25 expertos (NMSE medio 0,03204 con el plan refinado), así que no hay datos de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM estimada: el autor verifica el paquete en una RTX 5080 de 16 GB con Basalt v0.11.0. El fichero pesa 113,3433 GiB, pero la carga usa `--ple-io direct` para leer el Engram por filas sin cargarlo en RAM (0 GiB de RAM adicional) y el drafter DFly2.1 ocupa unos 0,87 GiB de VRAM al redondearse a Q4_0/Q8_0. La VRAM exacta por componente no está publicada.
- GPU recomendadas: RTX 5080 de 16 GB está verificada. Para las demás (A100, H100, RTX 4090, etc.) no hay datos.
- GPU de consumo: sí, la RTX 5080 de 16 GB está confirmada como suficiente.
- Opciones de despliegue: Basalt v0.11.0 compilado con `BASALT_MODELS=hy4flash;qwen4exp;gemma4;museglimmer` y sin parches de código. No hay soporte documentado para vLLM, llama.cpp ni Ollama, ya que el formato no es GGUF.
- Entorno de prueba del autor: Windows 11, RTX 5080 16 GB, Ryzen 9 7900, 64 GB de RAM.
- Latencia y throughput: no disponible, más allá de la verificación de que la decodificación especulativa con DFly2.1 funciona.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| reah74/Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt-16GB | 220,26B totales (activos no disponibles) | 1M | STQ-Trellis 2,50 bpw en expertos + Q8_0/BF16 en el resto | Tencent Hy License 1.0 | Basalt v2 (fichero único) |
| Blackfrost-Research/Hy4.1-flash-DERISKED | 220,26B | 1M (heredado de upstream) | BF16 nativo (410,29 GiB) | Tencent Hy License 1.0 | safetensors |
| tencent/Hy4.1-flash | No disponible | 1M | BF16 | Tencent Hy License 1.0 | safetensors |
| Builds GGUF de ISTA-DASLab (referencia de importancia) | No disponible | No disponible | Tipos escalares GGUF IQ2_XXS / IQ2_S por capa | No disponible | GGUF |

El paquete de reah74 es la única variante cuantizada con detalle técnico disponible en la información. No hay datos de modelos comparables de otros autores con los que contrastar rendimiento.

## Limitaciones y advertencias

- Es un empaquetado no oficial: el autor no pertenece a Tencent ni a Blackfrost-Research, y el modelo base ya es una modificación (DERISKED) del original.
- La refinación por experto con ±2 no equivale a una asignación RCO por experto; no debe interpretarse como tal.
- La lista exacta de las 50 claves modificadas en DERISKED no está publicada, por lo que la preservación de mejoras de DERISKED se basa en una protección heurística de conjunto.
- La conversión del Engram a `F8_E4M3_RAW` solo reproduce exactamente el 6,24% de los valores, con un error RMS relativo del 2,658%; puede degradar tareas que dependan fuertemente de la memoria de contexto extendida.
- Los expertos enrutados están a 2,125–3,25 bpw, tasas muy agresivas que pueden afectar al razonamiento complejo; el autor reporta NMSE medio de 0,03204 en una muestra de solo 25 expertos.
- El soporte de vídeo no existe en Basalt Hy4.1: solo se aceptan imágenes.
- El tool calling, el modo de razonamiento extendido y las capacidades de agente no están documentados.
- Licencia Tencent Hy License 1.0: el uso comercial está sujeto a sus términos; conviene revisar el fichero `LICENSE` antes de producción.
- Requiere el binario Basalt compilado con el modelo `hy4flash` habilitado; no funciona con herramientas habituales como llama.cpp, Ollama o vLLM.
- Riesgo de alucinación, sesgos conocidos y limitaciones idiomáticas más allá del trío inglés, coreano y chino: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/reah74/Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt-16GB
- Modelo base: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Upstream: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: fichero `LICENSE` en el repositorio del modelo
- Papers, blogs, repos y demos adicionales: no disponible
