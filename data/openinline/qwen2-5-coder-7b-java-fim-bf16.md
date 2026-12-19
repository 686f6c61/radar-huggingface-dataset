# OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 es un ajuste fino (finetune) del modelo Qwen/Qwen2.5-Coder-7B de Alibaba, desarrollado por OpenInline y especializado en generacion de codigo Java mediante la tarea de fill-in-the-middle (FIM). El modelo recibe un prefijo y un sufijo de codigo Java y genera la insercion que falta en el cursor, lo que lo hace directamente util para autocompletado inline en editores como VS Code.

El checkpoint publicado es la version BF16 fusionada con el adaptador Java (v0.2.0), con 7.615.616.512 parametros y un tamano de repositorio de 30,5 GB. Se distribuye bajo licencia Apache 2.0 y esta pensado para servirse localmente mediante servidores compatibles con la API de completions (por ejemplo, vLLM o TGI) sin necesidad de servicios en la nube.

Su relevancia radica en que ofrece una alternativa local y sin suscripcion para autocompletado Java de calidad, con variantes adicionales en LoRA, MLX (8 y 4 bits) y GGUF, y con una evaluacion empirica publicada por el autor sobre 1.099 casos historicos de Java.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, clase Qwen2ForCausalLM) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (checkpoint publicado); variantes MLX-8bit, MLX-4bit y GGUF distribuidas como repos separados |
| Idiomas soportados | no disponible (orientado a codigo Java) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards: 4,88 GB, 4,93 GB, 4,33 GB y 1,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros. Sobre esa base se aplico un ajuste fino supervisado con el dataset OpenInline/OpenInline-FIM, orientado a la tarea de fill-in-the-middle en Java: el prompt se construye con los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`, sin plantilla de chat, y el modelo devuelve unicamente la insercion en el cursor, preservando los espacios en blanco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO. El autor publica una evaluacion comparativa entre la version v0.1.0 y la v0.2.0 sobre 1.099 casos historicos de Java, con generacion greedy serial y limite de 128 tokens, en la que la v0.2.0 mejora en 27 decisiones exitosas (733 frente a 706) y en 23 hechos soportados (99 frente a 76), a costa de perder 3 coincidencias naturales (89 frente a 92).

## Capacidades

- Generacion de codigo Java mediante fill-in-the-middle: completa inserciones en el cursor a partir de prefijo y sufijo.
- Autocompletado inline para editores: disenado para integracion en VS Code mediante la extension OpenInline.
- Generacion de texto y codigo en modo conversacional segun los tags del modelo, aunque el uso recomendado es FIM sin plantilla de chat.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el ajuste esta orientado a Java.
- Capacidad especial: modo fill-in-the-middle con tokens FIM nativos de Qwen2.5-Coder.

## Casos de uso

- Autocompletado inline en VS Code: servir el checkpoint en un servidor local compatible con `/v1/completions`, desactivar el formateo de chat y conectar la extension OpenInline al endpoint `/v1` con la plantilla `qwen`. El modelo devuelve la insercion exacta en el cursor, lo que reduce la latencia y mantiene el codigo en la maquina del desarrollador.
- Asistentes de codigo en IDE con privacidad de datos: al ejecutarse en local, las peticiones de completado no salen de la maquina, lo que es adecuado para entornos con codigo propietario o requisitos de cumplimiento.
- Generacion de metodos y expresiones Java a partir de firmas y contexto: el modelo completa cuerpos de metodos, expresiones aritmeticas o inicializaciones cuando se le da el prefijo y el sufijo del bloque.
- Integracion en pipelines de revision de codigo: usar el modelo para proponer inserciones sobre fragmentos incompletos detectados por herramientas de analisis estatico, revisando siempre las suposiciones generadas.
- Rellenado de fixtures y pruebas unitarias Java: el autor menciona casos de continuaciones y fixtures independientes en su evaluacion, lo que lo hace util para completar esqueletos de tests.
- Despliegue en entornos con GPU consumer: al ser un modelo de 7,6B en BF16 (unos 15,23 GB de pesos), puede servirse en GPUs de 24 GB o mediante las variantes GGUF y MLX cuantizadas en equipos con menos VRAM.
- Base para otros formatos de inferencia: el checkpoint BF16 sirve como fuente para convertir a GGUF, MLX u otras cuantizaciones, segun indica el autor.

## Benchmarks y rendimiento

El autor publica una comparativa interna entre versiones del propio modelo, no frente a modelos externos:

| Check | v0.1.0 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Decisiones exitosas | 706 / 1.099 | 733 / 1.099 | +27 |
| Huecos naturales | 92 / 210 | 89 / 210 | -3 |
| Hechos soportados | 76 / 144 | 99 / 144 | +23 |
| Paradas intactas | 64 / 68 | 66 / 68 | +2 |
| Paradas por informacion ausente | 1 / 72 | 3 / 72 | +2 |
| Comprobaciones de tipos | 36 / 36 | 36 / 36 | 0 |

Ademas, el autor menciona una comparativa de desarrollo con 7B MLX 8-bit sobre 2.256 casos Java puntuados, y una prueba en 432 grupos relacionados en la que ambas variantes soportadas fueron exactas en 225 grupos, aunque solo dos de ellos se detuvieron cuando se elimino el hecho decisivo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 15,23 GB de pesos mas overhead de activaciones y KV cache, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100, H100 o GPUs consumer de 24 GB como RTX 4090 o RTX 3090 para BF16.
- Cabe en GPU consumer: si, en RTX 4090/3090 con BF16; en GPUs con menos VRAM, usar las variantes GGUF o MLX-4bit/8bit.
- Opciones de despliegue: servidores compatibles con la API de completions (`/v1/completions`) como vLLM o TGI; el autor menciona oMLX para las variantes MLX y el repositorio GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 | 7,6B | no disponible | FIM en Java | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B (base) | 7,6B | no disponible | Codigo general | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF | 7,6B | no disponible | FIM en Java, cuantizado | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit | 7,6B | no disponible | FIM en Java, MLX | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiende a adivinar cuando falta informacion: en la comparativa de desarrollo ofrecio texto en 422 de 432 prompts con informacion ausente, por lo que conviene revisar suposiciones, literales y argumentos repetidos.
- Riesgo de alucinacion en literales numericos: el autor detecto una finalizacion natural con un decimal implausiblemente largo; deben revisarse los literales numericos generados.
- Regresion respecto a v0.1.0: la v0.2.0 gana hechos soportados pero pierde 3 coincidencias naturales exactas.
- Requiere prompts FIM sin plantilla de chat; usar plantillas conversacionales puede degradar la calidad.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada; el ajuste esta orientado a Java.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de la licencia del modelo base Qwen2.5-Coder-7B.
- En produccion, ejecutar siempre el build y las pruebas habituales sobre el codigo generado antes de aceptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF
- Documentacion: https://docs.openinline.dev/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
