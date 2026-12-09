# suibianwakengba/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado por el usuario suibianwakengba en Hugging Face, que reproduce la arquitectura y las especificaciones del modelo DeepSeek-V4.1-Flash de DeepSeek AI. El modelo procesa de forma nativa imagenes y texto, y genera texto de manera autorregresiva. Su innovacion principal es la compresion extrema de la cache KV: reduce el footprint global a unos 890 bytes por token, aproximadamente una cuarta parte del de DeepSeek-V4-Flash y 437 veces menos que DeepSeek-V1, gracias a la atencion dispersa CSA2, el cacheo FP4 de la KV principal y el mecanismo SWA Bounded Replay.

La arquitectura Causal Encoder-Decoder (CED) organiza el modelo en 20 capas de encoder causal seguidas de 20 capas de decoder, lo que permite activar solo 8B parametros por token durante el prefill y 16B durante la decodificacion. El backbone cuenta con 552B parametros, aunque el checkpoint publicado en safetensors declara 763.205.315.794 parametros totales (incluyendo los 196B del modulo Engram de memoria condicional). Soporta contextos de hasta un millon de tokens y esta entrenado desde cero sobre un corpus multimodal de 45 billones de tokens.

El modelo es relevante para cargas de trabajo agenticas intensivas en entrada, donde el coste de la cache KV y del prefill domina el gasto computacional. Incluye decodificacion especulativa DSpark, un ajuste de esfuerzo de razonamiento controlable (entero de 1 a 100) y una licencia MIT permisiva. No obstante, conviene senalar que el repositorio no presenta descargas ni likes, y que el autor del checkpoint no es DeepSeek AI, por lo que la procedencia de los pesos debe verificarse antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED), transformer MoE de 40 capas (20 encoder causal + 20 decoder) |
| Parametros totales | 763.205.315.794 (safetensors); 552B de backbone segun la model card |
| Parametros activos | 8B por token en prefill, 16B por token en decode |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | FP8 (tag del repo), FP4 para cache KV principal (E2M1 con escala E4M3 por 16 canales), 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo de 510,3 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Causal Encoder-Decoder en la que la cache KV global del decoder se proyecta desde los estados ocultos finales del encoder, en lugar de derivarse de los estados de cada capa del decoder. Esto permite reducir los parametros activos a 8B por token en prefill y 16B en decode. La atencion usa Compressed Sparse Attention 2 (CSA2), que asigna a cada capa uno de tres modos estaticos (Full, Reindex o Reuse) para compartir la KV principal y la K del indexador entre capas y reutilizar los indices Top-K de atencion dispersa. En el decoder, un indexador jerarquico restringe las capas de indexacion posteriores a un pool de candidatos construido por la primera capa en modo Full, acotando el coste del indexador independientemente de la longitud del contexto. El cacheo FP4 de la KV principal (formato E2M1 con una escala E4M3 por cada 16 canales) reduce el footprint global a 890 bytes por token.

Cada capa MoE dispone de 1 experto compartido y 384 expertos enrutados, activando 6 expertos enrutados por token. El mecanismo SWA Bounded Replay reconstruye los estados KV de ventana deslizante ausentes replicando solo los ultimos n_win tokens, lo que evita persistir la KV de SWA en SSD. Otros componentes son Single-Pass mHC (mezcla del flujo residual con un kernel Mega-mHC), Engram conditional memory (196B parametros accedidos de forma dispersa mediante lookup por token) y DSpark speculative decoding (generacion de borradores semiautorregresiva con verificacion programada por confianza). La parte multimodal consta de un encoder visual DeepSeek-ViT entrenado desde cero con 2D-RoPE y downsampling pixel-unshuffle 3x3, mas un proyector MLP de dos capas. El preentrenamiento se realizo desde cero sobre 45T tokens multimodales, con atencion dispersa entrenada a longitud de secuencia de 64K y contexto extendido a 1M tokens a partir de los 34T tokens. El postentrenamiento sigue el paradigma SFT, RL y destilacion on-policy (OPD), con sintesis automatizada a gran escala de tareas y entornos de agente.

## Capacidades

- Generacion de texto autorregresiva y razonamiento con esfuerzo controlable mediante un entero de 1 a 100 que intercambia coste de inferencia por precision.
- Procesamiento nativo de imagenes y texto (pipeline image-text-to-text), con encoder visual DeepSeek-ViT y proyector MLP.
- Razonamiento de multiples pasos y flujos agenticos, respaldado por la sintesis a gran escala de tareas y entornos de agente durante el postentrenamiento.
- Contexto de hasta un millon de tokens, adecuado para documentos y trayectorias de agente muy largas.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, y el bajo coste de cache KV abarata las sesiones largas.
- Agentes autonomos de larga duracion: el bajo numero de parametros activos en prefill (8B) y la cache KV comprimida reducen el coste de las trayectorias con muchas llamadas y contexto acumulado.
- Analisis de documentos extensos con imagenes: la capacidad multimodal permite procesar informes, graficos y tablas junto al texto en una sola pasada de hasta 1M tokens.
- Generacion de codigo asistida: util en pipelines de desarrollo con contexto de repositorio amplio, aunque el soporte de tool calling no esta confirmado.
- Investigacion sobre compresion de cache KV: el modelo sirve como referencia para estudiar CSA2, FP4 en la KV y SWA Bounded Replay en entornos de evaluacion controlados.
- Razonamiento con presupuesto ajustable: el parametro de esfuerzo 1-100 permite desplegar el mismo modelo en tareas de baja latencia y en tareas de alta precision sin cambiar de checkpoint.
- Procesamiento por lotes de entradas masivas: el modo prefill de bajo coste lo hace adecuado para clasificacion y extraccion sobre corpus grandes.

## Benchmarks y rendimiento

La model card menciona resultados de evaluacion del modelo base y graficos de rendimiento agentico, pero el texto proporcionado se interrumpe antes de incluir las tablas numericas. No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en safetensors ocupa 510,3 GB, por lo que la inferencia en precision nativa requiere un nodo multi-GPU con al menos 512 GB de memoria agregada; en FP8 el peso ronda los 380-400 GB.
- GPU recomendadas: nodos con multiples H100 (80 GB) o A100 (80 GB); no cabe en una sola GPU de 80 GB en precision nativa.
- GPU de consumo: no es viable en RTX 4090 ni en GPUs consumer, incluso con cuantizacion agresiva, dado el tamano del backbone.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica mejoras de coste por el bajo numero de parametros activos y la cache KV de 890 bytes por token, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash (este checkpoint) | 763B totales / 8B prefill, 16B decode | 1M | MIT | Cache KV de 890 bytes/token, multimodal |
| DeepSeek-V4-Flash | No disponible | No disponible | No disponible | Referencia de la model card; cache KV 4x mayor |
| DeepSeek-V1 | No disponible | No disponible | No disponible | Referencia de la model card; cache KV 437x mayor |

Los datos de rendimiento comparado con modelos de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint lo publica el usuario suibianwakengba, no DeepSeek AI; la procedencia y la integridad de los pesos deben verificarse antes de usarlos en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que impide confirmar su validacion por la comunidad.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- El soporte de tool calling y function calling no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones independientes de fiabilidad.
- El esfuerzo de razonamiento controlable puede degradar la precision si se configura demasiado bajo.
- La licencia MIT permite uso comercial, pero conviene revisar los terminos del reporte tecnico y de los componentes de terceros.
- El tamano del modelo (510,3 GB) limita el despliegue a infraestructura de centro de datos.
- No se han publicado sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/suibianwakengba/DeepSeek-V4.1-Flash
- Reporte tecnico: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
