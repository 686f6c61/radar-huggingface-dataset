# scottlowry/Qwen3.8-Flash-Next-oQ4e-ngram-mtp

## Resumen

Qwen3.8-Flash-Next-oQ4e-ngram-mtp es una cuantización de precisión mixta publicada por el usuario scottlowry sobre un modelo base denominado Qwen3.8-Flash-Next, del que no se aporta información adicional en la model card. La ficha distribuida en Hugging Face contiene únicamente los detalles del proceso de cuantización: no incluye descripción del modelo original, autoría del modelo base, datos de entrenamiento ni resultados de evaluación. El checkpoint completo ocupa 178,1 GB y declara 180.000 millones de parámetros lógicos, aunque ese recuento no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

El artefacto está pensado para ejecutarse con MLX, la librería de Apple para inferencia en silicio unificado, y emplea la herramienta oQ (oMLX v0.8.6rc2) para aplicar cuantización de precisión mixta. La peculiaridad principal es la inclusión de una tabla de embeddings N-gram de 51.200 millones de parámetros que se mantiene en BF16 y que representa el 57,5 % del almacenamiento total, además de una cabeza MTP (multi-token prediction) de 2.607 millones de parámetros y un codificador visual de 449 millones.

Su relevancia es acotada: se trata de un experimento de cuantización con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta útil como referencia técnica para quienes estudian estrategias de cuantización mixta con embeddings N-gram y decodificación especulativa vía MTP en el ecosistema MLX, pero no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base no se describe; el checkpoint incluye componentes de lenguaje, visión y cabeza MTP) |
| Parametros totales | 180.000 millones lógicos (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ: affine 4-bit grupo 64 (123,313B), affine 8-bit grupo 128 (0,241B), affine 8-bit grupo 64 (4,731B), BF16 (51,716B), I64 (trazas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |
| Bits efectivos por peso | 4,700 excluyendo la tabla N-gram; 7,914 en el checkpoint completo |
| Tamano del repositorio | 178,1 GB (165,841 GiB) |
| Componentes | Lenguaje 125,744B (73,259 GB); N-gram embedding 51,200B (102,400 GB); visión 0,449B (0,898 GB); cabeza MTP 2,607B (1,513 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento: la model card solo documenta la cuantización. A partir de los componentes del checkpoint se puede inferir que el modelo original es multimodal (incluye un módulo de visión de 449 millones de parámetros), que incorpora una cabeza de predicción multi-token (MTP) de 2.607 millones de parámetros, presumiblemente para decodificación especulativa, y que utiliza una tabla de embeddings N-gram de gran tamaño (51.200 millones de parámetros lógicos) mantenida en BF16.

La innovación técnica documentada es la estrategia de cuantización mixta de oQ: el 68,5 % de los pesos lógicos se almacena en affine 4-bit con grupo de 64 (4,50 bits efectivos), un 2,8 % en affine 8-bit (8,25-8,50 bits efectivos) y un 28,7 % se conserva en BF16 (16 bits). La tabla N-gram, que domina el almacenamiento con 95,4 GiB, queda íntegramente en BF16, lo que explica que el promedio efectivo suba de 4,700 a 7,914 bits por peso al contabilizar el checkpoint completo.

## Capacidades

- Generación de texto: presumible por el componente de lenguaje de 125,744B, aunque no hay documentación que lo confirme.
- Procesamiento visual: el checkpoint incluye un módulo de visión de 0,449B de parámetros.
- Predicción multi-token: la cabeza MTP de 2,607B sugiere soporte de decodificación especulativa o generación de varios tokens por paso.
- Embeddings N-gram: la tabla de 51,200B apunta a un mecanismo de recuperación o memorización léxica de gran escala.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (etiquetas think), audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación en cuantización mixta: el checkpoint sirve como caso de estudio reproducible de la herramienta oQ, con una distribución de bits documentada al detalle (4-bit, 8-bit y BF16 por componente) que permite analizar el impacto del tamaño de grupo y de la preservación en BF16 sobre la calidad.
- Evaluación de embeddings N-gram a gran escala: la tabla de 51.200 millones de parámetros en BF16 permite estudiar si el almacenamiento léxico masivo compensa la cuantización agresiva del resto de la red en tareas de recuperación o memorización.
- Pruebas de decodificación especulativa con MTP: la cabeza de 2,607B permite medir la aceleración y la tasa de aceptación de la predicción multi-token en MLX frente a decodificación autoregresiva estándar.
- Desarrollo y depuración en Apple Silicon: al estar empaquetado para MLX, es adecuado para validar pipelines de inferencia local en equipos con memoria unificada amplia, sin depender de CUDA.
- Análisis multimodal controlado: el módulo de visión de 0,449B permite estudiar cómo afecta la cuantización del backbone de lenguaje a la calidad de las respuestas sobre imágenes.
- Referencia para pipelines de compresión: equipos que diseñen sus propias recetas de cuantización pueden usar la tabla de distribución de bits como plantilla para decidir qué capas mantener en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint completo pesa 165,841 GiB, por lo que la inferencia requiere al menos unos 166 GiB de memoria disponible, más overhead de activaciones y caché KV (no cuantificados en la información disponible).
- La tabla N-gram en BF16 consume por sí sola 95,368 GiB, lo que domina los requisitos y hace inviable reducir el peso total con una cuantización más agresiva del lenguaje.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (M-series con memoria unificada), no a GPUs NVIDIA.
- Cabe en GPU consumer: no. Ninguna GPU de consumo actual dispone de 166 GiB de memoria; en Apple Silicon requeriría configuraciones de memoria unificada muy alta (no confirmadas para este tamaño).
- Opciones de despliegue: MLX (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible y poco probable dado el formato y el tamaño.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base ni ofrece alternativas comparables; además, el recuento de parámetros no está verificado y no se han publicado benchmarks, por lo que cualquier comparación cuantitativa sería especulativa.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el modelo base: se desconoce su arquitectura, datos de entrenamiento, licencia e idiomas, lo que impide evaluar su idoneidad para cualquier uso.
- Licencia no declarada: no se puede asumir permiso para uso comercial ni para redistribución; en ausencia de licencia, los derechos quedan reservados por defecto.
- Recuento de parámetros sin verificar: los 180.000 millones lógicos no deben usarse para estimar VRAM ni rendimiento.
- Riesgo de alucinación: no evaluable sin benchmarks ni model card del modelo original.
- Sesgos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- El tamaño de 178,1 GB y el formato MLX restringen su uso a entornos con memoria unificada muy amplia; no es desplegable en infraestructura GPU convencional sin conversión.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad ni de que el checkpoint se haya probado más allá de su creación.
- La cuantización mixta puede degradar la calidad de forma desigual entre componentes; no se aportan evaluaciones comparativas frente al modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scottlowry/Qwen3.8-Flash-Next-oQ4e-ngram-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
