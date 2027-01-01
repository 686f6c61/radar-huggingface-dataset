# tahadhiab/README

## Resumen

`tahadhiab/README` no es un modelo de lenguaje, sino el repositorio de perfil y catálogo del autor Taha Mohammed Mohammed Saleh Dhiab (`tahadhiab`), estudiante de ingeniería informática e ingeniero de IA centrado en LLMs, ajuste fino (GRPO/RLVR, QLoRA, DPO, GGUF), VLMs para documentos en árabe, evaluación de agentes con MCP y visión en dispositivos de borde. El repositorio actúa como índice de su colección de modelos, conjuntos de datos y espacios de demostración publicados en Hugging Face.

El contenido es fundamentalmente documental: enumera 12 modelos, 4 datasets y 7 Spaces, con cifras agregadas de descargas (8.597 o más en total: 7.424 en modelos y 1.173 en datasets, según el autor a enero de 2027). Entre los artefactos destacados figuran `aradegdoc-vlm-gguf` (VLM de documentos en GGUF derivado de Qwen3.5-2B), `ara-reason-qwen3-1.7b-grpo` (razonamiento matemático en árabe sobre Qwen3-1.7B), `hasm-decision-mobile` / `hasm-decision-core` (modelos de decisión en ONNX) y adaptadores LoRA de llamada a funciones y DPO sobre Llama-3.2-3B.

Es relevante como punto de entrada para localizar artefactos de IA en árabe y de borde, no como un modelo desplegable. No se declara arquitectura, tamaño ni contexto propios porque el repositorio no contiene pesos de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de perfil y catálogo (no es un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el catálogo referencia cuantizaciones GGUF Q4_K_M y Q8_0, y ONNX FP32, en otros repositorios) |
| Idiomas soportados | No disponibles (los modelos referenciados trabajan con árabe e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: el repositorio no publica pesos; los artefactos referenciados usan GGUF, safetensors, ONNX, TFLite y NCNN |

## Arquitectura y entrenamiento

No existe arquitectura de modelo en este repositorio: se trata de un README con metadatos YAML (`license: apache-2.0`) y tablas de enlaces a colecciones, modelos, datasets y Spaces. Por tanto, no hay datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO aplicables a este identificador.

Las innovaciones técnicas que el autor describe pertenecen a otros repositorios de su catálogo: ajuste con GRPO con compuerta por idioma ("Language-Gated GRPO"), calibración de abstención en VLMs de documentos, QLoRA sobre Llama-3.2-3B para llamada a funciones y alineamiento DPO con UltraFeedback, y despliegue en borde con NCNN, TFLite y ONNX. Ninguna de esas técnicas se aplica ni se documenta en `tahadhiab/README`.

## Capacidades

- No ofrece capacidades de inferencia: no genera texto, código ni imágenes.
- Funciona como índice navegable de modelos, datasets y demos del autor.
- Enlaza 12 modelos, 4 datasets y 7 Spaces activos.
- Documenta cifras de descargas agregadas (8.597 o más; 7.424 en modelos y 1.173 en datasets, a enero de 2027).
- Incluye enlaces cruzados a GitHub (dos cuentas), LinkedIn y Kaggle del autor.
- Los modelos referenciados cubren razonamiento matemático en árabe, extracción JSON de documentos degradados, decisión calibrada, llamada a funciones, DPO y visión de borde (detección, segmentación, pose, clasificación, OBB).
- No dispone de soporte de tool calling, agentes, modo de razonamiento ni capacidades multimodales propias.

## Casos de uso

- Descubrimiento de modelos en árabe: usar el catálogo para localizar rápidamente artefactos de razonamiento matemático (`ara-reason-qwen3-1.7b-grpo`) o de extracción documental (`aradegdoc-vlm-gguf`) sin recorrer la búsqueda de Hugging Face.
- Evaluación de cuantizaciones para borde: el repositorio sirve de punto de partida para comparar opciones GGUF (`Q4_K_M`, `Q8_0`) y ONNX/TFLite/NCNN antes de elegir un despliegue en móvil.
- Selección de datasets de evaluación: enlaza `aradegdoc-bench`, `mcp-eval-results`, `aravision-harddoc-synth-2.4k` y `hasm-decision-eval-ar` para reproducir evaluaciones de documentos árabes degradados y agentes MCP.
- Probar demostraciones sin infraestructura: los 7 Spaces permiten validar extracción de documentos, razonamiento matemático en árabe y tableros de evaluación MCP desde el navegador.
- Integración de llamada a funciones: el adaptador `llama-3.2-3b-sft-function-calling-qlora` (que el autor reporta con 97,0 % de coincidencia exacta de argumentos frente a 0 % en 300 ejemplos retenidos) es candidato para pipelines de agentes con herramientas.
- Visión de borde en movilidad: los paquetes NCNN FP16 y TFLite FP16/INT8 (`yolo11-ncnn-mobile-suite`, `velopath-road-damage-yolo11`, `aravision-yolo11n-doc-seg-ncnn`) permiten segmentación de documentos y detección de daños en carretera en dispositivos sin GPU.
- Seguimiento del trabajo del autor: los enlaces a GitHub, LinkedIn y Kaggle facilitan contactar o revisar metodología y código de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. Las métricas que aparecen en la model card corresponden a otros artefactos del catálogo y se listan a continuación como referencia de lo que el autor reporta, no como resultados de `tahadhiab/README`:

| Artefacto referenciado | Métrica reportada por el autor |
|---|---|
| `ara-reason-qwen3-1.7b-grpo` | 53,06 % de precisión matemática (solo GRPO); 98,61 % de pureza en árabe (SFT+GRPO); GGUF de 1,11 GB |
| `llama-3.2-3b-sft-function-calling-qlora` | Coincidencia exacta de argumentos: 0 % a 97,0 % en 300 ejemplos retenidos |
| `aravision-yolo11n-doc-seg-ncnn` | `mAP50-M` de 0,9901 en prueba real; IoU medio de cuadriláteros 0,9654; entrada 320x320 |
| `aradegdoc-vlm-gguf` | 4.809 o más descargas (dato de popularidad, no de calidad) |

## Requisitos de hardware

- `tahadhiab/README` no requiere hardware: es un repositorio de texto y metadatos, sin pesos ni grafo de cómputo.
- VRAM para inferencia: no aplica a este repositorio; no disponible para el propio identificador.
- GPU recomendadas: no aplica; no disponible.
- Cabe en GPU de consumo: no aplica (no hay modelo).
- Opciones de despliegue: no aplica; no se puede servir con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Referencia del catálogo para dimensionar otros artefactos: los modelos citados van desde Qwen3-1.7B y Qwen3.5-2B (con GGUF de 1,11 GB en el caso de 1.7B) hasta Llama-3.2-3B y detectores YOLO11n en FP16/INT8 para móvil; los requisitos concretos de cada uno no están disponibles en esta información.

## Comparativa con modelos similares

| Aspecto | `tahadhiab/README` | Modelo de lenguaje típico (p. ej. Qwen3-1.7B) | Repositorio de perfil estándar de Hugging Face |
|---|---|---|---|
| Tipo de artefacto | Catálogo y perfil de autor | Pesos y model card | Tarjeta de perfil |
| Parámetros | No aplica | 1.700 millones (referencia del catálogo) | No aplica |
| Contexto | No disponible | No disponible en esta información | No aplica |
| Rendimiento | No disponible (agrega métricas de terceros) | No disponible | No disponible |
| Licencia | Apache 2.0 | Según el modelo referenciado | Variable |
| Disponibilidad | 0 descargas, 0 likes a la fecha de consulta | Según el repositorio referenciado | Pública |

## Limitaciones y advertencias

- No es un modelo: cualquier intento de cargarlo con `transformers`, `llama.cpp` u Ollama fallará porque no contiene pesos ni configuración de arquitectura.
- Las cifras de descargas y métricas proceden del propio autor y no se han verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, pese a las cifras agregadas que se citan para todo el perfil.
- La licencia Apache 2.0 se aplica a este README; cada modelo, dataset o Space enlazado puede tener su propia licencia y condiciones, que deben revisarse por separado.
- Los campos de idioma del repositorio figuran como no disponibles; las afirmaciones sobre soporte de árabe e inglés corresponden a los artefactos referenciados.
- Riesgo de alucinación: no aplica al propio repositorio, pero sí a los modelos del catálogo, que no se han evaluado aquí.
- La fecha de creación (26 de diciembre de 2026) y la de actualización (1 de enero de 2027) indican un repositorio muy reciente, con posible inestabilidad en los enlaces referenciados.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/README
- Colección "Arabic LLMs & Document VLMs (GRPO · GGUF · Benchmarks)": https://huggingface.co/collections/tahadhiab/arabic-llms-and-document-vlms-grpo-gguf-benchmarks-6b2614b8a20210a27c5e6308
- Colección "On-Device Edge AI & Applied Systems": https://huggingface.co/collections/tahadhiab/on-device-edge-ai-and-applied-systems-6b261589cce66ea665ec38bf
- Modelo `tahadhiab/aradegdoc-vlm-gguf`: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Modelo `tahadhiab/ara-reason-qwen3-1.7b-grpo`: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Modelo `tahadhiab/aradegdoc-vlm`: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Modelo `tahadhiab/hasm-decision-mobile`: https://huggingface.co/tahadhiab/hasm-decision-mobile
- Modelo `tahadhiab/hasm-decision-core`: https://huggingface.co/tahadhiab/hasm-decision-core
- Modelo `tahadhiab/llama-3.2-3b-sft-function-calling-qlora`: https://huggingface.co/tahadhiab/llama-3.2-3b-sft-function-calling-qlora
- Modelo `tahadhiab/llama-3.2-3b-dpo-ultrafeedback-qlora`: https://huggingface.co/tahadhiab/llama-3.2-3b-dpo-ultrafeedback-qlora
- Modelo `tahadhiab/velopath-road-damage-yolo11`: https://huggingface.co/tahadhiab/velopath-road-damage-yolo11
- Modelo `tahadhiab/yolo11-ncnn-mobile-suite`: https://huggingface.co/tahadhiab/yolo11-ncnn-mobile-suite
- Modelo `tahadhiab/aravision-yolo11n-doc-seg-ncnn`: https://huggingface.co/tahadhiab/aravision-yolo11n-doc-seg-ncnn
- Modelo `tahadhiab/shelf-pulse-ai`: https://huggingface.co/tahadhiab/shelf-pulse-ai
- Dataset `tahadhiab/aradegdoc-bench`: https://huggingface.co/datasets/tahadhiab/aradegdoc-bench
- Dataset `tahadhiab/mcp-eval-results`: https://huggingface.co/datasets/tahadhiab/mcp-eval-results
- Dataset `tahadhiab/aravision-harddoc-synth-2.4k`: https://huggingface.co/datasets/tahadhiab/aravision-harddoc-synth-2.4k
- Dataset `tahadhiab/hasm-decision-eval-ar`: https://huggingface.co/datasets/tahadhiab/hasm-decision-eval-ar
- Space `aradegdoc-demo`: https://huggingface.co/spaces/tahadhiab/aradegdoc-demo
- Space `ara-reason-qwen3-1.7b-demo`: https://huggingface.co/spaces/tahadhiab/ara-reason-qwen3-1.7b-demo
- Space `mcp-eval-leaderboard`: https://huggingface.co/spaces/tahadhiab/mcp-eval-leaderboard
- Space `hasm-decision-studio`: https://huggingface.co/spaces/tahadhiab/hasm-decision-studio
- Space `yemen-market-price-intelligence`: https://huggingface.co/spaces/tahadhiab/yemen-market-price-intelligence
- Space `gen-pulse-web`: https://huggingface.co/spaces/tahadhiab/gen-pulse-web
- Space `vision-pulse-web`: https://huggingface.co/spaces/tahadhiab/vision-pulse-web
- GitHub (IA): https://github.com/tahadeab-ai
- GitHub (portfolio): https://github.com/tahadeab
- LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Kaggle: https://www.kaggle.com/tahadhiab
