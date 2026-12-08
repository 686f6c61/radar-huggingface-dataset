# Xylolabs/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantización del modelo multimodal Qwen/Qwen3.5-9B, publicada por Xylolabs y orientada específicamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de aproximadamente 9.650 millones de parámetros que acepta entradas de imagen y texto y genera texto, con capacidades de agente multimodal nativo según el título del paper asociado ("Towards Native Multimodal Agents").

El problema que resuelve esta variante concreta es el despliegue eficiente del modelo sobre hardware Tensix: Xylolabs aplica un esquema de cuantización de bloque en coma flotante (block floating point, BFP) con formatos bfloat4_b y bfloat8_b, que son los formatos nativos que las unidades Tensix manejan en sus operaciones matriciales. El repositorio empaqueta dos carpetas, `bfp4/` (7,962 GB empaquetados, KL media de 0,03473 frente a BF16) y `bfp8/` (11,422 GB, KL media de 0,00074), e incluye utilidades para empaquetar y verificar las matrices en el dispositivo.

La relevancia actual radica en que permite ejecutar un modelo de casi 10.000 millones de parámetros con pesos de 4 bits sobre aceleradores Tenstorrent, un ecosistema alternativo a las GPU convencionales, manteniendo la licencia Apache 2.0 del modelo base. El repositorio tiene 192 descargas y fue creado el 11 de noviembre de 2026, con última actualización el 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con modulos de atencion, DeltaNet y MLP; no se detalla la topologia completa |
| Parametros totales | 9.653.104.368 (9,65 mil millones, dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el demo de tt-metal menciona variantes "traced_128" y "traced_128k", lo que sugiere soporte de hasta 128k en el entorno de pruebas, sin confirmacion oficial) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) para atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos JSON de cuantizacion (quant4.json) y scripts pack_tensix.py / verify_grid.py |
| Tamano del repo | 33,2 GB |
| Variante BFP4 | 7,962 GB empaquetados, KL media 0,03473 frente a BF16 |
| Variante BFP8 | 11,422 GB empaquetados, KL media 0,00074 frente a BF16 |
| Hardware objetivo | NPU Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria | transformers (carga en CPU/GPU mediante AutoModelForCausalLM), ttnn para ejecucion en Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal que procesa entradas de imagen y texto y genera texto. La model card de esta cuantizacion menciona explicitamente modulos de atencion, DeltaNet y MLP como las secciones cuantizadas, lo que indica que el modelo base incorpora capas DeltaNet (un mecanismo de estado lineal recurrente) junto con atencion estandar, una hibridacion coherente con la tendencia reciente en modelos Qwen. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion: Xylolabs aplica block floating point con formatos bfloat4_b y bfloat8_b, que son los formatos que las unidades Tensix de Tenstorrent ejecutan de forma nativa. El proceso se valida con una metrica de divergencia KL sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M. La variante BFP4 alcanza una KL media de 0,03473 y la BFP8 de 0,00074, lo que confirma que la cuantizacion a 4 bits introduce una degradacion medible pero contenida. El repositorio incluye scripts para empaquetar matrices en el dispositivo y verificar la ida y vuelta de valores.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno mediante plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual.
- Capacidades de agente multimodal nativo, segun el titulo del paper del modelo base Qwen3.5.
- Ejecucion sobre NPU Tensix mediante ttnn, con soporte de layouts TILE_LAYOUT y memoria DRAM.
- Carga estandar en transformers para inferencia en CPU o GPU antes de portar a Tensix.
- Soporte multilingue: la evaluacion KL incluye ingles y coreano; el conjunto completo de idiomas no esta documentado.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni modos de razonamiento extendido (etiquetas think) especificas de esta variante.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar Qwen3.5-9B sobre NPU Wormhole o Blackhole en entornos donde no se dispone de GPU NVIDIA, usando las carpetas bfp4 o bfp8 y el stack tt-metal.
- Inferencia multimodal en el borde: con 7,962 GB empaquetados en BFP4, el modelo cabe en aceleradores con memoria moderada, lo que permite procesar imagenes y texto en dispositivos locales.
- Prototipado de agentes multimodales: la combinacion de entrada de imagen y texto con generacion permite construir asistentes que interpretan capturas, diagramas o documentos escaneados.
- Investigacion en cuantizacion: los scripts pack_tensix.py y verify_grid.py, junto con las metricas KL publicadas, sirven para estudiar el impacto de BFP4 y BFP8 en modelos multimodales de ~10B.
- Evaluacion comparativa de hardware: el repositorio permite medir latencia y throughput de un modelo de 9,65B en Tensix frente a alternativas en GPU, usando el demo text_demo.py de tt-metal.
- Servicio de chat con contexto largo: si se confirma el soporte de 128k tokens sugerido por el demo, el modelo podria gestionar conversaciones o documentos extensos en produccion.
- Traduccion y procesamiento de texto en ingles y coreano: la validacion KL sobre estos idiomas respalda su uso en tareas bilingues, aunque no se garantiza calidad en otros idiomas.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| Tamano empaquetado (GB) | 7,962 | 11,422 | no disponible |
| KL media frente a BF16 | 0,03473 | 0,00074 | limite 1,5x Q4_K_M |
| Posiciones evaluadas | 16.312 | 16.312 | WikiText-2 test y Wikipedia coreano |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: la variante BFP4 ocupa 7,962 GB empaquetados y la BFP8 11,422 GB; a ello hay que sumar activaciones y cache KV, por lo que se recomienda al menos 12-16 GB en BFP4 y 16-20 GB en BFP8 para inferencia comoda.
- GPU recomendadas para la ruta transformers: RTX 4090 (24 GB), A100 (40/80 GB) o H100 (80 GB); el modelo en bf16 completo requiere aproximadamente 19,3 GB solo en pesos.
- GPU consumer: si, cabe en RTX 4090 y en tarjetas de 16 GB o mas con la variante BFP4, siempre que se use la ruta de carga estandar.
- Hardware objetivo principal: NPU Tenstorrent Tensix Wormhole y Blackhole, con el stack tt-metal (version v0.81.1 segun el demo) y ttnn.
- Opciones de despliegue: transformers con AutoModelForCausalLM, ttnn para Tensix, y el demo text_demo.py de tt-metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.5-9B-Tensix-BFP4 (este) | 9,65B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tensix, GPU via transformers |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | bf16 | Apache 2.0 | GPU, CPU |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | GPU, CPU |

La model card cita una referencia Q4_K_M como limite de calidad, pero no se detalla que modelo concreto es. No se dispone de datos de benchmarks de tareas para comparar el rendimiento real frente a otras alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03473 frente a BF16, superior a la de BFP8 (0,00074); para tareas sensibles a la precision conviene usar BFP8.
- El modelo esta disenado para NPU Tensix; fuera de ese hardware se pierde la ventaja de rendimiento y solo se aprovecha la carga en transformers.
- No se documentan los sesgos del modelo base ni del proceso de cuantizacion; se heredan los del Qwen3.5-9B original.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- La cobertura de idiomas no esta documentada; la validacion KL solo cubre ingles y coreano, por lo que el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y consultar NOTICE para los cambios introducidos.
- El repositorio tiene un numero bajo de descargas (192) y ningun "like", lo que sugiere un ecosistema de usuarios reducido y poca validacion externa.
- La longitud de contexto no esta confirmada oficialmente; el demo menciona variantes de 128 y 128k, pero no se garantiza su funcionamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
