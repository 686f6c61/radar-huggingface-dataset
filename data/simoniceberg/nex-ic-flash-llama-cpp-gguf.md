# simoniceberg/Nex-IC-Flash-llama.cpp-GGUF

## Resumen

Nex-IC-Flash-llama.cpp-GGUF es una conversión independiente a formato GGUF del modelo Nex-IC-Flash de Nex-AGI, un modelo multimodal (image-text-to-text) especializado en diseño de circuitos integrados analógicos, digitales y físicos, incluyendo tareas de RTL y EDA. La conversión la publica el usuario simoniceberg y está pensada para ejecutarse con llama.cpp, con cuantizaciones calibradas específicamente para las proyecciones de expertos enrutados del modelo.

El modelo base utiliza la arquitectura Qwen3.8 Flash Next, con 176.943.899.520 parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de gran escala con arquitectura MoE (mezcla de expertos). La conversión incluye dos presets de cuantización (Q4_K_M e IQ3_S) más un proyector de visión opcional en BF16, y una tabla de búsqueda n-gram de 28,8 GB en IQ4_NL embebida en cada archivo de texto.

Su relevancia radica en ser una de las pocas alternativas abiertas orientadas específicamente a generación de código RTL y diseño analógico de circuitos, un nicho donde la mayoría de modelos generalistas rinden de forma limitada. No obstante, los resultados publicados por el autor de la conversión muestran un rendimiento modesto en las pruebas cortas realizadas, lo que conviene tener en cuenta antes de adoptarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.8 Flash Next (transformer con mezcla de expertos, según la model card) |
| Parámetros totales | 176.943.899.520 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de ejecución usa `-c 49152`) |
| Tipos de cuantización | Q4_K_M (112,82 GB), IQ3_S (88,96 GB); proyector de visión en BF16 (0,91 GB); tabla n-gram IQ4_NL de 28,8 GB incluida en cada archivo de texto |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (para llama.cpp); el modelo base está en BF16 |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3.8 Flash Next, que según la model card corresponde a un diseño con proyecciones de expertos enrutados (MoE). La conversión a GGUF se realizó desde los pesos originales en BF16 y aplica una calibración específica para IC (circuitos integrados) en las proyecciones de expertos enrutados, lo que sugiere un ajuste orientado a preservar la calidad en tareas de diseño de circuitos tras la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La conversión incluye una tabla de búsqueda n-gram en IQ4_NL de 28,8 GB que el autor recomienda cargar con mmap y carga diferida desde almacenamiento SSD local rápido, leyendo filas bajo demanda.

## Capacidades

- Generación de texto y razonamiento general, orientado a tareas de ingeniería.
- Generación de código RTL (Verilog/SystemVerilog) para diseño digital de circuitos.
- Diseño analógico de circuitos integrados (tareas tipo AnalogPortBench).
- Diseño físico de circuitos integrados (EDA).
- Procesamiento de imágenes mediante el proyector de visión opcional (pipeline image-text-to-text), orientado a leer esquemáticos y diagramas de circuitos.
- Modo conversacional (etiqueta `conversational` en el Hub).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de modo razonamiento desactivable mediante el flag `--reasoning off` en llama.cpp (la model card menciona etiquetas think).
- Multilingüe: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Generación de código RTL en flujos de diseño digital: el modelo puede producir módulos Verilog/SystemVerilog a partir de descripciones en lenguaje natural, integrándose en pipelines de verificación donde se ejecuten tareas tipo CVDP. Su calibración específica para proyecciones de expertos en IC lo hace más adecuado que modelos generalistas para este dominio.
- Asistencia en diseño analógico de circuitos: con el proyector de visión activado, el modelo puede interpretar esquemáticos sintéticos o diagramas de circuitos y responder preguntas sobre ellos, como la lectura de etiquetas de resistencia en esquemáticos.
- Revisión y depuración de esquemáticos: el modelo puede procesar imágenes de diagramas de circuitos y generar explicaciones o sugerencias de corrección, útil en entornos EDA donde se combinan capturas de esquemáticos con consultas textuales.
- Automatización de tareas EDA en local: al ejecutarse con llama.cpp en hardware como DGX Spark con GB10, permite desplegar un asistente de diseño de circuitos sin dependencia de APIs externas, con control total sobre los datos.
- Generación de documentación técnica de circuitos: el modelo puede redactar descripciones de módulos RTL o de bloques analógicos a partir de código o esquemáticos, acelerando la creación de documentación en proyectos de IC.
- Prototipado conversacional de diseños: gracias a su naturaleza conversacional y a la ventana de contexto configurable (el ejemplo usa 49.152 tokens), puede mantener sesiones multi-turno para iterar sobre un diseño de circuito, refinando especificaciones y código RTL.
- Evaluación comparativa de cuantizaciones en entornos de investigación: los dos presets publicados (Q4_K_M e IQ3_S) permiten a investigadores medir el impacto de la cuantización en tareas de RTL y analog, con resultados publicados para CVDP easy y AnalogPortBench.

## Benchmarks y rendimiento

Resultados publicados por el autor de la conversión (una respuesta por tarea, temperatura cero, razonamiento desactivado; límites de 2.048 tokens para RTL y 4.096 para analog):

| Preset | CVDP easy | AnalogPortBench | Respuestas analog en límite de tokens |
|---|---:|---:|---:|
| Q4_K_M | 23/40 | 2/54 | 0 |
| IQ3_S | 17/40 | 0/54 | 23 |

Notas del autor: las 40 tareas CVDP easy no incluían código de partida; se ejecutaron los 54 prompts públicos de AnalogPortBench. El autor advierte que estas pruebas cortas difieren de las evaluaciones de agentes y razonamiento extendido de Nex-AGI y no permiten aislar el impacto de la cuantización. En visión, se compararon los 448.931.056 valores del proyector con el original; ambos modelos leyeron correctamente dos etiquetas de resistencia distintas en esquemáticos sintéticos idénticos, aunque esta comprobación no establece precisión en esquemáticos o layouts complejos.

No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 112,82 GB en disco; IQ3_S ocupa 88,96 GB. Ambos incluyen una tabla n-gram IQ4_NL de 28,8 GB que se recomienda cargar con mmap y carga diferida desde SSD local rápido, lo que reduce la RAM necesaria en el momento de la carga.
- GPU recomendadas: el autor probó llama.cpp (commit 8f3abef) en un DGX Spark con NVIDIA GB10. Por el tamaño de los pesos, se requiere hardware de gama alta con memoria unificada o múltiples GPU; no cabe en GPU de consumo convencionales.
- ¿Cabe en consumer GPU? No con los presets publicados (mínimo 88,96 GB de pesos más la tabla n-gram); no es viable en RTX 4090 (24 GB) ni en GPUs de consumo similares.
- Opciones de despliegue: llama.cpp (llama-server), con flags recomendados `-ngl 99 -lm mmap --lazy-mode on --parallel 4 -c 49152 --fit off --cache-ram 0 --reasoning off --jinja --no-context-shift`. Existe una release separada para el runtime DwarfStar (simoniceberg/Nex-IC-Flash-GGUF).
- Latencia y throughput: no disponibles. El ejemplo de ejecución usa `--parallel 4` y contexto de 49.152 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Nex-IC-Flash (nex-agi/Nex-IC-Flash) es la alternativa directa sin cuantizar, en BF16, con evaluaciones de agentes y razonamiento extendido publicadas por Nex-AGI. Otras alternativas de la misma categoría (modelos orientados a RTL/EDA) no están disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nex-IC-Flash-llama.cpp-GGUF (Q4_K_M) | 176.943.899.520 (totales) | no disponible | Qwen Community License 1.0 | GGUF | Hugging Face |
| Nex-IC-Flash-llama.cpp-GGUF (IQ3_S) | 176.943.899.520 (totales) | no disponible | Qwen Community License 1.0 | GGUF | Hugging Face |
| Nex-IC-Flash (base, BF16) | 176.943.899.520 (totales) | no disponible | Qwen Community License 1.0 | BF16 | Hugging Face |

## Limitaciones y advertencias

- Rendimiento modesto en las pruebas publicadas: 2/54 en AnalogPortBench con Q4_K_M y 0/54 con IQ3_S; el autor indica que ninguno de los presets rindió bien en la prueba corta de analog.
- IQ3_S repitió elementos de circuito con frecuencia y alcanzó el límite de salida en 23 de 54 tareas analógicas; el autor recomienda empezar por Q4_K_M si cabe en memoria.
- Las pruebas publicadas son cortas y no permiten aislar el impacto de la cuantización frente al modelo base; no sustituyen a las evaluaciones de agentes y razonamiento extendido de Nex-AGI.
- La comprobación de visión se limitó a dos etiquetas de resistencia en esquemáticos sintéticos; no establece precisión en esquemáticos o layouts complejos.
- Riesgo de alucinación en diseños generados: el autor advierte explícitamente de verificar de forma independiente cualquier diseño generado antes de usarlo.
- Restricciones de licencia: Qwen Community License 1.0 incluye condiciones de uso comercial que deben respetarse; se debe conservar la licencia y la atribución a Qwen (Copyright (c) 2026 Qwen).
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto oficial no disponible; el ejemplo de ejecución usa 49.152 tokens, pero no se confirma como máximo del modelo.
- Requisitos de almacenamiento y memoria muy elevados (mínimo 88,96 GB de pesos más 28,8 GB de tabla n-gram), lo que limita el despliegue a hardware de gama alta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente (creada el 2026-12-20) sin validación comunitaria extensa.

## Enlaces

- Hugging Face (conversión GGUF): https://huggingface.co/simoniceberg/Nex-IC-Flash-llama.cpp-GGUF
- Modelo base Nex-IC-Flash: https://huggingface.co/nex-agi/Nex-IC-Flash
- Modelo base (revisión concreta): https://huggingface.co/nex-agi/Nex-IC-Flash/tree/70ebbec752ece1b3c94b2e25b5fdde2acc588051
- Release DwarfStar: https://huggingface.co/simoniceberg/Nex-IC-Flash-GGUF
- llama.cpp (commit probado): https://github.com/ggml-org/llama.cpp/tree/8f3abefc738d5bd2a69160ec861281716094ece5
- Detalles de benchmarks y conversión: BENCHMARKS.md (en el repositorio del modelo)
- Mediciones: measurements.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
