# Userk21/llama.cpp_voidder

## Resumen

`Userk21/llama.cpp_voidder` es un repositorio de Hugging Face de 1,0 GB publicado por el usuario Userk21 el 23 de diciembre de 2026. Aunque se presenta como un espacio de modelo, su contenido real es una copia personalizada de `llama.cpp` (la librería de inferencia en C/C++ de ggml-org) junto con una unica referencia a un artefacto GGUF llamado `VӨIDDΣЯ_MXFP4_MOE_gemma-4-26B-A4B-it_Unlocked_imatrix.gguf`. Es decir, no es un modelo entrenado por el autor, sino un fork o empaquetado de herramientas de inferencia y una configuración de ejecución para un modelo cuantizado tipo MoE de 26B de parámetros totales y 4B activos, aparentemente derivado de la familia Gemma 4.

El interés del repositorio es practico: documenta comandos de construcción offline con Vulkan, LTO y una UI web, y comandos recomendados de `llama-server` optimizados para hardware modesto (Ryzen 5 5625U con gráfica integrada Vega 7 RADV UMA y 15 GiB de RAM compartida). También expone opciones experimentales del fork como `--lazy-mode`, `--agent`, `--tools all`, `--reasoning on`, `--kv-unified` y `--webui-mcp-proxy`.

No hay información sobre entrenamiento, datos, benchmarks, licencia ni idiomas del modelo subyacente. Cualquier evaluación de calidad debe hacerse sobre el modelo Gemma original y no sobre este repositorio, que es esencialmente una receta de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la referencia GGUF sugiere MoE; el contenido del repo es `llama.cpp`) |
| Parametros totales | No disponible (la cadena del archivo sugiere 26B) |
| Parametros activos | No disponible (la cadena del archivo sugiere A4B, ~4B activos) |
| Longitud de contexto | No disponible en el modelo; los comandos de ejemplo usan `-c 8192` y `-c 70000` |
| Tipos de cuantizacion | No disponible de forma oficial; el nombre del GGUF menciona `MXFP4`, `MOE`, `Unlocked` e `imatrix` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (referenciado en los comandos, no incluido de forma verificable en el repo) |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre la arquitectura del modelo ni sobre su entrenamiento. El único indicio es el nombre del archivo GGUF referenciado, que sugiere un modelo MoE (mezcla de expertos) con etiquetas `MXFP4`, `Unlocked` e `imatrix`, y una denominación `gemma-4-26B-A4B-it`. No se documentan número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones de atención o decodificación.

La parte técnica realmente documentada corresponde al runtime: un fork de `llama.cpp` con opciones adicionales de servidor (`--lazy-mode`, `--agent`, `--tools all`, `--reasoning on`, `--kv-unified`, `--webui-mcp-proxy`) y una compilación recomendada con `-DGGML_VULKAN=ON`, `-DGGML_LTO=ON`, `-DGGML_NATIVE=ON` y `-DGGML_VULKAN_OPTIMIZE=ON`. Se mencionan rutas de atención optimizadas para GCN5 (Flash Attention en Vega) y un tile `128x128` con `prefer_f16_b` para mejorar el prefill en gráficas integradas.

## Capacidades

- Generación de texto y razonamiento: el comando de ejemplo activa `--reasoning on`, lo que implica soporte de un modo de razonamiento (etiquetas think) en el runtime.
- Codigo y matemáticas: capacidad esperable por la familia Gemma, pero no documentada en este repositorio.
- Tool calling / function calling: el runtime expone `--tools all` y `--agent`, orientados a uso con herramientas.
- Agentes y razonamiento multi-paso: `--agent` y `--webui-mcp-proxy` apuntan a flujos de agente y proxy MCP.
- Multilingue: no disponible.
- Visión, audio o multimodal: no disponible en la información del repo (aunque el fork menciona un subsistema multimodal y TTS en su documentación general).
- Servidor compatible con API OpenAI: si, vía `llama-server` y `llama serve`.
- Web UI integrada: si, vía `LLAMA_BUILD_UI=ON` y `llama cli`.

## Casos de uso

- Despliegue local en portátil con gráfica integrada: el repositorio incluye comandos probados para Ryzen 5 5625U con Vega 7 y 15 GiB de UMA, con KV-cache en `q8_0`, `-fa on` y `-np 1`, lo que permite ejecutar un MoE de ~26B en hardware de consumo.
- Servidor local compatible con OpenAI: `llama-server --host 127.0.0.1 --port 9931` expone una API que se puede consumir desde clientes existentes sin cambiar el código.
- Agentes con herramientas en local: las banderas `--agent` y `--tools all`, junto con `--webui-mcp-proxy`, permiten montar un agente con acceso a herramientas MCP desde una única máquina.
- Flujos con razonamiento extendido: `--reasoning on` habilita un modo de razonamiento (etiquetas think) útil para tareas de análisis, planificación y depuración.
- Prototipado de cuantizaciones: el nombre del GGUF (`MXFP4`, `imatrix`, `Unlocked`) sugiere que el repo sirve para probar variantes de cuantización con pesos desbloqueados o recién publicados antes de adoptarlos en producción.
- Experimentación con backend Vulkan: las flags de compilación y ejecución permiten medir el impacto de LTO, `GGML_VULKAN_OPTIMIZE`, `GGML_NATIVE` y ajustes de `-b`/`-ub` en throughput de prefill.
- Automatización CI con servidor headless: la opción `LLAMA_BUILD_UI=OFF` permite compilar un binario sin UI para pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tampoco se aportan medidas de throughput o latencia concretas más allá de recomendaciones de parámetros (`-b 2048 -ub 512/1024`, `-t 6 -tb 6`).

## Requisitos de hardware

- VRAM/RAM: no disponible de forma oficial. Los comandos de ejemplo asumen 15 GiB de RAM compartida en un sistema UMA (Vega 7) y KV-cache en `q8_0` para reducir el consumo a la mitad.
- GPU recomendadas: no hay lista oficial; el ejemplo usa una iGPU AMD Vega 7 con Vulkan RADV. Con un MoE de ~26B en MXFP4, sería razonable esperar buen encaje en GPUs con 12–16 GB de VRAM dedicada, aunque no hay dato publicado.
- Consumer GPU: sí en el ejemplo documentado (Vega 7, 15 GiB UMA). No se confirman oficialmente otros modelos.
- Opciones de despliegue: `llama-server`, `llama cli`, `llama serve`, Docker, binarios precompilados; el fork añade flags propietarias (`--lazy-mode`, `--agent`, `--tools`, `--reasoning`, `--kv-unified`, `--webui-mcp-proxy`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables, y el repositorio se trata principalmente como un fork de `llama.cpp`, por lo que la comparación relevante sería con el `llama.cpp` upstream y no con otros LLMs.

## Limitaciones y advertencias

- El repositorio no es un modelo: es una copia del runtime con una referencia a un GGUF que no se distribuye de forma verificable en el propio repo. No debe evaluarse como si fuera el modelo.
- Propiedad y licencia del modelo subyacente no disponibles; los términos de uso de la familia Gemma (si procede) deben consultarse por separado.
- No hay información sobre sesgos, idiomas o riesgos de alucinación del modelo referenciado.
- Flags como `--tools all`, `--agent` y `--reasoning on` son extensiones no estándar del fork; su comportamiento no está documentado más allá de los comandos de ejemplo y podrían cambiar sin aviso.
- Los comandos de ejemplo usan rutas absolutas de la máquina del autor (`/home/userk21/...`) y parámetros ajustados a hardware específico; no son una configuración universal.
- En sistemas UMA con 15 GiB, ejecutar contexto largo (`-c 70000`) puede agotar la RAM pese al KV en `q8_0`; el propio README sugiere reducir a `-c 8192` y `-np 1`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Userk21/llama.cpp_voidder
- `llama.cpp` upstream: https://github.com/ggml-org/llama.cpp
- Página de instalación de `llama`: https://llama.app
- Releases de `llama.cpp`: https://github.com/ggml-org/llama.cpp/releases
- Documentación de Docker: https://github.com/ggml-org/llama.cpp/blob/master/docs/docker.md
- Guía de compilación: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- Wiki de trucos GGML: https://github.com/ggml-org/llama.cpp/wiki/GGML-Tips-&-Tricks
