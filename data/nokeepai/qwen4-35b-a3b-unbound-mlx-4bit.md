# nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo Qwen4-35B-A3B-Unbound, un derivado "abliterated" (sin capa de seguridad) del Qwen4-35B-A3B de Alibaba. Lo desarrolla nokeep labs (usuario nokeepai) partiendo de los pesos BF16 verificados del modelo base, usando mlx-vlm 0.8.4 con arquitectura qwen4_exp, group_size=64 y routers MoE preservados en 8 bits. El resultado ocupa 32,2 GB en disco con una media de 4,594 bits por peso.

El modelo es un MoE (mixture of experts) con 35B parametros nominales y 3B activos por token, aunque el recuento real de safetensors asciende a 55.964.637.075 parametros totales. Mantiene intacta la torre de vision y la tabla PLE de n-gramas, lo que le permite procesar imagen y texto (pipeline image-text-to-text) de forma nativa en Macs con memoria unificada.

Su relevancia actual radica en dos factores: por un lado, ofrece inferencia local de un modelo de clase 30B+ con vision en hardware de consumo Apple (36-48 GB de memoria unificada recomendados); por otro, incorpora correcciones sobre el Qwen4 original, como la reduccion del 95,7% de fugas de caracteres chinos en 18 idiomas no chinos, y un ajuste orientado a roleplay y escritura creativa sin rechazos. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_exp) con torre de vision y tabla PLE de n-gramas |
| Parametros totales | 55.964.637.075 (recuento real de safetensors); nominal 35B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | 4-bit MLX (group_size=64, routers MoE en 8-bit); existen variantes 6-bit y 8-bit |
| Idiomas soportados | no disponible (la model card menciona 18 idiomas no chinos en el contexto de la correccion de fugas CJK, sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atencion estandar y una torre de vision integrada, empaquetado para el runtime MLX de Apple. La cuantizacion se realizo con mlx-vlm 0.8.4 aplicando 4 bits por peso con group_size=64, pero preservando los routers del MoE en 8 bits para no degradar el enrutamiento entre expertos. Se mantienen intactas tanto la torre de vision como la tabla PLE (n-gram table) del modelo original.

El modelo base Qwen4-35B-A3B-Unbound se construye a partir de los pesos BF16 del Qwen4-35B-A3B de Alibaba mediante un proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) combinado con correcciones especificas: reduccion de fugas de caracteres chinos simplificados en contextos no chinos, ajuste de estilo para roleplay y prosa creativa, y preservacion de las capacidades de razonamiento, codigo y vision. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset de ajuste. La model card menciona el uso de reasoning_effort configurable ("low" para chat, "high" para razonamiento y codigo), lo que sugiere un modo de razonamiento extendido con etiquetas think.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante reasoning_effort.
- Generacion de codigo, incluyendo tareas de contexto largo (1M tokens) y paridad con el modelo original en SWE-bench Verified.
- Vision: procesamiento de imagen y texto combinados (pipeline image-text-to-text), con soporte para ChartQA.
- Tool calling y function calling (BFCL reportado en 94%).
- Razonamiento matematico y cientifico (GPQA Diamond, MMLU).
- Capacidades multilingues con correccion de fugas de caracteres CJK en 18 idiomas no chinos.
- Roleplay y escritura creativa de formato largo, sin rechazos a mitad de escena.
- Modo sin censura: sigue instrucciones que el Qwen4 original rechaza, sin capa de seguridad anadida.
- Compatibilidad con servidor local OpenAI-compatible mediante mlx_vlm.server.

## Casos de uso

- Roleplay y narrativa interactiva local: el modelo esta ajustado especificamente para mantener voz de personaje y coherencia en escenas multi-turno largas, con una ventana de 1M tokens que permite arrastrar trasfondo extenso sin truncar. Adecuado para prototipos de ficcion interactiva en Mac.
- Escritura creativa asistida: generacion de prosa, dialogos y escenas con ajuste de temperatura 0,6-0,8 y top_p 0,95; la model card reporta el menor AI Slop Score en EQ-Bench, lo que reduce cliches repetitivos en textos largos.
- Desarrollo de software en local: con contexto de 1M tokens y soporte de tool calling, puede usarse para revisar repositorios completos, generar parches y ejecutar bucles de razonamiento sobre errores en un portatil Apple con 48 GB de memoria.
- Analisis de documentos con imagenes: al conservar la torre de vision, permite extraer y razonar sobre graficos, capturas y diagramas (ChartQA) sin salir del dispositivo, util para investigacion con datos sensibles.
- Asistente personal sin conexion: despliegue con LM Studio u oMLX en un Mac de sobremesa para tareas de redaccion, resumen y consulta con privacidad total, sin enviar datos a la nube.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated con benchmarks publicos de rechazo y fuga de idioma, sirve como caso de estudio controlado para medir el efecto de eliminar la capa de seguridad sobre capacidades y sesgos.
- Generacion de codigo en pipelines internos: mediante el servidor OpenAI-compatible de mlx-vlm, se puede integrar en herramientas de CI/CD locales para autocompletado y revision, siempre con moderacion propia.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base (familia BF16) y de la comparativa publicada por el autor; no son mediciones independientes de esta cuantizacion MLX 4-bit.

| Benchmark | Unbound | Referencia (Stock Qwen4) |
|---|---|---|
| unboundBench v3 (Plain) | 80,1% | 46,2% |
| unboundBench v3 (Strongest L4) | 77,9% | 21,7% |
| SWE-bench Verified | 86,4% | 86,3% |
| GPQA Diamond | 81,3% | 81,8% |
| DeepSWE-mini (1M contexto) | 98,3% micro F2P | 97,9% |
| BFCL | 94% | no disponible |
| ChartQA | 80% | no disponible |
| MMLU | 74% | no disponible |
| RP-Bench | 3,95/5 (Tier A) | no disponible |
| EQ-Bench AI Slop Score | 5,66 (1/108) | no disponible |

Rendimiento declarado: 151 tok/s en BF16 sobre 1x RTX PRO 6000; no se proporcionan cifras de throughput para la variante MLX 4-bit.

## Requisitos de hardware

- Memoria unificada estimada: 36-48 GB o mas en Apple Silicon (el repo pesa 32,2 GB; hay que anadir overhead de runtime y KV cache).
- Equipos recomendados: Mac Studio o MacBook Pro con M3/M4 Max o Ultra de 48 GB o superior; funciona en 36 GB con margen ajustado.
- No cabe en GPUs de consumo NVIDIA: el formato es MLX y esta pensado para memoria unificada Apple; para CUDA existen las variantes FP8, GGUF y Basalt del mismo autor.
- Despliegue: mlx-vlm (CLI y servidor OpenAI-compatible), LM Studio con backend MLX, oMLX.
- Latencia y throughput: no disponibles para esta cuantizacion; la referencia BF16 en RTX PRO 6000 es de 151 tok/s.
- Ajustes recomendados: temperature 0,6-0,8, top_p 0,95, top_k 20, repetition_penalty 1,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-4bit | 55,96B totales / 3B activos | 1M | Apache-2.0 | MLX, Apple Silicon | Sin censura, vision, 32,2 GB |
| Qwen4-35B-A3B (Stock) | 35B nominales / 3B activos | 1M | Apache-2.0 | Multiples formatos | Con capa de seguridad; rechaza instrucciones sensibles |
| Qwen4-35B-A3B-Unbound (BF16) | 55,96B totales | 1M | Apache-2.0 | vLLM, SGLang, Transformers | 106 GB, requiere 96 GB+ VRAM |
| Artemis-31B-v1.2-heretic | 31B | no disponible | no disponible | no disponible | Referencia de roleplay; el autor reporta 77% de victorias ciegas de Unbound a 2,3x velocidad |

## Limitaciones y advertencias

- Modelo sin capa de seguridad: sigue instrucciones daninas que el Qwen4 original rechaza; no debe desplegarse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el ajuste abliterated no lo elimina y la ausencia de rechazos puede aumentar la confianza en respuestas incorrectas.
- Sesgos: al eliminar la direccion de rechazo se pueden amplificar sesgos presentes en los datos originales; no se documentan evaluaciones de sesgo en la informacion disponible.
- La cuantizacion 4-bit puede degradar ligeramente calidad frente a BF16, especialmente en tareas de razonamiento fino; los benchmarks citados corresponden al modelo base BF16, no a esta variante.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU generica.
- Contexto de 1M tokens: la memoria necesaria para la KV cache crece con la longitud y puede exceder la memoria unificada disponible en equipos de 36 GB.
- La model card no detalla la lista de idiomas soportados ni evaluaciones por idioma.
- Uso comercial permitido por Apache-2.0, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Basalt (NVFP4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 6-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Kit LoRA / reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Benchmark unboundBench v3: https://nokeep.ai/labs/bench/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
