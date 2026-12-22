# zhengmori/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) con 552B parámetros en el backbone, publicado en Hugging Face bajo el identificador `zhengmori/DeepSeek-V4.1-Flash`. La model card lo presenta como una iteración centrada en la compresión de la caché KV, con soporte de contextos de hasta un millón de tokens y procesamiento nativo de imágenes y texto. Su relevancia actual radica en que reduce el coste de atención en cargas con muchas entradas (agentes, documentos largos) mediante una arquitectura Causal Encoder-Decoder (CED) y mecanismos de atención dispersa comprimida (CSA2).

El modelo activa 8B parámetros por token durante el prefill y 16B durante el decode, lo que rebaja el coste computacional respecto a un MoE denso equivalente. La caché KV global se reduce a unos 890 bytes por token, aproximadamente una cuarta parte de la de DeepSeek-V4-Flash, gracias a la caché en FP4 y al esquema de atención dispersa. Se entrenó desde cero sobre 45T tokens multimodales, con extensión de contexto hasta 1M tokens a partir de los 34T tokens.

La ficha se basa en la información disponible en la model card y en los metadatos del repositorio. El repositorio ocupa 510,3 GB y está etiquetado con licencia MIT, pipeline `image-text-to-text` y formatos `safetensors` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED), Transformer de 40 capas (20 encoder causal + 20 decoder), MoE con atención dispersa CSA2 |
| Parametros totales | 552B en el backbone; 196B adicionales en Engram (memoria condicional dispersa) |
| Parametros activos | 8B por token en prefill; 16B por token en decode |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit, FP8 (según tags); caché KV principal en FP4 (formato E2M1 con escala E4M3 por cada 16 canales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

DeepSeek-V4.1-Flash emplea una arquitectura Causal Encoder-Decoder (CED) de 40 capas: 20 capas de encoder causal seguidas de 20 capas de decoder. La particularidad es que la caché KV global del decoder se proyecta desde los estados ocultos finales del encoder, en lugar de derivarse de los estados ocultos de cada capa del decoder. Esto permite activar solo 8B parámetros por token en prefill y 16B en decode. El mecanismo SWA Bounded Replay reconstruye los estados KV de ventana deslizante (SWA) reproduciendo únicamente los últimos n_win tokens, lo que evita persistir la caché SWA en SSD y reduce la huella persistente de KV a aproximadamente 1/8 de la de DeepSeek-V4-Flash.

La atención utiliza Compressed Sparse Attention 2 (CSA2), que asigna a cada capa de atención uno de tres modos estáticos (Full, Reindex o Reuse) para compartir la KV principal y la K del indexador entre capas y reutilizar índices de atención dispersa Top-K. En el decoder, un Hierarchical Sparse Indexer restringe las capas de indexación posteriores a un conjunto de candidatos construido por la primera capa en modo Full, acotando el coste del indexador independientemente de la longitud del contexto. Combinado con la caché KV principal en FP4, la caché global queda en unos 890 bytes por token, alrededor de 1/4 de la de DeepSeek-V4-Flash y 437 veces menor que la de DeepSeek-V1. Cada capa MoE usa 1 experto compartido y 384 expertos enrutados, activando 6 expertos enrutados por token. También incorpora Single-Pass mHC (mezcla de flujo residual revisada con kernel Mega-mHC), Engram (memoria condicional de 196B parámetros accedida de forma dispersa por búsqueda basada en token) y decodificación especulativa DSpark con verificación programada por confianza.

El componente multimodal incluye un encoder de visión DeepSeek-ViT, entrenado desde cero con 2D-RoPE y downsampling 3×3 pixel-unshuffle, más un proyector MLP de dos capas que convierte las imágenes en embeddings visuales procesados conjuntamente con los embeddings de texto desde el inicio del preentrenamiento. El preentrenamiento se realizó desde cero sobre un corpus multimodal de 45T tokens, con atención dispersa entrenada a longitud de secuencia de 64K y contexto extendido a 1M tokens a partir de los 34T tokens. El postentrenamiento sigue el paradigma estándar SFT → RL → destilación on-policy (OPD), sin modificaciones algorítmicas; los cambios sustantivos están en el pipeline de datos, con síntesis automatizada a gran escala de tareas y entornos de agentes. El modelo soporta un ajuste de esfuerzo de razonamiento continuamente controlable (entero de 1 a 100) que intercambia coste de inferencia por precisión.

## Capacidades

- Generación de texto autoregresiva y razonamiento con esfuerzo configurable (entero 1–100).
- Procesamiento multimodal nativo de imagen y texto (pipeline `image-text-to-text`).
- Contexto de hasta 1M tokens, adecuado para documentos extensos y conversaciones largas.
- Modo de razonamiento con etiquetas think y control continuo del esfuerzo de razonamiento.
- Decodificación especulativa DSpark para acelerar la generación.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante síntesis automatizada de tareas y entornos de agentes en el postentrenamiento.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas soportados no se detallan).
- Capacidades de audio: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de interacciones y documentación de producto sin truncar.
- Análisis de documentos extensos: con 1M tokens de contexto y una caché KV de 890 bytes por token, es viable procesar contratos, informes o expedientes completos en una sola pasada con un coste de memoria mucho menor que modelos comparables.
- Flujos agénticos de múltiples pasos: el postentrenamiento con tareas y entornos de agentes sintetizados, junto con el ajuste de esfuerzo de razonamiento, lo hace adecuado para pipelines donde el modelo planifica, ejecuta y verifica acciones.
- Procesamiento de documentos con imágenes: el encoder DeepSeek-ViT y el proyector MLP permiten extraer información de capturas, formularios o gráficos combinados con texto en tareas de extracción y resumen.
- Generación y revisión de código en entornos de desarrollo: el modo de razonamiento configurable permite ajustar el coste de inferencia según la complejidad de la tarea, desde autocompletado hasta revisión de parches.
- Razonamiento matemático y análisis técnico: el esfuerzo de razonamiento controlable (1–100) permite escalar la profundidad de la cadena de razonamiento según la dificultad del problema.
- Despliegue en cargas con muchas entradas (input-heavy): el prefill activa solo 8B parámetros por token, lo que reduce el coste en escenarios donde la entrada domina sobre la salida, como clasificación de documentos largos o resumen.

## Benchmarks y rendimiento

La model card incluye una sección de resultados de evaluación ("Evaluation Results") con una subsección "Base Model", pero el contenido numérico de las tablas no está disponible en la información proporcionada. La figura 1 menciona el rendimiento en benchmarks agénticos frente a modelos comparables, pero sin cifras concretas.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 510,3 GB y los pesos están en safetensors con etiquetas de 8-bit y FP8; no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio (510,3 GB), el despliegue en una sola GPU consumer no es viable; se requeriría hardware de centro de datos con memoria agregada suficiente.
- Cabe en GPU consumer: no disponible; el tamaño del repositorio sugiere que no.
- Opciones de despliegue: la librería indicada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. No se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. La model card menciona decodificación especulativa DSpark y reducción de caché KV, pero sin cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Caché KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B backbone + 196B Engram; 8B/16B activos | 1M tokens | ~890 bytes/token (FP4) | MIT | Hugging Face (`zhengmori/DeepSeek-V4.1-Flash`) |
| DeepSeek-V4-Flash | No disponible | No disponible | ~4× mayor que V4.1-Flash | No disponible | No disponible |
| DeepSeek-V1 | No disponible | No disponible | ~437× mayor que V4.1-Flash | No disponible | No disponible |

Los datos de DeepSeek-V4-Flash y DeepSeek-V1 proceden únicamente de las comparaciones de caché KV citadas en la model card; no se dispone de sus especificaciones completas en la información proporcionada. No se identifican otros modelos comparables con datos suficientes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no disponible de forma explícita; como modelo generativo autoregresivo, es susceptible de alucinación, pero no se aportan evaluaciones específicas.
- Limitaciones de contexto o idioma: el contexto máximo es de 1M tokens, pero no se detallan los idiomas soportados ni su cobertura.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- El repositorio está publicado bajo el usuario `zhengmori`, no bajo la organización oficial `deepseek-ai`; la model card enlaza a recursos de DeepSeek AI, pero conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- El recuento de parámetros no está verificado y el tamaño del repositorio (510,3 GB) es elevado; el despliegue requiere infraestructura de centro de datos.
- La model card no documenta soporte explícito de tool calling ni capacidades multilingües, por lo que estos usos deben validarse empíricamente.
- El ajuste de esfuerzo de razonamiento (1–100) implica un compromiso coste-precisión que debe calibrarse por caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/zhengmori/DeepSeek-V4.1-Flash
- Informe técnico (enlazado en la model card): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Página oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
