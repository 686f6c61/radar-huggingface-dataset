# xiaorui638/VERVE-Qwen2.5-VL-7B-plain

## Resumen

VERVE-7B-plain es un ajuste fino del modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado en el marco del trabajo de investigacion VERVE (Verified Visual Search) por Rui Xiao, Yiran Huang, Stephan Alaniz y Zeynep Akata. El modelo aborda un problema concreto en busqueda visual: el sesgo de los modelos multimodales a asumir que un objeto objetivo siempre esta presente en la imagen, lo que provoca respuestas afirmativas erroneas y alucinaciones perceptivas. VERVE introduce consultas de busqueda visual negativas (sin objetivo) durante el entrenamiento para que el modelo aprenda a verificar la existencia del objeto antes de responder.

El checkpoint conserva exactamente la misma arquitectura, tokenizador, procesador y plantilla de chat que el modelo base Qwen2.5-VL-7B-Instruct, con 8.292.166.656 parametros totales y pesos en safetensors. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Es relevante para equipos que necesitan un modelo de busqueda visual con menor tasa de falsos positivos, especialmente en aplicaciones donde una deteccion inexistente tiene coste alto.

La variante "plain" corresponde al modo de entrenamiento VERVE-Train sin tecnicas adicionales de mitigacion, segun la model card del autor. El repositorio tiene 44 descargas y ningun like en el momento de la consulta, lo que indica una adopcion todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), vision-language |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos originales en safetensors) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un transformer multimodal con un codificador visual acoplado a un modelo de lenguaje, con soporte para entrada image-text-to-text y plantilla de chat conversacional. No se introducen cambios estructurales respecto al base; el ajuste fino modifica unicamente los pesos. El tokenizador, el procesador y la plantilla de chat son identicos a los del modelo original, lo que facilita la sustitucion directa en pipelines existentes.

El entrenamiento utiliza VERVE-Train en modo "plain" sobre el checkpoint Qwen2.5-VL-7B-Instruct. La innovacion central es la incorporacion de consultas de busqueda visual negativas (sin objeto objetivo) en el conjunto de entrenamiento, de modo que el modelo aprende a verificar la presencia del objetivo en lugar de asumirla. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO adicionales. El paper asociado (arXiv 2612.00589) es la referencia para los detalles metodologicos completos.

## Capacidades

- Generacion de texto e interaccion conversacional multi-turno sobre imagenes.
- Busqueda visual verificada: evalua si un objeto objetivo esta presente en la imagen antes de responder, incluyendo casos negativos (objeto ausente).
- Respuesta a preguntas visuales (VQA) y descripcion de imagenes.
- Razonamiento multimodal sobre contenido visual y textual combinado.
- Soporte de plantilla de chat compatible con el ecosistema transformers y text-generation-inference.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling y function calling: no confirmadas en la informacion disponible; se heredarian del base Qwen2.5-VL-7B-Instruct, pero no se documentan en esta model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de inventario visual: el modelo puede comprobar si un producto concreto aparece en una imagen de estanteria o almacen y responder negativamente cuando no esta, reduciendo falsos positivos en sistemas de control de stock.
- Moderacion de contenido visual: deteccion de la presencia o ausencia de elementos prohibidos en imagenes enviadas por usuarios, con la ventaja de que el modelo ha sido entrenado para no asumir que el elemento siempre existe.
- Busqueda visual en catalogos: dado un objetivo descrito en texto, determinar si aparece en una imagen de catalogo o ficha de producto, y descartar coincidencias inexistentes.
- Asistencia en diagnostico por imagen: como capa de verificacion en pipelines donde se consulta si una determinada condicion visual esta presente, con menor riesgo de confirmacion erronea.
- Automatizacion de inspeccion de calidad: comprobar si un defecto o componente especifico aparece en fotografias de linea de produccion, incluyendo la respuesta "no presente".
- Sistemas de recuperacion aumentada por vision: integrar el modelo como verificador en pipelines RAG multimodales para confirmar que la imagen recuperada contiene realmente el objeto consultado.
- Investigacion en alucinacion multimodal: servir como checkpoint de referencia para medir el trade-off percepcion-alucinacion en busqueda visual, tal como propone el paper VERVE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 9-10 GB para pesos, aunque no se documentan cuantizaciones oficiales en la informacion disponible.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 5-6 GB para pesos, sujeta a la disponibilidad de versiones GGUF/AWQ no confirmadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) para inferencia en bf16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 y GPUs con 24 GB o mas en bf16; en GPUs de 12-16 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), endpoints compatibles. vLLM, llama.cpp y Ollama no se confirman en la informacion disponible, aunque al mantener la arquitectura Qwen2.5-VL serian tecnicamente plausibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERVE-7B-plain | 8,29 B | no disponible | Busqueda visual verificada (negativos) | Apache 2.0 | Hugging Face (44 descargas) |
| Qwen2.5-VL-7B-Instruct | ~8,3 B | no disponible | VLM generalista instruct | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Alternativas de busqueda visual verificada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros modelos especializados en busqueda visual verificada no esta disponible en la informacion proporcionada. El referente inmediato es el modelo base Qwen2.5-VL-7B-Instruct, del que VERVE-7B-plain hereda arquitectura y tokenizador, diferenciandose unicamente por el ajuste fino con consultas negativas.

## Limitaciones y advertencias

- El checkpoint es una variante "plain" de VERVE-Train; segun la model card, no incorpora las tecnicas adicionales de mitigacion que podrian existir en otras variantes del framework.
- Riesgo de alucinacion persistente: aunque el entrenamiento con negativos reduce el sesgo de asumir presencia, no lo elimina; en escenarios visuales ambiguos puede seguir produciendo falsos positivos.
- Sesgos conocidos: no documentados en la informacion disponible; se heredarian los del modelo base Qwen2.5-VL-7B-Instruct.
- Idiomas soportados no especificados; el rendimiento multilingue no esta garantizado mas alla del comportamiento del base.
- Longitud de contexto no documentada en esta ficha; debe consultarse la del modelo base antes de disenar pipelines con contexto largo.
- Adopcion muy baja (44 descargas, 0 likes) y fecha de creacion reciente en el momento de la consulta; no hay evidencia de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base y de los datos de entrenamiento del paper.
- No se documentan cuantizaciones oficiales ni formatos GGUF; el despliegue en hardware limitado requerira conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaorui638/VERVE-Qwen2.5-VL-7B-plain
- Paper (arXiv 2612.00589): https://huggingface.co/papers/2612.00589
- Pagina del proyecto: https://sean-xr.github.io/verve_project/
- Codigo: https://github.com/ExplainableML/verve
- Coleccion de checkpoints VERVE: https://huggingface.co/collections/xiaorui638/verve-models
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
