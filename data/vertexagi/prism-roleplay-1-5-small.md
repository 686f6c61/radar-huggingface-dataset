# VertexAGI/prism-roleplay-1.5-small

## Resumen

Prism Roleplay 1.5 Small es un modelo de generacion de texto especializado en roleplay de personajes y dialogo inmersivo, desarrollado por VertexAGI como parte de la familia Prism. Se construye mediante fine-tuning con LoRA sobre Qwen3-8B (en su variante cuantizada a 4 bits de mlx-community) y su objetivo explícito es mejorar la calidad de la prosa conversacional frente al modelo base, no solo corregir errores mecanicos.

El modelo resuelve un problema concreto del roleplay con LLM: la deriva hacia prosa plana y poco sustancial cuando se entrena sin filtrar datos reales de foros. VertexAGI aplica un filtro de calidad estricto (cada turno del asistente debe tener al menos 230 palabras, 3 parrafos y dialogo) que descarta el 87% del corpus de foros original, evitando así la media del corpus que arruinaba su experimento anterior.

Es relevante ahora porque demuestra un enfoque de destilacion y filtrado de datos orientado a calidad en un tamano manejable (8B) que puede ejecutarse en hardware de consumo. En evaluacion ciega contra el base Qwen3-8B logra una tasa de victoria del 83% (10 victorias, 2 derrotas, 4 empates en 16 escenas variadas), con turnos de 299 palabras de media frente a 210 del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (fine-tuning LoRA) |
| Parametros totales | 8B (segun nombre y tag del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit por defecto (MLX, group size 64); Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8.000 millones de parametros con soporte de modo razonamiento mediante etiquetas think. Sobre esta base se aplica un fine-tuning LoRA de rango 8, escala 20 y 16 capas, con 2.500 iteraciones totales y una longitud de secuencia de 2.048 tokens. La validacion se realiza con 100 batches por evaluacion, cifra que se elevo desde 20 tras comprobar que muestras mas pequenas producian oscilaciones de ±0.4 en la perdida por composicion de batches y no por sobreajuste.

El corpus de entrenamiento combina tres fuentes filtradas de forma independiente: datos reales de foros de roleplay (`lemonilia/Roleplay-Forums_2023-04`, 1.802 de ~14.000 transcripciones, un 13% superado el filtro), datos sinteticos de la version v1 de Prism Roleplay (generados con GLM 5.2 y Nemotron-3-Nano, 2.175 de 3.500) y datos sinteticos nuevos para esta version (3.991 de 5.000), generados con Nemotron-3-Ultra, Nemotron-3-Super y Nemotron-3-Nano a traves de NVIDIA NIM despues de que GLM 5.2 fuera retirado del servicio a mitad de ejecucion. El total final es de 7.570 ejemplos de entrenamiento y 398 de validacion, con un turno objetivo mediano de 254 palabras y 4.0 parrafos.

## Capacidades

- Generacion de texto conversacional inmersivo en ingles, orientada a roleplay de personajes.
- Mantenimiento de personaje y coherencia narrativa en escenas multi-turno.
- Escritura de prosa con parrafos, accion, dialogo e interioridad del personaje.
- Estructura de turnos limpia: 100% de presencia de dialogo y 4.5 parrafos de media en las escenas evaluadas.
- Razonamiento interno disponible mediante etiquetas think de Qwen3, suprimible en runtime (`-rea off` en llama.cpp, automatico en mlx-lm).
- Compatible con el template de chat de Qwen3.
- No incluye tool calling, function calling, vision, audio ni capacidades de agente documentadas en la informacion disponible.
- Multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Aplicaciones de roleplay de personajes: el modelo esta especificamente entrenado para encarnar personajes con un prompt de sistema (incluido en la model card) que fija personaje, prosa fluida y dialogo, produciendo turnos ricos de media 299 palabras.
- Generacion de ficcion interactiva y novelas colaborativas: su filtro de calidad garantiza parrafos sustanciales y dialogo natural, adecuado para chatbots narrativos con continuidad de personaje.
- Companeros conversacionales en aplicaciones de entretenimiento: la tasa de victoria del 83% frente al base en evaluacion ciega indica consistencia de calidad superior en escenas variadas (occultismo, ciencia ficcion, noir, fantasia, guerra).
- Prototipado en Apple Silicon: la distribucion MLX de 4-bit (4,61 GB) permite integrarlo en aplicaciones locales de macOS con mlx-lm usando un par de lineas de codigo.
- Despliegue local multiplataforma: la version GGUF Q4_K_M (5,03 GB) funciona en llama.cpp, Ollama y LM Studio, util para demos locales sin GPU dedicada de gran VRAM.
- Fine-tuning adicional o adaptacion de estilo: al partir de Qwen3-8B con licencia Apache 2.0, sirve como base para adaptaciones a dominios narrativos especificos.
- Simulacion de dialogos para guiones o videojuegos: util para generar borradores de conversaciones entre PNJ con registro y estilo controlados por el prompt de sistema.
- Evaluacion de calidad de roleplay: puede usarse como referencia en comparaciones frente a otros modelos de la misma categoria.

## Benchmarks y rendimiento

Evaluacion ciega por pares con juez `nvidia/nemotron-3-super-120b-a12b` (orden aleatorio) sobre 16 escenas variadas:

| Sistema | Win rate vs. base | Palabras medias | Parrafos medios | Dialogo presente | Defectos de formato |
|---|---|---|---|---|---|
| Base Qwen3-8B | — | 210 | 4,2 | 100% | 1 |
| Prism Roleplay 1.5 Small | 83% (10W–2L–4T) | 299 | 4,5 | 100% | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,6 GB para la version MLX 4-bit y alrededor de 5 GB para la GGUF Q4_K_M, mas overhead de contexto y runtime. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: Apple Silicon para MLX (memoria unificada, con 8 GB o mas recomendable para contexto amplio); para GGUF, cualquier GPU compatible con llama.cpp o Ollama. No se especifican GPUs concretas como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, por el tamano de los pesos (4,6–5 GB). Concretamente, cabe en tarjetas con 8 GB de VRAM o mas (por ejemplo RTX 3060 8 GB, RTX 4060) y en Mac con 8–16 GB de memoria unificada, siempre considerando el contexto y la cuantizacion.
- Opciones de despliegue: mlx-lm en Apple Silicon; llama.cpp, Ollama y LM Studio para la version GGUF. No se documenta soporte explicito de vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.
- Nota de ejecucion: en llama.cpp es necesario `-rea off` (o `--reasoning off`) para que el modelo no emita visiblemente el bloque de razonamiento antes de la respuesta en personaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism Roleplay 1.5 Small | 8B | no disponible | 83% win rate vs. base en evaluacion ciega (16 escenas) | Apache 2.0 | Hugging Face (MLX y GGUF) |
| Qwen3-8B (base) | 8B | no disponible | referencia; 210 palabras medias, 100% dialogo | Apache 2.0 | Hugging Face |
| Prism Roleplay v1 | no disponible (base 8B) | no disponible | no disponible | Apache 2.0 (segun familia) | Hugging Face (segunda generacion sintetica usada como dato) |

No se dispone de datos de benchmarks estandar de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a las cifras declaradas por el autor.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion y de deriva de personaje no evaluado en la informacion disponible; las pruebas son de calidad de prosa y formato, no de veracidad.
- Sesgos conocidos: no disponible en la informacion proporcionada; el entrenamiento con foros reales puede arrastrar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3-8B.
- En llama.cpp es imprescindible desactivar el razonamiento (`-rea off`) para evitar que aparezca el bloque de razonamiento antes de la respuesta en personaje; si no se hace, la experiencia de usuario empeora.
- No se documenta tool calling, function calling ni uso como agente; no es un modelo generalista, sino especializado en roleplay.
- El contexto maximo de trabajo no se especifica; el entrenamiento usa secuencias de 2.048 tokens, por lo que escenas muy largas pueden degradar la coherencia.
- La cuantizacion 4-bit puede reducir la calidad de la prosa frente a una version de mayor precision; la evaluacion se realizo sobre esta variante.
- El recuento de 8B parametros no esta verificado segun el aviso de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VertexAGI/prism-roleplay-1.5-small
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Dataset real de roleplay: `lemonilia/Roleplay-Forums_2023-04` (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
