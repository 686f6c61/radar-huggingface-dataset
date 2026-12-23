# Sai923/Chirayan-Omni-2.4B-4bit

## Resumen

Chirayan-Omni-2.4B-4bit es un modelo multimodal ("omni-modal") publicado por el usuario Sai923 en Hugging Face bajo licencia Apache-2.0. Combina un backbone de texto denso de 1,7B parametros con ventana de contexto de 1M tokens (`XHToken/Spark-X2.6-1.7B`), un codificador denso de vision/audio/texto (`google/embeddinggemma-2`) y conectores multimodales propios denominados `OmniConnectors`. El modelo se distribuye cuantizado en 4 bits (NF4) y ocupa 2,8 GB en el repositorio.

El autor lo presenta como un proyecto de tiempo libre desarrollado con asistencia de agentes de IA (Claude, Antigravity y otros modelos gratuitos), y advierte explicitamente en la propia model card de que, pese a la destilacion de conocimiento, presenta numerosas alucinaciones y resulta "inutilizable" desde la perspectiva de un consumidor general. No tiene descargas ni likes en el momento de la consulta.

Su relevancia es limitada: se trata de un experimento personal sin benchmarks publicados, sin idiomas declarados y con una autoevaluacion negativa del propio autor. Puede resultar de interes unicamente como referencia tecnica de integracion de codificadores multimodales sobre un backbone de contexto muy largo, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: backbone transformer denso de texto + codificador denso de vision/audio/texto + conectores (`OmniConnectors`) |
| Parametros totales | 2,4B (segun el nombre del modelo); el backbone de texto es de 1,7B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens (heredada del backbone `XHToken/Spark-X2.6-1.7B`) |
| Tipos de cuantizacion | 4-bit NF4 (version distribuida); no se documentan otras |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de integracion multimodal en tres piezas: un backbone de lenguaje denso (`XHToken/Spark-X2.6-1.7B`) con contexto declarado de 1M tokens, un codificador denso (`google/embeddinggemma-2`) que procesa vision, audio y texto, y una capa de conectores multimodales (`OmniConnectors`) que proyecta las representaciones del codificador al espacio del backbone. La model card no detalla la arquitectura interna de los conectores ni el mecanismo de fusion.

El entrenamiento combina destilacion de conocimiento y ajuste fino con QLoRA, usando `XHToken/Spark-X2.6-4B` como modelo profesor y, segun el autor, datos exclusivamente Apache-2.0. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El autor indica que el desarrollo se realizo con asistencia de agentes de IA, lo que no constituye una innovacion tecnica del modelo en si.

## Capacidades

- Generacion de texto y codigo sobre un backbone con contexto declarado de 1M tokens.
- Procesamiento de imagenes (vision) mediante el codificador `google/embeddinggemma-2`.
- Procesamiento de audio en formatos `.wav` y `.mp3`.
- Procesamiento de video en formato `.mp4`.
- Comprension de documentos en `.pdf`, `.docx` y `.txt`.
- Capacidades multimodales declaradas en los tags: multimodal, vision, audio, video y document-understanding.
- No se documenta soporte de tool calling, function calling, modo agente, modo de razonamiento extendido ni capacidades multilingues especificas.

## Casos de uso

- Prototipado academico de arquitecturas omni-modales: el modelo sirve como referencia para estudiar como se acoplan un codificador denso y un backbone de texto mediante conectores, dado que el codigo y los pesos son abiertos (Apache-2.0).
- Analisis exploratorio de documentos PDF/DOCX: permite experimentar con extraccion y resumen de contenido textual de documentos, aunque la tasa de alucinacion reportada por el autor desaconseja su uso en flujos reales.
- Transcripcion y analisis de audio en entornos de investigacion: soporta `.wav` y `.mp3`, util para probar pipelines de audio a texto sin coste de licencia.
- Experimentos con contexto largo: el contexto declarado de 1M tokens permite investigar el comportamiento de modelos densos de 1,7B en tareas de recuperacion sobre entradas muy extensas.
- Base para fine-tuning propio: al ser Apache-2.0 y estar cuantizado en NF4, puede usarse como punto de partida para ajustes QLoRA en GPU de consumo.
- Evaluacion comparativa de destilacion: util como caso de estudio de destilacion desde `XHToken/Spark-X2.6-4B` y de sus limitaciones practicas.
- Demostraciones educativas de IA multimodal: apropiado para talleres o clases donde se muestre la integracion de vision, audio y video en un unico modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni de tareas multimodales, y califica el modelo como "inutilizable" para consumidores generales por sus alucinaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB para los pesos en 4-bit NF4, mas overhead de contexto KV; con contexto de 1M tokens el consumo de KV cache puede crecer de forma significativa y no esta cuantificado.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para contexto corto; para contexto muy largo se requeririan GPUs de datacenter (A100, H100) o tecnicas de atencion eficiente no documentadas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12GB, RTX 4060 Ti 16GB o RTX 4090, siempre que el contexto se mantenga moderado.
- Opciones de despliegue: no se documentan; al estar en safetensors y no en GGUF, no es directamente compatible con llama.cpp u Ollama sin conversion previa. vLLM o TGI requeririan adaptar la arquitectura multimodal, que no es estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chirayan-Omni-2.4B-4bit | 2,4B (backbone 1,7B) | 1M tokens (declarado) | Apache-2.0 | Hugging Face, 0 descargas | Sin benchmarks; autor lo califica de inutilizable por alucinaciones |
| XHToken/Spark-X2.6-1.7B | 1,7B | 1M tokens | No disponible | Hugging Face | Backbone de texto del que deriva; sin datos de rendimiento en esta ficha |
| XHToken/Spark-X2.6-4B | 4B | No disponible | No disponible | Hugging Face | Modelo profesor usado en la destilacion |
| google/embeddinggemma-2 | No disponible | No disponible | No disponible | Hugging Face | Codificador de vision/audio/texto integrado en el modelo |

La comparativa con alternativas de la misma categoria (modelos omni-modales pequeños) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de numerosas alucinaciones y de que el modelo resulta inutilizable para consumidores generales.
- No hay benchmarks publicados que respalden ninguna capacidad declarada.
- No se especifican los idiomas soportados; el rendimiento multilingue es desconocido.
- El contexto de 1M tokens es una declaracion heredada del backbone y no hay evidencia de que el modelo lo aproveche tras la destilacion y el ajuste QLoRA.
- Es un proyecto personal desarrollado con agentes de IA; no hay garantia de mantenimiento, soporte ni calidad de los datos de entrenamiento.
- Aunque la licencia es Apache-2.0 y el autor afirma usar datos Apache-2.0, no se aporta documentacion sobre la procedencia y licencias de los datasets de destilacion y ajuste.
- La cuantizacion 4-bit NF4 puede degradar aun mas la calidad de un modelo ya reportado como propenso a alucinar.
- No se documenta compatibilidad con frameworks de despliegue estandar (vLLM, TGI, llama.cpp), lo que complica su uso en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sai923/Chirayan-Omni-2.4B-4bit
- Modelo base (backbone): https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Modelo base (codificador): https://huggingface.co/google/embeddinggemma-2
- Modelo base (profesor): https://huggingface.co/XHToken/Spark-X2.6-4B
