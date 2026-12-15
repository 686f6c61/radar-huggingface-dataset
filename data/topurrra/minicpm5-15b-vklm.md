# Topurrra/MiniCPM5-15B-VKLM

## Resumen

MiniCPM5-15B-VKLM es una conversión pre-empaquetada del modelo MoE openbmb/MiniCPM5-15B-A2.5B al formato `.vklm`, creada por el usuario Topurrra para su motor de inferencia vkllm (un binario C11 + Vulkan de unos 1,3 MB, sin dependencias, que funciona sobre GPU NVIDIA, AMD, Intel y CPU). El modelo tiene 15.000 millones de parámetros totales pero solo 2,5B activos por token gracias a su arquitectura de mezcla de expertos, lo que permite ejecutarlo en equipos con 16 GB de RAM.

La relevancia de esta ficha radica en que demuestra un caso práctico de inferencia local de un MoE de 15B en hardware de consumo (RTX 4060 de 8 GB), con cuantización Q4 en expertos enrutados y pesos densos a 8 bits. El formato `.vklm` y su motor vkllm son específicos de este proyecto y no son compatibles con vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 28 capas, capa 0 densa, 160 expertos enrutados por capa, router sigmoide con sesgo de puntuación y factor de escalado, experto compartido sin compuerta, sin q/k norm, atención completa en todas las capas |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible (el motor soporta caché KV con niveles f16/q8/q4) |
| Tipos de cuantizacion | Q4 en expertos enrutados + 8-bit en pesos densos (configuración por defecto de `tools/convert.py`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vklm` (9,2 GB, archivo único `MiniCPM5-15B.vklm`), requiere `config.json` adjunto |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 28 capas, donde solo la capa 0 es densa. Cada capa contiene 160 expertos enrutados, un router con activación sigmoide, sesgo de puntuación y factor de escalado, además de un experto compartido sin compuerta. No emplea q/k norm y mantiene atención completa en todas las capas (no hay atención lineal ni ventana deslizante). No incluye capa draft, por lo que la decodificación especulativa tipo MTP no está disponible en esta conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La conversión a `.vklm` se realizó con `tools/convert.py` de vkllm usando Q4 para expertos y 8 bits para pesos densos.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) compatible con el estilo de Qwen3.5; se puede desactivar con `--effort off`.
- Soporte de tool calling y MCP: no disponible en esta versión (la model card indica explícitamente "no MCP tools yet").
- Capacidades de visión: no disponibles (la model card indica "no pictures").
- Capacidades de agentes y razonamiento multi-paso: no documentadas de forma específica.
- Capacidades multilingües: no disponibles.
- Inferencia local en GPU y CPU mediante Vulkan, con caché de expertos calientes.

## Casos de uso

- Inferencia local en portátil o sobremesa con GPU de consumo: el modelo cabe en una RTX 4060 de 8 GB usando unos 5 GB de VRAM (1,5 GB de parte densa + 3,5 GB de caché de expertos calientes), lo que permite ejecutar un MoE de 15B sin servidor dedicado.
- Asistentes de texto en entornos sin conexión: al ser un binario C11 + Vulkan de 1,3 MB sin dependencias, se puede distribuir junto con el archivo `.vklm` en equipos Windows o Linux sin stack de Python ni CUDA.
- Prototipado de aplicaciones con razonamiento: el modo thinking permite activar o desactivar el razonamiento según la tarea, útil para comparar latencia frente a calidad en un mismo pipeline.
- Evaluación de cuantizaciones y caché KV: el motor expone `--gpu-check` y niveles de caché KV (f16/q8/q4), lo que permite medir el impacto de la cuantización en la calidad de la salida antes de fijar una configuración de producción.
- Despliegue en CPU pura: con 34–36 tok/s en un i9-14900KF y 15,5 tok/s en un portátil de 4 núcleos, es viable para aplicaciones de baja concurrencia donde no hay GPU disponible.
- Experimentación con arquitecturas MoE: la estructura de 160 expertos por capa y router sigmoide con sesgo permite estudiar el comportamiento de enrutamiento y la tasa de acierto de caché (58% inicial, 67–71% posterior) en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de inferencia, medidos en un equipo con NVIDIA RTX 4060 8 GB, i9-14900KF, 64 GB DDR5 y NVMe:

| Metrica | Valor |
|---|---|
| Decode en GPU | 36–42 tok/s |
| Decode en CPU (i9-14900KF) | 34–36 tok/s |
| Decode en CPU portátil 4 núcleos | 15,5 tok/s |
| Prefill (16+ tokens, Vulkan Tensor Cores) | 180–212 tok/s |
| Prefill en CPU | 140–163 tok/s |
| VRAM usada | ~5,0 GB (1,5 GB denso + 3,5 GB caché de expertos) |
| Tasa de acierto de caché de expertos | 58% tras la primera respuesta; 67–71% después |
| `--gpu-check` con KV f16 / q8 / q4 | 0,102 / 0,109 / 0,286 (preferir q8; q4 amplifica diferencias ~3x) |

## Requisitos de hardware

- VRAM estimada: ~5,0 GB en GPU (1,5 GB de pesos densos de las 28 capas + 3,5 GB de caché de expertos calientes) según la medición del autor.
- RAM estimada: ~16 GB para cargar el archivo `.vklm` de 9,2 GB y operar.
- GPU recomendadas: el autor reporta funcionamiento en RTX 4060 8 GB; el motor vkllm soporta NVIDIA, AMD e Intel mediante Vulkan, pero no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 4060 8 GB con ~5 GB de VRAM.
- Opciones de despliegue: exclusivamente vkllm v1.4.0+ (binario `vkllm.exe` en Windows o compilado con `make` en Linux); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode 36–42 tok/s en GPU y 34–36 tok/s en CPU de escritorio; prefill 180–212 tok/s en GPU y 140–163 tok/s en CPU. La primera respuesta es más lenta mientras se lee el archivo desde SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| MiniCPM5-15B-VKLM (esta ficha) | 15B totales / 2,5B activos | no disponible | `.vklm` (9,2 GB, Q4 + 8-bit) | Apache-2.0 | vkllm (Vulkan, C11) |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | safetensors (formato original) | Apache-2.0 | ecosistema estándar (no detallado) |
| Alternativas de 15B MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base openbmb/MiniCPM5-15B-A2.5B, del que esta ficha es una conversión de formato y cuantización. No se dispone de datos de benchmarks para comparar el rendimiento de calidad frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- La conversión es específica del motor vkllm; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI sin reconvertir el modelo.
- El archivo `.vklm` debe descargarse junto con `config.json`; descargar solo el `.vklm` provoca un seguimiento incorrecto de la descarga según la model card.
- No hay soporte de visión ni de herramientas MCP en esta versión.
- No hay capa draft, por lo que la decodificación especulativa MTP no está disponible.
- La cuantización Q4 en expertos enrutados y 8-bit en pesos densos puede degradar la calidad respecto al modelo base en tareas sensibles; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- La caché KV en q4 amplifica las diferencias ~3x en este modelo; la model card recomienda usar q8.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este modelo.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución al modelo base openbmb/MiniCPM5-15B-A2.5B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-15; se trata de una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Topurrra/MiniCPM5-15B-VKLM
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Motor vkllm: https://github.com/topurrra/vkllm
