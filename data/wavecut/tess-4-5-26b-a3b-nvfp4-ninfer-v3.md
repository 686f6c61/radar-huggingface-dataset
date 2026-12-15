# WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-NVFP4-NInfer-v3 es un artefacto cuantizado en formato `.ninfer` (v3) del modelo Tess-4.5-26B-A3B de Migel Tissera, un fine-tune orientado a agentes y programación construido sobre Inkling 2 Mini de Thinking Machines. El modelo es un transformer con arquitectura MoE y capas en bucle (*looped transformer*), con 26.400 millones de parámetros totales y 3.400 millones activos por token, y capacidades de visión, tool calling y razonamiento. Este artefacto concreto, publicado por WaveCut, empaqueta en un único archivo el modelo cuantizado en NVFP4, la torre de visión en Q8_0 y dos drafters de decodificación especulativa (DSpark y DFlash2).

La relevancia de este artefacto radica en que reduce el peso del modelo a 17,7 GiB (18.995.885.056 bytes) frente a los 37,9 GB del repositorio, y añade decodificación especulativa integrada, lo que permite servir un modelo de 26B con visión y contexto de hasta 65.536 tokens en GPUs de consumo. La contrapartida es que el artefacto solo funciona con NInfer-all, un fork del motor NInfer, y no con la versión upstream.

La licencia es Apache 2.0, el idioma declarado es inglés y el pipeline es image-text-to-text. El modelo base es migtissera/Tess-4.5-26B-A3B y el artefacto se creó el 27 de noviembre de 2026 y se actualizó el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped transformer); 24 capas almacenadas ejecutadas como 48 visitas (las capas 6-17 se recorren tres veces) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | Hasta 65.536 tokens (configurado con `--max-context 65536` en los ejemplos de ejecución) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (capas 0-19); Q8_0 en atención, head, tabla de tokens y expertos de capas 20-23; Q8_0 en torre de visión; IQ4_NL en drafter DSpark; Q8_G32 en proyecciones del drafter DFlash2; FP32 en router, convoluciones, controladores de bucle y normas; BF16 en tablas de Markov, convoluciones y codebooks |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (1.246 objetos: 856 FP32, 246 Q8_0, 48 BF16, 40 NVFP4, 36 Q8_G32, 15 IQ4_NL); el modelo base se distribuye en GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con una innovación estructural: capas en bucle. Almacena 24 capas pero las ejecuta como 48 visitas, recorriendo las capas 6-17 tres veces. Los expertos enrutados de las capas 0-19 están cuantizados en NVFP4, mientras que la atención, la head, la tabla de tokens y los expertos de las capas 20-23 usan Q8_0. Los routers, convoluciones, controladores de bucle y normas se mantienen en FP32 para preservar precisión en los mecanismos de enrutamiento y control.

Tess-4.5-26B-A3B es un fine-tune de Inkling 2 Mini de Thinking Machines orientado a agentes y programación. La torre de visión es idéntica tensor a tensor a la del modelo base y se incluye en Q8_0 (346 MB, frente a 642 MB en BF16). El artefacto incorpora dos drafters de decodificación especulativa: DSpark (re-cuantizado a IQ4_NL con cuantización ponderada por entrada, 373 MB frente a 749 MB en BF16) y DFlash2 de incoai (Q8_G32 en proyecciones, BF16 en convoluciones y codebooks). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Programación y tareas de código, orientado a flujos agenticos.
- Visión: entrada image-text-to-text mediante torre de visión Q8_0.
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa integrada con dos drafters (DSpark y DFlash2), activable o desactivable (`--spec dflash2 --draft-min-p 0.5` o `--spec none`).
- Multilingüe limitado: solo inglés declarado.
- Servidor compatible con protocolos OpenAI y Anthropic en el puerto 8080.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para historiales largos e integración de documentos de referencia, con tool calling para consultar sistemas internos.
- Generación de código en producción: su orientación agentica y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para revisión de código, generación de parches y ejecución de tareas multi-paso sobre repositorios.
- Asistentes de programación con visión: combinando la torre de visión y el razonamiento, puede analizar capturas de pantalla de interfaces, diagramas de arquitectura o errores en pantalla y proponer correcciones de código.
- Agentes autónomos de investigación: el modo de razonamiento y el soporte multi-paso permiten descomponer tareas complejas, invocar herramientas y sintetizar resultados en una ventana de contexto amplia.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer información de facturas, formularios o gráficos y responder preguntas sobre ellos en inglés.
- Despliegue en GPU de consumo: con 17,7 GiB en un único archivo y decodificación especulativa, es adecuado para prototipado y despliegue local en estaciones de trabajo con GPU NVIDIA, reduciendo costes frente a modelos de mayor tamaño.
- Servicio de inferencia compatible con OpenAI/Anthropic: el servidor NInfer-all expone ambos protocolos, lo que facilita sustituir backends existentes en aplicaciones ya integradas con esas APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 17,7 GiB (18.995.885.056 bytes); se necesita VRAM suficiente para el archivo más el contexto KV. Con contexto de 65.536 tokens, la VRAM requerida será notablemente superior a los 17,7 GiB del peso.
- GPU recomendadas: NVIDIA con soporte CUDA; el ejemplo de Docker menciona `cuda13.4` y `cuda12.9` para una Tesla V100.
- Cabe en GPU de consumo: sí, en GPUs NVIDIA con al menos ~24 GB de VRAM para el peso, aunque el contexto largo exige más memoria. No se especifican modelos concretos de consumo.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master`, release `2026-11-27.5` o posterior), mediante binario `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. La versión upstream de NInfer rechaza el archivo. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se menciona que DSpark redacta mientras se ejecuta una petición y que `--expert-residenc` (texto truncado en la model card) permite reducir memoria GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-NVFP4-NInfer-v3 (este) | 26,4B / 3,4B | hasta 65.536 | Apache 2.0 | `.ninfer` v3 / NInfer-all | Incluye visión, dos drafters, cuantización NVFP4 |
| migtissera/Tess-4.5-26B-A3B (base) | 26,4B / 3,4B | no disponible | Apache 2.0 | GGUF / safetensors | Modelo base sin cuantizar; sin drafters integrados |
| Inkling 2 Mini (Thinking Machines) | no disponible | no disponible | no disponible | GGUF (mmproj Q8_0) | Modelo original sobre el que se hace el fine-tune |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | no disponible | drafter DFlash2 | Solo drafter de decodificación especulativa, no modelo completo |

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all (fork de iamwavecut); la versión upstream de NInfer lo rechaza. Requiere la release `2026-11-27.5` o posterior.
- Solo soporta inglés de forma declarada; el rendimiento en otros idiomas no está garantizado.
- La cuantización NVFP4 en expertos y Q8_0 en atención puede introducir degradación de calidad frente al modelo en BF16; no se publican evaluaciones comparativas.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos de benchmarks que permitan cuantificarlo.
- La model card incluye una petición de patrocinio del autor del fork, lo que indica que el mantenimiento del motor depende de financiación externa; riesgo de discontinuidad.
- El tokenizador, la plantilla de chat y la configuración de generación provienen de Tess (revisión `aa468276`); cambios en el modelo base podrían no reflejarse.
- La torre de visión es idéntica a la del modelo base; no se ha re-entrenado para el fine-tune.
- El drafter DSpark está re-cuantizado a 4 bits (IQ4_NL), lo que puede afectar la tasa de aceptación de la decodificación especulativa.
- Uso comercial permitido por Apache 2.0, pero sujeta a las condiciones de la licencia del modelo base y de los componentes de terceros (DFlash2 de incoai, torre de visión de ggml-org).
- No hay soporte declarado para ecosistemas de despliegue estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad en producción.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3
- Modelo base Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release concreta `2026-11-27.5`: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-27.5
- Contacto del autor del fork: https://selit.ski/#contact
