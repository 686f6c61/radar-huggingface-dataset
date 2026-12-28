# zenlm/zen6-nano-9b

## Resumen

Zen 6 Nano 9B (`zenlm/zen6-nano-9b`) es un modelo de lenguaje multimodal y orientado a agentes, publicado en pesos abiertos bajo licencia Apache 2.0 por Hanzo AI y Zen LM, en colaboración con Zoo Labs Foundation. Se distribuye principalmente en formato GGUF cuantizado en ternario verdadero (`PTQ1_0`, 1,75 bits por peso) y esta pensado para inferencia local en dispositivo, incluyendo CPU, GPU de consumo y aceleradores heterogeneos.

La arquitectura declarada es un backbone hibrido que intercala bloques Gated-DeltaNet de atencion lineal con bloques de atencion completa con Grouped-Query Attention, complementado con un proyector de vision (`mmproj`) para tareas de imagen-texto a texto. El modelo derivado de la familia Zen 6 Mini 9B, de la que la model card indica que emplea la arquitectura hibrida de Qwen3.5 y dispone de modo de razonamiento conmutables mediante etiquetas think.

Su relevancia actual reside en la combinacion de tres factores: cuantizacion ternaria agresiva (1,75 bpw, tipo GGML 143) con recuperacion mediante QAT destilada del maestro BF16, soporte nativo de tool calling y MCP para flujos agénticos multi-paso, y una huella de memoria muy reducida (unos 2,00 GB para el GGUF `PTQ1_0` del 9B). El modelo figura en estado de pre-lanzamiento, pendiente de certificacion completa `hanzo-gate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloques Gated-DeltaNet (atencion lineal) y Grouped-Query Attention, MLP SwiGLU y proyector multimodal (`mmproj`) |
| Parametros totales | 9B (según nomenclatura del modelo); los metadatos del Hub declaran 1.470.621.184 parametros de pesos completos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `PTQ1_0` ternario verdadero (1,75 bpw, GGML tipo 143); `Q4_K_M`; `Q8_0`; BF16 (proyector de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal `PTQ1_0`, `Q8_0` y `BF16` para `mmproj`, `Q8_0` para el borrador especulativo DFlash2) |

Artefactos publicados en el repositorio:

| Fichero | Formato | Descripcion |
|---|---|---|
| `zen6-nano-9b-PTQ1_0.gguf` | `PTQ1_0` (1,75 bpw, GGML tipo 143) | 2,00 GB |
| `zen6-nano-9b-DFlash2-Q8_0.gguf` | `Q8_0` | 1,57 GB, borrador especulativo DFlash2 |
| `zen6-nano-9b-mmproj-Q8_0.gguf` | `Q8_0` | 624 MB, proyector de vision |
| `zen6-nano-9b-mmproj-BF16.gguf` | `BF16` | 922 MB, proyector de vision a precision completa |

## Arquitectura y entrenamiento

El backbone es un transformer hibrido que alterna bloques Gated-DeltaNet (atencion lineal) y bloques de atencion completa con Grouped-Query Attention en proporcion aproximada de 3 a 1, con MLP SwiGLU. El modelo incorpora un proyector de vision (`mmproj`) que habilita la entrada de imagenes junto con texto, coherente con el pipeline `image-text-to-text` declarado en el Hub.

La cuantizacion ternaria se realiza mediante una rotacion de outliers de Hadamard en base ortonormal Sylvester-Walsh-Hadamard, que elimina los valores atipicos de activaciones y permite que los pesos ternarios `{-d, 0, +d}` agrupados en bloques de 128 conserven capacidad. El empaquetado es en base 3 (5 trits por byte), lo que da 28 bytes por cada 128 pesos, es decir, 1,75 bits por peso. Segun la model card, los pesos ternarios se obtienen mediante QAT con recuperacion destilada desde un maestro BF16, mientras que la alineacion primaria se ejecuta sobre los maestros BF16 canonicos `zen6-*-aligned-bf16` antes de exportar a `Q4_K_M`, `Q8_0`, MLX 4-bit y `PTQ1_0`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento conmutable (etiquetas think).
- Tool calling y function calling con ejecucion multi-paso de etiquetas `tool_call` y sintesis de `tool_response`.
- Soporte de agentes con MCP (Hanzo MCP) sobre herramientas `fs`, `exec`, `code`, `git`, `test` y `hanzo`.
- Recuperacion de errores en flujos de herramientas y abstencion calibrada cuando no procede invocar una herramienta.
- Capacidades multimodales de imagen-texto a texto mediante el proyector `mmproj`.
- Compatibilidad con API compatible con OpenAI (`/v1/chat/completions`) a traves de `hanzo-engine`.
- Decodificacion especulativa mediante el borrador DFlash2 (block-diffusion speculative draft).
- Ejecucion nativa en CUDA, Metal, ROCm, Vulkan y CPU.

## Casos de uso

- Agentes de desarrollo local: el modelo puede leer ficheros, ejecutar comandos, lanzar pruebas y sintetizar resultados mediante las herramientas `fs`, `exec` y `test`, con recuperacion de errores en cadenas multi-paso.
- Automatizacion de pipelines CI/CD sin coste por token: con el GGUF `PTQ1_0` de 2,00 GB puede servir en runners de CPU para pruebas de integracion de LLM y tool calling sin claves de API, segun el ejemplo de la model card con el modelo hermano de 2B.
- Asistentes de programacion integrados en el IDE: la ventana de contexto no esta publicada, pero el soporte de tool calling y MCP permite invocar operaciones de `git`, `code` y `fs` en flujos de refactorizacion o revision.
- Procesamiento de documentos con imagenes: el proyector `mmproj` habilita tareas de imagen-texto a texto, como extraccion de informacion de capturas, formularios o diagramas tecnicos combinados con texto.
- Despliegue en portatiles y estaciones de trabajo sin GPU dedicada: los 2,00 GB del `PTQ1_0` y la ejecucion en CPU via `hanzo-engine` permiten servir el modelo localmente con huella de memoria minima.
- Analisis de repositorios con agentes especializados: la combinacion de herramientas `git` y `test` y la abstencion calibrada facilitan tareas de triaje de incidencias y ejecucion de pruebas dirigidas.
- Prototipado de asistentes conversacionales con razonamiento conmutable: el modo think permite activar o desactivar el razonamiento segun la latencia objetivo en cada turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los recibos de evaluacion `eval_receipts/*.json` y las sumas SHA256 se publicaran tras la certificacion completa `hanzo-gate`, actualmente pendiente.

## Requisitos de hardware

- VRAM estimada para el fichero `PTQ1_0`: aproximadamente 2,00 GB de pesos, mas el proyector `mmproj` (624 MB en `Q8_0` o 922 MB en `BF16`) y la memoria de estado de atencion y KV segun contexto.
- VRAM estimada para el borrador especulativo DFlash2 en `Q8_0`: unos 1,57 GB adicionales si se activa decodificacion especulativa.
- GPU recomendadas: la model card no fija un listado concreto; declara ejecucion nativa en CUDA, Metal, ROCm y Vulkan ademas de CPU. El tamano reducido lo hace apto para GPU de consumo como RTX 4090, tarjetas Apple con Metal y aceleradores ROCm; en el caso de aceleradores de datacenter (A100, H100) no hay datos especificos publicados.
- Cabe en GPU de consumo: si, con el fichero `PTQ1_0` de 2,00 GB mas el proyector de vision; el margen es amplio en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: `hanzo-engine` (servidor compatible con OpenAI en el puerto 36900, con `hanzo model serve` o `hanzo-engine serve`), y formatos `Q4_K_M` / `Q8_0` GGUF para runtimes GGUF compatibles; no se mencionan en la informacion disponible integraciones especificas con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo ni latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano 9B (`zenlm/zen6-nano-9b`) | 9B (segun nomenclatura) | No disponible | Ternaria `PTQ1_0` (1,75 bpw), `Q4_K_M`, `Q8_0` | Apache 2.0 | GGUF en Hugging Face, `hanzo-engine` |
| Zen 6 Nano 2B (`zenlm/zen6-nano-2b`) | 2B | No disponible | Ternaria `PTQ1_0` (~429 MB) | No disponible en la informacion | GGUF en Hugging Face |
| Zen 5 Nano 9B (`zenlm/zen5`) | 9B | No disponible | No disponible | No disponible en la informacion | Repositorio en Hugging Face |

La model card indica que Zen 6 Nano 9B comparte la arquitectura hibrida de Qwen3.5 con Zen 5 Nano 9B, pero con pesos distintos. No se dispone de datos de benchmarks ni de terceros comparables en la informacion proporcionada, por lo que la comparativa de rendimiento queda no disponible.

## Limitaciones y advertencias

- Estado de pre-lanzamiento: el modelo figura como `Pre-release staging` y pendiente de la certificacion completa 12/12 `hanzo-gate`; no hay recibos de evaluacion publicados.
- Posible inconsistencia en los metadatos de parametros: la nomenclatura indica 9B, mientras que los metadatos del Hub declaran 1.470.621.184 parametros de pesos completos; conviene verificar el artefacto antes de integrarlo en produccion.
- Riesgo de alucinacion no cuantificado: no se han publicado benchmarks ni evaluaciones de fiabilidad.
- Idiomas y longitud de contexto no declarados: no se puede valorar cobertura multilingue ni planificacion de contexto largo.
- La cuantizacion ternaria a 1,75 bpw puede degradar capacidades respecto al maestro BF16; la model card describe recuperacion por QAT con destilacion, pero no aporta cifras de perdida.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permisiva para uso comercial, con atribuciones de terceros recogidas en `NOTICE`; deben respetarse esas atribuciones al redistribuir.
- Dependencia del ecosistema `hanzo-engine` para ejecucion nativa del formato `PTQ1_0` (GGML tipo 143); los runtimes GGUF estandar pueden no soportar este tipo de tensor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6-nano-9b
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Papers: https://papers.zenlm.io
- Coleccion Zen 6 Nano: https://huggingface.co/collections/zenlm/zen-6-nano-on-device-inference
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Motor de inferencia `hanzo-engine`: https://github.com/hanzoai/engine
- Zen 6 Nano 2B: https://huggingface.co/zenlm/zen6-nano-2b
- Zen 5 Nano 9B: https://huggingface.co/zenlm/zen5
