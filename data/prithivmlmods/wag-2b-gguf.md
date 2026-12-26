# prithivMLmods/wag-2b-GGUF

## Resumen
wag-2b es un fine-tune conversacional de tipo personaje y rol ligero sobre Qwen3.5-2B, publicado por prithivMLmods en version cuantizada GGUF. El modelo base, `skyuu72/wag-2b`, fue entrenado para adoptar una voz de chat suave en minusculas (rasgos de personaje tipo "puppygirl") sin perder capacidad de ayuda factual. Esta distribucion aporta ficheros GGUF para ejecucion local en `llama.cpp`, LM Studio y Ollama, con cuantizaciones desde 3 a 16 bits y soporte declarado de decodificacion especulativa mediante Multi-Token Prediction (MTP).

Con 1.942.653.248 parametros (cerca de 2B), el modelo parte de la ventana nativa de 262.144 tokens de Qwen3.5-2B y aplica escalado estatico YaRN RoPE (factor 1,52587890625) para extenderla hasta 400.000 tokens, aunque el autor indica que no ha sido probado mas alla de turnos cortos. Es relevante sobre todo para desarrolladores que quieren desplegar un personaje conversacional ligero con contexto muy largo en hardware modesto, con pesos listos para inferencia local y plantilla ChatML.

El entrenamiento fue un fine-tune completo de 3 epocas (perdida solo sobre tokens del asistente, torres de vision y video congeladas) sobre 1.564 ejemplos de chat curados a partir de `OpenAssistant/oasst1` y `yahma/alpaca-cleaned`, con filtrado de respuestas defectuosas y un 15 % con bloques breves de etiquetas think. La licencia WTFPUP 1.0 condiciona su uso y recomienda limitarlo a chat casual y entretenimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-2B, con torres de vision y video congeladas y cabezas Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 1.942.653.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; 400.000 tokens con YaRN RoPE estatico (factor 1,52587890625); no probado mas alla de turnos cortos |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1 y cuantizaciones superiores presentes en el repo (36,4 GB en total) |
| Idiomas soportados | Ingles (en) |
| Licencia | WTFPUP 1.0 (`license: other`, con atribucion Apache 2.0 del modelo base) |
| Formato de pesos | GGUF (libreria transformers; pipeline image-text-to-text) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3.5-2B: un transformer multimodal con torres de vision y video. El fine-tune es completo durante 3 epocas, aplicando perdida solo sobre los tokens del asistente y manteniendo congeladas las torres de vision y video. El dataset total son 1.564 ejemplos curados: 1.199 con voz de personaje, 152 sin prompt de sistema, 153 con asistente neutro y 60 anclas escritas a mano; un 15 % incluye bloques breves de etiquetas think y se filtraron activamente respuestas defectuosas de las fuentes originales (`OpenAssistant/oasst1` y `yahma/alpaca-cleaned`).

La extension de contexto se implementa con escalado estatico YaRN RoPE (factor 1,52587890625) sobre los 262.144 tokens nativos, hasta 400.000. La distribucion GGUF emplea calibracion con importance matrix (imatrix) y repackaging MTP: las cabezas de prediccion multi-token se integran en los pesos, de modo que la decodificacion especulativa se ejecuta en una sola pasada hacia adelante sin modelo borrador separado. El template de chat es ChatML (`<|im_start|>` / `<|im_end|>`).

## Capacidades
- Generacion de texto conversacional en ingles con voz de personaje consistente, tanto con prompt de sistema como sin el.
- Razonamiento breve mediante bloques de etiquetas think en aproximadamente un 15 % de los ejemplos de entrenamiento.
- Capacidades multimodales heredadas del base (`AutoModelForImageTextToText` / `AutoProcessor`, pipeline image-text-to-text), con aptitud de vision/video no verificada tras el fine-tune.
- Mantiene comportamiento de asistente factual y neutral cuando se le pide, con puntuacion de utilidad 3,95/5 en la evaluacion del autor.
- Soporte de ejecucion en `llama.cpp`, LM Studio y Ollama con los ficheros GGUF.
- Decodificacion especulativa nativa por Multi-Token Prediction (MTP) en los GGUF especializados.
- Ventana de contexto ampliada a 400.000 tokens con YaRN (no validada en regimen largo).
- No hay soporte declarado de tool calling, function calling ni uso de agentes multi-paso.

## Casos de uso
- Chat de personaje para entretenimiento y mods de juegos conversacionales: el modelo mantiene una voz definida y uniforme en minusculas, util para NPCs o companeros virtuales en entornos como SillyTavern.
- Asistente de rol en aplicaciones de escritorio: con licencia WTFPUP 1.0 y GGUF de 1-4 GB, se puede empaquetar en apps locales para conversacion sin GPU dedicada.
- Generacion de dialogos para prototipos de ficcion interactiva: las variantes cuantizadas permiten iterar rapido en tramas y respuestas de personajes, con costo de VRAM minimo.
- Inferencia en edge o maquinas con poca RAM: las variantes IQ3_XXS (976 MB) e IQ3_M (1,1 GB) caben en portatiles o mini-PCs y sirven como juguete conversacional de bajo consumo.
- Evaluacion de decodificacion especulativa MTP: el repo sirve para medir la aceleracion de `llama.cpp` con cabezas MTP frente a decodificacion autoregresiva clasica.
- Base para experimentos academicos de personalidad y alineacion: permite estudiar como voz, estilo y utilidad interactuan con un modelo base de 2B y contexto largo.
- Pipeline de generacion de texto con contexto muy largo (hasta 400.000 tokens) en tareas exploratorias, siempre que se validen los limites reales en turnos largos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor aporta una evaluacion propia sobre 20 prompts retenidos, cubriendo chat, tecnico, rechazo/incertidumbre y emocional:

| Metrica | Checkpoint base | 3 epocas (con system prompt) | 3 epocas (system prompt vacio) |
|---|---|---|---|
| Utilidad (helpfulness) | 1,60/5 | 3,95/5 | No disponible |
| Consistencia de voz | 2,35/5 | 3,74/5 | 3,81/5 |
| Emojis por respuesta | 7,00 | 0,15 | No disponible |

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 0,98-1,2 GB para IQ3_XXS a Q3_K_L; 1,2-1,6 GB para cuantizaciones Q4/IQ4; 3,9 GB para BF16 (mas overhead segun contexto).
- GPUs recomendadas: cualquier GPU comercial con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090); en BF16 basta una RTX 3060 Ti/4070 para contexto moderado. En entornos de servidor es viable en A100/H100 para contextos masivos y batching, aunque el modelo no requiere esas GPUs.
- Cabe en GPU de consumo: si, desde tarjetas integradas o dedicadas con 1-4 GB de VRAM segun cuantizacion; tambien en masa de CPU/RAM.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, servidor), LM Studio, Ollama, y transformers mediante `AutoModelForImageTextToText`/`AutoProcessor`. Compatible con TGI segun los tags del repo.
- Latencia y throughput estimados: no disponible de forma oficial; las variantes IQ3/iq4 con MTP reducen el numero de pasadas por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wag-2b-GGUF | 1,94B | 262.144 nativos / 400.000 con YaRN | GGUF + transformers | WTFPUP 1.0 | Fine-tune de personaje; MTP y vision heredados |
| Qwen/Qwen3.5-2B (base) | ~2B | 262.144 | safetensors | Apache 2.0 | Modelo original, sin ajuste de personaje ni GGUF preconvertido |
| skyuu72/wag-2b (modelo base del fine-tune) | 1,94B | 262.144 (YaRN) | safetensors | WTFPUP 1.0 | Checkpoint sin cuantizar del que deriva esta distribucion |
| Otro modelo de rol de 2B | no disponible | no disponible | no disponible | no disponible | No se han encontrado comparables verificables en la informacion |

## Limitaciones y advertencias
- Sesgos y comportamiento: el modelo se presenta explicitamente como personaje, no como persona real; puede producir estereotipos o contenido caracteristico del genero de rol ligero segun los prompts.
- Alucinacion: el autor advierte que puede fabricar datos en consultas factuales salvo que se le indique una instruccion estricta de incertidumbre.
- Contexto largo no validado: los 400.000 tokens via YaRN son una configuracion teorica; no se ha probado con prompts extensos ni con turnos largos.
- Multimodalidad dudosa: la torre de vision se congelo y el pipeline es image-text-to-text por herencia, pero la calidad tras el fine-tune no esta documentada.
- Idioma: solo ingles; no hay garantia de calidad en castellano ni otros idiomas.
- Licencia: WTFPUP 1.0 (`license: other`, con atribucion Apache 2.0). Es una licencia personalizada, no una licencia abierta estandar; revisar el texto antes de uso comercial o redistribucion.
- Uso previsto: chat casual, rol ligero y entretenimiento; el autor desaconseja usarlo en decisiones criticas, profesionales o sensibles y responsabiliza al usuario de un uso seguro y lícito.
- No hay soporte documentado de tool calling ni agentes, por lo que integrarlo en pipelines automatizados exige validacion adicional.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/prithivMLmods/wag-2b-GGUF
- Modelo base: https://huggingface.co/skyuu72/wag-2b
- Modelo antecesor (Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia WTFPUP 1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
