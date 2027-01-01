# peonist-ai/halogen-qwen4-35b-a3b-ht5

## Resumen

`halogen-qwen4-35b-a3b-ht5` es una cuantizacion en 5 bits del modelo MoE Qwen4-35B-A3B, publicada por peonist-ai en formato propietario `.hgn` para su motor de inferencia halogen, disenado especificamente para AMD Strix Halo (gfx1151). El repositorio no contiene pesos compatibles con transformers, vLLM ni llama.cpp: es un paquete completo que incluye el checkpoint (23,4 GB), una tabla de busqueda n-gram (20,5 GB, usada en la capa 1 y leida desde disco mediante cache de ficheros), dos drafters entrenados para decodificacion especulativa (510 MB y 305 MB) y una torre de vision opcional (893 MB).

El modelo resuelve el problema de ejecutar un MoE de ~35.000 millones de parametros totales con 3.000 millones activos en hardware de consumo AMD con memoria unificada, manteniendo una fidelidad al BF16 original notablemente alta para una cuantizacion de 5 bits: divergencia KL de 0,035 y 92,3% de coincidencia en el token top-1 frente al modelo original, mejorando el 0,067 y 89,4% de la variante de 4 bits. La relevancia actual radica en que halogen 0.24.0+ ofrece un servidor compatible con la API de OpenAI (puerto 8731) con modo de concurrencia activado por defecto (17 a 64 streams en una sola pasada) y decodificacion especulativa con block drafter activo por defecto.

La ficha refleja la informacion disponible en el repositorio y la model card; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); modelo base Qwen4-35B-A3B |
| Parametros totales | ~35.000 millones (derivados del nombre del modelo base) |
| Parametros activos | ~3.000 millones (derivados del nombre del modelo base) |
| Longitud de contexto | No disponible en la ficha; se mencionan prompts de hasta 30.391 tokens en pruebas de prefill |
| Tipos de cuantizacion | 5 bits por peso (formato HT, trellis-coded); drafter block en mixto 4/8 bits; n-gram lookup en tabla HT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (checkpoint); licencia upstream propia para el block drafter (LICENSE-DFlash2) |
| Formato de pesos | `.hgn` (formato propio de halogen; incompatible con safetensors, GGUF y otros estandares) |

Otros datos del repositorio: tamano total del repo 45,6 GB; libreria `halogen`; pipeline `text-generation`; modelo base `Qwen/Qwen4-35B-A3B`.

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa una fraccion pequena de sus ~35.000 millones de parametros por token. El tronco y los expertos enrutados se almacenan en formato HT de halogen, codificados con trellis coding a 5 bits por peso. La model card no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); solo indica la derivacion: `base_model: Qwen/Qwen4-35B-A3B`, relacion `quantized`, revision upstream `849378c8db0d4537b7` (truncada en la informacion disponible).

La innovacion tecnica destacable del paquete es el ecosistema de decodificacion: una tabla n-gram leida en la capa 1 desde disco (nunca residente en memoria), un draft head opcional (`HALOGEN_DRAFTER=mtp`) y un block drafter entrenado para este modelo (4 y 8 bits mixtos) activado por defecto para decodificacion especulativa. El modo de concurrencia permite decodificar 17 a 64 streams en una sola pasada, y el prompt lookup funciona bajo muestreo manteniendo exacta la distribucion de salida.

## Capacidades

- Generacion de texto y chat, con modo thinking y non-thinking, y niveles de `reasoning_effort` del propio template del modelo.
- Soporte de llamadas a herramientas (tool calling): la model card confirma que los tool calls funcionan.
- Capacidades multimodales opcionales: con `qwen4-35b-a3b-vision.hgn` junto al checkpoint y `HALOGEN_VISION_TOWER=1` se habilita el procesamiento de imagenes; sin el flag no se carga nada para imagenes.
- Alta concurrencia: 17 a 64 streams decodificados en una pasada.
- Decodificacion especulativa con block drafter (por defecto) o draft head (`HALOGEN_DRAFTER=mtp`).
- Idiomas soportados: no disponible.
- Capacidades de agentes y razonamiento multi-paso: la model card menciona trazas de pruebas con requests de chat, codigo, herramientas y agentes, pero no documenta una capacidad de agente especifica.

## Casos de uso

- Servidor local de chat multi-usuario en Ryzen AI Max+ 395: el modo de concurrencia decodifica hasta 32 streams a ~532-537 tok/s totales (muestreado/greedy), lo que permite atender varias sesiones de chat simultaneas en una sola maquina de 128 GB de memoria unificada.
- Programacion asistida con respuestas cortas: en pruebas de prompts de codigo con respuestas de 256 tokens, un stream alcanza 126 tok/s greedy y 113 muestreado; con trazas de codigo reales llega a 145/137 tok/s, adecuado para autocompletado y asistentes en IDE.
- Procesamiento de prompts largos: prefill de 30.391 tokens a 4.340 tok/s y de 12.181 a 4.480 tok/s permiten resumir documentos extensos o alimentar el modelo con contexto de codigo o normativa sin penalizacion excesiva.
- Pipelines de agentes con tool calling: el soporte de tool calls y los niveles de `reasoning_effort` permiten orquestar flujos multi-paso sobre la API compatible con OpenAI del servidor halogen.
- Analisis de imagenes en local: con la torre de vision habilitada, el paquete puede procesar peticiones con imagenes para tareas de vision-lenguaje en un equipo de consumo AMD.
- Despliegue air-gapped o con privacidad estricta: el servidor puede descargar el repo en el primer arranque (`HALOGEN_DOWNLOAD`) y ejecutarse en contenedores Podman o Docker sin dependencias en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si reporta fidelidad frente al modelo original BF16:

| Metrica | 4 bits | 5 bits (este modelo) |
|---|---|---|
| Divergencia KL (menor es mejor) | 0,067 | 0,035 |
| Coincidencia en token top-1 | 89,4% | 92,3% |

Rendimiento de inferencia medido en una maquina Ryzen AI Max+ 395 (128 GB, ~117 W de potencia de paquete) con halogen 0.24.0 y block drafter:

| Escenario | Valor (tok/s) |
|---|---|
| Decode, 1 stream | 126 greedy / 113 muestreado |
| Decode, 8 streams (total) | 328 greedy / 302 muestreado |
| Decode, 32 streams (total) | 537 greedy / 532 muestreado |
| Prefill, prompt de 12.181 tokens | 4.480 |
| Prefill, prompt de 30.391 tokens | 4.340 |
| Decode, 1 stream, trazas reales | 145 greedy / 137 muestreado |

Condiciones de medida: respuestas de 256 tokens, `HALOGEN_KV_SLOTS=32` (por defecto 8), tokens generados sobre tiempo total, via API HTTP. El decode depende de la predictibilidad del texto.

## Requisitos de hardware

- VRAM o memoria unificada: 23,4 GB para el checkpoint, hasta 20,5 GB de cache de ficheros para la tabla n-gram, 305 MB para el block drafter, 510 MB para el draft head opcional y 893 MB para la torre de vision, mas el pool KV y memoria de trabajo del servidor. La configuracion de referencia usa 128 GB de memoria unificada.
- GPU soportada: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con driver AMD configurado. No es compatible con GPUs NVIDIA ni con stacks estandar.
- No cabe en consumer GPU NVIDIA; las pruebas se realizan sobre hardware AMD con memoria unificada.
- Opciones de despliegue: exclusivamente halogen 0.24.0 o superior, imagen `ghcr.io/peonist-ai/halogen-flash-server:0.27.1`, via Podman o Docker con `/dev/kfd`, `/dev/dri` y `--ipc=host`. Incompatible con vLLM, llama.cpp, Ollama, TGI y transformers.
- Latencia y throughput: prefill de 4.340-4.480 tok/s para prompts de 12k-30k tokens; decode de 126-145 tok/s por stream y hasta 537 tok/s agregados con 32 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-ht5 | ~35B totales / ~3B activos | No disponible | `.hgn` | Apache-2.0 | Solo halogen en AMD Strix Halo |
| halogen-qwen4-35b-a3b-ht4 | ~35B totales / ~3B activos | No disponible | `.hgn` | Apache-2.0 | Solo halogen en AMD Strix Halo; KL 0,067 (peor), ~5 GB menos de memoria |
| Qwen4-35B-A3B (BF16 original) | ~35B totales / ~3B activos | No disponible | Original Qwen | No disponible en la informacion | Necesita hardware de mayor memoria; mayor fidelidad por definicion |

No se dispone de datos de modelos comparables de otros ecosistemas (llama.cpp, GGUF, vLLM) para el mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos en `.hgn` no cargan en transformers, vLLM ni llama.cpp; el uso esta restringido a halogen sobre AMD Strix Halo gfx1151.
- La fidelidad al BF16 original es del 92,3% en token top-1: hay perdida de calidad cuantificable frente al modelo base.
- El widget de Hugging Face esta desactivado deliberadamente porque ningun componente del Hub puede cargar `.hgn`; no hay inferencia directa en la plataforma.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Requiere reservar hasta 20,5 GB de cache de ficheros ademas de los 23,4 GB del checkpoint; sin cache el rendimiento puede degradarse por la lectura de la tabla n-gram desde disco.
- La torre de vision solo se carga con `HALOGEN_VISION_TOWER=1`; sin el flag las peticiones con imagenes no funcionan.
- Riesgo de alucinacion intrinseco de los modelos de lenguaje; no se documentan evaluaciones de fiabilidad ni sesgos en la informacion disponible.
- La licencia Apache-2.0 aplica al checkpoint; el block drafter tiene una licencia upstream distinta (LICENSE-DFlash2) que debe revisarse antes de uso comercial.
- Requisitos de sistema especificos (driver AMD, contenedores con `/dev/kfd` y `/dev/dri`, memlock ilimitado) pueden complicar el despliegue en entornos gestionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Variante de 4 bits: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Repositorio halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Guia de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de imagenes: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.27.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
