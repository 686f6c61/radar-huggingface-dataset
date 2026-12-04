# tapsin/tapsin-01-12B-uncensored-1M

## Resumen

Tapsin-01-12B-Uncensored-1M es un modelo de lenguaje publicado por el usuario tapsin en Hugging Face, presentado por su autor como un LLM de 12 mil millones de parametros optimizado para conversacion en turco e ingles, procesamiento de contexto largo (hasta 1 millon de tokens segun la model card) y respuestas sin censura. El modelo se distribuye principalmente en formato GGUF, con un archivo principal de 5,63 GB y un proyector multimodal separado (mmproj) de 624 MB que anade procesamiento de imagenes, y esta pensado para su uso con llama.cpp y llama-cpp-python.

Existe una discrepancia relevante entre la model card y los metadatos reales del repositorio: el autor declara 12B de parametros, pero el recuento de safetensors indica 8.953.803.264 parametros (aproximadamente 9B). Ademas, la ventana de contexto declarada de 1 millon de tokens no es coherente con los ejemplos de uso de la propia model card, que invocan el modelo con `--ctx-size 1024` y `n_ctx=1024`. Estos datos deben tratarse con cautela.

El modelo se publica bajo licencia MIT, esta etiquetado como "uncensored" y "conversational", y su relevancia actual es limitada: apenas acumula 659 descargas y 3 likes, no incluye resultados de benchmarks y su model card mezcla especificaciones incompatibles entre si. Resulta util como base experimental para generacion de texto y traduccion turco-ingles en entornos locales, pero no como modelo de produccion verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (segun tags y model card); RoPE, activacion SwiGLU, tokenizer BPE |
| Parametros totales | 8.953.803.264 segun safetensors (el autor declara 12B en la model card) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 1.000.000 tokens declarados en la model card; los ejemplos de uso emplean 1.024 tokens |
| Tipos de cuantizacion | Q4_K_M (por defecto segun la model card); formato GGUF |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (principal) y safetensors (repositorio); precision declarada BF16/FP16 |

## Arquitectura y entrenamiento

La informacion disponible describe un transformer decoder-only con embeddings posicionales rotatorios (RoPE), activacion SwiGLU y tokenizer BPE, siguiendo el patron de la familia Llama que aparece en las etiquetas del repositorio. La model card menciona un proyector multimodal (mmproj) que anade capacidad de procesamiento de imagenes, aunque no se detalla la arquitectura del encoder visual ni como se integra con el decoder.

No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset (solo se cita "turco web, contenido tecnico y codigo abierto"), ni si hubo etapas de RLHF, DPO o ajuste de instrucciones. Tampoco se documenta el proceso de "eliminacion de censura" mas alla de la etiqueta uncensored. La ausencia de estos datos impide evaluar la calidad y la procedencia del entrenamiento, y la discrepancia entre los 12B declarados y los aproximadamente 9B reales sugiere que la model card no fue revisada tecnicamente.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con enfasis en respuestas multi-turno.
- Traduccion bidireccional turco-ingles segun la model card.
- Generacion de codigo, depuracion y diseno de arquitectura de software (declarado, sin benchmarks).
- Escritura creativa: poesia, relatos y guiones.
- Analisis de datos y redaccion de informes (declarado).
- Procesamiento de imagenes mediante el proyector multimodal mmproj (declarado, sin detalles tecnicos).
- Respuestas sin censura en temas sensibles (etiqueta uncensored).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Traduccion turco-ingles en local: el modelo declara soporte nativo de ambos idiomas y puede desplegarse con llama.cpp en una maquina sin GPU dedicada, lo que lo hace adecuado para traduccion de documentos internos con requisitos de privacidad.
- Generacion creativa en turco: poesia, relatos y guiones aprovechando el ajuste conversacional y la ausencia de filtros, util para prototipado de contenido editorial.
- Asistencia de codigo en entornos aislados: la model card declara capacidad de escritura y depuracion de codigo; al ejecutarse en local con GGUF, permite autocompletado sin enviar codigo a servicios externos.
- Experimentacion con modelos sin censura: investigacion sobre comportamiento de modelos sin alineacion, analisis de sesgos y evaluacion de riesgos en entornos controlados.
- Procesamiento de imagenes sencillo: con el proyector mmproj se pueden hacer descripciones o preguntas basicas sobre imagenes en un pipeline llama.cpp, aunque sin garantias de calidad documentadas.
- Chatbot de prototipo en turco: gracias a su tamano (~9B reales) y cuantizacion Q4_K_M, cabe en GPUs de consumo y permite levantar demos conversacionales rapidas con llama-cpp-python.
- Analisis de documentos largos (con reservas): si la ventana de 1M tokens fuese real, permitiria resumir documentos extensos; sin embargo, los ejemplos de la model card usan 1.024 tokens, por lo que este caso debe validarse antes de usarse en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla de rendimiento de la model card recoge metricas de inferencia, no de calidad:

| Metrica | Valor declarado |
|---|---|
| Throughput (CPU) | ~5-10 tokens/s |
| Throughput (GPU) | ~50-100 tokens/s |
| Memoria en carga completa | 12-14 GB |
| Cuantizacion por defecto | Q4_K_M |

## Requisitos de hardware

- VRAM estimada: 12-14 GB para carga completa segun la model card; el archivo GGUF Q4_K_M ocupa 5,63 GB, por lo que la inferencia cuantizada puede requerir bastante menos memoria que la cifra declarada.
- GPU recomendadas: no especificadas por el autor. Por tamano (~9B reales), una RTX 3090 o RTX 4090 (24 GB) permite cargar el modelo cuantizado con margen; una RTX 4060 Ti de 16 GB deberia ser suficiente para Q4_K_M.
- GPU de consumo: si, cabe en GPUs consumer de 12-16 GB con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (principal, con soporte mmproj), llama-cpp-python, y presumiblemente cualquier runtime compatible con GGUF (Ollama, LM Studio) aunque no se documenta explicitamente. vLLM y TGI no estan confirmados para este modelo.
- Latencia y throughput: ~5-10 tokens/s en CPU y ~50-100 tokens/s en GPU, segun la model card.

## Comparativa con modelos similares

No hay datos de benchmarks que permitan una comparacion de rendimiento fiable. A continuacion se comparan caracteristicas objetivas con alternativas de tamano y proposito similares:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tapsin-01-12B-Uncensored-1M | ~9B reales (12B declarados) | 1M declarado (1.024 en ejemplos) | tr, en | MIT | GGUF, safetensors |
| Llama 3.1 8B | 8B | 128K | multilingue | Llama 3.1 Community License | safetensors, GGUF |
| Mistral 7B / Nemo 12B | 7B / 12B | 32K / 128K | multilingue | Apache 2.0 | safetensors, GGUF |
| Qwen2.5 7B | 7B | 128K | multilingue (incluye turco) | Apache 2.0 | safetensors, GGUF |

La principal diferencia de Tapsin es su licencia MIT (mas permisiva que la de Llama 3.1) y su enfoque en turco, pero carece de benchmarks publicados y de documentacion tecnica solida frente a estas alternativas, que cuentan con evaluaciones extensas y soporte de la comunidad.

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 12B pero los safetensors suman ~8,95B; conviene verificar el modelo antes de dimensionar infraestructura.
- Contexto no verificado: los 1M tokens declarados no son coherentes con los ejemplos de uso (1.024 tokens); asumir una ventana real de 1M sin pruebas puede provocar degradacion o errores.
- Riesgo de alucinacion: sin benchmarks ni datos de entrenamiento documentados, no hay evidencia de fiabilidad en tareas factuales.
- Modelo sin censura: la ausencia de alineacion aumenta el riesgo de generar contenido toxico, ilegal o danino; requiere filtros externos en cualquier despliegue publico.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de mitigacion de sesgos.
- Idiomas limitados: solo turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Documentacion deficiente: la model card mezcla afirmaciones incompatibles y no incluye evaluaciones, lo que dificulta la reproducibilidad.
- Licencia MIT: permite uso comercial, pero el autor remite a un archivo LICENSE no incluido en la informacion disponible; conviene verificar los terminos exactos en el repositorio.
- Baja traccion: 659 descargas y 3 likes indican escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tapsin/tapsin-01-12B-uncensored-1M
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
