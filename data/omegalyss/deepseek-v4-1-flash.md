# omegalyss/DeepSeek-V4.1-Flash

## Resumen
DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) con 552B parámetros de backbone, distribuido en el repositorio `omegalyss/DeepSeek-V4.1-Flash` (una réplica del modelo `deepseek-ai/DeepSeek-V4.1-Flash`). Procesa nativamente imágenes y texto, y genera texto de forma autorregresiva, con soporte para contextos de hasta un millón de tokens. Su objetivo es reducir el coste de inferencia en cargas de trabajo con mucha entrada (prefill) y muchos pasos de agente, una de las partidas más caras en producción.

La novedad principal es la arquitectura Causal Encoder-Decoder (CED) combinada con Compressed Sparse Attention 2 (CSA2): activa solo 8B parámetros por token durante el prefill y 16B durante la decodificación, y comprime la caché KV global a unos 890 bytes por token (aproximadamente una cuarta parte de DeepSeek-V4-Flash). Se entrena desde cero con 45T tokens multimodales y añade memoria condicional Engram (196B parámetros accedidos de forma dispersa), decodificación especulativa DSpark y un modo de razonamiento con esfuerzo controlable (entero de 1 a 100).

Es relevante ahora porque el repositorio se publica el 25 de diciembre de 2026 bajo licencia MIT y se expone a través de `transformers` con pesos en safetensors, diseño que facilita su integración en pipelines existentes. Las cifras de especificaciones recogidas corresponden a la model card del autor, mientras que los metadatos del repositorio (autor `omegalyss`, 0 descargas, 0 likes) no confirman aún una revisión de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Causal Encoder-Decoder (CED), 40 capas (20 encoder causal + 20 decoder), MoE con 1 experto compartido y 384 expertos enrutados por capa, activando 6 expertos por token |
| Parametros totales | 552B de backbone (+ 196B de memoria condicional Engram, según la model card) |
| Parametros activos | 8B por token en prefill; 16B por token en decode |
| Longitud de contexto | Hasta 1M tokens (entrenado con atención dispersa a 64K y extendido a 1M a los 34T tokens) |
| Tipos de cuantizacion | FP8 (etiqueta del repo); caché KV principal en FP4 (formato E2M1 con una escala E4M3 por cada 16 canales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria / pipeline | transformers / image-text-to-text |
| Tamano del repositorio | 510,3 GB |

## Arquitectura y entrenamiento
DeepSeek-V4.1-Flash emplea una arquitectura Causal Encoder-Decoder (CED): 20 capas de encoder causal seguidas de 20 capas de decoder en las que la caché KV global se proyecta desde los estados ocultos finales del encoder en lugar de derivarse de cada capa del decoder. Esto habilita la activación de solo 8B parámetros por token en prefill y 16B en decode. Sobre esa base incorpora Compressed Sparse Attention 2 (CSA2), que asigna a cada capa de atención uno de tres modos estáticos (Full, Reindex o Reuse) para compartir KV principal e indexador K entre capas y reutilizar los índices Top-K de atención dispersa; un indexador disperso jerárquico restringe las capas de indexado posteriores a un conjunto de candidatos construido por la primera capa en modo Full. Con la caché KV principal en FP4, el resultado es una huella de 890 bytes por token, aproximadamente 1/4 de DeepSeek-V4-Flash y 1/437 respecto a DeepSeek-V1.

El modelo se completa con SWA Bounded Replay (reconstruye los estados KV de atención de ventana deslizante replicando solo los últimos n_win tokens, sin persistirlos en SSD, lo que reduce la caché KV persistente a ~1/8 de la de V4-Flash), Single-Pass mHC con el kernel Mega-mHC, memoria condicional Engram de 196B parámetros con acceso disperso por lookup de token y decodificación especulativa DSpark (borrador semiautoregresivo con verificación programada por confianza). La parte multimodal usa el vision encoder DeepSeek-ViT, entrenado desde cero con 2D-RoPE y downsampling 3×3 pixel-unshuffle, más un proyector MLP de dos capas; los embeddings visuales se procesan conjuntamente con los de texto desde el inicio del preentrenamiento.

El preentrenamiento se realizó desde cero sobre 45T tokens multimodales. El postentrenamiento sigue el paradigma estándar SFT → RL → destilación on-policy (OPD) sin cambios algorítmicos, pero con una tubería de datos muy ampliada mediante síntesis automática a gran escala de tareas y entornos de agente, con escalado progresivo de datos, tareas y rollouts. El razonamiento es continuamente controlable mediante un entero de 1 a 100 que intercambia coste de inferencia por precisión.

## Capacidades
- Generación de texto autorregresiva con razonamiento de longitud ajustable (esfuerzo de razonamiento controlable de 1 a 100).
- Comprensión conjunta de imágenes y texto (pipeline image-text-to-text); el vision encoder DeepSeek-ViT se entrena desde cero.
- Contextos largos de hasta 1M tokens con atención dispersa, aptos para documentos extensos, código de repositorios completos y memoria persistente de agente.
- Cargas de agente y razonamiento multi-paso: la model card destaca benchmarks de tipo agéntico y el postentrenamiento con síntesis de entornos y rollouts.
- Posible soporte de tool calling y function calling inferido del énfasis del autor en trabajo agéntico; no hay confirmación explícita en la información disponible.
- Caché KV muy comprimida (890 bytes/token) que permite mantener sesiones largas con menor uso de memoria.
- Idiomas soportados: no disponible.

## Casos de uso
- Atención al cliente con sesiones largas: con ventana de hasta 1M tokens y una caché KV de 890 bytes por token, se pueden mantener conversaciones multi-turno con historial extenso y documentación adjunta sin multiplicar el coste de memoria por sesión.
- Agentes autónomos multi-paso: el postentrenamiento incluye síntesis masiva de tareas y entornos de agente, y el modo de razonamiento ajustable (1-100) permite rebajar el coste en pasos triviales y elevarlo en decisiones críticas.
- Procesamiento de documentos con imagen incluida: el pipeline image-text-to-text permite extraer texto de formularios, facturas y capturas, resumiéndolos en un mismo bucle sin un OCR externo.
- Generación y revisión de código en repositorios grandes: con 1M de contexto se puede cargar un repositorio completo o una jerarquía de ficheros y pedir refactorizaciones o revisiones con referencias cruzadas.
- Razonamiento matemático y técnico de precisión: el esfuerzo de razonamiento controlable deja al operador fijar el presupuesto de cómputo según la criticidad de la tarea, escalando la precisión en problemas complejos.
- Asistentes de investigación con lectura de papers: cargar artículos, figuras y notas en la misma ventana y comparar hallazgos sin truncar documentación.
- Prefill intensivo en pipelines de producción: con 8B parámetros activos por token en prefill, el coste por token de entrada se reduce sensiblemente frente a un decoder puro de tamaño equivalente, algo adecuado para batch de resumen o clasificación de entradas muy largas.
- Búsqueda multimodal sobre catálogos: indexar descripciones textuales y asociarlas a imágenes del catálogo para responder consultas de producto combinando ambos canales.

## Benchmarks y rendimiento
La model card menciona una sección de "Evaluation Results" para el modelo base evaluado con un marco interno y una figura de rendimiento en benchmarks agénticos, pero los valores numéricos no se incluyen en la información proporcionada. Tampoco se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica además que las puntuaciones con diferencias inferiores a 0,3 se consideran equivalentes.

## Requisitos de hardware
- El repositorio pesa 510,3 GB, tamaño coherente con los 552B parámetros de backbone del autor, pero los metadatos advierten de que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de pesos; la VRAM estimada con precisión no está disponible.
- Con la cuantización FP8 indicada en las etiquetas del repo, se espera una huella de pesos del orden de 500-600 GB; no es una cifra oficial del autor.
- No cabe en GPU de consumo (RTX 4090 u similares). Se requiere clúster de varias GPU de centro de datos (A100, H100 o superiores) o descarga en CPU con disco suficiente.
- La carga de los 196B parámetros de memoria Engram con acceso disperso añade requisitos de memoria no cuantificados en la información disponible.
- La arquitectura CED reduce los parámetros activos a 8B en prefill y 16B en decode, lo que reduce el coste de cómputo por token frente a un decoder MoE equivalente, si bien la huella de pesos total sigue siendo de gran escala.
- Opciones de despliegue: el repo indica `transformers` con safetensors; no se documentan integraciones de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible. La decodificación especulativa DSpark y la compresión de caché KV a 890 bytes/token reducen el coste de memoria y, probablemente, la memoria por sesión larga, sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash (este repo, `omegalyss`) | 552B backbone, 8B/16B activos, 196B Engram | 1M | Benchmarks agénticos propios sin cifras publicadas | MIT | Hugging Face, safetensors, transformers |
| DeepSeek-V4-Flash (generación anterior) | No disponible en la info; caché KV por token ~4× la de V4.1-Flash | No disponible | Base de comparación del autor en tamaño de caché KV | No disponible | No disponible |
| DeepSeek-V1 | No disponible; caché KV por token ~437× la de V4.1-Flash | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Repositorio de terceros: la publicación está bajo `omegalyss`, no en la organización oficial `deepseek-ai`, con 0 descargas y 0 likes; no hay verificación de la comunidad sobre la integridad o fidelidad de los pesos.
- El recuento de parámetros no está verificado por la plataforma; el tamaño del repo (510,3 GB) no debe usarse para inferir VRAM con precisión.
- No hay datos de benchmarks numéricos en la información disponible, solo una referencia a una sección de evaluación interna y a una figura; no es posible contrastar el rendimiento con modelos similares.
- Idiomas soportados: no disponible, por lo que el soporte multilingüe no está garantizado.
- Riesgo de alucinación habitual en modelos generativos; no hay datos específicos de mitigaciones en la información disponible.
- Sesgos conocidos: no disponible; el autor no publica análisis de sesgo.
- La licencia MIT permite uso comercial sin restricciones, pero eso no valida la procedencia de los pesos ni la calidad del entrenamiento.
- Las innovaciones de arquitectura (CED, CSA2, FP4 en caché KV, DSpark) requieren kernels y soporte de runtime específicos que podrían no estar disponibles en todas las librerías de inferencia; conviene comprobar compatibilidad antes de producción.
- El pipeline image-text-to-text y los modos de razonamiento ajustable pueden aumentar de forma significativa la latencia por petición si se usan valores altos de esfuerzo de razonamiento.

## Enlaces
- Hugging Face: https://huggingface.co/omegalyss/DeepSeek-V4.1-Flash
- Informe técnico: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter/X de DeepSeek: https://twitter.com/deepseek_ai
- Logo de referencia en GitHub: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg
- Badge de referencia en GitHub: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/badge.svg
