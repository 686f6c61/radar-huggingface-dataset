# Xylolabs/medgemma-2-26B-A4B-it-NVFP4

## Resumen

medgemma-2-26B-A4B-it-NVFP4 es una cuantización NVFP4 de google/medgemma-2-26B-A4B-it, el modelo médico multimodal de Google basado en la familia Gemma 4. Lo publica Xylolabs Inc., un proyecto comunitario independiente, y está pensado para servir el modelo en vLLM, TensorRT-LLM y CUDA con pesos de 4 bits. El pipeline es image-text-to-text: recibe texto e imágenes y genera respuestas conversacionales en el ámbito de la salud.

El modelo base es un MoE con 26B de parámetros totales, de los que unos 4B están activos por token (A4B en la nomenclatura de Gemma). La cuantización NVFP4 reduce el repositorio a 18,788 GB, solo manteniendo en BF16 el codificador visual, la atención, el MLP compartido, los routers, las normalizaciones y los embeddings. Esto permite ejecutar un modelo médico de 26B en GPUs con menos memoria que en BF16, con una pérdida de fidelidad medida mediante KL divergence frente a la referencia BF16.

Es relevante ahora porque la demanda de modelos médicos multimodales desplegables en local crece, y las opciones cuantizadas en FP4 nativo (W4A4/W4A16) con soporte de vLLM permiten bajar el coste de inferencia manteniendo un acuerdo top-1 del 84,59%–87,49% con el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Gemma 4 (transformer con expertos enrutados) |
| Parametros totales | 26B (nomenclatura del base model, no verificado en esta ficha) |
| Parametros activos | ~4B (según el sufijo A4B del base model) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 y W4A16), grupo 16 para expertos MoE; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (otra, con restricciones) |
| Formato de pesos | safetensors (librería modelopt) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Gemma 4. Los expertos enrutados se cuantizan a NVFP4 con grupo de 16, mientras que el codificador de visión, la atención, el MLP compartido, los routers, las normalizaciones y los embeddings permanecen en BF16. La cuantización se realizó con modelopt y generó dos modos: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4).

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO. La arquitectura multimodal permite procesar entradas de imagen y texto, lo que habilita tareas médico-visuales como descripción de imágenes clínicas o cuestionarios con contexto visual.

## Capacidades

- Generación de texto conversacional en el dominio médico.
- Comprensión de imágenes y respuestas a preguntas sobre contenido visual (pipeline image-text-to-text).
- Razonamiento clínico y respuestas a preguntas médicas.
- Soporte de cuantización NVFP4 para despliegue eficiente en GPU.
- Compatible con vLLM mediante `vllm serve`.
- Capacidades de tool calling y agentes: no disponible.
- Idiomas: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente de triaje visual: el modelo puede describir hallazgos en imágenes médicas y responder preguntas estructuradas para orientar al personal sanitario en primer nivel de atención.
- Chat médico en local para investigación: gracias a su cuantización NVFP4, un equipo de investigación puede ejecutar un modelo médico de 26B en una GPU de gama alta sin depender de APIs externas.
- Preguntas y respuestas sobre literatura médica con material visual: el modelo puede responder a preguntas sobre diagramas, radiografías de ejemplo o esquemas anatómicos en entornos educativos.
- Documentación clínica asistida: resumir notas clínicas y responder preguntas sobre historiales, manteniendo los datos dentro de la infraestructura del hospital.
- Preprocesado en pipelines de ensayos clínicos: generación de etiquetas preliminares para imágenes médicas que luego revisan anotadores humanos.
- Evaluación de fidelidad en despliegue FP4: servir el modelo con vLLM en entornos CUDA y medir la deriva de calidad frente a la referencia BF16 con los KL proporcionados.
- Prototipos educativos para estudiantes de medicina: respuestas conversacionales sobre casos clínicos con apoyo de imágenes en un entorno controlado.

## Benchmarks y rendimiento

Resultados de fidelidad frente a la referencia PyTorch BF16 en NVIDIA H200 (según BENCHMARKS.md de la model card):

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans (33+7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18.788 GB | 0.409437 | 0.045684 | 0.198071 | 0.217731 | 87.49% | 33/33 + 7/7 |
| Xylolabs NVFP4 (W4A4) | 18.788 GB | 0.537658 | 0.070901 | 0.264804 | 0.291121 | 84.59% | 33/33 + 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 18,788 GB en NVFP4 (según la model card).
- VRAM estimada para inferencia: el tamaño de pesos es 18,788 GB; hay que añadir memoria para KV cache y activaciones, que no se especifica. Como referencia orientativa, hacen falta GPUs con al menos ~24 GB para cargar los pesos, pero no se ha publicado una cifra exacta de VRAM total.
- GPU recomendadas: NVIDIA H200 es la usada por el autor para mediciones; por la naturaleza NVFP4, requiere GPUs con soporte FP4 (architectures Blackwell/Hopper con kernels de vLLM). No se especifican otras.
- Cabe en consumer GPU: no disponible. NVFP4 nativo depende de hardware y kernels específicos; no se confirma compatibilidad con tarjetas de consumo.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/medgemma-2-26B-A4B-it-NVFP4 --dtype bfloat16`), TensorRT-LLM y CUDA. Existen formatos alternativos GGUF, MLX (8/6/4/3-bit) y Tenstorrent Tensix/tt-model publicados por el mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-NVFP4 (Xylolabs) | 26B totales / ~4B activos | No disponible | NVFP4 (W4A4 y W4A16), 18,788 GB | Health AI Developer Foundations | vLLM, TensorRT-LLM, CUDA; también GGUF, MLX y Tenstorrent |
| google/medgemma-2-26B-A4B-it (base) | 26B totales / ~4B activos | No disponible | BF16 (original) | Health AI Developer Foundations | Hugging Face |
| medgemma-2-26B-A4B-it-GGUF (Xylolabs) | 26B totales / ~4B activos | No disponible | GGUF (cuantizaciones varias) | Health AI Developer Foundations | llama.cpp y afines |
| medgemma-2-26B-A4B-it-MLX-8bit (Xylolabs) | 26B totales / ~4B activos | No disponible | MLX 8-bit | Health AI Developer Foundations | Apple Silicon |

## Limitaciones y advertencias

- Restricciones de licencia: los pesos están bajo Health AI Developer Foundations Terms of Use, con restricciones de uso de la sección 3.2 y la Política de Uso Prohibido. Cualquier uso o redistribución debe cumplirlas; no es una licencia permisiva tipo Apache o MIT.
- Ámbito médico: el modelo está orientado a aplicaciones sanitarias; no se recomienda su uso como único criterio clínico sin supervisión profesional.
- Cuantización: la cuantización NVFP4 introduce deriva frente a BF16 (Mean KL 0,218 en W4A16 y 0,291 en W4A4; Top-1 87,49% y 84,59%). En tareas sensibles conviene validar frente a la referencia.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación específicas en la información disponible.
- Sesgos: no disponibles.
- Idiomas: no se especifica qué idiomas soporta; probablemente inglés, pero no se confirma.
- Hardware: NVFP4 depende de kernels y GPUs compatibles; en GPUs sin soporte FP4 nativo habrá que usar los formatos GGUF o MLX alternativos.
- Proyecto comunitario: Xylolabs no está afiliado ni patrocinado por Tenstorrent ni por Google; los pesos están modificados respecto al modelo base por Jiyong Youn (hletrd).
- El recuento de parámetros no está verificado en esta ficha; el tamaño de 26B proviene del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Tenstorrent Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- tt-model: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- BENCHMARKS.md: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4/blob/main/BENCHMARKS.md
- Prohibited Use Policy: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4/blob/main/PROHIBITED_USE_POLICY.md
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
