# NOTHINGLAZER/SGR-Sol-Mini3B

## Resumen

SGR-Sol mini3B es un ajuste fino (fine-tuning) experimental de tipo conversacional construido sobre SmolLM3-3B, el modelo de 3.000 millones de parametros de HuggingFaceTB. Lo desarrolla el usuario NOTHINGLAZER y se publica bajo licencia Apache 2.0. El modelo se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M, lo que lo orienta a inferencia local en hardware modesto mediante llama.cpp u Ollama.

El ajuste se realizo con LoRA sobre un conjunto de solo 50 ejemplos, por lo que el autor lo describe explicitamente como un prototipo temprano cuyas capacidades estan limitadas por el tamano reducido del dataset de entrenamiento. No se documentan idiomas soportados, pipeline de la tarea ni resultados de evaluacion.

Su relevancia actual es limitada: se trata de una publicacion de bajo perfil (127 descargas, 0 likes) que sirve como ejemplo de fine-tuning ligero sobre una base abierta pequena, pero no constituye una opcion recomendable para produccion sin una evaluacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM3-3B, un transformer decoder-only de aproximadamente 3.000 millones de parametros. Sobre esa base se aplico un ajuste fino mediante LoRA con un conjunto de 50 ejemplos de entrenamiento, segun indica la model card. No se especifican hiperparametros de LoRA (rango, alpha, modulos objetivo), numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO posteriores.

No se documenta ninguna innovacion tecnica adicional en el ajuste. El unico artefacto publicado es el modelo cuantizado a Q4_K_M en formato GGUF, de 1,78 GB, sin que se ofrezcan pesos en safetensors ni adaptadores LoRA por separado en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la descripcion del autor.
- Resolucion de problemas y respuesta a preguntas de conocimiento general (declarado como proposito, sin evaluacion publicada).
- Generacion de codigo (declarado en la model card, sin benchmarks que lo respalden).
- Conversacion de caracter "amigable", orientada a asistencia general.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: al ser un GGUF Q4_K_M de 1,78 GB, se puede cargar en llama.cpp u Ollama en un portatil para probar flujos de chat sin infraestructura cloud.
- Experimentacion academica con fine-tuning LoRA: sirve como referencia de como un ajuste con muy pocos ejemplos (50) afecta al comportamiento de una base de 3B, util para estudiar sobreajuste y degradacion.
- Pruebas de integracion de pipelines GGUF: valido para verificar toolchains de cuantizacion, carga y servido (por ejemplo, endpoints compatibles con OpenAI) antes de pasar a modelos mayores.
- Generacion de texto de baja exigencia en entornos con recursos limitados: resumenes cortos o respuestas de chat donde no se requiere precision factual alta.
- Base para nuevos fine-tunings comunitarios: al estar bajo Apache 2.0 y en formato GGUF, se puede reutilizar como punto de partida en proyectos personales o docentes.
- Demostraciones y material didactico: ilustra el ciclo completo de publicacion de un modelo ajustado en Hugging Face, incluida la cuantizacion y el empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB con la cuantizacion Q4_K_M publicada (1,78 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere soporte para endpoints).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la implementacion. En una RTX 4090 se espera un throughput alto por el reducido tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SGR-Sol mini3B | 3,07B | no disponible | GGUF Q4_K_M | Apache 2.0 | Fine-tuning LoRA con 50 ejemplos |
| SmolLM3-3B (base) | ~3B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Modelo base oficial de HuggingFaceTB, con entrenamiento documentado |
| Qwen2.5-3B | ~3B | 32K (segun version) | safetensors, GGUF | Apache 2.0 (mayoria de variantes) | Base ampliamente evaluada y con soporte multilingue |
| Llama 3.2 3B | ~3B | 128K | safetensors, GGUF | Llama 3.2 Community License | Requiere aceptar licencia; buen rendimiento general |

La comparativa se limita a datos publicos de los modelos alternativos; para SGR-Sol mini3B no hay benchmarks que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Entrenado con solo 50 ejemplos: riesgo alto de sobreajuste y de degradacion de las capacidades originales de SmolLM3-3B.
- El propio autor lo califica como "prototipo temprano" con habilidades limitadas; no es apto para produccion sin evaluacion previa.
- Riesgo elevado de alucinacion: no hay datos de evaluacion de veracidad ni de calibracion.
- Idiomas no declarados: no se puede asumir un rendimiento multilingue solido.
- Longitud de contexto no documentada: no se debe asumir la ventana nativa de SmolLM3-3B sin verificacion.
- Solo se publica una cuantizacion Q4_K_M: la perdida de precision frente a pesos completos no esta medida.
- Sesgos: no documentados; al derivar de una base pequena y un dataset minimo, los sesgos heredados no estan caracterizados.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluacion hace recomendable una validacion propia antes de desplegarlo.
- Sin pipeline declarado ni tarjeta de datos: la trazabilidad del entrenamiento es minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTHINGLAZER/SGR-Sol-Mini3B
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio llama.cpp (inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
