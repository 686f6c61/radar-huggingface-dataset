# Xylolabs/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una versión cuantizada del modelo denso Qwen3-8B de Alibaba Qwen, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que aplica su propia técnica de cuantización en bloque de coma flotante (block floating point, BFP) para generar pesos en formato bfloat4_b y bfloat8_b que el hardware Tensix puede consumir directamente a través de la pila tt-metal / ttnn. El modelo base conserva la arquitectura transformer densa de Qwen3, con 8.190.735.360 parámetros, y hereda de él sus capacidades de razonamiento, generación de código y soporte multilingüe.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible llevar un modelo de 8B a un formato de 4 bits en bloque con una degradación medida y publicada (KL media de 0,0342 frente a BF16 sobre 16.240 posiciones de texto en inglés y coreano), lo que abre la puerta a inferencia de bajo coste en aceleradores no-GPU. Por otro, el repositorio incluye tanto los pesos empaquetados como las herramientas de verificación (`pack_tensix.py`, `verify_grid.py`) para reproducir el proceso.

El modelo se distribuye bajo licencia Apache 2.0, igual que el modelo base, y el repositorio ocupa 30,3 GB porque aloja simultáneamente las variantes BFP4 (7,152 GB empaquetados) y BFP8 (9,870 GB empaquetados). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos orientada a un backend de hardware concreto, lo que condiciona fuertemente su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible en la informacion proporcionada (el base Qwen3-8B es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` / `quant8.json` e indice de shards) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de la familia Qwen3, entrenado por Alibaba Qwen con un enfoque que combina pretraining a gran escala, ajuste supervisado y alineación por preferencias humanas (el modelo soporta conmutación entre modo thinking y modo no-thinking dentro del mismo modelo). La model card upstream menciona mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingüismo, pero no detalla el número exacto de tokens de entrenamiento ni la composición del dataset en la información disponible.

La contribución de Xylolabs no es de entrenamiento sino de compresión: aplica cuantización en bloque de coma flotante (block floating point) con un esquema GPTQ-like sobre los pesos del base. En la variante BFP4, las capas MLP usan bfloat4_b y las de atención bfloat8_b, dejando el resto en bf16; en BFP8, atención y MLP van a bfloat8_b. El repositorio incluye scripts para empaquetar matrices en tensores Tensix (`ttnn.as_tensor` con `ttnn.bfloat4_b` / `ttnn.bfloat8_b`, layout TILE) y verificar el round-trip de los valores empaquetados. La verificación de calidad se hace con divergencia KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Capacidades

- Generación de texto y diálogo multi-turno, heredadas del base Qwen3-8B.
- Razonamiento complejo con modo thinking y modo no-thinking conmutables (etiquetas think en la model card upstream).
- Generación de código y matemáticas, con rendimiento superior a QwQ y Qwen2.5-Instruct según la model card upstream.
- Soporte de tool calling / function calling y capacidades de agente en ambos modos.
- Capacidades multilingües (el base cubre múltiples idiomas; el detalle exacto no está en la información disponible).
- Alineación de preferencias humanas orientada a escritura creativa, role-play e instrucciones.
- Ejecución en NPU Tensix mediante tt-metal / ttnn, con verificación de empaquetado incluida.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar Qwen3-8B sobre NPU Tensix usando los pesos BFP4 o BFP8 ya empaquetados, evitando reconvertir el modelo en cada despliegue.
- Servicio de chat de bajo coste en hardware no-GPU: usar la variante BFP4 (7,152 GB) para diálogo general donde la huella de memoria es crítica y la pérdida de calidad (KL 0,0342) es aceptable.
- Razonamiento y matemáticas en producción: activar el modo thinking del base para tareas de lógica o cálculo, aprovechando que la cuantización solo afecta a MLP y atención.
- Generación de código asistida: integrar el modelo en pipelines de CI/CD o asistentes de IDE que necesiten un modelo de 8B ejecutándose en hardware Tensix.
- Agentes con tool calling: construir flujos multi-paso donde el modelo invoque funciones externas, apoyándose en las capacidades de agente del base Qwen3.
- Evaluación comparativa de cuantización: usar las dos carpetas (BFP4 y BFP8) para medir el impacto de la precisión en tareas concretas antes de fijar una variante en producción.
- Investigación en formatos BFP: emplear `pack_tensix.py` y `verify_grid.py` como referencia reproducible para estudiar cuantización en bloque sobre otros modelos.

## Benchmarks y rendimiento

| Variante | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 7,152 | 0,0342 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,870 | 0,00100 |

La KL se mide sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el destino es NPU Tensix. Como referencia, el repo completo ocupa 30,3 GB y la carpeta BFP4 pesa 7,152 GB empaquetada.
- GPU: la variante BFP4/BFP8 está pensada para Tenstorrent Tensix; para ejecución en GPU habría que usar el modelo base Qwen3-8B en bf16 (≈16 GB) o cuantizaciones GGUF/AWQ equivalentes.
- Consumer GPU: no es el objetivo de esta conversión; el base Qwen3-8B en bf16 no cabe en GPUs de 8 GB y requiere al menos 16 GB (RTX 4090, A100 40 GB, H100).
- Despliegue: tt-metal / ttnn para Tensix; transformers para cargar los pesos en bf16 con `dtype="bfloat16"`; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Tensix-BFP4 | 8,19B | no disponible | BFP4 / BFP8 (Tensix) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Otras conversiones Qwen3-8B (GGUF, AWQ, GPTQ) | 8,19B | no disponible | 4-8 bits | Apache 2.0 | Hugging Face |

La comparativa se limita al base y a conversiones de cuantización estándar; no se dispone de datos de benchmarks de tareas para comparar rendimiento entre ellas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible (KL 0,0342) frente a BF16; para tareas sensibles a la precisión conviene usar BFP8 (KL 0,00100) o el base en bf16.
- El modelo está empaquetado para Tensix; no es un artefacto portable a GPU sin reconversión.
- Riesgo de alucinación y sesgos heredados del base Qwen3-8B; la cuantización no los corrige y puede amplificarlos en casos límite.
- La información sobre idiomas soportados y longitud de contexto no está detallada en la ficha; hay que remitirse a la model card upstream de Qwen3-8B.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por los cambios introducidos respecto al base.
- El repositorio incluye dos carpetas (BFP4 y BFP8); descargar solo la necesaria para no duplicar los 30,3 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmark completo: BENCHMARKS.md en el repositorio del modelo
- Papers citados: arxiv:2309.00071, arxiv:2505.09388
