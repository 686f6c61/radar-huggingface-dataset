# Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-2B-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo vision-lenguaje Qwen3-VL-2B-Instruct de Alibaba Qwen, empaquetada por Xylolabs para ejecutarse en aceleradores NPU Tenstorrent Tensix (Blackhole y Wormhole). El repositorio distribuye los pesos en formato de tiles Tensix con dos precisiones de bloque (BFP4 y BFP8), manteniendo la torre de vision en bf16 para preservar la calidad multimodal.

El modelo base es un VLM denso de 2.000 millones de parametros con arquitectura Qwen3-VL, que incorpora Interleaved-MRoPE para modelado temporal de video, DeepStack para fusionar caracteristicas multi-nivel del ViT y alineacion texto-timestamp para localizacion de eventos. Ofrece una ventana de contexto nativa de 256K tokens, ampliable a 1M, y capacidades de agente visual, OCR en 32 idiomas y razonamiento multimodal.

Su relevancia radica en que permite desplegar un VLM de 2B en hardware Tenstorrent con un consumo de 65-70 W y un throughput de decodificacion de 140-180 tok/s en una sola placa Blackhole p300c, lo que lo hace apto para inferencia en el borde y entornos con restricciones energeticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3-VL: Interleaved-MRoPE, DeepStack, alineacion texto-timestamp) |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K nativo, ampliable a 1M |
| Tipos de cuantizacion | BFP4 (attention bfloat8_b, MLP bfloat4_b; vision tower, embeddings, norms y head en bf16) y BFP8 (attention y MLP bfloat8_b; resto en bf16) |
| Idiomas soportados | no disponibles (el modelo base soporta multiples idiomas; OCR en 32 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas bfp4-packed/ y bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del modelo base Qwen/Qwen3-VL-2B-Instruct. Se trata de un transformer denso multimodal que combina un codificador de vision ViT con un LLM, fusionados mediante DeepStack (fusion de caracteristicas ViT de multiples niveles para alinear imagen y texto con mayor granularidad). Para video emplea Interleaved-MRoPE, que asigna frecuencias posicionales sobre tiempo, ancho y altura, y alineacion texto-timestamp para localizacion precisa de eventos. El contexto nativo es de 256K tokens, expandible a 1M.

La cuantizacion aplicada por Xylolabs es de tipo block-floating-point (BFP) orientada a Tensix. En la variante BFP4, las capas de atencion usan bfloat8_b y las MLP bfloat4_b, mientras que la torre de vision, embeddings, normas y head se mantienen en bf16. En BFP8, atencion y MLP usan bfloat8_b y el resto bf16. La evaluacion de la cuantizacion se realizo sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano con plantilla de chat: BFP4 obtiene un KL medio de 0,05116 y Top-1 del 88,70% frente a BF16; BFP8 obtiene KL medio de 0,00153 y Top-1 del 97,56%. La coincidencia greedy-32 con transformers es 32/32 en ambas carpetas, con PCC por capa >= 0,999986.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y comprension de texto a la par de LLMs puros, con fusion texto-vision sin perdida.
- Razonamiento multimodal en STEM y matematicas, con analisis causal y respuestas basadas en evidencia.
- Comprension de imagenes y video de larga duracion (horas) con recuperacion completa e indexacion a nivel de segundo.
- Percepcion espacial avanzada: posicion de objetos, puntos de vista, oclusiones, grounding 2D y 3D para IA encarnada.
- Agente visual: opera GUIs de PC y movil, reconoce elementos, entiende funciones e invoca herramientas.
- Codigo visual: genera Draw.io, HTML, CSS y JS a partir de imagenes o videos.
- OCR ampliado a 32 idiomas, robusto en baja luz, desenfoque e inclinacion, con mejor manejo de caracteres raros y jerga.
- Reconocimiento visual amplio: celebridades, anime, productos, puntos de referencia, flora y fauna.
- Soporte de tool calling y function calling (heredado del modelo base Qwen3-VL).
- Capacidades de agente y razonamiento multi-paso.
- No se indica modo thinking en esta variante Instruct (el modelo base tiene edicion Thinking separada).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a sus 256K tokens de contexto y a la fusion texto-vision, permitiendo resolver incidencias sin escalar a un humano en casos frecuentes.
- Automatizacion de agentes GUI: al operar interfaces de PC y movil, reconoce elementos e invoca herramientas, por lo que puede integrarse en flujos RPA para rellenar formularios, navegar menus o extraer datos de pantallas.
- Digitalizacion de documentos con OCR: con soporte de 32 idiomas y robustez ante baja luz o inclinacion, es adecuado para pipelines de extraccion de texto y estructura en facturas, contratos y documentos historicos.
- Analisis de video de vigilancia o industrial: la indexacion a nivel de segundo y la alineacion texto-timestamp permiten buscar eventos concretos en grabaciones de horas sin procesar todo el material manualmente.
- Generacion de codigo front-end desde mockups: la capacidad de codigo visual permite convertir imagenes o videos de interfaces en HTML, CSS y JS o diagramas Draw.io, acelerando prototipado.
- Asistencia en IA encarnada y robotica: el grounding 2D/3D y la percepcion espacial lo hacen util para tareas de manipulacion y navegacion donde se necesita relacionar lenguaje con posiciones de objetos.
- Despliegue en el borde con Tenstorrent: con 65-70 W y 140-180 tok/s de decodificacion en una Blackhole p300c, es apto para inferencia local en entornos con restricciones de energia o sin acceso a GPU.

## Benchmarks y rendimiento

El repositorio no publica tablas numericas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para el modelo cuantizado. La model card del modelo base incluye graficas comparativas de rendimiento multimodal y de texto puro, pero no sus valores numericos en la informacion disponible.

Los datos de rendimiento publicados son de cuantizacion y de inferencia en Tenstorrent Blackhole (TT-QuietBox 2):

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 |
|---|---|---:|---:|---:|
| bfp4-packed/ | Attention bfloat8_b, MLP bfloat4_b; resto bf16 | 2,251 | 0,05116 | 88,70% |
| bfp8-packed/ | Attention y MLP bfloat8_b; resto bf16 | 2,743 | 0,00153 | 97,56% |

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 9.495,79 | 165,92 | 139,52 | 181,27 | 65,2 | 0,360 |
| bfp8-packed/ | 1 | 9.268,71 | 142,41 | 117,73 | 156,58 | 70,5 | 0,451 |

Mediciones en Blackhole p300c (limite de placa 180 W), batch 1, decodificacion de texto trazada sin MTP, con tensix-runner b4c11bd y tensix-kernels 02d7470 sobre TT-NN 0.83.0.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, concretamente Blackhole y Wormhole. No esta pensado para ejecutarse en GPU convencional en este formato empaquetado.
- VRAM/memoria: no aplica VRAM; el modelo ocupa 2,251 GB (BFP4) o 2,743 GB (BFP8) empaquetado, mas el espacio de trabajo de inferencia en la NPU.
- GPU recomendadas: no aplica; el formato de pesos es especifico de Tensix. Para ejecutar el modelo base Qwen3-VL-2B-Instruct en GPU se usaria el repositorio original en transformers.
- Cabe en consumer GPU: no en este formato. El modelo base de 2B si cabe en GPUs de consumo (por ejemplo, RTX 4090) en bf16 o cuantizado con llama.cpp/vLLM, pero no es el proposito de este repositorio.
- Opciones de despliegue: tensix-runner (repositorio de Xylolabs) con tensix-kernels y TT-NN 0.83.0. El comando de ejemplo descarga bfp4-packed/ con hf download y ejecuta tensix-runner run con --trace y --kernels.
- Latencia y throughput: en una Blackhole p300c, prefill pp512 de 9.268-9.495 tok/s, decode tg128 de 142-166 tok/s, decode d4096 de 117-139 tok/s y throughput sostenido de 156-181 tok/s, con 65-70 W de consumo y 0,36-0,45 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct-Tenstorrent-Tensix (este) | 2B | 256K (hasta 1M) | Tiles Tensix BFP4/BFP8 para Blackhole/Wormhole | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | 256K (hasta 1M) | safetensors bf16, GPU/CPU | Apache 2.0 | Hugging Face, modelo oficial |
| Qwen3-VL-2B-Thinking | 2B | 256K (hasta 1M) | safetensors, GPU/CPU | Apache 2.0 | Hugging Face, edicion con razonamiento |
| Otros VLM de ~2B (p. ej. Gemma 3 4B, SmolVLM) | 2-4B | variable | safetensors, GPU/CPU | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos numericos en la informacion proporcionada para establecer una comparativa de rendimiento cuantitativa frente a alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible: KL medio de 0,05116 y Top-1 del 88,70% frente a BF16, lo que puede afectar a tareas sensibles a precision (OCR fino, grounding espacial). BFP8 es mucho mas fiel (KL 0,00153, Top-1 97,56%) a costa de mayor tamano y menor throughput.
- El formato de pesos es exclusivo de Tenstorrent Tensix; no es portable a GPU, CPU o llama.cpp sin reconvertir al modelo base.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion inherente a los VLM de 2B, especialmente en tareas de razonamiento complejo o documentos largos; se recomienda validacion en produccion.
- No se dispone de informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo NOTICE (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por terceros.
- El modelo es la variante Instruct; no incluye el modo de razonamiento extendido (Thinking) del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Demo del modelo base: https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados en los tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
