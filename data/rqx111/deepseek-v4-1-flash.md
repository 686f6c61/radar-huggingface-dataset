# rqx111/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado por DeepSeek AI y redistribuido en Hugging Face por el usuario rqx111 bajo el identificador `rqx111/DeepSeek-V4.1-Flash`. Cuenta con 552.000 millones de parámetros en el backbone y soporta contextos de hasta un millón de tokens, procesando de forma nativa tanto texto como imágenes con generación autoregresiva de texto.

Su principal innovación es la compresión del KV cache: mediante la arquitectura Causal Encoder-Decoder (CED), la Compressed Sparse Attention 2 (CSA2) y el almacenamiento del KV principal en FP4, reduce la huella global de caché a unos 890 bytes por token, aproximadamente una cuarta parte de la de DeepSeek-V4-Flash. El modelo activa solo 8.000 millones de parámetros por token durante el prefill y 16.000 millones durante el decode, lo que abarata las cargas de trabajo agénticas con muchas entradas.

El repositorio ocupa 510,3 GB y se distribuye en formato safetensors con cuantización de 8 bits y FP8. La ficha se ha creado el 25 de diciembre de 2026 y no registra descargas ni métricas de uso relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED), Transformer de 40 capas (20 capas de encoder causal + 20 de decoder) con MoE y vision encoder DeepSeek-ViT |
| Parametros totales | 552B en el backbone; además, 196B en Engram conditional memory (memoria condicional de acceso disperso) |
| Parametros activos | 8B por token en prefill; 16B por token en decode |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | FP8 y 8-bit (tags del repositorio); KV cache principal en FP4 (formato E2M1, una escala E4M3 cada 16 canales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

DeepSeek-V4.1-Flash se construye sobre una arquitectura Causal Encoder-Decoder: un Transformer de 40 capas dividido en 20 capas de encoder causal y 20 de decoder. En lugar de derivar el KV cache global a partir de los estados ocultos de cada capa del decoder, este se proyecta desde los estados ocultos finales del encoder, lo que reduce el coste de inferencia en entradas largas. Cada capa MoE incorpora 1 experto compartido y 384 expertos enrutados, con 6 expertos enrutados activados por token.

La atención se resuelve con CSA2 (Compressed Sparse Attention 2), que asigna a cada capa uno de tres modos estáticos (Full, Reindex o Reuse) para compartir el KV principal y la K del indexador entre capas, reutilizando los índices Top-K de atención dispersa. El decoder añade un indexador disperso jerárquico que restringe las capas de indexación posteriores a un pool de candidatos construido por la primera capa en modo Full. Complementan el diseño SWA Bounded Replay (reconstrucción de estados KV de ventana deslizante replicando solo los últimos n_win tokens), Single-Pass mHC con kernel Mega-mHC, Engram conditional memory y DSpark, un esquema de decodificación especulativa semiautoregresiva con verificación programada por confianza.

El modelo se ha entrenado desde cero sobre un corpus multimodal de 45 billones de tokens, con atención dispersa entrenada a longitud de secuencia de 64K y extensión de contexto a 1M tokens a los 34 billones de tokens. El encuadre de visión utiliza un DeepSeek-ViT entrenado desde cero con 2D-RoPE y downsampling pixel-unshuffle 3×3, seguido de un proyector MLP de dos capas que convierte las imágenes en embeddings visuales procesados junto al texto desde el inicio del preentrenamiento. El postentrenamiento sigue el paradigma SFT → RL → destilación on-policy (OPD), sin modificaciones algorítmicas, con énfasis en la síntesis automática a gran escala de tareas y entornos agénticos.

## Capacidades

- Generación de texto autoregresiva y razonamiento con esfuerzo configurable de forma continua mediante un entero de 1 a 100 que intercambia coste de inferencia por precisión.
- Comprensión multimodal nativa imagen-texto: el pipeline del repositorio es `image-text-to-text`.
- Contexto de hasta 1 millón de tokens, adecuado para tareas con entradas masivas.
- Soporte para cargas de trabajo agénticas y multi-paso, respaldado por datos sintéticos específicos de agentes y entornos durante el postentrenamiento.
- Decodificación especulativa integrada (DSpark) para acelerar la generación.
- Memoria condicional de acceso disperso (Engram) que añade capacidad de recuperación de conocimiento sin activar todos los parámetros.
- Capacidades multilingües: no disponibles en la información.
- Tool calling / function calling: no se detalla de forma explícita en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historiales muy extensos gracias a su ventana de hasta 1M tokens y a la reducción del KV cache a unos 890 bytes por token, lo que abarata mantener sesiones largas en memoria.
- Procesamiento de documentos extensos con imágenes: informes, contratos o manuales en PDF con figuras y tablas, donde el modelo lee tanto el texto como las ilustraciones en una sola pasada sin trocear el documento.
- Pipelines de agentes con muchas entradas: la activación de solo 8B parámetros por token en prefill reduce el coste de tareas agénticas donde la mayor parte del presupuesto de tokens se consume leyendo contexto antes de decidir.
- Análisis de imágenes técnicas: inspección de captures, diagramas o capturas de pantalla para diagnóstico o generación de informes estructurados, aprovechando el codificador DeepSeek-ViT integrado.
- Analítica de series largas de registros o transcripciones: el contexto de 1M tokens permite analizar logs, entrevistas o expedientes completos sin resumen intermedio.
- Razonamiento ajustable según presupuesto: uso del nivel de esfuerzo (1-100) para elegir entre respuestas rápidas y baratas o razonamiento profundo en función del caso.
- Asistentes sobre repositorios o bases de código extensas: el contexto largo y el procesamiento multimodal habilitan consultas sobre documentación, diagramas y código en una misma ventana.

## Benchmarks y rendimiento

La model card menciona una sección de resultados de evaluación del modelo base y una figura con el rendimiento en benchmarks agénticos, pero los valores numéricos no están incluidos en la información disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repositorio ocupa 510,3 GB en disco, pero no se infiere tamaño de pesos ni VRAM a partir del recuento de parámetros.
- GPU recomendadas: no disponibles en la información; con 552B parámetros y cuantización FP8/8-bit se requiere infraestructura de gama alta (clase H100/A100 multi-GPU), pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del repositorio, es improbable en GPUs de consumo individuales.
- Opciones de despliegue: la librería declarada es transformers; no se indican soportes concretos de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la arquitectura promete activar 8B/16B parámetros por token y usar decodificación especulativa DSpark, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B backbone + 196B Engram; activos 8B prefill / 16B decode | 1M tokens | MIT | KV cache ≈ 890 B/token; multimodal |
| DeepSeek-V4-Flash | No disponible | No disponible | No disponible | Referenciado como generación anterior; el KV cache por token es aproximadamente 4 veces mayor |
| DeepSeek-V1 | No disponible | No disponible | No disponible | Referenciado como primera generación; el KV cache por token es aproximadamente 437 veces mayor |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No hay información de terceros en los datos proporcionados |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no se documenta evaluación específica; como modelo generativo autoregresivo, aplica el riesgo habitual.
- Idiomas soportados no declarados: aunque la licencia y la arquitectura son abiertas, no hay lista oficial de idiomas, lo que dificulta estimar cobertura multilingüe.
- La licencia MIT permite uso comercial, pero el repositorio es una redistribución de un tercero (`rqx111`) y no la cuenta oficial de DeepSeek; conviene verificar la integridad de los pesos y la trazabilidad antes de usarlos en producción.
- El repositorio no indica parámetros verificados; el recuento de parámetros proviene de la model card y no ha sido comprobado.
- La cuantización FP4 del KV cache y la decodificación especulativa DSpark pueden requerir kernels y soporte de software específicos que no están documentados en la ficha.
- El tamaño del repositorio (510,3 GB) implica requisitos de almacenamiento y descarga considerables.
- Las figuras y el informe técnico referenciados están en el repositorio de DeepSeek AI, no en el espacio del redistribuidor; comprobar su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/rqx111/DeepSeek-V4.1-Flash
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Sitio oficial de DeepSeek: https://www.deepseek.com/
- Chat DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek en X: https://twitter.com/deepseek_ai
- Technical Report (referenciado en la model card): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Logo del modelo (referenciado): https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg
- Licencia MIT: https://huggingface.co/rqx111/DeepSeek-V4.1-Flash/blob/main/LICENSE
