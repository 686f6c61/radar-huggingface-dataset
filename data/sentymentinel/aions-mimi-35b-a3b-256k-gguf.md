# SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF

## Resumen

AIONS-MiMi-35B-A3B-256k-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.6-35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) con 34.660.610.688 parametros totales (unos 34,7B) y unos 3B parametros activos por token, segun la nomenclatura "35B-A3B". El publicador es el usuario SENTYMENTINEL y el autor de la model card es Marcin Szul, que lo describe como "Agentic R&D Operator @ AIONS". La ficha esta orientada a un pipeline de agentes de codigo denominado AIONS Terminator (componentes `aions-revolver`, `aions-spitfire`, `aions-firestarter`, `aions-smack`).

La propuesta practica es ejecutar un MoE de ~35B con 3B activos en una GPU de 24 GB con `llama.cpp` (`llama-server`), usando cuantizacion `Q4_K_M` (~17 GB el modelo principal mas ~1,6 GB de un draft MTP) y decodificacion especulativa (`--spec-type draft-mtp --spec-draft-n-max 2`). El modelo se distribuye bajo licencia Apache 2.0 y el repo pesa 20,7 GB. Es relevante ahora porque muestra una via de despliegue "todo-en-una-GPU-consumer/prosumer" para agentes de codigo con ventana objetivo de 256k tokens (262144).

La informacion publicada es escasa en lo que respecta a datos de entrenamiento, idiomas y benchmarks generales: la model card se centra en resultados de Rust con Aider Polyglot sobre un Tesla P40 y en la configuracion de despliegue. Las cifras de tamano de contexto de 256k deben tratarse como objetivo de configuracion, no como garantia en cualquier dispositivo, tal y como indica la propia card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, base Qwen/Qwen3.6-35B-A3B (no se detallan capas, dimensiones ni atencion) |
| Parametros totales | 34.660.610.688 (~34,7B) segun metadatos del Hub |
| Parametros activos | ~3B (denominacion A3B del nombre del modelo y de la base) |
| Longitud de contexto | 262144 tokens como configuracion objetivo (`-c 262144`); la card advierte que no es garantia en todos los dispositivos |
| Tipos de cuantizacion | GGUF con cuantizacion `Q4_K_M` para el modelo principal (~17 GB) y `Q4_K_M` para un draft MTP (~1,6 GB); uso de imatrix (tag `imatrix`); no se listan otros niveles (Q2, Q3, Q5, Q8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, `llama.cpp`); base original en safetensors de Qwen/Qwen3.6-35B-A3B (este repo es la version cuantizada) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de Qwen/Qwen3.6-35B-A3B, un MoE de ~34,7B parametros totales con ~3B activos. La model card no describe el detalle arquitectonico del bloque transformer (cabezas, dimensiones, uso de atencion lineal o decodificacion especulativa en entrenamiento) ni los datos de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset ni fases de RLHF, DPO o RL. Lo que si se publica es la infraestructura de inferencia anadida: soporte de decodificacion especulativa mediante un draft MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) integrado en `llama-server`.

La card menciona tambien el modo non-thinking como opcion por defecto (`enable_thinking: false` en modo `fast`), indicando que el modelo dispone de etiquetas think para una fase de razonamiento y que desactivarlas evita bucles de prosa. La pieza diferencial respecto al modelo base es el empaquetado: cuantizacion con imatrix a `Q4_K_M`, un draft MTP de `Q4_K_M` y una receta de despliegue probada en llama.cpp con todas las capas en GPU (`-ngl 99`) sobre NVIDIA Tesla P40 24 GB y servidor Dell PowerEdge R730 de doble Xeon. Se etiqueta como `endpoints_compatible` en el Hub.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo no-thinking (`enable_thinking: false`) y con etiquetas think si se habilitan.
- Generacion de codigo, con foco declarado en Rust: la card reporta ejecucion de tests `rustc` y `cargo test` en un sandbox `bwrap` (`aions-spitfire` v0.3.0) con retroalimentacion sub-segundo.
- Integracion en flujos agente/editor: el modelo se usa en el proyecto AIONS Terminator, con llamadas a herramientas y bucles iterativos de compilacion y test.
- Decodificacion especulativa con draft MTP, pensada para reducir la latencia con 3B parametros activos.
- Ventana de contexto objetivo de 262144 tokens, adecuada para repositorios y sesiones largas si el hardware lo permite en memoria y velocidad.
- Formato GGUF ejecutable con `llama.cpp`/`llama-server`, con capacidad de exponer una API de servidor compatible con clientes de chat.
- No se documentan capacidades de vision, audio, tool calling nativo del formato, matematicas avanzadas ni multilingues; no disponibles.

## Casos de uso

- Agente de reparacion de tests en Rust: el modelo entra en un bucle contra `cargo test` en un sandbox (como `aions-spitfire`) y corrige el codigo hasta que pasa la suite; la card reporta 90/90 en Aider Polyglot Rust, lo que justifica este uso como tarefa de compilacion y test determinista.
- Asistente de codigo en CI/CD: con `llama-server` expuesto en formato compatible con endpoints, un job puede pedir parches y validarlos ejecutando `rustc` y `cargo test`, usando la ventana de 256k para incorporar archivos del repositorio.
- Servidor de chat sobre una unica GPU de 24 GB: la receta `Q4_K_M` principal (~17 GB) + draft MTP (~1,6 GB) con `-ngl 99` permite desplegar el MoE en un Tesla P40 o en una consumer GPU de 24 GB (RTX 3090/4090), sin reparto entre multiples GPUs.
- Revisión de codigo y exploracion de repositorios: con contexto objetivo de 262144 tokens se puede alimentar al modelo con varios ficheros fuente y un historial de conversacion largo; conviene validar el rendimiento real antes de asumir la ventana completa.
- Extraccion y edicion estructurada de codigo: al ser un MoE con ~3B activos, el coste por token es reducido frente a un denso de 35B, lo que permite iterar muchas generaciones cortas (parches, pruebas, explicaciones) por petición.
- Evaluacion comparativa de cuantizaciones GGUF: el repo sirve para medir calidad de `Q4_K_M` + imatrix frente al base Qwen/Qwen3.6-35B-A3B en tareas de codigo, con la misma receta de decodificacion especulativa.
- Prototipado de agentes multi-paso en local: la combinacion de MoE, GGUF y draft MTP se puede usar como banco de pruebas de orquestadores propios con un coste de hardware moderado (una torre con GPU de 24 GB).

## Benchmarks y rendimiento

La unica medicion publicada por el autor es Aider Polyglot en Rust con el sandbox `aions-spitfire` v0.3.0 y el modelo ejecutando en modo `fast` sin thinking, con draft MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) sobre una NVIDIA Tesla P40 de 24 GB.

| Tarea (Aider Polyglot, Rust) | Resultado | Tiempo |
|---|---|---|
| `pig_latin` (`pig_latin_mimi_v1`) | 22/22 PASS | 610 ms |
| `bowling` (`bowling_mimi_v4`) | 31/31 PASS | 738 ms |
| `poker` (`poker_mimi_v4`) | 37/37 PASS | 865 ms |
| Total | 90/90 (100%) | no disponible (suma de los tiempos parciales: 2,213 s) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de conocimiento o razonamiento en la informacion disponible. Tampoco se ofrecen comparaciones contra otros modelos en la card.

## Requisitos de hardware

- El autor informa de una configuracion probada en NVIDIA Tesla P40 de 24 GB, con todas las capas en GPU (`-ngl 99`), sobre Dell PowerEdge R730 con 2x Xeon.
- Peso en vram de la cuantizacion usada: `Q4_K_M` principal ~17 GB mas un draft MTP `Q4_K_M` de ~1,6 GB (aproximadamente 18,6 GB de pesos). Hay que anadir overhead de KV cache y buffers; con 262144 tokens de contexto el consumo de KV cache crece de forma proporcional a la longitud real y puede no caber en 24 GB.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) si se recorta el contexto o el numero de capas en GPU; la card no reporta pruebas en estas tarjetas.
- GPUs de 32 GB, 48 GB, 80 GB (A6000, A100, H100): margen amplio para contexto largo, aunque no hay mediciones publicadas de throughput ni de latencia en estas tarjetas.
- Motor: `llama.cpp` con `llama-server`; el repo es GGUF, por lo que no se documenta soporte en vLLM o TGI (esos motores suelen requerir safetensors del modelo base).
- Latencia: no hay datos generales de tokens por segundo. Solo se dan tiempos de ejecucion de los tests de Aider (610, 738 y 865 ms), que incluyen compilacion y ejecucion, no son cifras aisladas de inferencia.
- La decodificacion especulativa MTP se ofrece como optimizacion de velocidad y requiere cargar el draft adicional (mencionado en la configuracion de prueba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark publicado | Licencia | Formato |
|---|---|---|---|---|---|
| AIONS-MiMi-35B-A3B-256k-GGUF | ~34,7B totales, ~3B activos (MoE) | 262144 objetivo | 90/90 (100%) en Aider Polyglot Rust (sandbox propio) | apache-2.0 | GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B totales, ~3B activos (MoE) | no disponible | no disponible | apache-2.0 (segun el repo derivado) | safetensors |
| Qwen3-30B-A3B (referencia de la generacion anterior) | ~30B totales, ~3B activos (MoE) | no disponible en esta ficha | no disponible en esta ficha | apache-2.0 (por confirmar) | safetensors/GGUF |

La comparativa con el modelo base es la mas directa: AIONS-MiMi es una cuantizacion `Q4_K_M` con imatrix de Qwen/Qwen3.6-35B-A3B y anade la receta de despliegue con draft MTP y el benchmark de Rust. Sobre Qwen3-30B-A3B, no se dispone en la informacion proporcionada de resultados comparables que permitan afirmar una mejora; conviene consultar las fichas de ambos modelos.

## Limitaciones y advertencias

- No hay informacion sobre datos de entrenamiento, sesgos ni filtrado de seguridad del modelo base: no es posible evaluar riesgos de sesgo ni contenido generado inapropiado a partir de esta ficha.
- Riesgo de alucinacion: no documentado por el autor; en tareas de codigo conviene validar con compilacion y tests, como hace el propio benchmark publicado.
- Los 262144 tokens de contexto son un objetivo de configuracion; en 24 GB de vram el KV cache a esa longitud es probable que no quepa y la card no garantiza ese contexto en todos los dispositivos.
- El benchmark de 90/90 (100%) corresponde solo a tres tareas de Rust en Aider Polyglot dentro del sandbox del autor; no es extrapolable a otras lenguas, tareas ni a inferencia sin `aions-spitfire`.
- El modo `fast` con `enable_thinking: false` desactiva razonamiento; activar las etiquetas think puede introducir bucles de prosa segun la propia card (se menciona como causa de bloqueos por limite de tokens).
- No se documenta soporte de function calling, agentes con API estandar, vision ni multilingue; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0, por lo que el uso comercial esta permitido, sujeto a las condiciones de la licencia y a las del modelo base Qwen/Qwen3.6-35B-A3B; no se cargan avisos adicionales en la card.
- No hay soporte declarado en vLLM o TGI; el desepliegue documentado es `llama.cpp`/`llama-server`.
- No hay mediciones de throughput ni de latencia de inferencia; el rendimiento reportado (610-865 ms) incluye compilacion y tests.
- Repo con 3.572 descargas y 1 like en el momento de la consulta: se recomienda verificar que los pesos y cuantizaciones coinciden con el modelo base antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Codigo y motores AIONS Terminator: https://github.com/Marcin-Szul/aions-terminator-office
- Benchmarks: https://github.com/Marcin-Szul/aions-cortex-benchmarks
- Perfil del autor: https://github.com/Marcin-Szul
- Grabacion de 3 minutos: https://youtu.be/OVHGnFwuwBE
- Pelicula "AIONS - Welcome to the Future": https://youtu.be/-Sn9ft-X64U
