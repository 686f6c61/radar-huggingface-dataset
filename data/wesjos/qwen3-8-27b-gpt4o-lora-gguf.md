# wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF

## Resumen

`wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF` es un adaptador LoRA en formato GGUF (f16, 992 tensores) para llama.cpp, derivado de `wesjos/Qwen3.8-27B-gpt4o-LoRA` y pensado para aplicarse sobre el modelo base `Qwen/Qwen3.8-27B`. No es un modelo completo: es una corrección direccional de bajo rango entrenada con DPO (Direct Preference Optimization) sobre preferencias destiladas de GPT-4o, orientada a alinear las respuestas del modelo base.

El adaptador cubre las 12 clases objetivo del modelo base, incluidas las proyecciones Gated DeltaNet de la familia Qwen3.5 (`linear_attn.in_proj_qkv/z/b/a` y `out_proj`), lo que indica que el modelo base emplea una arquitectura híbrida con atención lineal de tipo DeltaNet. Se publica bajo licencia Apache-2.0 y con soporte declarado únicamente para inglés.

Su relevancia práctica es acotada: el repositorio tiene 0 descargas y 0 likes, el tamaño del repo es de 0,2 GB (coherente con un adaptador y no con un modelo de 27B) y la model card advierte de que la aplicación sobre cuantizaciones distintas de la usada en entrenamiento (NF4) es una aplicación cruzada entre cuantizaciones que debe verificarse. Es, por tanto, un artefacto experimental de ajuste fino, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido con proyecciones Gated DeltaNet (familia Qwen3.5/Qwen3.8); el adaptador en sí es un fichero GGUF f16 con 992 tensores |
| Parametros totales | No disponible (el adaptador no declara número de parámetros; el modelo base se denomina Qwen3.8-27B, sin verificar) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; la model card menciona una prueba con 8k de contexto en una RTX 4090 |
| Tipos de cuantizacion | Adaptador en f16 GGUF; el modelo base se sugiere en UD-Q4_K_M (16,5 GB). El entrenamiento se realizó sobre el base cuantizado en NF4 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (heredada de la línea del modelo base) |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA convertido a GGUF mediante `convert_lora_to_gguf.py` a partir de `wesjos/Qwen3.8-27B-gpt4o-LoRA`. El adaptador cubre las 12 clases objetivo del modelo base, incluidas las proyecciones de atención lineal Gated DeltaNet (`linear_attn.in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`), lo que confirma que el base combina atención estándar con capas de atención lineal de la familia Qwen3.5. El escalado efectivo es `alpha / r = 32/16 = 2.0`, que llama.cpp aplica automáticamente con `--lora-scale 1.0` por defecto.

El entrenamiento se realizó con DPO (Direct Preference Optimization) sobre preferencias destiladas de GPT-4o. La model card reporta una precisión de recompensa de test de 0,9966 (Σlogp, 291 pares). No se especifican el número de tokens de entrenamiento, la composición del dataset de preferencias ni si hubo etapas adicionales de SFT o RLHF más allá del DPO. El adaptador se entrenó sobre el modelo base cuantizado en NF4, por lo que aplicarlo sobre una cuantización Q4_K_M constituye una aplicación cruzada entre cuantizaciones: la propia model card recomienda verificar el comportamiento en los prompts propios.

## Capacidades

- Generación de texto en inglés, con el modelo base Qwen3.8-27B como motor.
- Alineación de preferencias orientada a respuestas más cercanas al estilo de GPT-4o, según el objetivo declarado del DPO con preferencias destiladas.
- Soporte de razonamiento extendido mediante etiquetas think heredadas del modelo base: con `enable_thinking=False` el modelo puede seguir emitiendo un bloque de etiquetas think (19 de 20 generaciones greedy según la model card), por lo que conviene eliminarlo en el cliente si se necesitan respuestas directas.
- Compatibilidad con llama.cpp y `llama-server`, incluyendo `--jinja` para plantillas de chat.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Ajuste de estilo de respuesta en un asistente en inglés: el adaptador corrige direccionalmente el comportamiento del base hacia preferencias destiladas de GPT-4o, útil para experimentar con alineación de tono y formato sin reentrenar el modelo completo.
- Evaluación de técnicas de alineación en investigación: con 291 pares de preferencias y una precisión de recompensa reportada de 0,9966, sirve como caso de estudio reproducible de DPO con destilación de un profesor comercial.
- Despliegue ligero con llama.cpp: al ser un adaptador de 0,2 GB, permite probar distintas variantes de ajuste sobre un mismo GGUF base sin duplicar el almacenamiento del modelo de 27B.
- Servicio local en una única RTX 4090: la model card reporta un pico de unos 20,7 GB con base Q4_K_M, adaptador y 8k de contexto, lo que encaja en una GPU de consumo de 24 GB para prototipado.
- Integración en pipelines de generación de texto en inglés con `llama-server` y la API compatible con OpenAI que expone, siempre que se valide la calidad tras la aplicación cruzada de cuantización.
- Comparación de variantes de LoRA: el formato GGUF permite cargar y descargar adaptadores con `--lora` en la misma instancia de servidor, facilitando pruebas A/B entre adaptadores sobre el mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico reportado es la precisión de recompensa de test del DPO (0,9966, Σlogp, 291 pares), que mide el ajuste al objetivo de preferencias y no el rendimiento en tareas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: unos 20,7 GB de pico en una RTX 4090 de 24 GB con base Q4_K_M (16,5 GB), adaptador f16 y 8k de contexto, según la model card.
- GPU recomendadas: RTX 4090 24 GB para el escenario validado por el autor; para contextos mayores o cuantizaciones más altas harían falta GPUs de 40-80 GB (A100, H100), aunque no se aportan medidas para esos casos.
- Cabe en GPU de consumo: sí, en una RTX 4090 con Q4_K_M y 8k de contexto; en GPUs de 16 GB o menos no cabe con esta configuración.
- Opciones de despliegue: llama.cpp y `llama-server` con `--lora`, `--n-gpu-layers 99`, `--flash-attn on` y `--jinja`. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF | Adaptador LoRA GGUF sobre Qwen3.8-27B | No disponible | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| wesjos/Qwen3.8-27B-gpt4o-LoRA | Adaptador LoRA original (origen de la conversión) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base completo | 27B (según denominación, sin verificar) | No disponible | Apache-2.0 (según la model card) | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar un GGUF del base Qwen3.8-27B (por ejemplo, UD-Q4_K_M de 16,5 GB) junto con `--lora`.
- Aplicación cruzada de cuantización: el adaptador se entrenó sobre el base en NF4 y se recomienda usarlo sobre Q4_K_M; el autor advierte explícitamente de que hay que verificar el comportamiento en los prompts propios.
- Fuga de razonamiento: con `enable_thinking=False` el modelo puede seguir emitiendo un bloque de etiquetas think (19 de 20 generaciones greedy), atribuido a un sesgo del base y no a la conversión a GGUF; hay que limpiarlo en el cliente.
- Idioma: solo inglés declarado; no hay garantía de comportamiento en castellano ni en otros idiomas.
- Sesgos: no se documentan sesgos específicos, pero el ajuste con preferencias destiladas de GPT-4o puede heredar los sesgos y el estilo del profesor, sin evaluación publicada al respecto.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas de fidelidad factual en la información disponible.
- Licencia: Apache-2.0 heredada de la línea del modelo base; conviene verificar las condiciones del modelo base Qwen3.8-27B antes de uso comercial.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (15 de diciembre de 2026), sin evidencia de uso en producción.
- El recuento de parámetros del modelo base no está verificado y no debe inferirse de él el tamaño de pesos ni la VRAM.

## Enlaces

- Hugging Face (adaptador GGUF): https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF
- Adaptador LoRA original: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
