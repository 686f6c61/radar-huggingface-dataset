# vox-foundation/vox-mens-index

## Resumen

Vox Mens Index es el punto de entrada del proyecto Vox Mens, un conjunto de modelos afinados por vox-foundation para escribir y reparar codigo en Vox (`.vox`), un lenguaje que compila a Rust y TypeScript. El repositorio actua como indice y guia de enrutado de la familia, que incluye variantes de 0.8B, 2B, 4B, 9B y 27B construidas sobre bases Qwen (etiquetadas como qwen3-5 en los repos de 0.8B a 9B y qwen3-8 en el de 27B).

El problema que aborda es concreto: un modelo de codigo generico sin adaptar apenas produce `.vox` valido, ya que tiende a introducir sintaxis de Rust y JSX; la model card reporta 0/52 en comprobaciones de compilacion para un modelo de 0.8B sin adaptar. Tras el ajuste con QLoRA y datos verificados por compilador, incluso el checkpoint de 0.8B alcanza un 82.7% de compilacion a la primera en 52 tareas no vistas, y el de 27B llega al 86.5%.

La relevancia actual reside en su estrategia de despliegue: una unica base fijada en memoria con adaptadores LoRA pequenos que se intercambian en caliente, de modo que el modelo base responde directamente cuando ya supera al especialista. El repositorio es un indice, no un conjunto de pesos: su tamano es de 0.0 GB y no contiene checkpoints descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (bases Qwen; el indice agrega adaptadores LoRA/QLoRA sobre bases fijadas) |
| Parametros totales | No disponible en este repositorio (la familia cubre 0.8B, 2B, 4B, 9B y 27B en repos separados) |
| Parametros activos | No aplica (no se describe arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible explicitamente; se menciona QLoRA para el ajuste |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica a este repositorio (0.0 GB); los modelos de la familia se publican como Safetensors independientes con PEFT y, en el caso de 27B, PEFT con adaptador Candle |

## Arquitectura y entrenamiento

Vox Mens se organiza como un esquema de hub y spokes: una base Qwen fijada permanece cargada y los adaptadores LoRA especializados se activan solo cuando superan a la base en pruebas en vivo. Los adaptadores se entrenaron con QLoRA sobre programas `.vox` verificados por compilador. El enrutado es restrictivo: cada adaptador debe superar a su base sin adaptar en un test de dominio de 108 tareas, mantener el resultado en un conjunto sellado de 36 tareas y conservar el rendimiento en matematicas y logica (etiquetas think) en 384 problemas emparejados. Si la base ya gana, el adaptador no se usa.

Entre las innovaciones tecnicas documentadas destaca una cache de prompt compartida: reutilizar el prompt de sistema en cache reduce el tiempo mediano de respuesta un 35.9% (de 1.8 s a 1.2 s, 1.56x mas rapido) con 7680 tokens cacheados reutilizados y 12/12 salidas identicas. El spoke `vox-lang` se publica como adaptador para generar tablas, consultas, mutaciones, vistas web y flujos de trabajo en Vox. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo en Vox (`.vox`) verificado por el compilador `vox check`, con sintaxis propia de tablas, consultas, mutaciones, vistas web y flujos.
- Reparacion de codigo y correccion de errores de compilacion en archivos `.vox`.
- Generacion de codigo en Rust y TypeScript como destino de compilacion.
- Conversacion multi-turno (etiqueta `conversational`).
- Razonamiento matematico y logico: la model card cita comprobaciones con etiquetas think en 384 problemas emparejados.
- Capacidades de tool calling documentadas solo de forma indirecta: se menciona un adaptador de tool calls y una prueba de 72 tareas donde `Qwen3.5-9B` base lidera; no se detalla el protocolo.
- Intercambio en caliente de adaptadores (dictado de voz, tool calls, vistas web, Rust de compilador).
- Soporte multilingue limitado al ingles segun la metadata del repositorio.

## Casos de uso

- Desarrollo de aplicaciones full-stack en Vox: el modelo genera archivos `.vox` con esquema de base de datos, consultas y mutaciones en una sola unidad tipada que compila a Rust y TypeScript, reduciendo el ciclo de iteracion al evitar errores de sintaxis prestada de Rust o JSX.
- Reparacion automatizada de errores de compilacion en CI: dada la salida de `vox check`, el adaptador `vox-lang` reescribe el fragmento defectuoso; el enrutado por compuertas garantiza que solo se sirve un adaptador que supera a la base en pruebas de dominio.
- Asistente de codigo local en equipos con poco hardware: el checkpoint de 0.8B compila el 82.7% de las tareas a la primera con 13341 MiB de memoria pico durante el ajuste, lo que permite ejecutarlo en estaciones de trabajo sin GPU de datacenter.
- Despliegue multi-proposito con una sola base en memoria: mantener una base Qwen caliente y alternar adaptadores de dictado de voz, tool calls, vistas web y Rust evita cargar seis modelos de varios gigabytes simultaneamente.
- Servicio de inferencia en produccion con vLLM, Ollama o Hugging Face Inference Providers: los checkpoints de 0.8B a 9B se publican como Safetensors independientes con PEFT y se pueden servir sin pasos de conversion adicionales.
- Evaluacion comparativa de modelos de codigo especializados: el indice documenta la metodologia de compuertas (108 tareas de dominio, 36 tareas selladas, 384 problemas de matematicas y logica) para medir si un ajuste compensa frente a la base sin adaptar.
- Demostracion interactiva en el Playground Space: comparar en vivo todos los tamanos (0.8B a 27B) y los especialistas lado a lado antes de descargar pesos.

## Benchmarks y rendimiento

Datos de la model card (held-out pass@1 sobre 52 tareas de compilacion `vox check` no vistas, sin modo de razonamiento):

| Modelo | Held-out pass@1 | Memoria pico | VRAM de servicio | Version publicada |
|---|---|---|---|---|
| Vox Mens 0.8B | 43/52 (82.7%) | 13341 MiB | No registrada | v4 |
| Vox Mens 2B | 39/52 (75.0%) | 22537 MiB | No registrada | v3 |
| Vox Mens 4B | 42/52 (80.8%) | 42708 MiB | No registrada | v2 |
| Vox Mens 9B | 40/52 (76.9%) | 45865 MiB | No registrada | v2 |
| Vox Mens 27B | 45/52 (86.5%) | 28492 MiB | No registrada | v2 |

Comparacion indirecta reportada: un modelo de codigo de 0.8B sin adaptar obtiene 0/52; un modelo base de 27B sin adaptar queda por debajo del 0.8B ajustado. Para el spoke `vox-lang` en la variante de 2B, la model card reporta 0/108 a 0/108 (+0.0 pp) en el test de dominio, 1/36 en el conjunto sellado y una mejora en la comprobacion de compilacion de 0/52 a 20/52 (38.5%) sin stubs de relleno. No se publican resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia: no disponible (la model card distingue un valor "Serving VRAM" que aparece como "not recorded" para todos los tamanos).
- Memoria pico durante el ajuste QLoRA: 13341 MiB (0.8B), 22537 MiB (2B), 42708 MiB (4B), 45865 MiB (9B) y 28492 MiB (27B, adaptador Candle).
- GPU recomendadas: no disponibles. Por los valores de memoria pico de ajuste y el hecho de que el 0.8B se presenta como ejecutable en hardware modesto, los tamanos pequenos son compatibles con GPU de consumo; no se especifican modelos concretos como RTX 4090, A100 o H100.
- Opciones de despliegue: Ollama, vLLM, Hugging Face Inference Providers (para los checkpoints independientes con Safetensors y PEFT) y el comando propio `vox mens serve`; la descarga local se hace con `vox mens hub download --repo ... --output-dir ...`.
- Latencia y throughput: con cache de prompt compartida, el tiempo mediano de respuesta baja un 35.9% (1.8 s a 1.2 s, 1.56x mas rapido) reutilizando 7680 tokens de prompt de sistema, con 12/12 salidas identicas. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Vox | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 0.8B | 0.8B | No disponible | 43/52 (82.7%) | Apache 2.0 | Hub, Ollama, vLLM, Playground |
| Vox Mens 27B | 27B | No disponible | 45/52 (86.5%) | Apache 2.0 | Hub (PEFT + adaptador Candle) |
| Modelo de codigo base sin adaptar (0.8B) | 0.8B | No disponible | 0/52 | No disponible | Referencia de la model card |
| Modelo base sin adaptar de 27B | 27B | No disponible | Inferior al 0.8B ajustado | No disponible | Referencia de la model card |

No se dispone de datos de otros lenguajes derivados comparables (alternativas tipo StarCoder o DeepSeek-Coder evaluadas en Vox) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio `vox-mens-index` no contiene pesos (0.0 GB): es un indice y guia de enrutado; los pesos estan en los repos individuales de la familia.
- Idioma restringido a ingles segun la metadata; no se documenta cobertura en castellano u otros idiomas.
- Las metricas de compilacion se miden sobre un conjunto fijo de 52 tareas; el conjunto sellado y los tests de dominio muestran resultados muy superiores a la base pero limitados en tamano (por ejemplo, 1/36 en el conjunto sellado para el especialista de 2B).
- Los adaptadores solo se sirven si superan a la base: para algunas capacidades (tool calling en 72 tareas, Rust general en 40 tareas) la base Qwen3.5-9B es la que responde, no un adaptador entrenado.
- No se han publicado resultados en benchmarks estandar de NLP (MMLU, HumanEval, GSM8K); la evaluacion es especifica del lenguaje Vox.
- El ajuste con QLoRA puede degradar capacidades de proposito general no medidas; la model card solo documenta comprobaciones de matematicas y logica en 384 problemas emparejados.
- Se desconoce la longitud de contexto y la VRAM de servicio, datos relevantes para planificar despliegues en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan las licencias y condiciones de las bases Qwen subyacentes en la informacion disponible, que deben verificarse en cada repositorio de la familia.
- Riesgo de alucinacion en sintaxis y API de Vox fuera de los patrones cubiertos por `vox check`; la model card recomienda validar siempre con compilador, y el propio diseno de compuertas depende de ello.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vox-foundation/vox-mens-index
- Playground Space: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Vox Mens 0.8B: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-0.8b
- Vox Mens 2B: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-2b
- Vox Mens 4B: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-4b
- Vox Mens 9B: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-9b
- Vox Mens 27B: https://huggingface.co/vox-foundation/vox-mens-qwen3.8-27b
- Documentacion del lenguaje Vox: https://voxlang.org
- Referencia de modelos MENS (que es MENS): https://voxlang.org/reference/mens-models/#what-mens-is
- Referencia de modelos MENS (capability lanes): https://voxlang.org/reference/mens-models/#hub-and-spoke
- Referencia de modelos MENS (release checks): https://voxlang.org/reference/mens-models/#gating
