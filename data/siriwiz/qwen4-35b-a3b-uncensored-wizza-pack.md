# siriwiz/Qwen4-35B-A3B-Uncensored-Wizza-Pack

## Resumen

Qwen4-35B-A3B-Uncensored-Wizza-Pack es un paquete de inferencia listo para ejecutar del modelo Qwen4-35B-A3B en su variante sin censura, empaquetado por el usuario siriwiz para su motor propio Wizza Engine v2.0 (HyperCore). El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.037.607.040 parametros totales y 3B parametros activos, derivado de la cuantizacion GGUF publicada por AtomicChat sobre la arquitectura Qwen4-35B-A3B.

El pack no es un modelo nuevo: redistribuye los pesos del trunk en cuantizacion IQ4_XS (20,71 GB) junto con embeddings por capa (PLE) en Q5_1 (14,65 GB), un bundle de tokenizador y tensores densos, y dos borradores de decodificacion especulativa (RadixArk DFlash2 Q4 y HyperMTP IQ4_NL). Su relevancia actual radica en que permite ejecutar un MoE de 35B con 262K de contexto sobre una GPU consumer de 12 GB (RTX 4070 SUPER) a velocidades de decodificacion superiores a 140 tok/s en ingles, algo inusual para ese tamano de modelo.

La licencia declarada es Apache-2.0 y el modelo cubre ingles, tailandes y multilingue. La libreria de inferencia es wizza-engine, no llama.cpp ni vLLM, lo que condiciona fuertemente el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (30 capas GDN + 10 capas QSA, segun la model card) |
| Parametros totales | 35.037.607.040 (~35B) |
| Parametros activos | ~3B (MoE A3B) |
| Longitud de contexto | 262K (KV cache elastica INT8) |
| Tipos de cuantizacion | IQ4_XS (trunk), Q5_1 (embeddings PLE), Q4_0 (draft DFlash2), IQ4_NL (draft HyperMTP) |
| Idiomas soportados | en, th, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (trunk), .ple (embeddings), .pack (drafters), .bin (perfil de routing) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas en total, de las cuales la model card distingue 30 capas GDN y 10 capas QSA, con 35B parametros totales y aproximadamente 3B activos por token. El pack incluye un perfil de frecuencia de routing MoE (`expert-profile.bin`, 80 KB) que permite precargar en VRAM los expertos mas usados, y un vocabulario de 248.320 tokens con plantilla de chat Jinja de Qwen4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los pesos del trunk y los embeddings PLE no han sido modificados respecto al modelo base de AtomicChat, y que todos los tokens especulativos se verifican con rejection sampling exacto de Leviathan. La innovacion tecnica destacable es el sistema de doble borrador especulativo (DFlash2 Q4 y HyperMTP IQ4_NL) con compresion en tiempo de ejecucion a una cabeza Q4_0 de 79,2 MiB, mas una KV cache elastica INT8 que permite el contexto de 262K.

## Capacidades

- Generacion de texto conversacional en ingles, tailandes y otros idiomas multilingues.
- Razonamiento y generacion de codigo (capacidades inferidas de la arquitectura Qwen4; no detalladas en la model card).
- Decodificacion especulativa con doble borrador (DFlash2 y HyperMTP) seleccionable mediante `--draft auto`.
- Contexto largo de hasta 262K tokens con KV cache INT8 elastica.
- Compatibilidad con clientes OpenAI (`/v1`) y Anthropic (`/v1/messages`) a traves de Wizza Studio.
- Variante "uncensored" del modelo base, sin las restricciones de rechazo habituales de los modelos alineados.
- Perfil de routing MoE precomputado para precarga en VRAM de expertos calientes.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU consumer: el modelo cabe en 12 GB de VRAM con cuantizacion IQ4_XS y ofrece 143,6 tok/s en ingles, suficiente para interaccion en tiempo real sin depender de la nube.
- Procesamiento de documentos extensos: el contexto de 262K tokens con KV cache INT8 permite analizar contratos, informes o libros completos en una sola pasada, con un prefill de 16,7K a 4.916 tok/s.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local con Wizza Engine, el codigo no sale de la maquina; la compatibilidad con la API de OpenAI facilita integrarlo en asistentes de IDE.
- Aplicaciones en tailandes y entornos multilingues: el borrador HyperMTP esta optimizado para escrituras no latinas, lo que mejora la decodificacion especulativa en tailandes (127,2 tok/s combinado EN+TH).
- Investigacion sobre decodificacion especulativa: el pack expone dos borradores distintos (DFlash2 y HyperMTP) y tres presets (hyper, turbo, lossless) para comparar latencia frente a fidelidad de routing.
- Despliegue en Windows con CUDA 12: pensado para usuarios con RTX 20 a RTX 50 (sm_75 a sm_120) que quieren un servidor local compatible con clientes OpenAI y Anthropic sin configurar infraestructura Linux.
- Prototipado de agentes con contexto largo: la ventana de 262K y el soporte de API compatible permiten cadenas multi-paso con historial extenso, aunque no se documenta tool calling explicito.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA GeForce RTX 4070 SUPER 12 GB con AMD Ryzen 9 7900, 64 GB DDR5, Windows 11, KV cache INT8 de 262K y temperatura 0:

| Preset | Decode EN (15 prompts) | Decode EN+TH (34 prompts) | TTFT mediano | Prefill agregado | Prefill 16,7K |
|---|---:|---:|---:|---:|---:|
| Wizza v2.0 Hyper | 143,6 tok/s (pico 247,0) | 127,2 tok/s | 308,5 ms | 3.256,8 tok/s | 4.916 tok/s |
| Wizza v2.0 Turbo | 137,8 tok/s | 124,7 tok/s | 298,5 ms | 3.223,8 tok/s | 4.917 tok/s |
| Wizza v2.0 Lossless | 132,3 tok/s | 119,8 tok/s | 398,7 ms | 3.111,4 tok/s | 4.890 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 8 GB; recomendado 12 GB o mas para KV cache INT8 de 262K y doble borrador especulativo.
- GPU soportadas: NVIDIA desde RTX 20 / T4 (sm_75) hasta RTX 50 / Blackwell (sm_120). El benchmark de referencia usa una RTX 4070 SUPER 12 GB.
- RAM del sistema: 32 GB minimo, 64 GB recomendado para el arena de expertos fijado en host y paginas grandes de 2 MB en Windows.
- Sistema operativo: Windows 10/11 x64 con driver NVIDIA 550 o superior. El binario publicado es Win64 CUDA 12.
- Espacio en disco: aproximadamente 37 GB para el pack completo (38,6 GB de repositorio).
- Despliegue: exclusivamente mediante Wizza Engine v2.0 (binario Win64 CUDA 12) con Wizza Studio en `http://127.0.0.1:8090/`. No se documenta soporte para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: TTFT mediano de 298,5 a 398,7 ms segun preset; decodificacion de 132 a 143,6 tok/s en ingles y 119,8 a 127,2 tok/s en EN+TH.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Wizza-Pack | 35B totales / 3B activos | 262K | 143,6 tok/s EN en RTX 4070 SUPER (medido por el autor) | Apache-2.0 | Solo via Wizza Engine (Windows/CUDA) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | GGUF generico, ejecutable en llama.cpp y derivados |
| Qwen4-35B-A3B (modelo base original) | 35B totales / 3B activos | 262K segun el pack derivado | no disponible | Apache-2.0 | Pesos originales y cuantizaciones comunitarias |

La comparativa con otros MoE de tamano similar (por ejemplo, familias tipo Mixtral o DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina filtros de rechazo del modelo base; el contenido generado puede incluir material sensible y requiere politicas de moderacion propias en produccion.
- No hay datos publicados de calidad (benchmarks de razonamiento, codigo o matematicas); el rendimiento reportado es solo de velocidad.
- Dependencia total de Wizza Engine: no hay soporte documentado para llama.cpp, vLLM u otros runtimes, y el binario publicado es exclusivamente Windows x64 con CUDA 12.
- Requiere GPU NVIDIA (sm_75 a sm_120); no hay soporte para AMD, Apple Silicon ni CPU pura documentado.
- El contexto de 262K exige KV cache INT8 elastica y al menos 12 GB de VRAM para el modo completo; con 8 GB puede degradarse.
- El modelo esta entrenado o ajustado principalmente para ingles y tailandes; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad factual.
- La ficha del repositorio tiene muy poca traccion (413 descargas, 1 like) y fue creada en diciembre de 2026; la verificacion independiente del rendimiento declarado es inexistente.
- La licencia Apache-2.0 del modelo no cubre necesariamente el binario de Wizza Engine, que se distribuye bajo MIT segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/siriwiz/Qwen4-35B-A3B-Uncensored-Wizza-Pack
- Modelo base cuantizado: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Motor de inferencia Wizza Engine: https://github.com/siriwiz/wizza-engine
- Release v2.0.0 del binario Win64 CUDA 12: https://github.com/siriwiz/wizza-engine/releases/tag/v2.0.0
