# Wolkyen/Neptun3-One

## Resumen

Neptun3 One es un modelo de lenguaje compacto de aproximadamente 354 millones de parámetros desarrollado por Wolkyen, distribuido en formato GGUF y pensado para inferencia en CPU, dispositivos edge y despliegues locales de latencia ultrabaja. Se construye sobre la arquitectura `Lfm2ForCausalLM`, un diseño híbrido de 16 capas que intercala bloques de convolución corta con bloques de atención completa con grouped-query attention (GQA), lo que reduce el crecimiento del KV-cache y acelera el prefill en hardware modesto.

El modelo declara una ventana de contexto nativa de 128.000 tokens (`rope_theta` de 1.000.000), vocabulario de 65.536 entradas con embeddings atados y soporte nativo de tool calling mediante formato ChatML con etiquetas específicas para listas de herramientas y respuestas de herramientas. Wolkyen publica un espectro completo de cuantizaciones, desde BF16/FP16 hasta IQ2_XS, con variantes IQ calibradas mediante una importance matrix real generada a partir del GGUF FP16 sobre WikiText-2.

Su relevancia actual reside en la combinación de tamaño reducido (archivos desde ~127 MiB en IQ2_XS hasta ~679 MiB en FP16), contexto muy amplio para su clase y un consumo de memoria que permite ejecutarlo en equipos sin GPU dedicada. La licencia Apache-2.0 facilita su integración comercial, aunque el soporte de idiomas declarado se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2ForCausalLM` híbrida (16 capas: 10 de convolución corta, 6 de atención completa con GQA) |
| Parametros totales | ~354.483.968 (~350M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (`max_position_embeddings: 128000`, `rope_theta: 1.000.000`) |
| Tipos de cuantizacion | BF16, FP16, Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_XS (las IQ calibradas con imatrix real) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 3,3 GB con múltiples variantes); no se indica disponibilidad de safetensors en la información proporcionada |
| Tamano oculto / FFN | 1024 / 6656 (SwiGLU) |
| Cabezas de atencion | 16 query heads / 8 KV heads (GQA) |
| Vocabulario | 65.536 (embeddings atados) |
| Contexto de entrenamiento | no disponible |

## Arquitectura y entrenamiento

Neptun3 One emplea una arquitectura híbrida de 16 capas que combina 10 bloques de convolución corta con 6 bloques de atención completa. La atención usa 16 cabezas de consulta y 8 cabezas de clave/valor (GQA), con un tamaño oculto de 1024 y una FFN SwiGLU de 6656. Esta mezcla busca acelerar el prefill y contener el crecimiento del KV-cache, algo especialmente relevante en CPU y dispositivos edge, donde el coste de memoria de la atención domina el rendimiento. El vocabulario de 65.536 tokens con embeddings atados reduce el peso de la matriz de salida.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se documenta el proceso de cuantización: las variantes IQ3_M, IQ3_XS, IQ3_XXS, IQ2_M e IQ2_XS se calibran con una importance matrix real generada desde `Neptun3-One-FP16.gguf` sobre WikiText-2, lo que según el autor preserva la precisión en anchos de bit bajos. El modelo soporta ChatML (`<|im_start|>` / `<|im_end|>`) y etiquetas específicas de tool calling (`<|tool_list_start|>`, `<|tool_response_start|>`).

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Tool calling / function calling nativo mediante etiquetas dedicadas en el prompt.
- Razonamiento de un solo paso y tareas de instrucción simples; el razonamiento multi-paso complejo es limitado por el tamaño.
- Contexto largo de hasta 128.000 tokens, útil para resúmenes o recuperación sobre documentos extensos.
- Inferencia en CPU y dispositivos edge con footprint de memoria reducido.
- Compatibilidad con endpoints OpenAI a través de `llama-server` (`--jinja`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistentes locales en dispositivos edge: con cuantizaciones IQ3_XS o Q4_K_M (~176-219 MiB) el modelo cabe en Raspberry Pi, mini-PC o móviles de gama alta, ofreciendo chat offline sin dependencia de la nube.
- Clasificación y enrutamiento de texto en pipelines: su baja latencia y tool calling permiten usarlo como primer eslabón que decide qué herramienta o modelo mayor invocar, reduciendo coste en arquitecturas multi-modelo.
- Extracción de información de documentos largos: la ventana de 128k tokens permite procesar contratos, informes o transcripciones completas en una sola pasada, aunque conviene validar la fidelidad en contextos muy extensos.
- Autocompletado y generación asistida en editores: el tamaño reducido y la velocidad de decodificación en CPU lo hacen apto para sugerencias en tiempo real dentro de IDE o herramientas de escritura.
- Prototipado rápido y pruebas de concepto: la licencia Apache-2.0 y el formato GGUF facilitan desplegar un endpoint compatible con OpenAI en minutos con `llama-server`, sin GPU.
- Moderación y filtrado ligero: puede usarse como clasificador de seguridad o de intención en el borde, marcando contenido antes de enviarlo a modelos mayores.
- Agentes simples con herramientas: el soporte nativo de tool calling permite construir flujos de un solo paso (consultar una API, formatear una respuesta) en entornos con recursos muy limitados.

## Benchmarks y rendimiento

La model card incluye una sección titulada "16k Context Speed Benchmark (NVIDIA GeForce RTX 3060 12 GB)", pero en la información proporcionada no se incluyen los valores numéricos de esa medición. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima según cuantización (contexto 2k): ~320 MB (IQ2_XS), ~360 MB (IQ3_XS), ~420 MB (Q4_K_M), ~600 MB (Q8_0), ~900 MB (FP16/BF16).
- VRAM/RAM mínima según cuantización (contexto 8k): ~520 MB (IQ2_XS), ~560 MB (IQ3_XS), ~620 MB (Q4_K_M), ~800 MB (Q8_0), ~1,1 GB (FP16/BF16).
- El autor indica que RAM mínima en CPU y VRAM mínima con offload completo (`-ngl 99`) son aproximadamente iguales: tamaño del archivo más 150-250 MB de overhead a 2k de contexto, o 300-450 MB a 8k con KV-cache `q8_0` o `f16`.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 12 GB (usada por el autor para el benchmark de velocidad a 16k), RTX 4090, e incluso iGPU y aceleradores integrados.
- Despliegue recomendado con `llama.cpp`: `llama-cli` para chat y `llama-server` para endpoint compatible con OpenAI, con flags `-fa on`, `--jinja`, `-ctk q8_0 -ctv q8_0`.
- No se documentan cifras de throughput o latencia en la información disponible, salvo la existencia de un benchmark de velocidad a 16k de contexto cuya tabla no se ha facilitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neptun3 One | ~354M | 128k | Apache-2.0 | GGUF | Híbrido conv + GQA, tool calling nativo, cuantizaciones IQ con imatrix |
| Qwen2.5-0.5B | ~494M | 32k (versión base) | Apache-2.0 | safetensors, GGUF | Mayor tamaño, sin arquitectura híbrida; multilingüe |
| SmolLM2-360M | ~362M | 8k | Apache-2.0 | safetensors, GGUF | Tamaño comparable, contexto mucho menor |
| LFM2-350M (base de Liquid AI) | ~350M | 32k (según versión) | Licencia específica de Liquid AI | safetensors, GGUF | Arquitectura de origen en la que se basa Neptun3 One |

No se dispone de resultados de benchmarks comparativos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Al ser un modelo de ~350M, puede fallar en razonamiento multi-paso complejo, matemáticas avanzadas, recuperación factual de nicho y tareas de horizonte largo.
- Las cuantizaciones de 2 y 3 bits (IQ2_M, IQ2_XS, IQ3_XXS) degradan de forma notable la coherencia y la precisión factual; verificar salidas cuando la exactitud importe.
- Soporte de idiomas limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a modelos pequeños; no debe usarse como fuente de verdad sin verificación externa.
- Aunque la ventana es de 128k tokens, la calidad en contextos muy largos no está validada con benchmarks públicos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos de la arquitectura base LFM2 de Liquid AI si se redistribuye o modifica.
- El modelo tiene pocas descargas y likes en Hugging Face (959 descargas, 1 like en el momento de la consulta), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Wolkyen/Neptun3-One
- Web del autor (Neptun3): https://wolkyen.com/neptun3
- Web del autor: https://wolkyen.com
- No se han encontrado en la información proporcionada enlaces a papers, repositorios de código o demos adicionales.
