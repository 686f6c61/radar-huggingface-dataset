# ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF

## Resumen

`ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF` es un fine-tune del modelo base `google/gemma-4-26B-A4B-it`, distribuido en formato GGUF cuantizado con imatrix. El modelo está especializado en diálogo de personajes en tiempo real, conversaciones multi-personaje y etiquetas estructuradas de acción y estado para el proyecto de rol conversacional Home: Equestria (versión 0.3.3 Ponyville Overhaul).

El entrenamiento se realizó en dos fases: primero un SFT QLoRA (v6) y después un DPO QLoRA (v7), ambos con el modo de razonamiento desactivado (`enable_thinking=False`) para reducir la latencia en inferencia local. El autor lo publica cuantizado con un importance matrix específico del dominio (`equestria-v4.imatrix.gguf`, 120 chunks de calibración) en formato `iIQ4_XS_Q8attn`, que combina expertos MoE en `IQ4_XS`/`IQ4_NL` con proyecciones de atención y FFN densas en `Q8_0` para preservar la precisión de instrucciones y etiquetas.

El modelo hereda la arquitectura MoE del base: 25.233.142.046 parámetros totales con 128 expertos y 8 activos (aproximadamente 4B parámetros activos). El repositorio ocupa 14,8 GB y contiene únicamente los pesos del modelo de lenguaje, sin proyector de visión. Es relevante para desarrolladores que despliegan personajes conversacionales con baja latencia en hardware local, y para quienes necesitan un caso de estudio de cuantización mixta orientada a MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (128 expertos, 8 activos) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | ~4B (denominacion A4B del modelo base) |
| Longitud de contexto | No especificada en la model card; el ejemplo de llama-server usa `--ctx-size 16384` |
| Tipos de cuantizacion | iIQ4_XS_Q8attn: `IQ4_XS` + `IQ4_NL` en expertos MoE, `Q8_0` en atencion y FFN densas, `Q6_K` en embeddings, `F32` en normas, routers y escalas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos con 128 expertos y 8 activos por token, lo que da unos 4B parámetros activos sobre 25,2B totales. El fine-tune se realizó con Unsloth y TRL en dos etapas: SFT QLoRA (v6) con `r=16`, `alpha=16` y pérdida solo sobre la respuesta, longitud máxima de secuencia 6144; y DPO QLoRA (v7) con longitud máxima 8192. En ambas se mantuvo el router MoE congelado, lo que preserva la compatibilidad con la cabeza draft MTP del modelo base para decodificación especulativa.

La cuantización se generó desde los pesos v7-DPO fusionados en BF16 usando un importance matrix específico del dominio con 120 chunks de calibración y 295 entradas. El esquema mixto asigna `Q8_0` a 115 tensores de atención y 90 de FFN densas, `IQ4_XS` e `IQ4_NL` a 30 tensores de expertos cada uno, `Q6_K` a los embeddings y `F32` a normas, routers y escalas. El resultado pesa 14.786.295.360 bytes (13,77 GiB).

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y dialogo de personajes.
- Banter multi-personaje y etiquetas estructuradas de accion y estado para el motor Home: Equestria.
- Modo de razonamiento desactivado por diseno (`enable_thinking=False`), pensado para baja latencia.
- Compatible con decodificacion especulativa MTP usando la cabeza draft del modelo base (`mtp-gemma-4-26B-A4B-it.gguf`).
- Soporte opcional de steering mediante vectores de control ReLU y penalizacion DRY para reducir frases hechas, sin modificar los pesos.
- No incluye capacidades de vision (sin archivo `mmproj`).
- Soporte de tool calling y uso de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Dialogo de personajes en tiempo real: el modelo esta entrenado con el modo de razonamiento desactivado para minimizar la latencia, y con la cabeza draft MTP alcanza una mediana de 154,5 tok/s en la suite de cumplimiento de 60 casos, lo que permite respuestas interactivas fluidas en local.
- Motores de rol conversacional (Home: Equestria): genera etiquetas estructuradas de accion y estado que el motor del juego parsea directamente, gracias al SFT/DPO con perdida solo sobre la respuesta y a la preservacion de precision en etiquetas mediante `Q8_0` en atencion.
- Banter multi-personaje: el entrenamiento en dos fases con DPO reduce frases hechas y mejora la coherencia entre turnos de varios personajes, adecuado para escenas con varios interlocutores.
- Despliegue local en estaciones de trabajo: el GGUF de 13,77 GiB cabe en GPU de consumo de 16 GB o superiores con `--n-gpu-layers 99`, sirviendo un endpoint compatible con la API de llama-server en el puerto 18791.
- Reduccion de repeticiones en produccion: el pack de steering v7 con `relu_proj` en capas 12-24 y penalizacion DRY (base 1,75, allowed length 3, last-n 4096) permite ajustar la diversidad de respuestas sin reentrenar.
- Evaluacion de tecnicas de cuantizacion MoE: el esquema mixto con imatrix de dominio y `Q8_0` en atencion sirve como referencia reproducible para comparar calidad frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es la mediana de 154,5 tok/s en la suite de cumplimiento de 60 casos con decodificacion especulativa MTP (`--spec-draft-n-max 3`).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 13,77 GiB; con `--n-gpu-layers 99` y contexto de 16384 se necesita aproximadamente 15-16 GB de VRAM, dependiendo del tamaño de la cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor menciona una build CUDA de llama.cpp para las pruebas.
- Cabe en GPU de consumo de 16 GB o mas (por ejemplo, RTX 4080/4090); en GPUs de 8-12 GB requeriria descargar capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--reasoning off`, vectores de control y DRY; el autor publica una build parcheada de llama.cpp con `cvec-relu-v1.0`.
- Latencia y throughput: mediana de 154,5 tok/s con decodificacion especulativa MTP en la suite de cumplimiento de 60 casos; sin MTP no se proporciona dato.
- Parametros de muestreo recomendados: `--temp 0.6 --top-k 64 --top-p 0.9 --min-p 0.05 --repeat-penalty 1.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-equestria-v7-dpo (este) | 25,2B totales / ~4B activos | No especificado (ejemplo con 16384) | Apache 2.0 | GGUF iIQ4_XS_Q8attn | Fine-tune DPO para roleplay en Home: Equestria |
| google/gemma-4-26B-A4B-it | 25,2B totales / ~4B activos | No disponible | Apache 2.0 | No disponible | Modelo base instruct sin especializar |
| mtp-gemma-4-26B-A4B-it.gguf | No disponible | No disponible | No disponible | GGUF | Cabeza draft MTP del base, usada como complemento para decodificacion especulativa |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evidencia de capacidades multilingues.
- Especializado en un dominio muy concreto (Home: Equestria); fuera de ese contexto el comportamiento puede degradarse respecto al modelo base.
- No incluye proyector de vision: cualquier tarea multimodal requiere otro componente.
- El modo de razonamiento esta desactivado por entrenamiento; tareas que requieran cadenas de pensamiento largas pueden verse penalizadas.
- Riesgo de alucinacion no evaluado en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El steering pack con ReLU y DRY requiere una build parcheada de llama.cpp; la build fijada muestra un aviso de argumento duplicado para los sequence breakers (aunque el autor confirma que los seis tienen efecto en la build CUDA).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento del fine-tune no se detallan en la informacion proporcionada.
- El repositorio tiene 1823 descargas y 1 like en el momento de la consulta; es un proyecto de autor individual, sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Proyecto Home: Equestria: https://github.com/homedevanon/home-equestria
- Build parcheada de llama.cpp (cvec-relu-v1.0): https://github.com/ponywizard/llama.cpp/releases/tag/cvec-relu-v1.0
- Pack de steering v7: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF/resolve/main/equestria-v7-steering.zip
