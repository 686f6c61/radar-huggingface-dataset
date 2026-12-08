# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs, orientada específicamente a la inferencia en aceleradores Tenstorrent Tensix mediante la pila de software tt-metal y ttnn. No se trata de un modelo nuevo: los pesos, la tokenizador y el comportamiento funcional derivan del Phi-4-mini-instruct original de Microsoft, pero los tensores de las capas MLP y de atención se han recodificado en formatos de coma flotante por bloques (block floating point) propios del hardware Tensix, concretamente bfloat4_b y bfloat8_b.

El objetivo es doble: reducir la huella de memoria del modelo (de aproximadamente 8,9 GB en el repositorio a 3,444 GB empaquetado en el formato BFP4) y permitir que las matrices se carguen directamente en la DRAM del dispositivo Tensix sin conversiones intermedias costosas. Para ello se emplea una técnica de cuantización post-entrenamiento basada en GPTQ adaptada a los formatos de bloque de Tenstorrent, distribuida como código abierto en el repositorio tensix-bfp-gptq.

Con 4.450.618.368 parámetros totales, el modelo conserva la arquitectura transformer densa del Phi-4-mini, con una ventana de contexto de 4.096 tokens en generación estándar (ampliable mediante el adaptador de reconstrucción de prefijo incluido). Es relevante para equipos que despliegan LLM sobre hardware Tenstorrent y necesitan una alternativa ligera y con licencia MIT, aunque su alcance es acotado: solo inglés, sin tool calling documentado en esta ficha y con una pérdida de calidad medible frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Phi-4-mini-instruct) |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en generación estándar; el adaptador install_prefix_rebuild reconstruye el prefijo al cruzar ese umbral para generación con caché larga |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto en bf16); también se mencionan bfloat8_b y bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (pesos); adaptador y herramientas Apache 2.0 |
| Formato de pesos | safetensors (carpeta bfp4/), con metadatos quant4.json y model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Phi-4-mini-instruct de Microsoft: un transformer denso de aproximadamente 4.450 millones de parámetros, diseñado para instrucciones y razonamiento ligero. Xylolabs no reentrena el modelo; aplica una cuantización post-entrenamiento con GPTQ adaptada a los formatos de bloque de Tenstorrent. En concreto, las capas MLP se almacenan en bfloat4_b (bloques de 4 bits con exponente compartido) y las capas de atención en bfloat8_b, mientras que el resto de tensores permanece en bf16. El resultado se empaqueta en 3,444 GB, frente a los 8,9 GB del repositorio completo.

La innovación técnica principal es el formato block floating point nativo de Tensix, que permite cargar las matrices directamente en la DRAM del dispositivo mediante ttnn.as_tensor con layout TILE_LAYOUT, sin necesidad de desempaquetar a coma flotante estándar. La calidad de la cuantización se mide con divergencia KL frente al modelo BF16 sobre 16.312 posiciones de un conjunto de referencia inglés/coreano, con un valor medio de 0,0502733368136. El adaptador install_prefix_rebuild, instalado en tiempo de ejecución, reconstruye el prefijo de la caché KV cuando la generación supera los 4.096 tokens, lo que permite mantener coherencia en contextos largos pese a la ventana nativa.

## Capacidades

- Generación de texto en inglés con calidad cercana al Phi-4-mini-instruct original, aunque degradada por la cuantización BFP4.
- Razonamiento de propósito general y respuesta a instrucciones conversacionales.
- Generación de código y matemáticas básicas, heredadas del modelo base.
- Generación con caché de prefijo larga gracias al adaptador install_prefix_rebuild, que reconstruye el prefijo al cruzar los 4.096 tokens.
- Ejecución nativa en aceleradores Tenstorrent Tensix mediante ttnn, con carga directa de tensores en formatos bfloat4_b y bfloat8_b.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo directamente sobre NPUs Tensix usando ttnn, aprovechando la carga nativa de matrices en bfloat4_b y bfloat8_b para evitar conversiones en tiempo de ejecución.
- Prototipado de asistentes conversacionales en inglés: el modelo responde a instrucciones multi-turno con un template de chat estándar, adecuado para demos y entornos de desarrollo sobre aceleradores Tenstorrent.
- Generación de texto con caché larga: gracias a install_prefix_rebuild, se puede usar para tareas que requieren prefijos de más de 4.096 tokens, como resúmenes de documentos extensos o conversaciones con historial amplio.
- Evaluación de cuantización BFP4: sirve como referencia para medir la degradación (KL de 0,0503 frente a BF16) al comparar con el modelo original, útil en investigación sobre formatos de bloque.
- Docencia y experimentación con block floating point: el repositorio incluye pack_tensix.py y verify_grid.py para inspeccionar y verificar el empaquetado de matrices, lo que facilita su uso en cursos y laboratorios sobre cuantización.
- Despliegue con licencia permisiva: al ser MIT, se puede integrar en productos comerciales internos sin las restricciones de licencias copyleft, siempre que se respete la atribución.
- Generación de código en pipelines ligeros: para tareas acotadas de autocompletado o generación de snippets en inglés, con la salvedad de que no se documenta tool calling.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 3,444 GB |
| KL media frente a BF16 | 0,0502733368136 |
| Posiciones evaluadas en KL | 16.312 (16 secuencias, referencia inglés/coreano) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a BENCHMARKS.md para la comparación completa con rivales, pero ese contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM/DRAM estimada: 3,444 GB de pesos empaquetados en BFP4; en el dispositivo Tensix se cargan en DRAM del acelerador, no en VRAM de GPU convencional.
- GPU recomendadas: no aplica para el formato BFP4 nativo; para ejecución en GPU habría que usar el modelo base o convertir los pesos, lo cual no está documentado en esta ficha.
- Cabe en consumer GPU: no está documentado para este formato; el modelo base Phi-4-mini-instruct sí cabe en GPUs de consumo, pero esta variante está pensada para Tensix.
- Opciones de despliegue: ttnn sobre tt-metal (dispositivo Tensix), y Transformers 5.23.0 con dtype bfloat16 y device_map="auto" para ejecución en CPU/GPU con el adaptador install_prefix_rebuild.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 | 4,45 B | 4.096 (ampliable con adaptador) | BFP4/BFP8 | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-mini-instruct | 3,8 B aprox. (modelo base) | 128 K en el original | bf16 | MIT | GPU/CPU |
| Versiones GGUF/AWQ de Phi-4-mini | 3,8 B aprox. | variable | 4-8 bits | MIT | GPU/CPU |

La comparación con alternativas de la misma categoría (por ejemplo, Llama-3.2-3B o Qwen2.5-3B) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el formato BFP4 nativo para Tensix y la reducción de tamaño, a costa de una ventana de contexto efectiva menor y una pérdida de calidad medida por KL.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantización BFP4 introduce una divergencia medible frente a BF16 (KL media de 0,0503), lo que puede degradar tareas sensibles a la precisión, como matemáticas o código complejo.
- La ventana de contexto nativa es de 4.096 tokens; para contextos mayores es necesario instalar el adaptador install_prefix_rebuild, y no se documenta el comportamiento más allá de ese umbral.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- El formato BFP4 está atado al hardware Tensix; su uso en GPU o CPU requiere el modelo base o conversiones no documentadas.
- Requiere Transformers 5.23.0 y la ruta del adaptador en sys.path; versiones anteriores pueden no funcionar.
- Aunque la licencia es MIT, el adaptador y las herramientas son Apache 2.0, y se debe citar el modelo original de Microsoft.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia de pesos: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks (referenciado, no incluido en los datos): BENCHMARKS.md en el repositorio del modelo
