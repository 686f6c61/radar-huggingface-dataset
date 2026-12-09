# TiGa-RCE/Qwen2.5-0.5B-oQ5

## Resumen

Qwen2.5-0.5B-oQ5 es una version cuantizada del modelo Qwen2.5-0.5B de Alibaba Cloud, publicada por el usuario TiGa-RCE en Hugging Face. Se trata de una cuantizacion de precision mixta realizada con oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion orientada al ecosistema MLX de Apple. El checkpoint resultante pesa 0.328 GiB y emplea una media efectiva de 5.701 bits por peso, lo que lo hace especialmente atractivo para inferencia en hardware Apple Silicon con memoria unificada limitada.

El modelo base Qwen2.5-0.5B es un transformer decoder-only de aproximadamente 494 millones de parametros, disenado para tareas de generacion de texto, razonamiento basico y comprension multilingue. Esta version cuantizada conserva la arquitectura original pero reduce drasticamente el espacio en disco y el uso de memoria respecto al checkpoint original en BF16.

La relevancia de esta ficha radica en que ilustra el flujo de trabajo de cuantizacion mixta sobre modelos pequenos para despliegue local en macOS. No obstante, el repositorio no incluye model card detallada sobre capacidades, licencia ni idiomas, y presenta cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (0.494B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: affine 5-bit (89.655%), 6-bit (5.502%), 8-bit (4.829%), BF16 (0.014%); media efectiva 5.701 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-0.5B, un transformer decoder-only con atencion causal estandar. El checkpoint publicado no reentrena el modelo: aplica cuantizacion de precision mixta con oQ (oMLX v0.8.6rc1), que asigna distintos niveles de bits a diferentes tensores segun su sensibilidad. La distribucion resultante concentra el 89.655% de los pesos logicos en affine 5-bit con grupo 64, reserva el 6-bit y 8-bit para capas mas sensibles y deja un remanente minimo en BF16.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion mixta, que es el rasgo diferencial de este checkpoint.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento basico y comprension lectora de complejidad limitada, acorde a su tamano.
- Generacion de codigo sencillo y respuesta a instrucciones cortas.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Soporte de tool calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Prototipado local en macOS: el checkpoint MLX permite ejecutar el modelo en un Mac con Apple Silicon sin conversion previa, ideal para validar pipelines antes de escalar a modelos mayores.
- Pruebas de cuantizacion: util para investigadores que quieran comparar la calidad de la precision mixta de oQ frente a cuantizaciones uniformes de 4 u 8 bits sobre un modelo pequeno.
- Asistentes embebidos de bajo consumo: dado su tamano de 0.328 GiB, puede integrarse en aplicaciones de escritorio que requieran generacion de texto sin conexion.
- Generacion de texto auxiliar en entornos con memoria unificada limitada, como Macs de 8 GB, donde modelos mayores no caben con comodidad.
- Educacion y experimentacion: sirve como ejemplo didactico de cuantizacion mixta y del ecosistema MLX para quienes aprenden despliegue de LLM.
- Filtrado o clasificacion de texto simple en local, aprovechando la baja latencia esperada de un modelo de 0.5B en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0.33 GiB para los pesos en disco; en ejecucion, la memoria unificada necesaria ronda 0.5-1 GB incluyendo overhead de MLX.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. No es compatible de forma nativa con CUDA.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; no aplica a GPUs NVIDIA/AMD por la dependencia de MLX.
- Opciones de despliegue: MLX y oMLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es especifico de MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-oQ5 | 0.494B | no disponible | Mixta 5.701 bits (MLX) | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-0.5B (original) | 0.494B | no disponible | BF16 | Apache 2.0 (segun modelo base) | Hugging Face oficial |
| Qwen2.5-0.5B-Instruct GGUF | 0.494B | no disponible | 4-8 bits uniforme | Apache 2.0 (segun modelo base) | Hugging Face (comunidad) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de esta cuantizacion concreta. La diferencia clave frente a las alternativas GGUF es el ecosistema (MLX frente a llama.cpp) y el esquema de precision mixta.

## Limitaciones y advertencias

- Modelo de 0.5B: capacidad de razonamiento y conocimiento factual muy limitada en comparacion con modelos de mayor tamano; propenso a errores en tareas complejas.
- Riesgo elevado de alucinacion en preguntas abiertas, inherente a su escala.
- Licencia no especificada en el repositorio: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen2.5-0.5B (Apache 2.0) antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; el comportamiento multilingue puede degradarse tras la cuantizacion.
- Repositorio de terceros con cero descargas y cero likes: sin validacion comunitaria, sin garantias de mantenimiento y con fecha de creacion futura (2026-12-09), lo que sugiere un artefacto experimental.
- Dependencia exclusiva de MLX: no desplegable en infraestructura CUDA sin conversion previa.
- La cuantizacion mixta puede introducir degradaciones no uniformes; no se han publicado evaluaciones de calidad tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/Qwen2.5-0.5B-oQ5
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
