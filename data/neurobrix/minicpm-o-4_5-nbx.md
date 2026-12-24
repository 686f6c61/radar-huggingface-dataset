# Neurobrix/MiniCPM-o-4_5-nbx

## Resumen

MiniCPM-o-4_5-nbx es una variante optimizada del modelo multimodal MiniCPM-o 4.5 de OpenBMB, publicada por Neurobrix bajo su propia librería de inferencia local llamada neurobrix. El modelo mantiene la naturaleza *any-to-any* del original: acepta y genera texto, imagen, audio y vídeo, con soporte para conversación multimodal en tiempo real (visión, reconocimiento de voz y síntesis de voz). La variante nbx reempaqueta los pesos para su ejecución con kernels Triton en entornos de inferencia local, orientados a GPU consumer y despliegue sin dependencias de grandes frameworks.

El modelo tiene aproximadamente 8.000 millones de parámetros totales con 1.000 millones de parámetros activos en modo MoE (según la información pública del modelo base MiniCPM-o 4.5), y mantiene la ventana de contexto nativa de 32.768 tokens del original. La licencia es Apache 2.0, lo que permite uso comercial, pero el acceso al repositorio está restringido (gated) en Hugging Face y requiere aceptar las condiciones de uso.

Su relevancia actual radica en que ofrece una alternativa de inferencia local end-to-end para modelos any-to-any con activación MoE, reduciendo el coste por token activo a ~1B parámetros y habilitando ejecución en GPUs de 24 GB o menos con cuantización. Es especialmente interesante para desarrolladores que quieren probar pipelines multimodales (visión-a-voz, voz-a-voz, agente con herramientas) sin salir de infraestructura propia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal any-to-any (base MiniCPM-o 4.5) con kernels Triton |
| Parametros totales | ~8.000 millones (estimado a partir del base MiniCPM-o 4.5) |
| Parametros activos | ~1.000 millones (MoE) |
| Longitud de contexto | 32.768 tokens (valor del base MiniCPM-o 4.5) |
| Tipos de cuantizacion | No disponible en la ficha; el repo ocupa 81,3 GB, lo que sugiere pesos sin cuantizar (fp16/bf16) |
| Idiomas soportados | No disponible (la ficha de HF no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible de forma explícita; librería neurobrix con backend Triton |
| Repositorio | Neurobrix/MiniCPM-o-4_5-nbx (HF) |
| Tamaño del repo | 81,3 GB |
| Acceso | Gated (requiere aceptar condiciones) |
| Librería | neurobrix |

## Arquitectura y entrenamiento

La variante nbx se construye como *finetune* del modelo base openbmb/MiniCPM-o-4_5 (etiquetas `base_model:openbmb/MiniCPM-o-4_5` y `base_model:finetune:openbmb/MiniCPM-o-4_5`). No se publica información sobre datos de entrenamiento adicionales, número de tokens, composición del dataset ni si hubo RLHF/DPO específico en esta variante. Los detalles de arquitectura heredados del base corresponden a un transformer multimodal con módulo MoE, encoder de visión, encoder de audio y cabeza de síntesis de voz, más adaptadores multimodales para intercalar tokens de imagen, audio y texto.

La innovación específica de nbx está en la capa de ejecución: etiquetas `triton` y `local-inference` indican que el paquete está preparado para ejecutarse con kernels personalizados en Triton, lo que suele traducirse en mayor aprovechamiento de memoria y menor overhead de decodificación frente a implementaciones genéricas. No obstante, el repositorio no documenta *benchmarks* de velocidad ni comparativa con la versión original.

## Capacidades

- Generación de texto en modo conversacional multi-turno.
- Comprensión de imagen: descripción, VQA y OCR en el base; heredado por la variante nbx.
- Comprensión de audio y síntesis de voz (pipeline *any-to-any*), con soporte para flujos voz-a-voz.
- Procesamiento de vídeo como entrada multimodal (heredado del base).
- Razonamiento multi-paso y modo *thinking* (propio del base MiniCPM-o).
- Soporte de *tool calling* y *function calling* (heredado del base).
- Capacidades de agente en escenarios multimodales (ver, oír y actuar).
- Ejecución local con backend neurobrix/Triton.
- Capacidad multilingüe limitada a la que herede el base (la ficha no declara idiomas).

## Casos de uso

- Asistente de voz en primer plano: el modelo procesa audio de entrada y devuelve audio de salida en una sola tubería, lo que lo hace adecuado para interfaces conversacionales de baja fricción que no requieran transcripción previa.
- Atención al cliente multimodal: permite al usuario enviar capturas, audio o texto y recibir respuestas; el MoE de ~1B activos abarata el ticket por intercambio comparado con modelos densos de 7-8B.
- Accesibilidad: descripción de imágenes o vídeo corto en voz alta para usuarios con discapacidad visual, ejecutándose en equipos locales con GPU consumer.
- Análisis de documentos con OCR: extracción de texto y estructura en capturas de formularios, facturas o tickets; la combinación de visión y texto evita pipelines separados.
- Agentes en portátil o estación local: al ejecutarse con backend Triton y pesos cargables en una RTX 4090 con cuantización, permite prototipar agentes con *tool calling* sin coste de API externa.
- Investigación en voz-a-voz: usado como sistema de partida para experimentos de diálogo hablado con modelo abierto (Apache 2.0) y pesos reproducibles.
- Automatización multimedia en pipelines internos: evaluación de fragmentos de vídeo o audio para búsqueda de contenido con un único checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio Neurobrix/MiniCPM-o-4_5-nbx no aporta números de MMLU, HumanEval, GSM8K ni métricas específicas de multimodalidad, y no se dispone de comparativas de latencia o throughput para esta variante Triton.

## Requisitos de hardware

- VRAM estimada: los 81,3 GB del repositorio indican pesos en bf16 (multiplica por ~2 el número de parámetros totales). Para inferencia con fp16 el modelo necesita >16 GB de VRAM en el estado de pesos, más KV cache y activaciones; con cuantización a int8 o int4 bajaría holgadamente al rango de 10-12 GB, aunque no se publican recetas de cuantización en la ficha.
- GPU recomendadas para explotar el modelo completo: A100 80 GB, H100 80 GB o L40S 48 GB por holgadez de contexto y precisión bf16.
- GPU consumer: con cuantización int4/int8, caben en RTX 4090 (24 GB) y, con margen ajustado, en RTX 3090 (24 GB); no se documenta ejecución estable en tarjetas de 12-16 GB.
- Opciones de despliegue: el repositorio está empaquetado para la librería neurobrix (backend Triton) y no anuncia integración directa con vLLM, TGI, llama.cpp u Ollama. Cualquier despliegue alternativo requiere convertidores adicionales no documentados.
- Latencia y throughput: no disponibles; el modelo base MiniCPM-o 4.5 publica cifras de velocidad, pero el repositorio nbx no reproduce esas medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-4_5-nbx (este) | ~8B totales / ~1B activos (MoE) | 32K | Apache 2.0 | Gated en HF, librería neurobrix | Variante Triton de ejecución local |
| openbmb/MiniCPM-o-4_5 (base) | ~8B totales / ~1B activos (MoE) | 32K | Apache 2.0 | Abierto en HF | Modelo original, sin optimización Triton específica |
| Qwen2.5-Omni | No disponible en esta ficha | No disponible | Apache 2.0 (según su card) | HF | Alternativa any-to-any de Alibaba |
| Llama 3.2 Vision | No disponible en esta ficha | No disponible | Llama Community License | HF | Multimodal solo imagen+texto, sin audio |

Las cifras de Qwen2.5-Omni y Llama 3.2 Vision no se han obtenido en la búsqueda aportada; se listan como categorías comparables, pero los datos específicos no están disponibles en la ficha proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; el uso requiere aceptar condiciones de Neurobrix/OpenBMB en Hugging Face.
- Licencia Apache 2.0 del checkpoint, pero el código de inferencia neurobrix puede tener su propia licencia; conviene verificar antes de uso comercial.
- No hay información sobre datos de entrenamiento ni de evaluación específica de la variante nbx; los riesgos de sesgo son los del base y no se han auditado aquí.
- Riesgo de alucinación en generación de texto y en OCR de documentos degradados; como todo modelo multimodal, puede inventar contenido a partir de imagen o audio ambiguos.
- La ventana de 32K es inferior a la de varios LLM actuales (128K), lo que limita casos de conversación muy larga o análisis de vídeos extensos.
- No se declaran idiomas soportados; probablemente cubra chino e inglés bien y tenga cobertura irregular en castellano, pero no consta en la ficha.
- Dependencia del backend neurobrix/Triton: no hay garantía de compatibilidad con vLLM, TGI o llama.cpp sin trabajo adicional de conversión.
- Tamaño del repositorio (81,3 GB) implica coste de almacenamiento y descarga considerables.
- No se publican métricas de rendimiento: no es posible afirmar que la variante Triton sea más rápida o precisa que el modelo base sin medición propia.

## Enlaces

- Hugging Face (repositorio del modelo): https://huggingface.co/Neurobrix/MiniCPM-o-4_5-nbx
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM-o-4_5
- No se han encontrado otros enlaces (papers, repos de GitHub, demos) en la búsqueda web proporcionada.
