# shankuriakose/llama31-8b_gptq_w8a16_hi-en

## Resumen

`llama31-8b_gptq_w8a16_hi-en` es una cuantización weight-only GPTQ en esquema W8A16 (pesos en 8 bits, activaciones en 16 bits) del modelo `meta-llama/Llama-3.1-8B-Instruct` de Meta, publicada por el usuario `shankuriakose`. El proceso de cuantización se realizó con la herramienta `llm-compressor` (modificador `GPTQModifier`) y se calibró sobre texto de dominio general en hindi e inglés en proporción 50/50, con 512 muestras de hasta 2048 tokens cada una.

El modelo se presenta explícitamente como un artefacto de investigación, no como un modelo ajustado ni evaluado para uso en producción. Forma parte de una rejilla experimental que estudia si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. Su relevancia radica en ese propósito comparativo: permite analizar el impacto de la cuantización W8A16 sobre un modelo base ampliamente utilizado en contextos bilingües hindi-inglés.

El repositorio ocupa 9,2 GB y se distribuye en formato `safetensors` con integración en `transformers` y compatibilidad con `text-generation-inference` y endpoints. La licencia heredada del modelo base es la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct, cuantizado con GPTQ W8A16) |
| Parametros totales | No disponible (el recuento de parámetros del Hub está sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.1 8B Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | GPTQ weight-only W8A16 (pesos 8 bits, activaciones 16 bits); calibración 512 muestras × hasta 2048 tokens sobre hindi-inglés 50/50 |
| Idiomas soportados | No disponible (la calibración usa hindi e inglés 50/50, pero la model card no declara la lista oficial de idiomas soportados) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (compatible con compressed-tensors; carga en vLLM y transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de la familia Llama 3.1 de Meta. Sobre ese checkpoint se aplicó una cuantización weight-only GPTQ en esquema W8A16 mediante `llm-compressor` 0.14.0.1 con el modificador `GPTQModifier`. Las capas objetivo son las lineales (`Linear`), con `lm_head` excluido de la cuantización. El modelo se cargó en `torch.bfloat16` durante el proceso.

La calibración se realizó con 512 muestras de hasta 2048 tokens cada una, en condición `hi_en` (hindi-inglés 50/50) sobre texto de dominio general. El entorno de construcción registrado incluye Python 3.10.22, `compressed-tensors` 0.19.0, `transformers` 5.17.0, `torch` 2.13.0, `datasets` 5.2.0 y `accelerate` 1.15.0. No se realizó ajuste fino adicional ni entrenamiento posterior a la cuantización; el modelo es un artefacto de investigación para estudiar el efecto de la cuantización en entradas con code-switching.

## Capacidades

- Generación de texto en el modelo base Llama 3.1 8B Instruct (capacidades heredadas, no reevaluadas en esta cuantización).
- Manejo de entradas con code-switching hindi-inglés, al haber sido calibrado específicamente en condición `hi_en` 50/50.
- Compatibilidad con `transformers`, `text-generation-inference` y vLLM (ejemplo de uso con `LLM(model="<this repo id>")`).
- Integración con el ecosistema `compressed-tensors` para carga de pesos cuantizados.
- No se documentan capacidades adicionales específicas (tool calling, agentes, visión, audio, modo thinking) en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización y multilingüismo: comparar el comportamiento de este checkpoint W8A16 calibrado en hindi-inglés frente al modelo base en tareas de code-switching, evaluando si la cuantización degrada de forma diferencial el hindi monolingüe frente a entradas mixtas.
- Experimentos de ablación de calibración: usar este artefacto como una celda de una rejilla experimental para medir el efecto de la condición de calibración (`hi_en`) frente a otras condiciones de calibración.
- Evaluación de pipelines de cuantización con `llm-compressor`: servir como referencia reproducible de una receta GPTQ W8A16 con parámetros documentados (512 muestras, 2048 tokens, `lm_head` excluido).
- Despliegue de bajo coste en entornos de prueba: al ser una cuantización W8A16, permite reducir la huella de memoria de pesos respecto al modelo en bf16 para prototipos y validaciones internas, siempre que se acepte que no está evaluado para producción.
- Benchmarking de inferencia con vLLM y TGI: validar la compatibilidad y el rendimiento de servidores de inferencia con checkpoints `compressed-tensors` en esquema W8A16.
- Docencia y formación técnica: ilustrar el flujo completo de cuantización GPTQ con calibración bilingüe y sus compromisos de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 9,2 GB en disco; el tamaño real de los pesos cuantizados y la VRAM necesaria no se han confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Al tratarse de una cuantización W8A16 de un modelo de la familia 8B, el despliegue típico requeriría GPUs con suficiente memoria para pesos en 8 bits más activaciones en 16 bits, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en consumer GPU: no disponible; no se confirma en la model card.
- Opciones de despliegue: vLLM (ejemplo incluido en la model card), `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` en el Hub) y compatibilidad con `compressed-tensors`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/llama31-8b_gptq_w8a16_hi-en` | No disponible (base 8B) | No disponible | Sin benchmarks publicados | llama3.1 | Hugging Face (0 descargas, 0 likes) |
| `meta-llama/Llama-3.1-8B-Instruct` (modelo base) | 8B (familia Llama 3.1) | No confirmado en la información disponible | No disponible en la información proporcionada | llama3.1 | Hugging Face (modelo oficial de Meta) |
| Otras cuantizaciones GPTQ W8A16 de Llama 3.1 8B Instruct | No disponible | No disponible | No disponible | llama3.1 | No disponible en la información proporcionada |

La comparativa se limita al modelo base y a la categoría de cuantizaciones GPTQ W8A16; no se dispone de datos de rendimiento ni de otras alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no está ajustado ni evaluado para uso en producción.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.) para esta cuantización.
- Riesgo de degradación por cuantización: el esquema W8A16 puede introducir pérdida de precisión frente al modelo base en bf16, especialmente en tareas sensibles a la cuantización; no se cuantifica en la información disponible.
- Calibración restringida: la calibración se hizo solo con 512 muestras de hasta 2048 tokens en hindi-inglés 50/50, lo que puede no representar otros dominios o idiomas.
- Idiomas soportados no declarados: aunque la calibración es hindi-inglés, no se documenta la lista oficial de idiomas soportados.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Llama 3.1 8B Instruct.
- Riesgo de alucinación: no evaluado en esta cuantización; se hereda el del modelo base.
- Restricciones de licencia: sujeta a la Llama 3.1 Community License, que impone condiciones de uso comercial y atribución ("Built with Llama"); es necesario revisar `LICENSE` antes de cualquier uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- Longitud de contexto no confirmada en la model card; no asumir valores del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_gptq_w8a16_hi-en
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de `llm-compressor`: no disponible en la información proporcionada
- Repositorio de `compressed-tensors`: no disponible en la información proporcionada
- Paper o blog asociado: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
