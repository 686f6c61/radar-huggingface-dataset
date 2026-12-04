# pawanpaudel93/cascadia-playground-runtime

## Resumen

Cascadia Playground runtime (Linux arm64) es un repositorio de artefactos binarios publicado por pawanpaudel93 que reúne las compilaciones necesarias para ejecutar el servidor de inferencia de LLM Cascadia dentro de un navegador. No se trata de un modelo de lenguaje, sino de un paquete de distribución que contiene dos builds Linux arm64 de Cascadia (uno estático con musl enlazado contra llama.cpp y otro con glibc enlazado contra OpenVINO GenAI), una compilación de unkernel (Linux en el navegador) y el plugin de dispositivo VULKAN de OpenVINO. El objetivo es servir modelos Qwen3 desde el propio navegador mediante WebGPU.

El repositorio existe porque ninguno de estos componentes tiene una distribución oficial para arm64: Cascadia no publica descargas para esa arquitectura, la build de unkernel incorpora un cambio que aún no está en una release, y el plugin Vulkan no tiene otro binario disponible. El resto de dependencias (llama.cpp b12843, OpenVINO GenAI 2026.4.1, la imagen Debian y Qwen3-0.6B) se cargan desde sus fuentes oficiales y se verifican contra su SHA-256.

Es relevante para desarrolladores interesados en inferencia local en el navegador sobre hardware arm64, y como referencia de empaquetado reproducible de binarios con verificación criptográfica. El tamaño del repositorio es de 0,1 GB y no incluye pesos de modelo propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (runtime de inferencia; sirve modelos Qwen3 vía llama.cpp y OpenVINO GenAI) |
| Parametros totales | No disponible (no es un modelo; el playground sirve Qwen3-0.6B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo servido y del backend) |
| Tipos de cuantizacion | No disponible (el plugin Vulkan menciona modelos Qwen3 int8/int4) |
| Idiomas soportados | No disponible |
| Licencia | Other (Cascadia Apache-2.0; unkernel MIT AND GPL-2.0-only; plugin Vulkan Apache-2.0) |
| Formato de pesos | No aplica (binarios ELF arm64, .so, paquete npm .tgz) |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay datos de entrenamiento, tokens ni proceso de RLHF/DPO. El repositorio contiene artefactos de software: un binario estático `cascadia` compilado con `cargo zigbuild` para `aarch64-unknown-linux-musl` que ejecuta modelos mediante llama.cpp; un binario `cascadia-ov/cascadia` para `aarch64-unknown-linux-gnu` enlazado contra OpenVINO GenAI 2026.4.1 con un parche (`arm64-libdir.patch`) para localizar las librerías de Intel en `lib/aarch64`; el paquete npm de unkernel 0.3.0 con instrucciones Arm dot-product (SDOT/UDOT, `asimddp`) necesarias para que OpenVINO mantenga pesos comprimidos en memoria; y el plugin `libopenvino_vulkan_plugin.so` v0.2.0, que procesa prompts en lotes de hasta 256 tokens y reparte la atención entre workgroups en contextos profundos.

Ambas builds de Cascadia proceden del commit `147454a5621a91b64c06a59625d09d00703380ac` de la rama `feat/ov-genai-stateful-stream`, aún no fusionada en `main`; en esa rama la ruta stateful de OpenVINO emite la respuesta token a token. La build de unkernel deriva de `pithings/unkernel` `main` @ `3ef745b` más dos commits del PR #117. Todos los artefactos incluyen SHA-256 en la model card para verificación, y el paquete npm incluye su integridad sha512.

## Capacidades

- Servir modelos de lenguaje Qwen3 (el playground usa Qwen3-0.6B) mediante llama.cpp b12843 o OpenVINO GenAI 2026.4.1.
- Ejecución de inferencia LLM dentro del navegador a través de unkernel (Linux en el navegador) y WebGPU.
- Aceleración por GPU Vulkan en Linux arm64 mediante el plugin de dispositivo VULKAN de OpenVINO, con soporte de pesos int8/int4.
- Streaming token a token en la ruta stateful de OpenVINO.
- Procesamiento de prompts por lotes de hasta 256 tokens en el plugin Vulkan v0.2.0.
- Distribución reproducible con verificación SHA-256 de cada artefacto y de las dependencias externas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; dependen del modelo servido, no del runtime.

## Casos de uso

- Inferencia LLM en el navegador sobre equipos arm64: el playground carga unkernel para ejecutar Cascadia y servir Qwen3-0.6B sin instalación local, útil para demos y entornos educativos.
- Pruebas de WebGPU con modelos cuantizados: el plugin Vulkan permite ejecutar Qwen3 int8/int4 sobre la GPU expuesta por el navegador, lo que sirve para validar rendimiento de cuantizaciones en hardware gráfico heterogéneo.
- Distribución reproducible de binarios arm64: los SHA-256 publicados y el detalle de los commits de origen permiten a un equipo de plataforma auditar y reconstruir exactamente los artefactos antes de desplegarlos.
- Servidor de inferencia local en dispositivos arm64 (por ejemplo, SBC o portátiles ARM): la build estática musl de Cascadia con llama.cpp se puede desplegar sin dependencias de glibc.
- Integración de OpenVINO GenAI en pipelines arm64: la build glibc con el parche de `lib/aarch64` facilita usar el runtime de Intel en distribuciones Linux arm64 estándar.
- Referencia para portar runtimes LLM a WebAssembly: el paquete unkernel con instrucciones SDOT/UDOT documenta los requisitos de compilación para mantener pesos comprimidos en memoria en entornos Wasm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para Qwen3-0.6B en int8/int4 el requisito es bajo (del orden de cientos de MB a ~1 GB), pero el repositorio no publica cifras.
- GPU recomendadas: no disponible; el plugin Vulkan requiere una GPU con soporte Vulkan en Linux arm64 y, en el playground, WebGPU en el navegador.
- Cabe en GPU de consumo: previsiblemente sí para Qwen3-0.6B cuantizado, aunque no se confirma en la información disponible.
- Opciones de despliegue: binario Cascadia (musl o glibc), llama.cpp b12843, OpenVINO GenAI 2026.4.1 con plugin VULKAN, unkernel para ejecución en navegador. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Runtime | Backend | Plataforma | Licencia | Distribución |
|---|---|---|---|---|
| Cascadia Playground runtime | llama.cpp + OpenVINO GenAI + Vulkan | Linux arm64, navegador (unkernel) | Other (Apache-2.0 / MIT AND GPL-2.0-only) | Binarios en Hugging Face, sin release oficial arm64 |
| llama.cpp (oficial) | ggml | Multiplataforma | MIT | Releases oficiales en GitHub |
| OpenVINO GenAI (Intel) | OpenVINO | Linux, Windows (x86 y arm64) | Apache-2.0 | Archivos oficiales de Intel |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse como tal ni se le pueden atribuir capacidades de generación propias.
- Las builds de Cascadia proceden de una rama no fusionada (`feat/ov-genai-stateful-stream`), por lo que la API y el comportamiento pueden cambiar sin aviso.
- La build OpenVINO no incluye las librerías de Intel; es obligatorio descargar `openvino_genai_ubuntu22_2026.4.1.0_arm64.tar.gz` por separado.
- El paquete unkernel incorpora cambios no publicados en una release oficial (PR #117), lo que incrementa el riesgo de divergencia futura.
- La licencia del repositorio es "other" y combina Apache-2.0, MIT y GPL-2.0-only; el uso comercial debe revisarse componente a componente, especialmente por la parte GPL-2.0-only de unkernel.
- El plugin Vulkan está limitado a Linux arm64 y a GPUs con soporte Vulkan; no hay build para x86 ni para otras plataformas en este repositorio.
- No se documentan sesgos ni riesgos de alucinación del runtime; estos dependerían del modelo servido (Qwen3-0.6B).
- El playground solo sirve Qwen3-0.6B; no se garantiza compatibilidad con otros modelos o tamaños.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pawanpaudel93/cascadia-playground-runtime
- Cascadia (servidor de inferencia): https://github.com/labscommunity/cascadia
- unkernel (Linux en el navegador): https://github.com/pithings/unkernel
- Build de unkernel usada: https://github.com/pawanpaudel93/unkernel/tree/47238ec740ebf560955e463d854befb2562e502f
- PR de unkernel #117: https://github.com/pithings/unkernel/pull/117
- Plugin OpenVINO Vulkan: https://github.com/pawanpaudel93/openvino-vulkan-plugin/tree/412860e5dbe023fe18735cb356f4b5f66a1c4bf0
- llama.cpp b12843: release de ggml-org en GitHub
- OpenVINO GenAI 2026.4.1: distribución oficial de Intel
- Qwen3-0.6B: subida oficial en Hugging Face
