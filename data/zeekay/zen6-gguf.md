# zeekay/zen6-gguf

## Resumen

Zen 6 Mini 27B en formato ternario GGUF es una distribucion cuantizada del modelo Zen 6 27B publicada por Zach Kelling (zeekay) como edicion de investigacion personal derivada del repositorio canonico `zenlm/zen6-gguf`. Empaqueta los pesos en formato ternario `PTQ1_0` a 1,75 bits por peso, lo que reduce el modelo de lenguaje a aproximadamente 5,95 GB y lo hace ejecutable en GPUs de consumo con menos de 8 GB de VRAM mediante el runtime `hanzo-engine`.

El paquete incluye, ademas del modelo de lenguaje, un borrador especulativo DFlash2 en cuantizacion `Q8_0` y dos proyectores de vision (en `BF16` y `Q8_0`), lo que habilita el pipeline `image-text-to-text`. La distribucion esta orientada a cargas agenticas con soporte de tool calling y MCP, y se publica bajo licencia Apache 2.0.

Su relevancia actual reside en la combinacion de tres factores: cuantizacion ternaria real (no simulada) en GGUF, decodificacion especulativa integrada y capacidades multimodales en un unico paquete desplegable. Los metadatos del Hub informan de 1.924.404.480 parametros de pesos completos y un tamano de repositorio de 9,6 GB repartido en cuatro ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 1.924.404.480 (metadatos del Hub); la model card se refiere al modelo como "Zen 6 Mini 27B", sin aclarar la discrepancia |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `PTQ1_0` ternario (1,75 bpw) para el LLM; `Q8_0` para el borrador DFlash2 y el proyector de vision reducido; `BF16` para el proyector de vision completo; tensores residuales en `FP32` (353) y `BF16` (96) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 ficheros; 9.563.457.696 bytes en total) |
| Pipeline | image-text-to-text |
| Tensores | 851 en total: 402 en `PTQ1_0`, 353 en `FP32`, 96 en `BF16` |
| Runtime requerido | `hanzo-engine` (soporte nativo de `PTQ1_0` en CUDA, ROCm, Metal y CPU SIMD) |

Ficheros del repositorio:

| Fichero | Funcion | Bytes |
|---|---|---:|
| `zen6-27b-PTQ1_0.gguf` | Modelo de lenguaje (`PTQ1_0`) | 5.946.649.120 |
| `zen6-27b-DFlash2-Q8_0.gguf` | Borrador especulativo (`Q8_0`) | 2.056.415.360 |
| `zen6-27b-mmproj-BF16.gguf` | Proyector de vision (`BF16`) | 931.146.048 |
| `zen6-27b-mmproj-Q8_0.gguf` | Proyector de vision (`Q8_0`) | 629.247.168 |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de lenguaje de tipo transformer cuantizado en formato ternario `PTQ1_0` a 1,75 bits por peso. De los 851 tensores del fichero principal, 402 estan almacenados en `PTQ1_0`, 353 se mantienen en `FP32` y 96 en `BF16`; esta mezcla es habitual en esquemas de cuantizacion post-entrenamiento (PTQ) donde capas sensibles, normalizaciones y cabeceras quedan en mayor precision para preservar la calidad.

El paquete incorpora dos innovaciones tecnicas destacadas: por un lado, la cuantizacion ternaria real soportada de forma nativa por `hanzo-engine` en CUDA, ROCm, Metal y CPU SIMD; por otro, un borrador especulativo DFlash2 (formato `Q8_0`), que permite decodificacion especulativa para acelerar la generacion. La model card atribuye el empaquetado a Hanzo AI, Inc. y Zoo Labs Foundation bajo Apache 2.0. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Capacidad multimodal de imagen a texto (`image-text-to-text`) mediante los proyectores de vision incluidos en `BF16` o `Q8_0`.
- Soporte de tool calling y function calling, explicitamente etiquetado en la model card.
- Soporte de agentes y flujos MCP (Model Context Protocol), segun las etiquetas del repositorio.
- Ejecucion en GPU de consumo gracias a la cuantizacion ternaria a 1,75 bpw.
- Decodificacion especulativa con el borrador DFlash2 para reducir latencia de generacion.
- Razonamiento multi-paso orientado a cargas agenticas (indicado por las etiquetas `agentic` y `mcp`).

## Casos de uso

- Agentes locales con tool calling: el modelo soporta function calling y MCP, por lo que puede integrarse en un orquestador local que invoque herramientas (busqueda, calculo, acceso a ficheros) en un bucle multi-paso.
- Asistente multimodal en estacion de trabajo: con el proyector de vision `Q8_0` (629 MB) se puede procesar imagenes y responder preguntas sobre ellas en una GPU de consumo, sin necesidad de servidor dedicado.
- Despliegue en portatiles o equipos con GPU de gama media: el fichero principal ocupa 5,95 GB, lo que permite cargarlo en GPUs con menos de 8 GB de VRAM usando `hanzo-engine`.
- Prototipado rapido de aplicaciones conversacionales: el servidor se levanta con un unico comando (`hanzo-engine serve`) y expone un endpoint compatible con el ecosistema de inferencia, lo que facilita pruebas de integracion.
- Investigacion en cuantizacion ternaria: el repositorio publica la mezcla exacta de tensores en `PTQ1_0`, `FP32` y `BF16`, util para estudios de degradacion de calidad frente a precision completa.
- Evaluacion de decodificacion especulativa: el borrador DFlash2 permite medir el impacto en throughput respecto a generacion autoregresiva estandar en el mismo hardware.
- Automatizacion de tareas administrativas con contexto documental e imagenes: formularios, capturas o documentos escaneados pueden procesarse localmente con el pipeline `image-text-to-text`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de lenguaje `zen6-27b-PTQ1_0.gguf` ocupa 5,95 GB; la model card indica que el modelo es ejecutable en menos de 8 GB de VRAM. Sumando el proyector de vision `Q8_0` (0,63 GB) el total ronda 6,6 GB; con el proyector `BF16` (0,93 GB) sube a unos 6,9 GB. El borrador especulativo DFlash2 anade 2,06 GB si se usa decodificacion especulativa.
- GPUs recomendadas: no se especifican modelos concretos. El runtime `hanzo-engine` declara soporte para CUDA, ROCm, Metal y CPU SIMD.
- GPU de consumo: si cabe en GPUs con menos de 8 GB de VRAM segun la model card, lo que incluye tarjetas de gama media actuales con 8 GB o mas.
- Opciones de despliegue: `hanzo-engine` es el runtime indicado por el autor (`hanzo-engine serve -m ./zen6-gguf/zen6-27b-PTQ1_0.gguf --port 36900`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato `PTQ1_0` requiere soporte nativo, por lo que otros runtimes no lo cargaran sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zeekay/zen6-gguf` | 1.924.404.480 (metadatos Hub) | no disponible | `PTQ1_0` ternario (1,75 bpw), `Q8_0`, `BF16` | Apache 2.0 | GGUF, solo `hanzo-engine` |
| `zenlm/zen6` | no disponible | no disponible | NVIDIA NVFP4 / FP8 | no disponible | Edicion canonica para GPU NVIDIA |
| `zenlm/zen6-mlx` | no disponible | no disponible | formato MLX | no disponible | Apple Silicon |

Los modelos citados como comparables son las ediciones hermanas del mismo modelo base (`zenlm/zen6` y `zenlm/zen6-mlx`), segun la informacion proporcionada. No hay datos de terceros alternativos en la documentacion disponible.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo ni sobre la composicion de los datos de entrenamiento.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad ni benchmarks de referencia.
- La cuantizacion ternaria a 1,75 bpw puede degradar la calidad respecto a la version completa; no se han publicado mediciones al respecto.
- El despliegue esta restringido al runtime `hanzo-engine`: el formato `PTQ1_0` no es estandarizado en GGUF y otros motores de inferencia (llama.cpp, vLLM, Ollama) no lo cargaran sin soporte explicito.
- Discrepancia entre el nombre "Zen 6 Mini 27B" de la model card y los 1.924.404.480 parametros de pesos completos reportados por el Hub; no se aclara en la documentacion.
- Licencia Apache 2.0 permite uso comercial, pero el uso de vision implica cargar proyectores adicionales que deben revisarse en su propio NOTICE (no disponible en la informacion).
- La model card incluye un aviso de que es una edicion personal de investigacion derivada de un repositorio canonico; conviene preferir `zenlm/zen6-gguf` para despliegues en produccion salvo que se justifique la edicion de zeekay.
- No se han publicado analisis de rendimiento en idiomas distintos del que se use en la evaluacion, ni evaluaciones multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen6-gguf
- Repositorio canonico base: https://huggingface.co/zenlm/zen6-gguf
- Edicion NVIDIA: https://huggingface.co/zenlm/zen6
- Edicion Apple Silicon: https://huggingface.co/zenlm/zen6-mlx
- Autor: https://zeekay.io · https://blog.zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo · https://zoo.network
- Verificacion de ficheros: https://huggingface.co/zenlm/zen6-gguf/raw/main/SHA256SUMS
- Aviso legal: https://huggingface.co/zenlm/zen6-gguf/raw/main/NOTICE
- Licencia: https://huggingface.co/zenlm/zen6-gguf/raw/main/LICENSE
