# netprojects/DaisyRose-27B-MLX-6bit

## Resumen

DaisyRose-27B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo RadixArk/DaisyRose-27B, publicada por el usuario netprojects para su ejecucion en Apple Silicon. DaisyRose-27B es, a su vez, la version entrenada con aprendizaje por refuerzo (RL) de Qwen3.8-27B que desarrolla RadixArk, sin ajuste supervisado ni destilacion, sobre aproximadamente 1.200 tareas de agente de horizonte largo. Conserva la arquitectura, el tokenizador, la plantilla de chat, la comprension de imagenes y la ventana de contexto de 256K del modelo base.

El modelo resuelve el problema de desplegar un modelo de 27.781.427.952 parametros con capacidades multimodales (image-text-to-text) y razonamiento por defecto en equipos macOS con memoria unificada, sin necesidad de GPU dedicada. Esta build concreta pesa 23,1 GB, cuantiza las capas lineales a 6 bits (afin, grupo de 64) e incluye tanto el codificador de vision como la capa propia de prediccion multi-token (MTP) de DaisyRose, que actua como modelo borrador integrado para acelerar la decodificacion.

Es relevante ahora porque demuestra que un modelo de clase 27B con contexto de 256K, tool calling y vision puede ejecutarse en un Mac de 36 GB o mas, manteniendo un 98,7 por ciento de coincidencia en el siguiente token respecto a bf16 y una divergencia KL de solo 0,0014. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8-27B, con capa MTP propia |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 6 bits afin, grupo de 64 (build publicada); existen tambien 8, 4, 3, 2.5 bits y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas model-mtp.safetensors para la capa MTP |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer denso de 27.781.427.952 parametros con soporte multimodal (codificador de vision incluido) y una capa propia de prediccion multi-token (MTP). El config y la lista de tensores de DaisyRose-27B son identicos a los de Qwen3.8-27B, lo que confirma que RadixArk no modifico la topologia, solo los pesos. Sobre esa base, RadixArk aplico exclusivamente aprendizaje por refuerzo, sin SFT ni destilacion, sobre unas 1.200 tareas de agente de horizonte largo, y el modelo conserva el tokenizador, la plantilla de chat y la comprension de imagenes del original.

La build MLX de netprojects convierte los pesos a formato MLX mediante mlx-vlm, cuantizando las capas lineales a 6 bits (afin, grupo de 64) e incluyendo el codificador de vision y la capa MTP tambien en 6 bits. La capa MTP se usa como modelo borrador integrado para decodificacion especulativa: cada token propuesto se verifica con el modelo completo, de modo que con decodificacion voraz el texto coincide con la decodificacion normal salvo en empates cercanos. La build se valido comprobando que cada archivo del modelo original en la revision 293a7a2 coincide con los hashes SHA-256 del Hub.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (el razonamiento aparece antes de la etiqueta think de cierre).
- Comprension de imagenes (pipeline image-text-to-text), incluyendo capturas de pantalla y contenido visual.
- Tool calling y function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm devuelve como `tool_calls` de OpenAI.
- Razonamiento de agente multi-paso y tareas de horizonte largo, entrenado especificamente para ello.
- Parametro `reasoning_effort` en la plantilla de chat con valores `xhigh` (por defecto), `medium` y `low`, y opcion `enable_thinking=False` para responder directamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion acelerada mediante la capa MTP integrada como modelo borrador.

## Casos de uso

- Automatizacion de tareas de terminal y agentes de linea de comandos: gracias a su entrenamiento especifico en tareas de agente de horizonte largo y su puntuacion de 12,0 en Terminal Bench 4.1 frente a 5,6 del base, es adecuado para orquestar comandos y resolver incidencias en entornos de shell.
- Asistencia en ingenieria de software: con 94,7 en SWE Bench Pro v2 y 46,2 en DeepSWE v1.1, puede integrarse en pipelines de revision de codigo, generacion de parches y resolucion de issues en repositorios.
- Analisis de capturas de pantalla y documentacion visual: el codificador de vision permite responder preguntas sobre imagenes, como diagnosticar el error mostrado en una terminal, mediante mlx-vlm.
- Atencion al cliente con contexto largo: la ventana de 256K tokens permite gestionar conversaciones multi-turno con historiales extensos y documentacion adjunta sin truncar.
- Razonamiento cientifico y tecnico: con 90,7 en GPQA Diamond y 34,3 en HLE, es util para asistencia en dominios de posgrado y resolucion de problemas complejos con pensamiento extendido.
- Cumplimiento de instrucciones en produccion: su 82,4 en IFBench lo hace apropiado para flujos donde el modelo debe seguir especificaciones estrictas de formato y restricciones.
- Despliegue local en Mac para desarrollo y prototipado: con 23,1 GB de peso y 23,4 GB de memoria pico con prompt de 8K tokens, cabe en Macs de 36 GB o mas y permite trabajar sin conexion ni GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por RadixArk para los pesos originales BF16/FP8, segun recoge la model card:

| Benchmark | DaisyRose-27B | Qwen3.8-27B |
|---|---:|---:|
| Terminal Bench 4.1 | 12,0 | 5,6 |
| Terminal Bench 2.1 | 75,5 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 |
| SWE Bench Pro v2 | 94,7 | 91,3 |
| HLE (solo texto) | 34,3 | 33,9 |
| IFBench | 82,4 | 79,5 |
| GPQA Diamond | 90,7 | 89,2 |

Metricas de fidelidad de la cuantizacion de esta build (6 bits):

| Metrica | Valor |
|---|---|
| Tamano | 23,1 GB |
| Bits por peso | 6,66 |
| Mismo siguiente token que bf16 | 98,7 por ciento |
| KL respecto a bf16 | 0,0014 |
| GSM8K (50 preguntas) | 44/50 |
| Memoria pico con prompt de 8K tokens | 23,4 GB |
| Mac recomendado | 36 GB o mas |
| Tool call / coding / thinking / vision | pass / 3/3 / 2/2 / pass |

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 23,4 GB de pico con prompt de 8K tokens en la build de 6 bits; contextos mas largos requieren mas memoria.
- Mac recomendado: 36 GB o mas para la build de 6 bits. La build de 8 bits requiere 48 GB o mas; la de 4 bits, 32 GB o mas; las de 3 y 2.5 bits caben en Macs de 24 GB.
- En Macs con menos memoria se puede elevar el limite de GPU hasta el siguiente reinicio, por ejemplo `sudo sysctl iogpu.wired_limit_mb=27000` en un Mac de 32 GB, dejando varios GB para macOS y las aplicaciones. Con limite elevado y contextos cortos suele funcionar la talla siguiente: 6 bits en 32 GB, 4 bits en 24 GB.
- GPU dedicadas: no aplica; el modelo esta empaquetado para Apple Silicon (MLX). No se proporcionan datos para A100, H100 o RTX 4090.
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI mediante `mlx_lm.server`) y mlx-vlm para entrada de imagenes. Tambien se etiqueta lm-studio.
- Latencia y throughput: no disponibles de forma numerica; la build incluye la capa MTP para acelerar la decodificacion mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-MLX-6bit (esta build) | 27,78B | 256K | Apache 2.0 | MLX safetensors | Cuantizacion 6 bits, vision y MTP incluidos |
| DaisyRose-27B-MLX-8bit | 27,78B | 256K | Apache 2.0 | MLX safetensors | 29,9 GB, 99,5 por ciento de coincidencia con bf16 |
| DaisyRose-27B-MLX-4bit | 27,78B | 256K | Apache 2.0 | MLX safetensors | 16,3 GB, 95,8 por ciento de coincidencia con bf16 |
| RadixArk/DaisyRose-27B | 27,78B | 256K | Apache 2.0 | BF16/FP8 | Modelo original sin cuantizar |
| Qwen3.8-27B | no disponible | 256K | no disponible | no disponible | Modelo base; DaisyRose lo supera en todos los benchmarks publicados |

## Limitaciones y advertencias

- La build esta pensada exclusivamente para Apple Silicon con MLX; no es directamente utilizable en GPU NVIDIA o AMD sin conversion.
- Con decodificacion voraz y MTP, el texto puede divergir ligeramente del de la decodificacion normal en empates cercanos, porque la verificacion por lotes puede redondear al otro lado.
- Las cifras de benchmarks corresponden a los pesos BF16/FP8 originales, no a esta cuantizacion de 6 bits; la fidelidad medida es del 98,7 por ciento en el siguiente token y KL de 0,0014, con 44/50 en GSM8K.
- Riesgo de alucinacion: no se documenta de forma especifica; como modelo generativo con pensamiento extendido, puede producir razonamientos plausibles pero incorrectos, especialmente en tareas fuera de su distribucion de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el alcance multilingue.
- El modelo piensa por defecto y puede consumir muchos tokens en razonamiento; conviene reservar espacio suficiente para respuestas largas en problemas dificiles.
- En mlx-vlm el pensamiento esta desactivado salvo que se pase `--enable-thinking`, lo que puede cambiar el comportamiento respecto a mlx-lm.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build de 8 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-3bit
- Build de 2.5 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/DaisyRose-27B-MLX-bf16
