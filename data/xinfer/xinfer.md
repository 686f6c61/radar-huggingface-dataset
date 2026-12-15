# Xinfer/Xinfer

## Resumen

Xinfer no es un modelo de lenguaje en sentido estricto, sino un motor de inferencia para LLM y VLM escrito en C++/CUDA para Windows, acompanado de un proxy de intercambio en caliente compatible con las APIs de OpenAI y Anthropic, y una aplicacion de escritorio. Lo desarrolla el usuario Judge-M (repositorio GitHub Judge-M/Xinfer) y se distribuye bajo licencia Apache 2.0. Su propuesta es ejecutar modelos densos de hasta 27B y modelos MoE grandes con offload a NVMe en equipos de consumo con GPU NVIDIA Blackwell (8-16 GB de VRAM), unos 32 GB de RAM de sistema y Microsoft DirectStorage 1.4.0, sin necesidad de Linux, configuraciones multi-GPU ni memoria de estacion de trabajo.

El repositorio de Hugging Face Xinfer/Xinfer actua como catalogo de pesos preempaquetados en formato propietario `.xinfer` v1, con 19 repositorios listos en fragmentos de menos de 4 GB, y el repositorio principal ocupa 3.8 GB. La relevancia actual reside en que permite servir modelos de 27B y MoE de 26.4B/3.4B activos en tarjetas consumer como la RTX 5080, combinando pesos densos en VRAM con expertos en host y streaming desde disco mediante DirectStorage.

No se dispone de datos sobre arquitectura interna del motor, parametros propios ni contexto maximo en la informacion proporcionada; la model card describe el software y el catalogo de modelos soportados, no un modelo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia C++/CUDA para LLM y VLM (no es un modelo) |
| Parametros totales | No disponible (el repo principal ocupa 3.8 GB; el catalogo incluye modelos de 2B a 35B-A3B) |
| Parametros activos | No disponible (Inkling-2-Mini: 26.4B totales / 3.4B activos; Qwen3.6-35B-A3B y Qwen4-35B-A3B: MoE) |
| Longitud de contexto | No disponible (la model card menciona ventanas KV NVFP4 de hasta ~737K-987K tokens en Qwen3.5-2B y ~127K en Qwen3.8-27B) |
| Tipos de cuantizacion | NVFP4 (KV cache), NF4 (Disk PLE), pesos `.xinfer` v1 empaquetados con DirectStorage |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xinfer` v1 (fragmentos < 4 GB), `.ninfer`; conversion desde safetensors de Hugging Face |

## Arquitectura y entrenamiento

Xinfer es un motor de inferencia, no un modelo entrenado. Su arquitectura de software se compone de tres piezas: un motor C++/CUDA (`xinfer`, `xinfer-serve`), un proxy de intercambio en caliente (`xinfer-swap`) compatible con las APIs de OpenAI y Anthropic, y una aplicacion de escritorio con banco de trabajo agentico. El motor soporta modelos densos (Qwen3.5-2B, Qwen3.5-4B, Qwen3.5-9B, Qwen3.8-27B, Qwen3.6-27B) y modelos MoE con offload (Inkling-2-Mini 26.4B/3.4B activos con `dspark` K=7, Qwen3.6-35B-A3B, Qwen4-35B-A3B con 256 expertos y Disk PLE NF4).

La innovacion tecnica destacable es el uso de Microsoft DirectStorage 1.4.0 para transmitir pesos MoE desde NVMe durante la inferencia, combinado con una cache LRU de expertos en GPU y pesos densos residentes en VRAM (por ejemplo, 2.82 GiB en Inkling-2-Mini o 3.15 GiB en Qwen3.6-35B-A3B). Tambien incorpora decodificacion especulativa mediante `mtp` (multi-token prediction) en varios modelos del catalogo, y soporte de `--embedding-host` para liberar VRAM en modelos de 27B. No hay datos de entrenamiento porque no se entrena ningun modelo propio.

## Capacidades

- Inferencia de LLM y VLM en Windows con GPU NVIDIA Blackwell (8-16 GB VRAM) y ~32 GB de RAM.
- Streaming de pesos MoE desde NVMe mediante DirectStorage 1.4.0 con cache LRU de expertos en GPU.
- Proxy de intercambio en caliente compatible con APIs de OpenAI y Anthropic (`http://127.0.0.1:8080/v1`), utilizable desde Cursor, Continue o Claude Code.
- Servidor HTTP (`xinfer-serve`) y CLI (`xinfer`).
- Conversion y empaquetado de checkpoints safetensors de Hugging Face al formato `.xinfer` v1.
- Banco de trabajo agentico con `assistant-ui` y Microsoft Agent Framework (AG-UI), con sandbox Docker aislado por defecto y modo local con aprobacion de herramientas.
- Soporte de proveedores en la nube BYOK (OpenAI, Anthropic, Gemini y URLs personalizadas).
- Memoria en dos niveles: `MEMORY.md` + SQLite FTS5 (nivel 1) y busqueda/lectura de boveda Obsidian con `@tobilu/qmd` (nivel 2, con `.obsidian/` bloqueado).
- Servidores MCP personalizados y vista previa de artefactos HTML/SVG.
- Soporte de vision y `mtp` en varios modelos del catalogo (Qwen3.5-2B, Qwen3.5-4B, Qwen3.5-9B, Qwen3.8-27B, Qwen3.6-27B).
- Instalacion en un clic de modelos `.xinfer` filtrados por nivel de VRAM (8, 12 o 16 GB).

## Casos de uso

- Ejecucion local de modelos de 27B en PC de consumo: con una RTX 5080 de 16 GB y `--embedding-host`, Qwen3.8-27B ocupa ~11.6 GiB de VRAM y deja hasta ~127K tokens de KV en NVFP4, permitiendo asistencia de codigo y chat largo sin estacion de trabajo.
- Offload de MoE a NVMe: Inkling-2-Mini (26.4B totales, 3.4B activos) mantiene solo 2.82 GiB de pesos densos en GPU y transmite expertos desde disco con DirectStorage, adecuado para equipos con 32 GB de RAM y SSD NVMe.
- Proxy de intercambio en caliente para IDEs: apuntando Cursor, Continue o Claude Code a `http://127.0.0.1:8080/v1`, el proxy `xinfer-swap` permite alternar entre modelos locales y proveedores en la nube sin reconfigurar el cliente.
- Agente con herramientas y sandbox: el banco de trabajo AG-UI ejecuta herramientas en un contenedor Docker aislado por defecto, con aprobacion en linea en modo local, util para tareas de codigo que requieren ejecucion controlada.
- Memoria persistente para asistentes: la combinacion de `MEMORY.md`, SQLite FTS5 y busqueda en boveda Obsidian con `@tobilu/qmd` permite asistentes con recuperacion de notas personales y bloqueo de `.obsidian/`.
- Conversion de checkpoints propios: el runtime de conversion (Python 3.12 + PyTorch CUDA en `%LOCALAPPDATA%\Xinfer\venv`) empaqueta safetensors locales o repos abliterated al formato `.xinfer` v1 para su uso en `xinfer`, `xinfer-serve` y `xinfer-swap`.
- Despliegue de VLM locales: Qwen3.5-4B y Qwen3.5-9B con vision y `mtp` sirven tareas de descripcion de imagenes y analisis multimodal en GPUs de 8-12 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta cifras de rendimiento del motor, no de calidad de modelos:

| Metrica | Valor |
|---|---|
| Throughput Qwen3.5-4B | hasta ~455 tok/s |
| Throughput Qwen3.5-9B | ~274-280 tok/s |
| VRAM Qwen3.5-2B | ~1.96-2.16 GiB (KV NVFP4 hasta ~737K-987K) |
| VRAM Qwen3.5-9B | ~5.7-6.0 GiB |
| VRAM Qwen3.8-27B (con `--embedding-host`) | ~11.6 GiB (KV NVFP4 hasta ~127K) |
| VRAM Qwen3.6-27B (con `--embedding-host`) | ~11.6 GiB |
| Pesos densos en GPU Inkling-2-Mini | 2.82 GiB |
| Pesos densos en GPU Qwen3.6-35B-A3B | 3.15 GiB |

## Requisitos de hardware

- VRAM: 8 GB para Qwen3.5-2B y Qwen3.5-4B; 12 GB para Qwen3.5-9B; 16 GB para Qwen3.8-27B y Qwen3.6-27B (con `--embedding-host`); 8-16 GB mas 32 GB de RAM y NVMe para MoE con offload (Inkling-2-Mini, Qwen3.6-35B-A3B, Qwen4-35B-A3B).
- GPU recomendadas: NVIDIA Blackwell de consumo, con la RTX 5080 (16 GB) como referencia explicita en la model card; no se citan A100, H100 ni RTX 4090.
- RAM de sistema: ~32 GB para los modelos MoE con offload.
- Almacenamiento: SSD NVMe con Microsoft DirectStorage 1.4.0 para el streaming de pesos MoE.
- Sistema operativo: Windows x64 (instalador `Xinfer-win-x64-setup.exe` o zip portable `Xinfer-win-x64-portable.zip`).
- Despliegue: CLI `xinfer`, servidor HTTP `xinfer-serve`, proxy `xinfer-swap`, aplicacion de escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta ~455 tok/s en Qwen3.5-4B y ~274-280 tok/s en Qwen3.5-9B segun la model card; el resto no disponible.

## Comparativa con modelos similares

| Aspecto | Xinfer | llama.cpp | vLLM | Ollama |
|---|---|---|---|---|
| Tipo | Motor C++/CUDA + proxy + app de escritorio | Motor C/C++ de inferencia | Servidor de inferencia de alto rendimiento | Gestor y runtime de modelos |
| Plataforma principal | Windows x64 con DirectStorage | Multiplataforma | Linux (principalmente) | Multiplataforma |
| Offload MoE a disco | Si, con DirectStorage 1.4.0 y cache LRU de expertos | Parcial (mmap, sin DirectStorage) | Si, con CPU offload | Parcial |
| Formato de pesos | `.xinfer` v1 propio | GGUF | safetensors | GGUF |
| Compatibilidad API | OpenAI y Anthropic via `xinfer-swap` | Servidor compatible OpenAI | Compatible OpenAI | Compatible OpenAI |
| Licencia | Apache 2.0 | MIT | Apache 2.0 | MIT |
| Soporte Blackwell consumer | Explicito (RTX 5080) | Si (CUDA) | Si (CUDA) | Si (CUDA) |

No se dispone de datos comparativos de rendimiento entre estos motores en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion disponible describe el motor y su catalogo, no un modelo concreto; no hay datos de parametros, contexto ni benchmarks del repositorio principal Xinfer/Xinfer.
- El formato de pesos `.xinfer` v1 es propietario; la conversion desde safetensors requiere el runtime de conversion con Python 3.12 y PyTorch CUDA.
- Dependencia de Windows x64, NVIDIA Blackwell y Microsoft DirectStorage 1.4.0; no se documenta soporte en Linux, macOS ni GPUs no Blackwell.
- Los modelos MoE con offload requieren ~32 GB de RAM de sistema y SSD NVMe; el rendimiento dependera del ancho de banda del disco.
- El catalogo incluye variantes "uncensored" y "abliterated" de terceros (Huihui, Heretic) cuya calidad y sesgos no estan evaluados en la informacion disponible.
- La licencia Apache 2.0 se aplica al repositorio Xinfer; las licencias de los modelos empaquetados en el catalogo deben verificarse individualmente.
- No hay datos de sesgos, alucinacion ni evaluaciones de seguridad; el banco de trabajo agentico ejecuta herramientas en sandbox Docker por defecto, pero el modo local con aprobacion en linea requiere supervision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica adopcion nula o muy reciente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xinfer/Xinfer
- Catalogo de modelos Xinfer: https://huggingface.co/Xinfer
- Repositorio GitHub: https://github.com/Judge-M/Xinfer
- Releases e instalador: https://github.com/Judge-M/Xinfer/releases/latest
- Documentacion CLI: docs/cli.md
- Documentacion de servido HTTP: docs/serving.md
- Documentacion de arranque y configuracion: docs/startup-configuration.md
- Documentacion de conversion de pesos: docs/weight-conversion.md
- Configuraciones de ejemplo: examples/configs/README.md
- Qwen3.5-2B: https://huggingface.co/Xinfer/Qwen3.5-2B-Xinfer
- Qwen3.5-4B: https://huggingface.co/Xinfer/Qwen3.5-4B-Xinfer
- Qwen3.5-4B Abliterated: https://huggingface.co/Xinfer/Huihui-Qwen3.5-4B-abliterated-Xinfer
- Qwen3.5-9B: https://huggingface.co/Xinfer/Qwen3.5-9B-Xinfer
- Qwen3.5-9B Abliterated: https://huggingface.co/Xinfer/Huihui-Qwen3.5-9B-abliterated-Xinfer
- Qwen3.8-27B: https://huggingface.co/Xinfer/Qwen3.8-27B-5080-Xinfer
- Qwen3.8-27B Abliterated: https://huggingface.co/Xinfer/Huihui-Qwen3.8-27B-abliterated-5080-Xinfer
- Qwen3.6-27B: https://huggingface.co/Xinfer/Qwen3.6-27B-5080-Xinfer
- Qwen3.6-27B Heretic v2: https://huggingface.co/Xinfer/Qwen3.6-27B-uncensored-heretic-v2-5080-Xinfer
- Inkling-2-Mini: https://huggingface.co/Xinfer/Inkling-2-Mini-Xinfer
- Inkling-2-Mini Abliterated: https://huggingface.co/Xinfer/Huihui-Inkling-2-Mini-abliterated-Xinfer
- Qwen3.6-35B-A3B: https://huggingface.co/Xinfer/Qwen3.6-35B-A3B-Xinfer
- Qwen3.6-35B-A3B Abliterated: https://huggingface.co/Xinfer/Huihui-Qwen3.6-35B-A3B-abliterated-Xinfer
- Qwen4-35B-A3B: https://huggingface.co/Xinfer/Qwen4-35B-A3B-Xinfer
- Qwen4-35B-A3B Uncensored: https://huggingface.co/Xinfer/Qwen4-35B-A3B-Uncensored-Xinfer
