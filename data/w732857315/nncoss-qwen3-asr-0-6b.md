# w732857315/nncoss-Qwen3-ASR-0.6B

## Resumen

nncoss-Qwen3-ASR-0.6B es un paquete de modelo en formato `.nncoss` que empaqueta Qwen/Qwen3-ASR-0.6B (revision `5eb144179a02acc5e5ba31e748d22b0cf3e303b0`) para el motor de inferencia nncoss. El modelo subyacente es un sistema de reconocimiento automatico del habla (ASR) de 0,6 mil millones de parametros desarrollado por Qwen, con soporte para chino e ingles, distribuido bajo licencia Apache 2.0. El paquete incluye el codificador de audio con tensores BF16 originales y el decodificador de texto preconvertido a INT8 (Q8_0 en bloques) en sus 28 capas.

El empaquetado resuelve un problema de despliegue: permite ejecutar el modelo sin Python, en CPU, GPU via Vulkan (`--gpu`) y WASM (`nncoss-runtime` con `+simd128`), con carga de aproximadamente 2,5 s frente a los 6,4 s necesarios desde el directorio original de Hugging Face. La salida es byte-identica a la obtenida cargando el directorio original, lo que garantiza fidelidad numerica. Es relevante para desarrolladores que necesitan ASR embebido en aplicaciones de escritorio, navegador o entornos sin dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con codificador de audio y decodificador de texto de 28 capas) |
| Parametros totales | 0,6 B (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (Q8_0 en bloques) para el decodificador de texto; BF16 para el codificador de audio |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncoss` (paquete unico de 1.048.001.152 bytes); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3-ASR-0.6B ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se especifica es la estructura del paquete `.nncoss`: contiene los ficheros de configuracion y tokenizador necesarios en carga, los tensores BF16 originales del codificador de audio y el decodificador de texto de 28 capas preconvertido a INT8 con cuantizacion Q8_0 en bloques.

El paquete se genera de forma determinista con `nncoss pack` a partir del directorio original, produciendo un fichero byte-identico en cada generacion. Los resultados intermedios (caracteristicas mel, salida del codificador, prompt, logits por paso y tokens generados) coinciden byte a byte con los obtenidos desde el directorio original. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en chino e ingles, con salida de texto.
- Seleccion explicita de idioma mediante `--language` (por ejemplo, `--language Chinese`).
- Soporte de contexto de prompt (`--context`) para sesgar el reconocimiento hacia terminos concretos (por ejemplo, nombres propios).
- Integracion con interfaces de chat para entrada por voz (`nncoss chat --listen`).
- Ejecucion multiplataforma con salida de reconocimiento identica bit a bit en CPU, GPU Vulkan y WASM.
- Lectura directa de WAV; MP3, M4A, FLAC y otros formatos requieren ffmpeg (o afconvert en macOS).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay modo thinking ni capacidades de vision o audio generativo.

## Casos de uso

- Dictado y entrada por voz en aplicaciones de escritorio: el motor nncoss ejecuta el modelo en CPU con un pico de memoria de aproximadamente 1,6 GB, lo que permite integrar dictado en herramientas nativas sin Python ni dependencias pesadas.
- Transcripcion de reuniones y notas de voz en chino o ingles: con una tasa de tiempo real de aproximadamente 0,2 (8,8 s de audio procesados en 1,7 s en un i7-9750H de 12 hilos), es adecuado para transcripcion casi en tiempo real en portatiles.
- Asistentes de voz en navegador via WASM: el runtime `nncoss-runtime` con `+simd128` permite ejecutar el modelo en el cliente, manteniendo el audio en el dispositivo y evitando el envio a servidores.
- Biasing de vocabulario tecnico mediante `--context`: en dominios con jerga o nombres propios (por ejemplo, terminologia medica o marcas), el prompt de contexto mejora la exactitud del reconocimiento sin reentrenar el modelo.
- Pipelines de transcripcion por lotes en servidores sin Python: la carga en aproximadamente 2,5 s y la ausencia de dependencias de Python simplifican el despliegue en contenedores minimos o entornos embebidos.
- Subtitulado y transcripcion de contenido audiovisual en chino e ingles: tras extraer el audio con ffmpeg, el modelo genera el texto; no obstante, la generacion de marcas de tiempo no esta disponible porque el ForcedAligner no esta implementado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son mediciones del autor en un i7-9750H con 12 hilos:

| Metrica | Valor |
|---|---|
| Tiempo de carga desde el paquete | ~2,5 s (frente a ~6,4 s desde el directorio de Hugging Face) |
| Pico de memoria | ~1,6 GB |
| Audio chino de 8,8 s | 1,7 s (RTF ~0,2) |
| Audio ingles de 5,0 s | 1,1 s (RTF ~0,2) |
| Fidelidad de salida | byte-identica al modelo original |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,6 GB de pico en CPU con el paquete INT8; el codificador de audio mantiene tensores BF16.
- GPU recomendadas: no se especifican modelos concretos; el motor soporta GPU via Vulkan (`--gpu`), por lo que funciona en GPUs con soporte Vulkan (AMD, Intel, NVIDIA).
- Cabe en GPU de consumo: si, siempre que soporte Vulkan; no se detallan modelos concretos.
- Opciones de despliegue: motor nncoss (CLI `nncoss asr` / `nncoss run`), CPU, Vulkan GPU y WASM (`nncoss-runtime`, `+simd128`, monohilo). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF aproximado de 0,2 en CPU (i7-9750H, 12 hilos); carga de ~2,5 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin empaquetar:

| Modelo | Parametros | Contexto | Formato | Licencia | Carga |
|---|---|---|---|---|---|
| nncoss-Qwen3-ASR-0.6B | 0,6 B | no disponible | `.nncoss` (INT8 decodificador, BF16 codificador) | Apache 2.0 | ~2,5 s |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | no disponible | safetensors (directorio HF) | Apache 2.0 | ~6,4 s |

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay soporte documentado para otros idiomas.
- No implementa el ForcedAligner, por lo que no genera marcas de tiempo.
- Requiere una version de nncoss con soporte de paquetes `.nncoss` (desde 2026-12-05).
- El runtime WASM es monohilo, con el rendimiento inferior que ello implica.
- Los formatos de audio distintos de WAV requieren ffmpeg (o afconvert en macOS).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben consultarse en la model card del modelo base Qwen/Qwen3-ASR-0.6B.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/w732857315/nncoss-Qwen3-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Documentacion del formato `.nncoss`: https://github.com/732857315/nncoss/blob/main/docs/format.md
