# Xeiron/qwen3-4b-vl-krea-2-turbo-textencoder-xeiron

## Resumen

`Xeiron/qwen3-4b-vl-krea-2-turbo-textencoder-xeiron` es una cuantizacion del modelo Qwen3-VL-4B de Alibaba, distribuida por el autor independiente Xeiron (Axel Rocholl Gullon) como text encoder para el pipeline de generacion de imagenes Krea 2 Turbo. El modelo original es un transformer multimodal de 4.440 millones de parametros (4.020 millones en la parte de texto) que Krea 2 Turbo emplea para codificar los prompts, por lo que esta version se publica en dos variantes: solo texto (suficiente para generar imagenes) y completa con la torre de vision.

La particularidad del repositorio no es el modelo en si, sino el metodo de compresion: cuantizacion polar sobre el toro de Clifford con angulos, almacenada en un formato binario propio `.xeiron`. El autor publica un preprint en Zenodo (DOI 10.5281/zenodo.24864290) describiendo el metodo y su implementacion en GitHub. Los ficheros cubren un rango de 3,44 a 8,26 bits por peso, con tamanos de 1,75 GB a 4,60 GB, lo que permite ejecutar el text encoder en GPUs de consumo.

Es relevante porque demuestra una via alternativa a GGUF o bitsandbytes para comprimir encoders multimodales de 4B y porque el propio autor publica material de evaluacion comparativo (imagenes generadas, mapas de diferencia y un informe en castellano). Ahora bien, es una primera version experimental: los `.xeiron` no funcionan con `transformers` por si solos y requieren el codigo de XEIRON y una GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-4B); parte de texto y torre de vision |
| Parametros totales | 4.440 millones (variante completa con vision); 4.020 millones (variante solo texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Cuantizacion polar sobre el toro de Clifford (formato `.xeiron`); variantes de 3,44 / 3,77 / 3,81 / 4,35 / 4,66 / 4,69 / 6,25 / 6,26 / 8,25 / 8,26 bits por peso |
| Idiomas soportados | Ingles y espanol (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (formato binario propietario de XEIRON) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL con una torre de vision acoplada al modelo de lenguaje. La parte de texto concentra 4.020 millones de parametros y la torre de vision anade unos 420 millones adicionales hasta los 4.440 millones de la variante completa. El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo original de Qwen y no se reproduce aqui.

La innovacion tecnica de esta ficha es el esquema de cuantizacion XEIRON: representacion polar de los tensores en el toro de Clifford con angulos, almacenada en un contenedor binario `.xeiron`. El nombre de cada fichero (`A<n>-<S|L>`) codifica los bits por peso reales, donde `n` es la parte entera y `S`/`L` la mitad inferior o superior de la parte decimal; los bits por peso son el promedio almacenado en la cabecera del fichero. El autor menciona ademas un mecanismo de fusion especifico para Qwen3 que se desactiva con versiones de `transformers` distintas de la fijada (5.14.1), con una advertencia y decodificacion mas lenta.

## Capacidades

- Codificacion de prompts de texto para el pipeline de generacion de imagenes Krea 2 Turbo (funcion principal).
- Codificacion de imagenes y descripcion visual en la variante completa con torre de vision (`Krea-2-Turbo-TextEncoder-VL-...`).
- Generacion de texto y respuesta a prompts conversacionales, ya que es el modelo Qwen3-VL-4B completo; el autor lo describe como comprobacion funcional, no como via rapida.
- Capacidades multilingues limitadas a ingles y espanol segun la model card.
- No hay soporte documentado de tool calling, function calling ni modo agente en la informacion disponible.
- No hay modo thinking documentado en la informacion disponible.

## Casos de uso

- Generacion de imagenes con Krea 2 Turbo en GPU de consumo: sustituir el text encoder original por una variante `.xeiron` de 3,44 o 4,35 bits por peso reduce el peso a 1,75-2,37 GB (solo texto) y permite ejecutar el pipeline completo en tarjetas de 8-12 GB de VRAM.
- Evaluacion de metodos de cuantizacion: el repositorio incluye la carpeta `evaluation/` con imagenes, mapas de diferencia y graficos por variante, lo que permite comparar objetivamente el impacto de cada nivel de bits por peso sobre la calidad de generacion.
- Investigacion sobre cuantizacion polar: el preprint de Zenodo y el codigo en GitHub permiten reproducir el metodo y aplicarlo a otros tensores, no solo a este encoder.
- Despliegue de un encoder multimodal ligero en pipelines de difusion personalizados: la variante VL de 4,35 bits por peso (2,43 GB) anade descripcion de imagenes al pipeline sin superar los 3 GB de pesos.
- Pruebas de concepto de inferencia multimodal en local: el autor documenta que el modelo puede responder prompts de texto y describir imagenes con el codigo XEIRON, a unos 1-4 tokens/s, util para validar integraciones antes de escalar.
- Comparacion de formatos de compresion frente a GGUF o bitsandbytes: el mismo modelo base en distintos esquemas permite medir degradacion de calidad frente a tamano en un caso real de produccion (text encoder de difusion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una evaluacion cualitativa y comparativa en `evaluation/` (imagenes generadas, mapas de diferencia y graficos por variante) y un informe en Markdown en `report/`, pero no se proporcionan cifras de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,75 GB (variante solo texto A3-S) y 4,60 GB (variante VL A8-S) solo en pesos; hay que sumar el resto del pipeline de Krea 2 Turbo (transformer, tokenizer y VAE) para la generacion de imagenes.
- GPU recomendadas: el autor indica que se necesita una GPU NVIDIA; no especifica modelos concretos.
- Cabe en GPU de consumo: si, las variantes de 3,44 a 4,69 bits por peso (1,75-2,60 GB) estan pensadas explicitamente para GPUs de consumo.
- Opciones de despliegue: exclusivamente el codigo de XEIRON de GitHub con el formato `.xeiron`; no es compatible con `transformers` por si solo, ni con vLLM, llama.cpp, Ollama o TGI. El servidor local de XEIRON y ComfyUI no soportan el uso como modelo de lenguaje.
- Latencia y throughput: en modo lenguaje, unos 1-4 tokens/s segun el autor. Para la generacion de imagenes no se dan cifras.
- Requisito de version: `transformers==5.14.1` fijada; con otra version el mecanismo de fusion de Qwen3 se desactiva con advertencia y la decodificacion es mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xeiron/qwen3-4b-vl-krea-2-turbo-textencoder-xeiron | 4,02B (texto) / 4,44B (VL) | no disponible | `.xeiron` | Apache 2.0 | Hugging Face, 41 descargas |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4,44B | no disponible | safetensors | Apache 2.0 | Hugging Face, oficial |
| krea/Krea-2-Turbo | no disponible | no disponible | no disponible | no disponible | Hugging Face, oficial |

El modelo base Qwen3-VL-4B-Instruct es la alternativa directa y oficial, con soporte nativo en `transformers` y sin dependencia del codigo de XEIRON; a cambio, ocupa bastante mas que las variantes cuantizadas de 1,75-4,60 GB. Krea 2 Turbo es el pipeline para el que se construye este encoder, no un modelo comparable en la misma categoria.

## Limitaciones y advertencias

- Primera version experimental: el propio autor la califica como tal.
- Los ficheros `.xeiron` no funcionan con `transformers` por si solos; requieren el codigo de XEIRON y una GPU NVIDIA.
- No es un producto oficial de Qwen ni de Krea, y no esta respaldado por ellos.
- En modo lenguaje rinde a 1-4 tokens/s, por lo que no es apto para produccion conversacional.
- No es compatible con el servidor local de XEIRON ni con ComfyUI en modo lenguaje.
- Requiere `transformers==5.14.1`; otras versiones degradan el rendimiento de decodificacion.
- Las variantes solo texto no pueden describir imagenes; para eso hace falta la variante VL completa.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales documentadas para uso comercial.
- El repositorio incluye carpetas de evaluacion y un informe que no son necesarios para usar el modelo, pero el informe esta solo en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/qwen3-4b-vl-krea-2-turbo-textencoder-xeiron
- Organizacion Xeiron: https://huggingface.co/Xeiron
- Codigo XEIRON en GitHub: https://github.com/Aishor/xeiron
- Web del autor: https://xeiron.dev
- Evaluacion del text encoder: https://llm.xeiron.dev/krea/
- Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Transformer de Krea 2 Turbo cuantizado: https://huggingface.co/Xeiron/krea2-turbo-xeiron
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Preprint XEIRON (DOI): https://doi.org/10.5281/zenodo.24864290
- Preprint en ingles (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Preprint en espanol (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
