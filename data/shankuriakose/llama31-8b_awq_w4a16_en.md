# shankuriakose/llama31-8b_awq_w4a16_en

## Resumen

`llama31-8b_awq_w4a16_en` es una cuantizacion weight-only AWQ W4A16 del modelo `meta-llama/Llama-3.1-8B-Instruct`, publicada por el usuario shankuriakose. El proposito declarado por el autor no es ofrecer un modelo listo para produccion, sino servir como una celda dentro de una parrilla de investigacion que estudia si la cuantizacion afecta de forma distinta a entradas con code-switching hindi-ingles frente a hindi monolingue. Se trata, por tanto, de un artefacto de investigacion sin ajuste fino ni evaluacion para uso productivo.

El modelo hereda la arquitectura y capacidades del Llama 3.1 8B Instruct original de Meta, pero con los pesos de las capas lineales comprimidos a 4 bits y las activaciones mantenidas en 16 bits. La calibracion se realizo exclusivamente con texto general en ingles, lo que condiciona el comportamiento del modelo cuantizado en otros idiomas y en escenarios bilingues.

Es relevante ahora porque permite estudiar el impacto de la cuantizacion AWQ en un modelo ampliamente utilizado y con licencia permisiva para investigacion, y porque el repositorio incluye la receta exacta de `llm-compressor` empleada, lo que facilita su reproduccion total. El tamano del repositorio es de 5,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct), capas lineales cuantizadas con AWQ |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ weight-only W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (el autor menciona hindi, ingles y code-switching hindi-ingles como objeto de estudio, pero no declara una lista oficial) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con `transformers` y `vLLM`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de Meta. Sobre esa base no se realiza entrenamiento adicional: la unica transformacion es una cuantizacion post-entrenamiento de tipo weight-only AWQ en esquema W4A16, aplicada con el modificador `AWQModifier` de `llm-compressor` en modo `oneshot`. Se cuantizan las capas `Linear` y se excluye `lm_head` de la cuantizacion. La calibracion usa 512 muestras de hasta 2048 tokens, cargadas en `torch.bfloat16` y restringidas a texto general en ingles.

Las versiones de las librerias empleadas estan documentadas en la model card: Python 3.10.22, `llmcompressor` 0.14.0.1, `compressed-tensors` 0.19.0, `transformers` 5.17.0, `torch` 2.13.0, `datasets` 5.2.0 y `accelerate` 1.15.0. No se documentan innovaciones arquitectonicas adicionales mas alla de la propia cuantizacion; el interes tecnico reside en la reproducibilidad de la receta y en el diseno experimental en torno al code-switching.

## Capacidades

- Generacion de texto conversacional, heredada de Llama 3.1 8B Instruct.
- Razonamiento de proposito general y respuesta a instrucciones.
- Generacion de codigo y resolucion de tareas de matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, segun el modelo base.
- Capacidades multilingues del modelo base, aunque la calibracion en ingles puede degradar el comportamiento en otros idiomas.
- Uso como material de investigacion para comparar el efecto de la cuantizacion AWQ en entradas monolingues frente a code-switched.
- No se declaran modos especiales como thinking mode, vision o audio.

## Casos de uso

- Investigacion sobre cuantizacion y multilingüismo: usar este checkpoint como celda de control en ingles dentro de una parrilla experimental que compare el rendimiento en hindi e hindi-ingles frente a variantes calibradas en otros idiomas.
- Evaluacion de robustez de AWQ: medir la degradacion de perplexity y de exactitud en tareas de generacion al comparar este modelo con el Llama 3.1 8B Instruct sin cuantizar.
- Reproduccion de recetas: reutilizar la configuracion documentada (`AWQModifier`, 512 muestras de hasta 2048 tokens, exclusion de `lm_head`) para generar variantes calibradas con otros corpus.
- Despliegue de bajo coste en investigacion: servir el modelo con `vLLM`, que reconoce el formato `compressed-tensors`, para experimentos que requieran menor huella de memoria que el modelo en bf16.
- Generacion de texto asistida por ordenador en ingles: usar el modelo como generador de borradores o resumenes en ingles, donde la calibracion coincide con el dominio de uso.
- Analisis de sesgos inducidos por cuantizacion: comparar las respuestas del modelo cuantizado y del original en prompts sensibles para detectar desviaciones introducidas por la compresion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano a partir del peso de los ficheros.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base es un 8B y la cuantizacion W4A16 reduce la huella de pesos, pero no se documentan mediciones.
- Compatibilidad con GPU de consumo: no confirmada por el autor.
- Opciones de despliegue: `vLLM` (la model card incluye un ejemplo con `from vllm import LLM`), `transformers` con `compressed-tensors` y `text-generation-inference` (etiqueta `text-generation-inference` presente en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/llama31-8b_awq_w4a16_en` | no disponible (base 8B) | no disponible | AWQ W4A16, calibrado en ingles | Llama 3.1 Community License | Hugging Face |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128k (segun la model card oficial de Meta) | sin cuantizar | Llama 3.1 Community License | Hugging Face |
| Otras cuantizaciones AWQ de Llama 3.1 8B Instruct | 8B | 128k (heredado) | AWQ W4A16 con calibracion variable | Llama 3.1 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor indica que no esta ajustado ni evaluado para uso en produccion.
- Calibracion exclusivamente en ingles: el comportamiento en hindi, hindi-ingles y otros idiomas puede degradarse de forma no medida.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni de perplexity que permitan cuantificar la perdida frente al modelo original.
- Recuento de parametros sin verificar: no debe inferirse el tamano del modelo ni la VRAM necesaria a partir de los metadatos del repositorio.
- Riesgo de alucinacion: inherente al modelo base y potencialmente alterado por la cuantizacion, sin evaluacion disponible.
- Sesgos: no documentados por el autor; se heredan los del modelo base de Meta.
- Restricciones de licencia: sujeta a la Llama 3.1 Community License, que impone condiciones de uso comercial y de atribucion ("Built with Llama").
- Sin descargas ni interacciones: el repositorio no cuenta con validacion de la comunidad, lo que reduce la confianza en su correcto funcionamiento sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_awq_w4a16_en
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
