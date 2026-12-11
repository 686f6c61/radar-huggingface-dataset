# Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-8B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo denso Qwen3-8B de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs con arquitectura tt-metal/ttnn). El modelo conserva la arquitectura transformer densa del original, con 8.190.735.360 parámetros totales, y sustituye parte de los pesos en bf16 por formatos de bloque en coma flotante (bfloat4_b y bfloat8_b) que el hardware Tensix procesa de forma nativa.

El objetivo no es mejorar al modelo base, sino reducir el coste de memoria y aprovechar el formato de tile de las NPUs de Tenstorrent, ofreciendo dos variantes: una BFP4 (MLP en bfloat4_b, atención en bfloat8_b) de 7,15 GB empaquetada con una divergencia media KL de 0,0342 frente a BF16, y una BFP8 (atención y MLP en bfloat8_b) de 9,87 GB con una KL media de 0,00100. Ambas se distribuyen junto a copias "packed" en formato de tile Tensix que cargan directamente con tensix-runner.

Es relevante para quienes despliegan Qwen3-8B en hardware Tenstorrent y necesitan una ruta de cuantización validada tensor a tensor, con licencia Apache 2.0 heredada del modelo base y herramientas de empaquetado y verificación publicadas en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado para NPU Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16); variantes empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (evaluacion KL sobre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp8/ y versiones packed/ en tiles Tensix) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de la familia Qwen3 con soporte de modo thinking y capacidades de instruccion, agentes y multilingues. Sobre esa base, Xylolabs aplica una cuantizacion de bloque en coma flotante (block floating point) adaptada al formato de tile de Tensix: en la variante BFP4 las capas MLP se almacenan en bfloat4_b y la atencion en bfloat8_b, mientras que el resto de pesos permanece en bf16; en BFP8 tanto atencion como MLP pasan a bfloat8_b. No se realiza un reentrenamiento completo, sino un proceso de cuantizacion post-entrenamiento (los tags referencian GPTQ) con verificacion tensor a tensor contra los ficheros publicados.

La innovacion principal es la alineacion con el hardware: los pesos se pueden almacenar como bytes de tile Tensix (carpetas packed) y cargarse con tensix-runner, evitando conversiones en tiempo de ejecucion. La model card reporta la divergencia KL frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, lo que permite comparar la perdida de fidelidad entre variantes. No se detallan en la informacion disponible el numero de tokens de entrenamiento original ni la composicion del dataset de Qwen3-8B.

## Capacidades

- Generacion de texto e instruccion siguiendo el comportamiento del Qwen3-8B base.
- Modo thinking (razonamiento logico y matematico) heredado del modelo original, con etiquetas think.
- Capacidades de agente y razonamiento multi-paso segun el modelo base.
- Soporte de tool calling / function calling heredado de Qwen3.
- Capacidades multilingues del modelo base (no se detalla lista cerrada en la informacion disponible).
- Ejecucion nativa en NPUs Tenstorrent Tensix mediante ttnn, con formatos bfloat4_b y bfloat8_b.
- Carga en transformers con dtype bfloat16 y device_map auto para la variante no empaquetada.
- Verificacion y empaquetado de pesos mediante pack_tensix.py y verify_grid.py.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Qwen3-8B en NPUs Tensix aprovechando los formatos bfloat4_b/bfloat8_b y las copias packed para evitar conversion en runtime.
- Inferencia de bajo coste de memoria: la variante BFP4 ocupa 7,15 GB empaquetada, adecuada para entornos con DRAM limitada en la NPU.
- Servicio de chat multi-turno: usar la plantilla de chat del modelo base para asistentes conversacionales con contexto gestionado por la aplicacion.
- Razonamiento y matematicas: activar el modo thinking para tareas que requieren cadenas de razonamiento largas.
- Agentes con tool calling: integrar el modelo en pipelines que requieran llamadas a funciones, apoyandose en las capacidades del Qwen3-8B original.
- Evaluacion de cuantizacion: comparar BFP4 y BFP8 mediante la metrica KL reportada para decidir el equilibrio entre tamano y fidelidad en produccion.
- Prototipado en transformers: cargar la carpeta bfp4/ con AutoModelForCausalLM para pruebas rapidas antes de pasar a Tensix.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (bfp4/) | 7,152 | 0,0342 |
| BFP4 packed (bfp4-packed/) | 7,164 | 0,0342 |
| BFP8 (bfp8/) | 9,870 | 0,00100 |
| BFP8 packed (bfp8-packed/) | 9,881 | 0,00100 |

La metrica KL se calcula sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para estas variantes cuantizadas.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 alrededor de 7,15 GB empaquetada; BFP8 alrededor de 9,87 GB empaquetada (mas overhead de runtime).
- Hardware objetivo: NPUs Tenstorrent Tensix con tt-metal/ttnn; las copias packed requieren tensix-runner 1cd8d64 o posterior.
- Carga en transformers: posible con dtype bfloat16 y device_map auto, requiriendo memoria suficiente para los pesos en bf16 durante la carga.
- GPU consumer: no es el objetivo del modelo; no se documenta compatibilidad ni rendimiento en GPUs convencionales.
- Despliegue: ttnn (Tensix), tensix-runner para las variantes packed, transformers para las carpetas sin empaquetar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Tenstorrent-Tensix-BFP4 (este) | 8,19 B | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-8B (GPTQ/AWQ/GGUF) | 8,19 B | no disponible | 4/8 bits estandar | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas de rendimiento frente a otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media KL de 0,0342 frente a BF16, superior a la de BFP8 (0,00100); puede degradar tareas sensibles a precision.
- El modelo esta pensado para NPUs Tenstorrent; su uso en GPUs convencionales no esta documentado ni optimizado.
- Las copias packed requieren una version concreta de tensix-runner (1cd8d64 o posterior).
- La evaluacion KL se limita a ingles y coreano; el comportamiento en otros idiomas no esta verificado en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base Qwen3-8B; la cuantizacion puede amplificarlo en casos límite.
- Sesgos conocidos del modelo base no se detallan en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y los avisos de NOTICE.
- No se publican benchmarks de tareas para las variantes cuantizadas, lo que limita la evaluacion previa a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md (en el repositorio del modelo)
- Paper referenciado: arxiv:2309.00071
- Paper referenciado: arxiv:2505.09388
- Qwen Chat: https://chat.qwen.ai/
