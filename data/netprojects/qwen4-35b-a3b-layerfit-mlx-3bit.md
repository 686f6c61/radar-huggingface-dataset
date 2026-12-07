# netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-3bit es una compilacion cuantizada a 3 bits del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba Group) y empaquetado para Apple Silicon por NetProjects. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de vision y lenguaje, disenado para ejecutarse sobre MLX, el framework de Apple para inferencia en chips de la familia M. El repositorio contiene los pesos en 7 shards con un total de 30,9 GB, incluyendo entrada de texto e imagen, tool calling y la cabeza MTP (multi-token prediction) nativa.

El modelo base declara 35B parametros totales y 3B activos por token, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros, cifra que incluye una tabla de embeddings n-gram de 20B y la cabeza MTP. Esta build LayerFit aplica una cuantizacion selectiva por sensibilidad: las rutas siempre activas (expertos compartidos, proyecciones de atencion lineal, tabla de embeddings) se mantienen a 5-8 bits, mientras que los expertos enrutados se cuantizan a 3 bits con grupo 64. La tabla n-gram de 12,8 GB se guarda en 4 bits afinado con grupo 32 y puede mapearse en memoria o residir en SSD.

Su relevancia actual radica en que permite ejecutar un modelo MoE vision-lenguaje de gran tamano en Macs de 16 GB o mas, con perdida de fidelidad medida frente al BF16 original (85,5% de acuerdo top-1 en texto y codigo, 91,1% en respuestas de chat). Es una opcion practica para desarrolladores que quieren probar capacidades multimodales y de tool calling en hardware de consumo Apple sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con atencion lineal, vision-lenguaje y cabeza MTP; runtime MLX |
| Parametros totales | 56.823.261.843 (segun safetensors; el nombre comercial indica 35B, con 3B activos) |
| Parametros activos | 3B (8 de 256 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en expertos enrutados (grupo 64); 5-8 bits en rutas siempre activas; 6 bits en cabeza de salida; 4 bits (grupo 32) en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 30,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados de los que se activan 8 por token, complementado con expertos compartidos siempre activos. Incorpora atencion lineal en determinadas proyecciones, mezcladores de hiper-conexion y una cabeza MTP (multi-token prediction) nativa que permite decodificacion especulativa. La componente de vision lo habilita como modelo image-text-to-text. Ademas, incluye una tabla de embeddings n-gram de 20B parametros (12,8 GB en esta build) que actua como memoria asociativa de tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion LayerFit se calibro con 1.024 muestras de 512 tokens recogidas sobre los pesos BF16 originales, capa a capa, aplicando redondeo con matriz de importancia. La herramienta de construccion fue oMLX 0.8.5 en modo mejorado con calibracion en streaming. El repositorio se construyo y probo el 4 de diciembre de 2026 sobre la revision upstream `849378c8db0d4537b7c6731738147378729d8920`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen y respuesta en texto (image-text-to-text), incluyendo preguntas sobre atributos visuales (por ejemplo, color de formas).
- Tool calling y function calling estructurado; la model card confirma que el paquete paso una llamada a herramienta estructurada y el uso del resultado devuelto.
- Razonamiento multi-paso y soporte de agentes (segun las capacidades del modelo base).
- Generacion de codigo (incluido en el conjunto de evaluacion de fidelidad).
- Cabeza MTP para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir una imagen y responder preguntas sobre ella (por ejemplo, identificar formas o colores) sin salir del equipo, gracias a su soporte image-text-to-text y a la cuantizacion a 3 bits que reduce el peso a 30,9 GB.
- Automatizacion de agentes con tool calling: integrable en flujos donde el modelo genera llamadas estructuradas a funciones y consume sus resultados, adecuado para orquestacion de tareas en local sobre Apple Silicon.
- Generacion y revision de codigo en el escritorio: con 85,5% de acuerdo top-1 frente al BF16 en texto y codigo, sirve para autocompletado, explicacion y refactorizacion en entornos de desarrollo sobre Mac.
- Prototipado de aplicaciones de vision por computador: permite validar pipelines de VQA o descripcion de imagenes antes de migrar a infraestructura con GPU, usando el runner offline incluido `run_qwen4.py`.
- Despliegue en Macs de 16 GB mediante offload: con la tabla n-gram en SSD y el 25% de expertos en memoria, el modelo ocupa unos 6,8 GB de pico y mantiene 90,5% de acuerdo top-1, lo que habilita asistentes conversacionales en equipos modestos.
- Servicio local con oMLX: se puede servir como endpoint mediante oMLX 0.8.5, util para pruebas de integracion de aplicaciones que requieren inferencia privada sin conexion.
- Evaluacion comparativa de cuantizaciones: al existir builds de 2,5, 4, 5, 6 y 8 bits y GGUF, sirve para medir el compromiso calidad/velocidad en un mismo hardware.

## Benchmarks y rendimiento

Fidelidad frente al modelo BF16 original (medida el 4 de diciembre de 2026, mismos token ids):

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 85,5% | 0,104 |
| Respuestas de chat (12 prompts) | 451 | 91,1% | 0,153 |

Rendimiento con offload de expertos (M5 Max, limite MLX de 10 GB, prompts cortos):

| Expertos en memoria | Pico de memoria MLX | Acuerdo top-1 vs BF16 | Decodificacion (indicativa) |
|---|---|---|---|
| 100% | 16,7 GB | 91,1% | ~100 tok/s |
| 25% | 6,8 GB | 90,5% | ~29 tok/s |
| 15% | 5,5 GB | 90,9% | ~24 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,7 GB de pico con todos los expertos en memoria; 6,8 GB con el 25% residente; 5,5 GB con el 15%.
- Hardware objetivo: Apple Silicon (chips de la familia M). Probado en un M5 Max con limite de memoria MLX de 10 GB; el autor indica que la configuracion al 25% esta dimensionada para Macs de 16 GB, aunque no se probo en una maquina de 16 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta build MLX; para esas plataformas existe la build GGUF del mismo autor.
- Opciones de despliegue: runtime Qwen4 incluido en oMLX 0.8.5 (instalacion via Homebrew), o el runner offline `run_qwen4.py` incluido (decodificacion greedy, una peticion a la vez). Requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Throughput indicativo: ~100 tok/s con todos los expertos en memoria, ~29 tok/s al 25% y ~24 tok/s al 15% (M5 Max, prompts cortos).
- La cache KV crece con el contexto, por lo que el consumo de memoria aumenta en conversaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-3bit (este) | 56,8B (3B activos) | no disponible | MLX, safetensors | Apache 2.0 | 30,9 GB, vision y tool calling |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | no disponible | no disponible | MLX | Apache 2.0 | Mayor fidelidad, mayor tamano |
| Qwen4-35B-A3B-LayerFit-MLX-8bit | no disponible | no disponible | MLX | Apache 2.0 | Maxima fidelidad de la familia LayerFit |
| Qwen4-35B-A3B-GGUF (IQ2_M a Q8_0) | no disponible | no disponible | GGUF / llama.cpp | Apache 2.0 | 9 tamanos, incluye proyector de imagen |

No se dispone de datos de rendimiento de benchmarks estandar para comparar directamente con modelos de otros autores.

## Limitaciones y advertencias

- Perdida de fidelidad respecto al BF16: 85,5% de acuerdo top-1 en texto y codigo y 91,1% en chat, con divergencia acumulable en generaciones largas.
- La cuantizacion a 3 bits puede degradar tareas sensibles (matematicas, razonamiento complejo) mas de lo que reflejan las metricas de acuerdo top-1.
- El soporte de Qwen4 no esta en `mlx-lm` ni `mlx-vlm` estandar; requiere el runtime de oMLX 0.8.5 o el runner incluido, lo que limita la portabilidad.
- El offload de expertos y de la tabla n-gram en SSD reduce la velocidad (hasta ~24 tok/s) y depende de la latencia del almacenamiento.
- El runner offline incluido es greedy y de una sola peticion; no es apto para produccion concurrente sin oMLX.
- Idiomas soportados no documentados; riesgo de rendimiento desigual fuera de los idiomas principales del modelo base.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no esta afiliado a Alibaba ni al equipo Qwen; la atribucion corresponde al modelo base.
- No se han publicado evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
