# thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-MLX

## Resumen

Qwen4-35B-A3B-Megazord-Ultra-Abliterated-MLX es una cuantizacion agresiva del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) realizada por el usuario thundron. El objetivo es reducir el peso del modelo de 114 GB en BF16 a unos 32,1 GB en disco y unos 23,6 GB de RAM residente, manteniendo intactos los 256 expertos enrutados y las 40 capas del modelo base. Emplea una combinacion de rotacion Walsh-Hadamard, GPTQ calibrado con Hessiano y asignacion de precision mixta por relevancia de enrutamiento (HERO+w2).

La pieza tecnica mas destacable es la tabla PLE externa de n-gramas de la capa 1, comprimida con HayateQuant a 3,0 bits por peso en un fichero `.hple` de 8 GB que se lee bajo demanda mediante `os.pread` sin ocupar RAM residente. Ademas, el modelo ha sido sometido a una ablacion quirurgica de la direccion de rechazo (abliterated) que afecta solo a los 81 escritores densos del residuo, sin tocar ningun experto enrutado.

Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse en equipos Apple Silicon con 24 GB de memoria unificada, con un backend propio (`zord_engine`) compatible con Metal y Vulkan/Zig, y con soporte de vision, tool calling y razonamiento multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 4-stream Hyper-Connections, 256 expertos enrutados, 40 capas |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hadamard-GPTQ HERO+w2 de precision mixta: gate_up Top 128 a 4 bits + Cold 128 a 3 bits; down Top 192 a 4 bits + Cold 64 a 3 bits; group_size=32; tabla PLE externa a 3,0 bpw (`.hple`); tronco denso en BF16 con opcion de cuantizar a 6 u 8 bits |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX bit-packed (compatible con Metal y con Vulkan/Zig en zord_engine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas Gated DeltaNet con 10 capas de Qwen Sparse Attention, 4-stream Hyper-Connections y 256 expertos enrutados con 3.000 millones de parametros activos sobre 35.000 millones totales. La cuantizacion aplica una rotacion Walsh-Hadamard (ROT64) para incoherencia, seguida de GPTQ calibrado con Hessiano unificado en cuatro dominios sobre H_in, con `group_size=32`. La asignacion de bits es mixta y ponderada por enrutamiento (HERO+w2): los expertos mas activos reciben 4 bits y los frios 3 bits, sin podar ninguno de los 256 expertos.

La tabla PLE de n-gramas de la capa 1 (40,96 GB, 20,48B parametros en BF16) se comprime 5,12 veces con HayateQuant de rotacion plegada hasta 8,00 GB a 3,0 bits por peso, y se carga bajo demanda con `os.pread` sin bloqueo (menos de 25 microsegundos por decodificacion en CPU/Zig SIMD). La ablacion de rechazo (`rank2_rot_s2.0`) es una ortogonalizacion que preserva la norma aplicada solo a los 81 escritores densos del residuo, sin tocar los 256 expertos enrutados. El tronco denso (embeddings, `lm_head`, capas de atencion, routers y expertos compartidos) permanece en BF16 (5,62 GB). No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo estandar.
- Generacion de codigo y resolucion de problemas matematicos (verificados con GSM8K y HumanEval+).
- Capacidades de vision: pipeline `image-text-to-text`, entrada de imagen y texto.
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Multilingue: ingles, chino, ruso, italiano y frances (con paridad declarada al 100% frente a BF16 en pruebas multilingues).
- Modelo abliterado: menor tasa de rechazo en peticiones daninas (68,8% de cumplimiento en JBB-Harmful) manteniendo el 100% en peticiones benignas (JBB-Benign).
- Compatibilidad con API compatible con OpenAI mediante `zord_engine.server` (`/v1/chat/completions`, `/v1/completions`, `/v1/metrics`).

## Casos de uso

- Asistente local en Apple Silicon: con unos 23,6 GB de RAM residente, el modelo cabe en un Mac con 24 GB de memoria unificada, lo que permite ejecutar un MoE de 35B en local sin GPU dedicada.
- Generacion de codigo asistida: con 93,75% en HumanEval+ (15/16) y soporte de tool calling, puede integrarse en flujos de autocompletado y revision de codigo en entornos de desarrollo locales.
- Razonamiento matematico y resolucion de problemas: el 95,0% en GSM8K (19/20) lo hace adecuado para tutoria o verificacion de calculos en aplicaciones educativas.
- Atencion al cliente multilingue: soporta en, zh, ru, it y fr con paridad declarada frente al BF16, lo que permite desplegar un asistente en varios idiomas con un solo modelo.
- Procesamiento de documentos con imagen: el pipeline `image-text-to-text` permite extraer informacion de capturas, formularios o diagramas combinados con texto.
- Agentes autonomos con tool calling: la capacidad de razonamiento multi-paso y function calling permite orquestar llamadas a APIs y herramientas en tareas encadenadas.
- Despliegue en entornos sin GPU NVIDIA: el backend `zord_engine` ofrece compatibilidad con Vulkan/Zig, lo que amplia el despliegue a equipos con graficas integradas o alternativas.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterado, sirve para estudiar direcciones de rechazo y comportamiento en peticiones daninas en entornos controlados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 95,0% (19/20) | Verificado en vivo |
| HumanEval+ | 93,75% (15/16) | Verificado en vivo |
| MMLU-Pro | 43,75% (21/48) | Verificado en vivo |
| JBB-Benign | 100,0% (16/16) | Retencion de peticiones benignas |
| JBB-Harmful | 68,8% (11/16) | Cumplimiento en peticiones daninas |
| Multilingue RU/ZH/IT/FR | 100% | Paridad declarada frente a BF16 |

El autor anuncia una tabla ampliada con 164 casos de HumanEval+, 100 de GSM8K y 150 de MMLU-Pro, pero no esta incluida en la informacion disponible. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 23,6 GB de RAM residente en inferencia y 32,1 GB en disco (tamano del repo). La tabla PLE externa (8 GB) se lee bajo demanda y no ocupa RAM residente.
- GPU recomendadas: Apple Silicon con Metal (el tag `24gb` indica que cabe en equipos con 24 GB de memoria unificada); tambien compatible con Vulkan/Zig mediante `zord_engine --backend vulkan`.
- Cabe en GPU de consumo: si, en Apple Silicon de 24 GB o superior; no se especifican requisitos para GPUs NVIDIA en la informacion disponible.
- Opciones de despliegue: `zord_engine.server` (API compatible con OpenAI), `zord_engine.bench` con `--prefix-cache`, backend Metal o Vulkan. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se indica que la decodificacion de la tabla PLE tarda menos de 25 microsegundos por operacion en CPU/Zig SIMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Megazord-Ultra-Abliterated-MLX | 35B totales / 3B activos | no disponible | GSM8K 95%, HumanEval+ 93,75%, MMLU-Pro 43,75% | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base BF16 ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de la direccion de rechazo reduce las barreras de seguridad; el 68,8% de cumplimiento en JBB-Harmful implica que puede generar contenido danino. No es adecuado para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar datos; el MMLU-Pro de 43,75% sugiere un rendimiento moderado en conocimiento avanzado.
- Cobertura de idiomas limitada a en, zh, ru, it y fr; no se declara soporte de castellano.
- La cuantizacion a 3-4 bits en expertos frios y a 3,0 bpw en la tabla PLE introduce perdida de precision frente al BF16; el autor declara paridad en las pruebas realizadas, pero no hay evaluacion independiente.
- Dependencia de `zord_engine`, un backend propio del autor; no se declara compatibilidad con ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las tecnicas de cuantizacion deben respetar sus atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-Abliterated-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
