# UralMash777/Syntropy-1-Chat

## Resumen

Syntropy-1-Chat es un modelo de lenguaje en ruso de aproximadamente 291 millones de parametros, desarrollado por el usuario UralMash777 y publicado en Hugging Face. Se trata de un modelo entrenado desde cero (no es un fine-tuning de un modelo existente) sobre un corpus 100 % en ruso y sin Wikipedia, compuesto por un 52 % de contenido tematico de la red rusa distribuido en 24 temas, un 38 % de libros modernos publicados a partir de 1995 y un 10 % de peliculas, series y subtitulos.

La arquitectura es `Qwen3ForCausalLM`, con 30 capas, dimension de vector de 896, atencion con GQA (14 cabezas de consulta y 2 de clave/valor, `head_dim=64`) y QK-Norm, y una ventana de contexto de 16 384 tokens mediante NeoX RoPE con `rope_theta=500000.0`. Esta es la variante Instruct/Chat, con soporte del formato ChatML (etiquetas `im_start` e `im_end`).

Su relevancia radica en que es un modelo pequeno y entrenado integramente en ruso, una lengua con menos recursos que el ingles, lo que lo hace utili para experimentacion, despliegue local en hardware modesto y estudio de modelos de dominio linguistico especifico. No obstante, la ficha carece de informacion sobre licencia, benchmarks y detalles de entrenamiento, por lo que debe tratarse con cautela antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Qwen3ForCausalLM`) con GQA, QK-Norm, SwiGLU y NeoX RoPE |
| Parametros totales | ~290 907 264 (~291 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16 384 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (formato GGUF) |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible |
| Formato de pesos | Safetensors y GGUF |

Datos adicionales de arquitectura: 30 capas, dimension de vector 896, tamano intermedio SwiGLU 2560, 14 cabezas de consulta y 2 de clave/valor con `head_dim=64`, `rope_theta=500000.0`. Tokenizador propio Byte-Level BPE en ruso con 32 768 tokens, pre-tokenizador `llama-bpe` y tokens especiales reservados para ChatML.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal densa basada en la implementacion `Qwen3ForCausalLM`, con atencion de consulta agrupada (GQA) para reducir el coste de la cache KV, normalizacion QK-Norm en la atencion y capas feed-forward con activacion SwiGLU. El contexto se amplia a 16 384 tokens mediante embeddings rotatorios NeoX con una base de 500 000, lo que favorece la extrapolacion a secuencias largas.

El entrenamiento se realizo desde cero sobre un corpus exclusivamente ruso y sin Wikipedia: un 52 % de contenido tematico de la red rusa repartido en 24 temas, un 38 % de libros modernos publicados desde 1995 y un 10 % de peliculas, series y subtitulos. No se proporcionan datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, ni detalles de la fase de SFT que dio lugar a la variante Chat. La model card unicamente indica que la version Instruct/Chat incorpora el formato ChatML con etiquetas `im_start` e `im_end`.

## Capacidades

- Generacion de texto en ruso, orientada a conversacion multi-turno mediante el formato ChatML.
- Razonamiento y generacion de texto general en dominio linguistico ruso.
- Capacidad de chat instructivo, con reserva de tokens especiales para SFT.
- Ventana de contexto de 16 384 tokens, adecuada para conversaciones largas y documentos de tamano medio.
- Soporte de cuantizacion a GGUF (F16, Q8_0, Q4_K_M), lo que permite ejecucion local.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ruso segun los metadatos del modelo.

## Casos de uso

- Asistente conversacional en ruso para entornos con recursos limitados: el modelo, con ~291 M de parametros y cuantizacion Q4_K_M, puede ejecutarse en CPU o en GPU de gama baja para gestionar conversaciones multi-turno con el formato ChatML.
- Prototipado de chatbots de dominio ruso: util para experimentar con un modelo entrenado desde cero en ruso, sin dependencia de corpus en ingles, en fases de investigacion y pruebas de concepto.
- Generacion de texto creativo en ruso: el corpus incluye un 38 % de libros modernos y un 10 % de subtitulos de peliculas y series, lo que puede favorecer la generacion de narrativa y dialogos.
- Educacion y experimentacion academica: un modelo de ~291 M entrenado desde cero sirve para estudiar el efecto del preentrenamiento monolingue y del formato ChatML en modelos pequenos.
- Despliegue local con llama.cpp, LM Studio, Ollama o PocketPal AI: los archivos GGUF publicados permiten ejecutar el modelo en portatiles y estaciones de trabajo sin GPU dedicada.
- Filtrado y clasificacion de texto en ruso: como modelo base de chat, puede adaptarse mediante prompts para tareas de resumen, reescritura o clasificacion sencilla en ruso.
- Integracion en pipelines de generacion con `transformers` y text-generation-inference: los tags del repositorio indican compatibilidad con `endpoints_compatible` y TGI, lo que facilita su despliegue como servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en F16 (291 M de parametros a 2 bytes), ~0,3 GB en Q8_0 y ~0,2 GB en Q4_K_M, sin contar la cache KV.
- Cache KV: con 30 capas, 2 cabezas KV de dimension 64 y contexto de 16 384 tokens, la cache KV en F16 ocupa del orden de 120 MB, por lo que el modelo completo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer, incluidas RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con suficiente memoria; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1-2 GB de VRAM libres.
- Opciones de despliegue: `transformers` (con `dtype=torch.bfloat16` y `device_map="auto"`), llama.cpp, LM Studio, Ollama, PocketPal AI y text-generation-inference (segun los tags del repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura con la familia Qwen3, pero no se han publicado metricas que permitan una comparacion cuantitativa con alternativas de tamano similar (por ejemplo, modelos rusos de ~300 M o modelos multilingues pequenos).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Syntropy-1-Chat | ~291 M | 16 384 | No disponible | Hugging Face (safetensors y GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Modelo de ~291 M de parametros: su capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparacion con modelos de mayor tamano.
- Entrenado exclusivamente en ruso y sin Wikipedia: el conocimiento enciclopedico y factual puede ser escaso o poco fiable, con riesgo elevado de alucinacion.
- Sin datos de benchmarks: no hay evidencia publicada de su rendimiento en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Sin informacion sobre RLHF, DPO o filtrado de seguridad: no se conocen mitigaciones frente a contenido danino, sesgos o respuestas inapropiadas.
- Sesgos conocidos: no documentados, pero el corpus procede de la red rusa, libros modernos y subtitulos, lo que puede introducir sesgos tematicos y estilisticos.
- Contexto de 16 384 tokens: suficiente para conversaciones largas, pero no para documentos extensos ni tareas de retrieval a gran escala.
- Uso en produccion: la ausencia de licencia, benchmarks y documentacion de seguridad desaconseja su uso en entornos criticos sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/UralMash777/Syntropy-1-Chat
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
