# WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3

## Resumen

Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3 es un artefacto de inferencia publicado por WaveCut para su motor NInfer-all, un fork del motor NInfer. Empaqueta el modelo Gemma 4 26B-A4B en su variante QAT (quantization-aware training) y "uncensored" de HauhauCS, junto con el drafter MTP (multi-token prediction) y el proyector de visión que acompañan a la release original, todo en formato GGUF y consumido por una librería propietaria del ecosistema NInfer.

El modelo subyacente es un Gemma 4 de arquitectura MoE con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos (de ahí "A4B"), con 30 bloques de atención (25 de ventana deslizante y 5 de atención completa) y 128 expertos enrutados por bloque. La variante "uncensored" elimina los rechazos del modelo instruct original, y la cuantización QAT preserva el comportamiento del modelo entrenado a baja precisión.

Su relevancia es doble: por un lado, demuestra que es posible ejecutar un MoE multimodal de 26B en una GPU de consumo (RTX 3090) combinando cuantización QAT, decodificación especulativa con MTP y un motor optimizado; por otro, muestra el coste de ese enfoque, ya que el artefacto solo funciona con un fork concreto del motor (NInfer-all), no con llama.cpp, Ollama ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 30 bloques de atención (25 sliding-window, 5 full-attention) y 128 expertos enrutados por bloque |
| Parametros totales | 26B (nombre del modelo) |
| Parametros activos | ~4B (nombre "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT; pesos en Q4_K, Q6_K, Q8_0, Q5_0 y Q4_0 segun componente; drafter Q4_0; vision tower en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (matrices ggml con bloques propios del motor NInfer) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B en su versión instruct y multimodal: 30 bloques de atención, de los cuales 25 usan ventana deslizante y 5 atención completa, con 128 expertos enrutados por bloque en el MLP. El artefacto incluye tres componentes diferenciados: el modelo principal (atención con Q, K y salida en Q4_K y V en Q6_K o Q4_K según bloque; MLP denso con gate/up en Q4_K y down en Q8_0 o Q5_0; tabla de tokens y cabeza atada en Q6_K; normas, router y escalas en FP32), un drafter MTP de cuatro bloques y anchura 1024 que lee la propia caché KV del modelo para decodificación especulativa, y un proyector de visión de 27 bloques y anchura 1152 con matrices BF16 y normas FP32, idéntico byte a byte al mmproj QAT de Google.

La cuantización es de tipo QAT (quantization-aware training), por lo que el modelo fue entrenado teniendo en cuenta la precisión reducida y no es una cuantización post-entrenamiento clásica. El artefacto no re-cuantiza: cada matriz conserva los bloques ggml de la release original y el motor multiplica los bloques in-place. La variante "uncensored" procede de HauhauCS, que eliminó los rechazos del modelo instruct; "Balanced" indica el compromiso entre capacidad y censura. Se desconoce el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal: acepta texto, imágenes y vídeo (pipeline `image-text-to-text`).
- Razonamiento con modo thinking: el razonamiento se emite en un canal propio cuando la petición activa el modo pensamiento.
- Tool calling y function calling: las llamadas en el markup de Gemma se devuelven como tool calls en formato OpenAI.
- Salida estructurada (structured output).
- Decodificación especulativa con MTP (`--spec mtp`) para acelerar la generación.
- Codificación de imágenes y vídeo mediante el vision tower (`--vision`).
- Servicio concurrente de una a ocho peticiones con reutilización de prefijo de prompt (incluidas imágenes).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo con RTX 3090: el artefacto está desarrollado y medido para esa GPU, de modo que un investigador puede ejecutar un MoE de 26B con visión y tool calling sin depender de la nube.
- Análisis de imágenes y vídeo en pipelines de investigación: el vision tower codifica imágenes y vídeo junto al texto, útil para descripción de contenido, extracción de información o anotación asistida.
- Agentes con tool calling: las llamadas en markup de Gemma se traducen a tool calls OpenAI, lo que permite integrar el modelo en frameworks de agentes existentes sin adaptadores propios.
- Generación de código con razonamiento activado: el canal de thinking separado facilita depurar cadenas de razonamiento en tareas de programación.
- Procesamiento por lotes con prefijos compartidos: la reutilización de prefijo de prompt, imágenes incluidas, reduce el coste en escenarios con instrucciones o documentos repetidos.
- Experimentación con decodificación especulativa: el drafter MTP incluido permite medir el impacto de la decodificación especulativa en throughput sin entrenar un drafter propio.
- Evaluación de modelos sin censura para investigación de seguridad: la variante uncensored permite estudiar comportamientos de rechazo y sesgo en un modelo de tamaño medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 53,4 GB e incluye modelo principal, drafter y proyector de visión. El modelo principal en Q4_K/Q6_K/Q8_0 mixto debería caber en una GPU de 24 GB junto con el drafter y el proyector, aunque no se especifica el reparto exacto por componente.
- GPU recomendadas: RTX 3090 (familia desarrollada y medida en esa GPU); builds para RTX 40 y RTX 50 compilan pero no están medidas.
- Cabe en GPU de consumo: sí, según el autor, en RTX 3090.
- Opciones de despliegue: únicamente NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`, build compatible 2026-12-17.4 o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). Las builds estándar de NInfer rechazan el archivo; llama.cpp, Ollama, vLLM y TGI no están soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP (base) | 26B totales / ~4B activos | no disponible | gemma | Hugging Face, formato GGUF |
| Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3 (este) | 26B totales / ~4B activos | no disponible | gemma | Solo NInfer-all |
| Modelos Gemma 4 oficiales de Google | no disponible | no disponible | gemma | Múltiples motores (llama.cpp, vLLM, etc.) |

El artefacto se diferencia de la release base en que añade el drafter MTP y el proyector de visión en un único paquete y en que solo es consumible por NInfer-all. Frente a los modelos Gemma 4 oficiales, pierde portabilidad a cambio de un motor especializado con decodificación especulativa y visión integradas.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: las builds estándar de NInfer rechazan el archivo y otros motores no lo soportan. La familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea del fork.
- La variante "uncensored" elimina los rechazos del modelo instruct, lo que aumenta el riesgo de contenido inapropiado o dañino en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados.
- Idiomas soportados no disponibles.
- Licencia Gemma: existen restricciones de uso comercial y una política de uso aceptable que deben revisarse antes de desplegar.
- El autor advierte de que el proyecto depende de financiación externa para alquiler de GPU; el mantenimiento del fork no está garantizado.
- El tokenizer incluye la corrección de glitch tokens de Google (2026-11-27); en la prueba de repetir 30 cadenas, el archivo repite 25 frente a 17 de la revisión anterior.
- Las builds para RTX 40 y RTX 50 compilan pero no están medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit del vision tower: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Contacto del autor: https://selit.ski/#contact
