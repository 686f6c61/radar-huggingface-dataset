# ZoomieProject/Qwen3.8-27B-Zoomie-NVFP4

## Resumen

Qwen3.8-27B-Zoomie-NVFP4 es un pack de pesos cuantizados del modelo Qwen/Qwen3.8-27B (27 000 millones de parámetros, BF16) publicado por el proyecto ZoomieProject. No es un modelo nuevo: es una receta de cuantización NVFP4 (FP4 con escalas FP8 por bloque de 16 valores y escala global) aplicada sobre los pesos originales, empaquetada en un formato propietario denominado `model.zoomie` que solo puede servir el binario de Zoomie compilado para una familia de GPU concreta.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización agresiva a 4 bits con preservación de la torre de visión, algo poco habitual en el ecosistema de checkpoints NVFP4. Por otro, ilustra un patrón de distribución cerrado: el checkpoint no se carga con transformers, vLLM ni llama.cpp de forma directa, sino que exige compilar un binario específico a partir del pack y de los metadatos del checkpoint original.

El pack ocupa 19,84 GiB y requiere unos 23,8 GiB de VRAM estimada para inferencia, lo que lo sitúa en el rango de GPUs profesionales de un solo dispositivo (RTX PRO 6000 Blackwell) y de aceleradores de centro de datos (H100, H200). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, tag `qwen3_5`), con torre de visión y capas MTP no empaquetadas |
| Parametros totales | 27 000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4 pesos y activaciones, escala FP8 por cada 16 valores y escala global) en MLP salvo las 8 últimas capas; FP8 con escala por canal de salida en MLP de las 8 últimas capas, atención q/k/v/o, GDN in_proj_qkv/in_proj_z/out_proj y lm_head; FP8 por fila en embeddings; KV cache FP8 con escalas estáticas calibradas; BF16 en el resto de capas lineales y en la torre de visión |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.zoomie` (pack propietario de Zoomie, 19,84 GiB, SHA-256 `08d4a92dc1aaec9e97db1494cf1ca5133c2ef156df10382240f383fe4d2220a0`); no se distribuyen safetensors cargables directamente, aunque el repo usa el tag `safetensors` y `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen3 (tag interno `qwen3_5`), con atención estándar, capas MLP y una torre de visión que permite entrada multimodal de imágenes. El checkpoint incluye además capas MTP (multi-token prediction) que, según la model card, no se empaquetan en el pack de Zoomie. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: esos datos corresponden al modelo base y no se reproducen en esta ficha.

La innovación técnica de esta publicación es la receta de cuantización mixta. Los MLP usan NVFP4 en todas las capas excepto las 8 últimas, que se mantienen en FP8 con escala por canal de salida; la atención y las proyecciones GDN van en FP8; los embeddings en FP8 por fila; la KV cache en FP8 con escalas estáticas calibradas; y la torre de visión se preserva en BF16. El proceso se realizó con llmcompressor 0.15.0, compressed-tensors 0.20.1, transformers 5.20.2 y accelerate 1.16.0. En GPUs `sm90a` (H100/H200), que carecen de aritmética FP4 nativa, las capas NVFP4 se ejecutan con activaciones BF16 (pesos de 4 bits), igual que hace vLLM con NVFP4 en ese hardware.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imágenes: la torre de visión se conserva en BF16, por lo que el modelo mantiene entrada multimodal.
- Salidas estructuradas: la model card reporta 4 de 4 pruebas superadas en `sm120f` y 4 de 4 en `sm90a` para esquemas JSON, tool calls obligatorias y gramáticas de guidance.
- Tool calling y function calling: validado explícitamente en las pruebas de salidas estructuradas.
- Razonamiento multi-paso y uso como agente: no se documenta de forma específica en la información disponible, pero es coherente con las capacidades del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no se menciona en la model card de este pack.

## Casos de uso

- Servicio de inferencia multimodal en producción sobre RTX PRO 6000 Blackwell: el pack está compilado para `sm120f` y ocupa unos 23,8 GiB, por lo que un solo dispositivo puede servir texto e imagen con KV cache FP8 y hasta 256 secuencias concurrentes (configuración de ejemplo del `build.toml`).
- Despliegue en clústeres H100/H200: la variante `sm90a` permite reutilizar aceleradores existentes sin FP4 nativo, ejecutando los pesos de 4 bits con activaciones BF16 y manteniendo la fidelidad reportada (top-1 del 96,95 % en texto y 97,64 % en imagen frente a la referencia BF16).
- Extracción estructurada de datos a partir de documentos e imágenes: la combinación de torre de visión en BF16 y salidas estructuradas validadas permite generar JSON con esquema fijo desde capturas, formularios o facturas.
- Agentes con tool calling: las pruebas de tool calls obligatorias superadas indican que el modelo puede integrarse en pipelines donde la respuesta debe ser una llamada a función con argumentos válidos.
- Asistencia conversacional de contexto largo: aunque la longitud de contexto no se detalla en esta ficha, el modelo base Qwen3.8-27B está pensado para conversaciones multi-turno; el pack conserva esa ventana con KV cache FP8 para reducir memoria.
- Evaluación de recetas de cuantización: el pack y sus informes en `ZoomieProject/zoomie-check` sirven como referencia reproducible para medir el impacto de NVFP4 frente a BF16 en tareas de texto e imagen.
- Prototipado de serving propietario: útil para equipos que quieran evaluar el runtime Zoomie frente a vLLM con el mismo checkpoint cuantizado, ya que la model card publica comparativas directas entre ambos.

## Benchmarks y rendimiento

La model card reporta pruebas de fidelidad de la cuantización (no benchmarks de tareas como MMLU o HumanEval). Se comparan las salidas del pack servido por Zoomie frente a dos referencias servidas por vLLM 0.32.1rc1.dev438: la misma copia cuantizada cargada por vLLM y el original BF16. La métrica top-1 es la fracción de posiciones donde coincide el token más probable; la KL media se mide en nats sobre el top-20 de la referencia más un bucket de cola.

| Familia | GPU | Prompts | Top-1 (mismos pesos) | KL media (mismos pesos) | Top-1 (BF16) | KL media (BF16) | Resultado |
|---|---|---|---|---|---|---|---|
| `sm120f` | RTX PRO 6000 Blackwell Server Edition, 188 SMs | texto | 96,55 % | 0,0190 | 95,98 % | 0,0254 | pass |
| `sm120f` | RTX PRO 6000 Blackwell Server Edition, 188 SMs | imagen | 95,77 % | 0,0218 | 96,09 % | 0,0245 | pass |
| `sm90a` | H100 80GB HBM3, 132 SMs | texto | 96,95 % | 0,0125 | 97,07 % | 0,0148 | pass |
| `sm90a` | H100 80GB HBM3, 132 SMs | imagen | 97,64 % | 0,0156 | 97,31 % | 0,0156 | pass |

Brecha de cuantización (vLLM sirviendo este checkpoint frente a vLLM sirviendo el original BF16):

| Prompts | Top-1 | KL media |
|---|---|---|
| texto | 95,98 % | 0,0247 |
| imagen | 96,83 % | 0,0241 |

Salidas estructuradas: 4 de 4 superadas en `sm120f` y 4 de 4 en `sm90a`. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 23,8 GiB (19,84 GiB del pack más unos 4 GiB para contexto CUDA, buffers de trabajo y KV cache mínima).
- GPUs soportadas: familia `sm120f` (RTX PRO 6000 Blackwell) y familia `sm90a` (H100, H200). El binario se compila para una familia y funciona en cualquier GPU de ella.
- En `sm90a` no hay aritmética FP4 nativa: las capas NVFP4 se ejecutan con activaciones BF16 (pesos de 4 bits), como hace vLLM.
- GPU de consumo: no se documenta soporte para RTX 4090 ni otras GPUs consumer; las familias listadas son profesionales y de centro de datos.
- Despliegue: exclusivamente mediante el runtime Zoomie. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este pack; vLLM solo se usa como referencia de comparación con el checkpoint compressed-tensors original.
- Compilación: `zoomie build` desde un host Linux x86_64 con CUDA toolkit, sin necesidad de GPU; descarga el pack y los metadatos del checkpoint, verifica el SHA-256 y genera el binario.
- Latencia y throughput: no disponibles en la información proporcionada. La configuración de ejemplo fija `max_seqs = 256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Zoomie-NVFP4 | 27 000 M | No disponible | NVFP4/FP8 mixta, KV cache FP8 | Apache-2.0 | Zoomie (binario por familia de GPU) | Pack `model.zoomie` en HF |
| Qwen/Qwen3.8-27B (BF16) | 27 000 M | No disponible | BF16 | Apache-2.0 | transformers, vLLM, TGI | Pesos safetensors en HF |
| Checkpoint compressed-tensors NVFP4 de referencia | 27 000 M | No disponible | NVFP4/FP8 mixta | Apache-2.0 | vLLM | Referencia usada en las pruebas de Zoomie |

La comparativa se limita al mismo modelo base en distintas formas de empaquetado, ya que no se dispone de datos de benchmarks de tareas para comparar con alternativas de otros fabricantes. La diferencia práctica entre las tres filas es el runtime y el formato: el pack de Zoomie exige compilar un binario y no es portable a otros servidores, mientras que el BF16 y el compressed-tensors estándar se cargan con herramientas convencionales.

## Limitaciones y advertencias

- Formato cerrado: el pack `model.zoomie` solo lo acepta un binario Zoomie compilado para una familia de GPU concreta (`sm120f` o `sm90a`). No es cargable con transformers, vLLM, llama.cpp ni Ollama.
- Portabilidad limitada: un binario construido para `sm120f` no funciona en `sm90a` y viceversa; hay que recompilar por familia.
- Sin capas MTP: el pack no incluye las capas de multi-token prediction del checkpoint original, por lo que no se puede usar decodificación especulativa basada en MTP con este artefacto.
- Embeddings cuantizados a FP8 por fila: vLLM no puede ejecutar esa cuantización, según la model card, lo que obliga a la referencia de mismos pesos a mantener embeddings BF16 dequantizados. Esto complica la comparación directa con otros runtimes.
- Idiomas soportados no documentados en esta ficha: la model card del pack no los enumera; conviene consultar la del modelo base.
- Contexto no documentado: la longitud de contexto no aparece en la información proporcionada, lo que impide planificar despliegues con ventanas largas sin verificar el modelo base.
- Riesgo de alucinación y sesgos: no se documentan en la model card del pack; son los heredados del modelo base Qwen3.8-27B y deben evaluarse por caso de uso.
- Madurez: el proyecto declara versión v0.1.0 y las pruebas se midieron en un commit de desarrollo concreto (`bd1f4e7d`); los resultados pueden variar en versiones posteriores del runtime.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones del runtime Zoomie (no detalladas en la información disponible) deben verificarse por separado antes de producción.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.8-27B-Zoomie-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de Zoomie: https://github.com/dillon-blake/Zoomie
- Documentación de compilación: https://github.com/dillon-blake/Zoomie/blob/main/docs/build.md
- Informes de verificación (dataset): https://huggingface.co/datasets/ZoomieProject/zoomie-check
- Informe `sm120f`, texto e imagen: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.8-27B/nvfp4/sm120f/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Informe `sm90a`, texto e imagen: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.8-27B/nvfp4/sm90a/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
