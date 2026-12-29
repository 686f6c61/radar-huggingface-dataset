# peonist-ai/halogen-qwen3.8-27b-ht4

## Resumen

halogen-qwen3.8-27b-ht4 es una cuantización a 4 bits de Qwen3.8-27B publicada por peonist-ai en formato propio `.hgn`, pensada exclusivamente para su motor de inferencia halogen, orientado a aceleradores AMD Strix Halo (gfx1151, ROCm) como los Ryzen AI Max. No es un modelo nuevo: es el checkpoint base Qwen3.8-27B comprimido por el propio autor desde los pesos BF16 originales, sin reutilizar cuantizaciones de terceros, y acompañado de una torre de visión opcional en un archivo separado.

La relevancia de esta ficha está en su restricción de despliegue. El checkpoint ocupa 12,84 GiB frente a unos 52 GiB en BF16, lo que deja la mayor parte de la memoria unificada de una máquina Strix Halo libre para la ventana de contexto; sin embargo, los archivos `.hgn` no cargan en transformers, vLLM ni llama.cpp, y únicamente los sirve halogen 0.21.0 o posterior (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.26.0`), que expone una API compatible con OpenAI y Anthropic en el puerto 8731.

El repositorio tiene 15,6 GB, 0 descargas y 1 like en el momento de la consulta, y fue creado el 19 de noviembre de 2026 con última actualización el 29 de diciembre de 2026. El tokenizador es el del modelo base, sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.8-27B; no se detalla en la model card (formato de pesos `.hgn` de halogen) |
| Parametros totales | 27B (herencia del modelo base; no se indica desglose) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits por peso en el modelo de lenguaje (12,84 GiB frente a ~52 GiB en BF16); torre de vision sin cuantizar, en BF16 bit a bit |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (derivada del modelo base Qwen/Qwen3.8-27B; el motor halogen es de codigo cerrado con sus propios terminos) |
| Formato de pesos | `.hgn` (formato propietario de halogen); no compatible con safetensors, GGUF, transformers, vLLM ni llama.cpp |
| Tamano del repositorio | 15,6 GB |
| Archivos | `qwen38-27b-ht4.hgn` (13.786.218.048 bytes) y `qwen38-27b-vision.hgn` (921.514.496 bytes) |
| Motor requerido | halogen 0.21.0 o superior (`halogen-flash-server:0.26.0`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), ROCm |
| Libreria | halogen |
| Pipeline | text-generation (widget desactivado deliberadamente) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento de Qwen3.8-27B: no hay datos sobre número de tokens, composición del dataset ni si se aplicó RLHF o DPO. Lo que sí se detalla es el procedimiento de cuantización: todos los valores cuantizados se generaron a partir de los tensores BF16 originales del modelo base, sin importar cuantizaciones de terceros. El checkpoint incluye además el "draft head" del modelo, lo que sugiere soporte de decodificación especulativa dentro del motor halogen, aunque la model card no lo describe explícitamente como tal.

El resultado son dos artefactos separados. El primero, `qwen38-27b-ht4.hgn`, contiene el modelo de lenguaje a unos 4 bits por peso (12,84 GiB). El segundo, `qwen38-27b-vision.hgn`, contiene la torre de visión del modelo base en BF16 sin cuantizar; es opcional y se activa con la variable `HALOGEN_VISION_TOWER=1` colocando el archivo junto al checkpoint. Un servidor arrancado sin ese archivo no carga nada para imágenes y funciona como motor estrictamente de texto. El tokenizador es el del modelo base, sin modificaciones, y hay una copia plana en el repositorio `peonist-ai/halogen-qwen3.8-27b/tree/main/tokenizer`.

## Capacidades

- Generación de texto en el pipeline declarado (`text-generation`).
- Comprensión de imágenes mediante la torre de visión opcional, que se carga desde un archivo `.hgn` independiente.
- Decodificación especulativa implícita: el checkpoint incorpora el draft head del modelo.
- Adaptadores LoRA: el servidor carga adaptadores PEFT colocados en una carpeta `adapters` junto al checkpoint, hasta 8, invocables como `halogen-qwen3.8-27b:<nombre del adaptador>` y listados en `/v1/models`.
- API compatible con OpenAI y Anthropic en el puerto 8731, con id de modelo `halogen-qwen3.8-27b`.
- Descarga automática del repositorio en el primer arranque mediante `HALOGEN_DOWNLOAD=peonist-ai/halogen-qwen3.8-27b-ht4`.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no documentadas en la información proporcionada.

## Casos de uso

- Inferencia local en Ryzen AI Max / Strix Halo: el caso principal del repositorio. El checkpoint de 12,84 GiB cabe en la memoria unificada de estas máquinas y libera espacio para contexto, que es exactamente la razón de ser de una cuantización a 4 bits frente a los ~52 GiB en BF16.
- Servidor local con API OpenAI/Anthropic: halogen expone ambos protocolos en el puerto 8731, de modo que se puede apuntar un cliente existente (SDK de OpenAI o de Anthropic) al id `halogen-qwen3.8-27b` sin reescribir la capa de integración.
- Despliegue reproducible con contenedores: el arranque se hace con `podman run` o `docker run` (en Docker se sustituye `--group-add keep-groups` por `--group-add video --group-add render`), con la imagen `ghcr.io/peonist-ai/halogen-flash-server:0.26.0` y memoria bloqueada con `--ulimit memlock=-1:-1`.
- Personalización por dominio con LoRA: la carga de hasta 8 adaptadores PEFT permite servir varias variantes (por ejemplo, distintos estilos o tareas) sobre el mismo checkpoint base y seleccionarlas por id en la petición.
- Flujos con imagen opcional: al mantener la torre de visión en un archivo separado y en BF16, se puede activar la lectura de imágenes solo cuando se necesita, sin penalizar el arranque en modo texto.
- Replicación de pesos por integridad: el repositorio publica tamaño y SHA-256 de cada archivo (`cd2570dc…eff` para el checkpoint y `869fa7d2…829` para la torre de visión), lo que permite verificar la descarga antes de servir en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 12,84 GiB para el modelo de lenguaje a 4 bits; 0,86 GiB adicionales si se activa la torre de visión (0,878 GiB exactos según el SHA-256 y el tamaño de 921.514.496 bytes).
- Hardware objetivo declarado: AMD Strix Halo (gfx1151) con ROCm configurado; el repositorio enlaza una guía de configuración del host (`docs/host-setup.md`).
- Cabe en aceleradores integrados de Ryzen AI Max, donde la memoria es unificada y compartida con el sistema.
- No hay dato de encaje en GPU de consumo NVIDIA ni de comportamiento bajo CUDA.
- Opciones de despliegue: únicamente el servidor halogen en contenedor (`ghcr.io/peonist-ai/halogen-flash-server:0.26.0`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, y la torre de visión se activa con `HALOGEN_VISION_TOWER=1`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peonist-ai/halogen-qwen3.8-27b-ht4 | 27B (4 bits, 12,84 GiB) | No disponible | `.hgn`, halogen 0.21.0+ | apache-2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen3.8-27B | 27B | No disponible | Pesos originales (BF16, ~52 GiB) | Segun el modelo base | Hugging Face |
| peonist-ai/halogen-qwen3.8-27b | 27B | No disponible | `.hgn`, halogen-server 0.1.4 | Segun el modelo base | Hugging Face; no lo carga halogen 0.21.0 |
| Qwen3.8-Flash-Next | No disponible | No disponible | `.hgn`, halogen-flash-server 0.26.0 | No disponible | Servido por la misma imagen que este checkpoint |

Los tres primeros comparten el mismo modelo base; las diferencias relevantes son el nivel de cuantización, el formato propietario y la versión de motor que los carga. No hay datos de contexto ni de rendimiento del modelo base en la información disponible.

## Limitaciones y advertencias

- Los archivos están en formato propietario `.hgn` y no cargan en transformers, vLLM ni llama.cpp; cualquier despliegue fuera de halogen es imposible sin reconvertir.
- La compatibilidad entre versiones de halogen está rota por diseño: halogen 0.21.0 no carga el checkpoint del repositorio `halogen-qwen3.8-27b` y el servidor antiguo (`halogen:0.1.4`) no carga estos archivos.
- El motor halogen es de código cerrado y se distribuye bajo sus propios términos, separados de la licencia de los pesos.
- La licencia apache-2.0 del repositorio no otorga derechos adicionales: los pesos son obra derivada y se rigen por la licencia del modelo base Qwen/Qwen3.8-27B, cuyos términos deben verificarse antes de cualquier uso comercial.
- "halogen" es una marca de Peonist, LLC (solicitud de registro en EE. UU.). El uso permitido de la marca se describe en `TRADEMARKS.md` del repositorio del servidor.
- La torre de visión ocupa 0,86 GiB adicionales y solo se activa colocando el archivo junto al checkpoint y con `HALOGEN_VISION_TOWER=1`; sin ella, el modelo funciona en modo texto únicamente.
- El widget de inferencia está desactivado a propósito, porque la plataforma no puede cargar `.hgn`; el tag de pipeline se mantiene solo por el filtrado.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni longitud de contexto, de modo que la evaluación de calidad y de seguridad debe hacerse sobre el modelo base.
- Solo se anuncia soporte para Strix Halo (gfx1151) con ROCm; no se menciona compatibilidad con CUDA ni con otras GPU.
- El repositorio está recién creado y tiene un uso mínimo (0 descargas, 1 like), por lo que no hay evidencia de comunidad que valide el funcionamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen3.8-27b-ht4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio previo, formato incompatible con 0.21.0: https://huggingface.co/peonist-ai/halogen-qwen3.8-27b
- Tokenizador del modelo base (copia plana): https://huggingface.co/peonist-ai/halogen-qwen3.8-27b/tree/main/tokenizer
- Motor halogen (halogen-flash-server): https://github.com/peonist-ai/halogen-flash-server
- Guia de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Motor anterior (halogen-server): https://github.com/peonist-ai/halogen-server
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.26.0
