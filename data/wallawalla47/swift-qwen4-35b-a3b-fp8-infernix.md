# wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix

## Resumen

Swift-Qwen4-35B-A3B-FP8-Infernix es un artefacto de inferencia empaquetado por el usuario wallawalla47 para el motor Infernix, un motor C++/CUDA orientado a ejecutar modelos MoE grandes en una única GPU de consumo. El artefacto deriva del fine-tune Swift-Qwen4-35B-A3B de ukisai, a su vez basado en Qwen4-35B-A3B de Qwen, y se distribuye en cuantización FP8 con los expertos enrutados fuera de la VRAM (offload a RAM o SSD detrás de una caché de expertos en GPU).

El modelo es un MoE multimodal (image-text-to-text) de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, según la convención de nomenclatura A3B. La conversión es bit-exacta para el modelo principal y la torre de visión: los pesos se almacenan sin modificar y solo los drafters se recuantizan. Incluye además un drafter MTP, el drafter DFlash2 de RadixArk, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas.

Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de hasta 32.768 tokens en una RTX 5090 de 32 GB, algo que no sería posible manteniendo los 30 GiB de expertos FP8 residentes en la tarjeta. La tabla de n-gramas PLE (160.003.584 filas) no está incluida en el repositorio y debe obtenerse de los volúmenes publicados de Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet y atención dispersa), hyper-connections, PLE con tabla de n-gramas y torre de visión |
| Parametros totales | ~35B (según nomenclatura 35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (verificado con `--max-context 32768`) |
| Tipos de cuantizacion | FP8 para el modelo principal; drafters recuantizados; cabezas en 2 bits; tabla n-gramas en FP8 o BF16-P12 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (dos ficheros: 32.000.000.000 y 8.110.240.000 bytes); tabla n-gramas en `.ngram` |
| Tamano del repo | 40,2 GB |
| Motor requerido | Infernix release windows-2026.12.11 (`main` en `3c059182d`) o posterior |
| Hardware objetivo | NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida que combina Gated DeltaNet (atención lineal) con atención dispersa, además de hyper-connections y per-layer embeddings (PLE) que consultan una tabla de n-gramas de 160.003.584 filas. El fine-tune Swift de ukisai se presenta como una variante "reasoning-efficient" que, según su model card, razona con notablemente menos tokens que el modelo base; el método y los benchmarks están en la tarjeta de ukisai.

La conversión realizada por wallawalla47 es bit-exacta: cada peso del modelo principal y de la torre de visión se almacena sin cambios, y solo los drafters (que proponen tokens para que el modelo los verifique) se recuantizan. Según la información disponible, los expertos enrutados, el router, los expertos compartidos, las hyper-connections y la torre de visión conservan los bytes de Qwen, mientras que las proyecciones de atención (Gated DeltaNet y atención dispersa) son los valores BF16 propios de Swift. El artefacto integra decodificación especulativa mediante un drafter MTP y el drafter DFlash2 de RadixArk, además de una cabeza de propuesta para `--lm-head-draft`. Los 30 GiB de expertos FP8 enrutados residen en RAM o SSD detrás de una caché de expertos en VRAM.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), optimizado para reducir el número de tokens de razonamiento respecto al base.
- Procesamiento multimodal image-text-to-text mediante torre de visión incluida en el artefacto.
- Generación de código y matemáticas (capacidades heredadas de Qwen4-35B-A3B; sin benchmarks específicos en la información disponible).
- Decodificación especulativa con drafter MTP y DFlash2 para acelerar la inferencia.
- Conversación multi-turno con contexto de hasta 32.768 tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Sidecar opcional de "refusal-cut" (`ablation/refusal-cut-v1-qwen4-35b-a3b/`) para modificar el comportamiento de rechazo.
- Adaptador de bucle Looped Qwen4-35B-A3B (Jason Titus, MIT) incluido en `loop-adapter/`.

## Casos de uso

- Asistente de razonamiento en estación de trabajo local: ejecutar un MoE de 35B con modo de pensamiento en una RTX 5090 gracias al offload de expertos a RAM, útil para desarrolladores que necesitan razonamiento de calidad sin depender de la nube.
- Análisis de documentos e imágenes: la torre de visión y el contexto de 32.768 tokens permiten procesar capturas, diagramas o páginas escaneadas junto con texto largo en una sola pasada.
- Generación y revisión de código en local: el modelo puede integrarse en flujos de edición asistida siempre que el pipeline admita el motor Infernix; no hay datos publicados sobre tool calling, por lo que la integración con CI/CD requeriría validación previa.
- Investigación sobre decodificación especulativa: el artefacto incluye drafter MTP y DFlash2, lo que lo convierte en un banco de pruebas para medir aceleración de inferencia en MoE con offload de expertos.
- Experimentación con cuantización y offload: útil para estudiar el equilibrio entre tamaño de caché de expertos en VRAM, latencia y throughput en GPUs de 32 GB.
- Evaluación de fine-tunes con razonamiento eficiente: comparar Swift frente a Qwen4-35B-A3B base en número de tokens de pensamiento y calidad de respuesta usando el mismo motor y volumen n-gramas.
- Despliegue con modificación de rechazos: el sidecar de refusal-cut permite estudiar cómo cambia el comportamiento del modelo al alterar la política de rechazo en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tarjeta de ukisai/Swift-Qwen4-35B-A3B-FP8 para el método y los benchmarks del fine-tune, y no incluye cifras propias de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM: los pesos densos, los drafters, la caché KV y la caché de expertos comparten la tarjeta; con `--max-context 32768` el artefacto está diseñado para caber en 32 GB de VRAM, dejando los 30 GiB de expertos FP8 enrutados en RAM o SSD.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB), única tarjeta probada y sobre la que se ha ajustado el motor.
- Otras GPU: no han sido probadas según la información disponible.
- Almacenamiento: se recomienda NVMe para el artefacto (40,2 GB) y para el volumen n-gramas (20,48 GB en FP8 o 34,49 GB en BF16-P12).
- RAM: debe alojar los expertos enrutados (30 GiB) si se opta por residencia en RAM en lugar de SSD.
- Despliegue: exclusivamente mediante el motor Infernix (release windows-2026.12.11 o posterior); no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FP8-Infernix | ~35B totales, ~3B activos | 32.768 | Apache 2.0 | `.infernix` / Infernix | Fine-tune Swift, offload de expertos, drafters MTP y DFlash2 |
| Qwen4-35B-A3B-FP8-Infernix | ~35B totales, ~3B activos | 32.768 | Apache 2.0 | `.infernix` / Infernix | Mismo recetario sobre el modelo base de Qwen; sin el fine-tune Swift |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors (BF16/FP8) | Modelo original de Qwen; requiere más VRAM sin offload |
| Swift-Qwen4-35B-A3B-FP8 (ukisai) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors FP8 | Checkpoint de origen del fine-tune; no empaquetado para Infernix |

## Limitaciones y advertencias

- El propio autor advierte que el artefacto, la receta de conversión, el motor y buena parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o no del todo preciso.
- Solo se ha probado en una RTX 5090; el comportamiento en otras GPU es desconocido.
- Requiere una versión concreta del motor Infernix (windows-2026.12.11 o posterior); no es utilizable con stacks estándar como vLLM, llama.cpp, Ollama o TGI.
- La tabla de n-gramas PLE no está en el repositorio y debe descargarse por separado (20,48 GB en FP8); sin ella el modelo no funciona.
- El artefacto está vinculado al volumen FP8 de Qwen; los otros volúmenes publicados se midieron solo sobre los artefactos del modelo base.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; se heredan los del modelo base Qwen4-35B-A3B y del fine-tune Swift.
- Idiomas soportados: no disponible, por lo que no se puede garantizar cobertura multilingüe.
- Soporte de tool calling y agentes: no disponible; no debe asumirse en producción sin validación.
- La licencia Apache 2.0 permite uso comercial, pero el sidecar de refusal-cut y el adaptador de bucle tienen procedencias y licencias propias (MIT para el adaptador de Jason Titus) que conviene revisar.
- El tamaño del repositorio (40,2 GB) más el volumen n-gramas exige espacio en disco NVMe y planificación de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint FP8 de ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto hermano (modelo base empaquetado): https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Volumen n-gramas FP8 de Qwen: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- Volumen n-gramas BF16-P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Volumen n-gramas NVFP4/RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix (repositorio): https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
