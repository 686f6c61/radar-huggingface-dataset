# WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-NVFP4-NInfer-v3 es un artefacto cuantizado del modelo Tess-4.5-26B-A3B de Migel Tissera, un ajuste fino orientado a programación agéntica construido sobre Inkling 2 Mini de Thinking Machines. El modelo original cuenta con 26.400 millones de parámetros totales y 3.400 millones activos por token, lo que lo sitúa en la categoría de modelos MoE de tamaño medio con coste de inferencia reducido. Esta versión concreta, publicada por WaveCut, empaqueta el modelo, su torre de visión y dos drafters de decodificación especulativa en un único archivo de formato propietario `.ninfer` de 17,7 GiB.

La relevancia de esta ficha radica en que no se trata de una cuantización convencional en GGUF para llama.cpp, sino de un artefacto específico para el runtime NInfer-all, que emplea cuantización NVFP4 (formato de 4 bits de NVIDIA) en los expertos enrutados y Q8_0 en las capas de atención. El archivo incorpora además el drafter DSpark requantizado a IQ4_NL y el drafter DFlash2 de incoai, lo que habilita decodificación especulativa integrada sin archivos auxiliares.

El modelo soporta entrada de imagen y texto, tool calling y razonamiento multi-paso, y está pensado para ejecutarse en GPUs NVIDIA bajo Linux o Windows. Su licencia es Apache 2.0, lo que facilita el uso comercial, aunque las pruebas publicadas por el autor del artefacto se limitan a verificaciones de equivalencia numérica y no incluyen benchmarks de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE y looped-transformer (24 capas almacenadas ejecutadas como 48 visitas; las capas núcleo 6-17 se recorren tres veces) |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.400 millones (3.4B) por token |
| Longitud de contexto | Hasta 65.536 tokens configurable en `ninfer-serve` (`--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), Q8_0 (atención, head, tabla de tokens, expertos capas 20-23), FP32 (router, convoluciones, controladores de bucle, norms), BF16 (proyección de parches de visión, tablas Markov del drafter), IQ4_NL (drafter DSpark), Q8_G32 (proyecciones del drafter DFlash2); torre de visión en Q8_0 |
| Idiomas soportados | Inglés (único idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (archivo único propietario del runtime NInfer-all); el modelo base también está disponible en GGUF y NVFP4 GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 26.4B parámetros totales y 3.4B activos, derivado de Inkling 2 Mini de Thinking Machines. La innovación estructural más destacable es su naturaleza de *looped-transformer*: el archivo almacena 24 capas, pero la ejecución realiza 48 visitas, repitiendo las capas núcleo 6 a 17 tres veces. Este esquema incrementa la profundidad efectiva sin aumentar el número de tensores almacenados, lo que reduce el tamaño del archivo a costa de mayor cómputo por token.

La distribución de precisión es heterogénea y deliberada: los expertos enrutados de las capas 0-19 se almacenan en NVFP4, mientras que las capas de atención, la head, la tabla de tokens y los expertos de las capas 20-23 usan Q8_0. El router, las convoluciones, los controladores de bucle y las normas se mantienen en FP32. Según las comprobaciones del autor, los valores NVFP4 de la capa 0 igualan bit a bit el checkpoint original, mientras que los expertos de la capa 20 (MXFP8 en el checkpoint) difieren un 0,54-0,55 % de RMS relativo al convertirse a Q8_0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

El artefacto incorpora dos drafters para decodificación especulativa: DSpark (requantizado de BF16 a IQ4_NL, 373 MB frente a 749 MB) y DFlash2 de incoai, entrenado para el modelo base. La torre de visión se toma de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org y ocupa 346 MB. El archivo completo contiene 1.246 objetos: 856 FP32, 246 Q8_0, 48 BF16, 40 NVFP4, 36 Q8_G32 y 15 IQ4_NL.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de `reasoning_effort` en niveles `high` y `xhigh`.
- Programación y tareas agénticas de código: el modelo base es un ajuste fino específico para coding agéntico.
- Tool calling y function calling: verificado mediante `ninfer-serve`, con una secuencia de llamada `Read` seguida de `Bash` y respuesta basada en el contenido del archivo leído.
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` con torre de visión Q8_0; validado sobre imágenes renderizadas (gráficos, código, documentos, tablas, terminal) y fotografías.
- Decodificación especulativa integrada con dos drafters alternativos (DSpark por defecto, DFlash2 opcional vía `--spec dflash2`).
- Capacidades multilingües limitadas: solo inglés declarado, aunque las pruebas del drafter incluyeron un prompt en ruso sin degradación aparente de la salida.
- Servidor compatible con los protocolos OpenAI y Anthropic en el puerto 8080.

## Casos de uso

- Asistencia de programación agéntica en IDE o CLI: el modelo puede leer archivos, ejecutar comandos y responder a partir del resultado, como demuestra la secuencia `Read` → `Bash` → respuesta verificada por el autor. Su ventana de 65.536 tokens permite mantener el contexto de un repositorio mediano.
- Automatización de tareas de refactorización multi-archivo: con tool calling y razonamiento `xhigh`, puede encadenar lecturas, ediciones y verificaciones dentro de un pipeline de CI/CD, siempre que se le proporcionen las definiciones reales de herramientas y el directorio de trabajo en el system prompt.
- Análisis de documentación técnica y capturas: la torre de visión Q8_0 procesa gráficos, tablas, fragmentos de código y terminales renderizados con una similitud coseno media de 0,99965 frente a la torre BF16, lo que lo hace apto para extraer datos de diagramas o pantallas.
- Despliegue en estaciones de trabajo con GPU de 24 GB: con `--expert-residency host`, los expertos enrutados residen en 14,7 GiB de memoria de host fijada, permitiendo ejecutar el modelo en una RTX 3090 con 8.192 tokens de contexto y 18,0-18,7 GiB planificados en GPU.
- Servicio de inferencia compatible con OpenAI/Anthropic: al exponer ambos protocolos, puede sustituir a APIs comerciales en herramientas existentes sin cambiar el cliente, con decodificación especulativa activa para reducir latencia.
- Procesamiento por lotes de código y prosa con verificación de consistencia: los drafters DSpark y DFlash2 producen exactamente el mismo texto que la ejecución sin drafting en las pruebas realizadas, por lo que pueden activarse para acelerar sin alterar la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la información disponible. El autor del artefacto indica explícitamente que las puntuaciones de la model card de Tess fueron medidas por su autor sobre otros archivos y no dicen nada sobre este. Las únicas métricas publicadas son de equivalencia numérica y de aceptación del drafter:

| Prueba | Resultado |
|---|---|
| Aceptación DSpark BF16 (749 MB) | 667 / 3.628 (18,38 %) |
| Aceptación DSpark Q8_0 (504 MB) | 666 / 3.635 (18,32 %) |
| Aceptación DSpark IQ4_NL (373 MB, este archivo) | 666 / 3.637 (18,31 %) |
| Aceptación DSpark Q4_K (373 MB) | 662 / 3.663 (18,07 %) |
| Similitud coseno media torre de visión vs BF16 | 0,99965 |
| Percentil 1 de similitud coseno (visión) | 0,9970 |
| Mínimo de similitud coseno (visión) | 0,923 |
| RMS relativo torre de visión vs BF16 | 2,3 % |
| Diferencia expertos capa 20 (MXFP8 → Q8_0) | 0,54-0,55 % RMS relativo |

## Requisitos de hardware

- VRAM estimada: 16,4 GiB de pesos en GPU sin drafting con 8.192 tokens; 16,8 GiB con DSpark; 17,0 GiB con DFlash2. Con `--vision --max-context 65536`, 17,1 GiB de pesos y 2,64 GiB libres tras el arranque en una tarjeta de 24 GB.
- GPU recomendadas: NVIDIA con soporte CUDA. El autor ha probado el archivo en una RTX 3090 (24 GB) y ofrece imagen Docker `cuda13.4` o `cuda12.9` para Tesla V100.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y presumiblemente en RTX 4090 (24 GB); no se han publicado pruebas en tarjetas de 16 GB o menos.
- Modo de memoria reducida: `--expert-residency host` mantiene los expertos enrutados en 14,7 GiB de memoria de host fijada; el autor solo lo ha ejecutado así en una tarjeta de 24 GB.
- Opciones de despliegue: exclusivamente NInfer-all, rama `master`, release `2026-11-27.5` o posterior. Las builds estándar de NInfer rechazan el archivo. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conoce la tasa de aceptación del drafter (18,31 % con IQ4_NL), que condiciona la ganancia de la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-NVFP4-NInfer-v3 (este) | 26,4B | 3,4B | 65.536 | Apache 2.0 | `.ninfer` / NInfer-all | Incluye visión Q8_0 y dos drafters |
| migtissera/Tess-4.5-26B-A3B (base) | 26,4B | 3,4B | no disponible | Apache 2.0 | safetensors / GGUF | Modelo original sin cuantizar para NInfer |
| migtissera/Tess-4.5-26B-A3B-GGUF | 26,4B | 3,4B | no disponible | Apache 2.0 | GGUF / llama.cpp y derivados | Fuente del que se deriva este artefacto |
| Thinking Machines Inkling-2-Mini | 26,4B | 3,4B | no disponible | no disponible | safetensors / GGUF | Modelo base sobre el que se ajustó Tess |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está evaluado sistemáticamente.
- No hay benchmarks de tarea publicados para este artefacto; las puntuaciones de la model card de Tess corresponden a otros archivos y no son extrapolables.
- Dependencia total del runtime NInfer-all: las builds estándar de NInfer rechazan el archivo y no hay soporte para llama.cpp, vLLM, Ollama ni TGI.
- Requiere GPU NVIDIA; no hay soporte documentado para CPU, AMD o Apple Silicon.
- El modo `--expert-residency host` solo se ha probado en una tarjeta de 24 GB; su comportamiento en configuraciones de menor VRAM es desconocido.
- La cuantización NVFP4 de los expertos y Q8_0 de atención introducen desviaciones numéricas respecto al checkpoint (0,54-0,55 % RMS en los expertos de la capa 20); no se ha verificado la equivalencia en todas las capas.
- La torre de visión presenta un mínimo de similitud coseno de 0,923 en las nueve imágenes de prueba, lo que indica degradación puntual en algunos casos.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual para este artefacto.
- El autor recomienda encarecidamente incluir el directorio de trabajo en el system prompt y las definiciones reales de herramientas en `tools`; omitirlos degrada el comportamiento agéntico.
- La licencia Apache 2.0 del artefacto no garantiza que los pesos del modelo base o de Inkling 2 Mini tengan la misma licencia; conviene verificar las condiciones de los modelos upstream antes de un uso comercial.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3
- Modelo base Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF de Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Inkling 2 Mini (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-11-27.5: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-27.5
- Artefacto relacionado Inkling-2-Mini-UD-IQ4_XS-NInfer-v3: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
