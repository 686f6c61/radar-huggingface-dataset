# root4k/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una conversión no oficial al formato MLX del modelo Mistral NemoChonk Nano 95B-A7B Preview de Mistral AI, publicada por el usuario root4k. El nombre indica una arquitectura Mixture of Experts (MoE) con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, aunque el recuento de parámetros del repositorio no está verificado.

El paquete está cuantizado en oQ4e (base afín de 4 bits con group size 64) y se distribuye en 12 shards de Safetensors que suman 58,44 GB, junto con los pesos de visión, el procesador y la cabeza MTP (multi-token prediction) para decodificación especulativa. Está pensado para motores de inferencia sobre Apple Silicon que soporten explícitamente la arquitectura `mistral_large5` en MLX.

Su relevancia radica en ofrecer una ruta de ejecución local en hardware Apple de un modelo MoE de gran escala con capacidades de visión y decodificación especulativa, algo poco habitual en el ecosistema MLX. No obstante, es una derivada de terceros sin benchmarks propios publicados y sujeta a la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia `mistral_large5` (según tags y model card) |
| Parámetros totales | ~95B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | ~7B (según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | oQ4e (base afín 4-bit, group size 64) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | Safetensors (12 shards, 58,44 GB), MLX |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `mistralai/NemoChonk-Nano-95B-A7B-Preview` y etiqueta la arquitectura como `mistral_large5`. El nombre del checkpoint sugiere un diseño MoE con aproximadamente 95B parámetros totales y 7B activos, pero no se proporcionan detalles sobre número de expertos, dimensión de capas, mecanismo de enrutamiento ni función de activación.

No hay información sobre el número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card sí confirma que el paquete incluye pesos de visión y configuración del procesador (pipeline `image-text-to-text`), así como una cabeza MTP (multi-token prediction) que habilita decodificación especulativa si el backend la soporta; la mera inclusión de la cabeza no activa la especulación de forma automática.

Esta conversión concreta fue realizada por un tercero (root4k) mediante cuantización oQ4e sobre el checkpoint de Mistral. No es el checkpoint MXFP4 original ni un GGUF, y no se ha evaluado en el motor Splash.

## Capacidades

- Generación de texto conversacional multirrondo (tag `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`, pesos de visión incluidos).
- Decodificación especulativa mediante cabeza MTP, condicionada al soporte del backend MLX instalado.
- Ejecución local en Apple Silicon a través de builds compatibles con MLX/oMLX que soporten `mistral_large5`.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete está diseñado para cargarse en motores MLX compatibles con `mistral_large5`, permitiendo ejecutar un MoE de ~95B en equipos Apple de gama alta sin depender de la nube.
- Asistentes multimodales de escritorio: al incluir pesos de visión y procesador, puede emplearse en aplicaciones que reciben imágenes y texto (capturas, documentos escaneados) y devuelven respuestas conversacionales.
- Prototipado de decodificación especulativa: la inclusión de la cabeza MTP permite experimentar con加速 de inferencia en backends MLX que soporten especulación, midiendo el impacto en latencia y throughput.
- Evaluación comparativa de cuantizaciones: sirve para comparar la calidad de oQ4e frente al checkpoint MXFP4 original o frente a conversiones GGUF en tareas de texto y visión.
- Investigación sobre MoE en hardware de consumo: permite estudiar el comportamiento de un modelo de ~7B activos en memoria unificada de Apple Silicon, útil para análisis de escalado y eficiencia.
- Pipelines de visión por computador con LLM: integrable en flujos que requieren descripción de imágenes, extracción de información de documentos o respuesta a preguntas visuales, siempre que el backend MLX soporte el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones publicadas del preview upstream no certifican esta conversión y que este paquete no ha sido evaluado en Splash.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 58,44 GB en disco; se requiere al menos esa cantidad de memoria unificada disponible para cargar los pesos completos, más overhead de contexto y activaciones.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada suficiente (Mac Studio, Mac Pro con 64 GB o más). No aplica a GPU NVIDIA/AMD en esta conversión concreta, al ser MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con ≥64 GB de memoria unificada; no está pensado para GPUs de consumo NVIDIA.
- Opciones de despliegue: builds de MLX/oMLX que soporten `mistral_large5`; no es compatible con llama.cpp, vLLM, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp (este) | ~95B totales / ~7B activos (no verificado) | No disponible | MLX oQ4e, Safetensors | Mistral 5 Ecosystem Open-Weight License | Hugging Face (root4k) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (upstream) | ~95B / ~7B (según nombre) | No disponible | MXFP4 (checkpoint original) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Mistral AI) |
| Conversiones GGUF de modelos Mistral MoE | No disponible | No disponible | GGUF | Según licencia upstream | No disponible |

La única comparación directa documentada es con el checkpoint upstream de Mistral, del que esta conversión deriva. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Conversión no oficial de terceros: no está avalada por Mistral AI y puede contener diferencias de calidad frente al checkpoint original.
- Sin benchmarks propios: no hay evidencia publicada de que la cuantización oQ4e preserve el rendimiento del modelo base.
- Compatibilidad restringida: requiere un backend MLX que soporte explícitamente `mistral_large5`; no funciona en llama.cpp, vLLM, Ollama ni TGI.
- La cabeza MTP no activa la decodificación especulativa por sí sola; es necesario verificar el soporte en la versión instalada del motor.
- Licencia con condiciones: la Mistral 5 Ecosystem Open-Weight License exige atribución y una licencia comercial separada para uso comercial; es necesario revisar `LICENSE.md`.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar el modelo base.
- Riesgo de alucinación y sesgos: no hay información específica; aplican los riesgos habituales de los LLM de gran escala.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 58,44 GB corresponde a pesos cuantizados, no a parámetros en precisión completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/root4k/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/root4k/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp/blob/main/LICENSE.md
