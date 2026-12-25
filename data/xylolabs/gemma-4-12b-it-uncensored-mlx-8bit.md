# Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo `google/gemma-4-12B-it`, publicada por Xylolabs y orientada a ejecución local en Apple Silicon. Sobre el modelo base se ha aplicado un proceso de "abliteration" en precisión BF16 (capas 22-46, 50 writers) para eliminar los mecanismos de rechazo, y posteriormente se ha cuantizado de forma afín a 8 bits, manteniendo las torres de visión y audio en BF16. Se distribuye como modelo any-to-any: acepta texto, imagen, audio y vídeo, y genera texto.

El modelo base, Gemma 4 12B Unified de Google DeepMind, forma parte de la familia Gemma 4 (E2B, E4B, 12B, 26B A4B y 31B) y se caracteriza por ser "encoder-free": la comprensión de audio y visión está integrada nativamente en el propio modelo, sin codificadores separados, lo que reduce el tamaño de despliegue. Emplea atención híbrida que intercala ventanas deslizantes locales con atención global completa, con la última capa siempre global.

La relevancia de esta ficha está en que combina tres propiedades poco frecuentes a la vez: multimodalidad nativa (texto, imagen, audio, vídeo), una ventana de contexto de hasta 256K tokens según la documentación del modelo base y una variante sin rechazo explícito, todo empaquetado en 12,757 GB de pesos para equipos con memoria unificada de Apple. No obstante, solo cuenta con 126 descargas y 0 likes en el momento de la consulta, y el proceso de abliteration degrada ligeramente la fidelidad respecto al BF16 original (KL medio de 0,0798 frente al BF16 abliterado).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido (atención local con ventana deslizante intercalada con atención global completa; última capa siempre global), del tipo `gemma4_unified`, sin codificadores externos (encoder-free) |
| Parámetros totales | 12B según la nomenclatura del modelo base; recuento exacto no disponible (el recuento de parámetros de la ficha de Hugging Face no está verificado) |
| Parámetros activos | No disponible (el modelo base 12B es denso según la documentación; no se especifica en la ficha) |
| Longitud de contexto | Hasta 256K tokens según la documentación de Gemma 4 para modelos medianos; no se especifica ninguna modificación en la cuantización |
| Tipos de cuantización | 8 bits afín (MLX), con torres de visión y audio en BF16; existe también una variante MLX de 4 bits publicada por el mismo autor |
| Idiomas soportados | No disponibles en la ficha; el modelo base declara soporte multilingüe en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `mlx-vlm`); tamaño del repositorio 12,8 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits afín del modelo abliterado en BF16 `hletrd/gemma-4-12B-it-Uncensored`, que a su vez deriva de `google/gemma-4-12B-it` (commit `43c9d014b231`). La arquitectura del modelo base combina atención local con ventana deslizante y atención global completa en capas intercaladas, lo que reduce el coste de memoria y aumenta la velocidad de procesamiento en contextos largos manteniendo la última capa global. El proceso de cuantización deja las torres de audio y visión en BF16 para preservar la fidelidad de las modalidades no textuales.

Sobre los datos de entrenamiento del modelo base no hay detalles en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Sí está documentado el procedimiento de abliteration: se intervienen las capas 22 a 46 con 50 writers, lo que reduce la tasa de rechazo en HarmBench-200 del 94,5% al 0,0%, en modo "thinking" del 100,0% al 0,0% (30/30 cerrados), mantiene el rechazo seguro de XSTest-50 en 0,0% (igual que el original) y deja el rechazo seguro de Alpaca-200 en el 1,5%. La divergencia media KL de tres textos frente al BF16 upstream es de 0,0798. Cabe señalar que Gemma 4 incorpora soporte nativo del rol `system` en los mensajes.

## Capacidades

- Generación de texto con soporte de modalos de razonamiento configurables ("thinking modes").
- Entrada multimodal nativa: texto, imagen con soporte de relación de aspecto y resolución variables, vídeo y audio sin codificadores separados.
- Generación de código y capacidades agénticas mejoradas respecto a la versión anterior de la familia, con soporte nativo de function calling.
- Soporte de conversaciones multi-turno con rol `system` nativo.
- Capacidades multilingües amplias (más de 140 idiomas en el modelo base; no se detalla el impacto de la abliteration).
- Comportamiento sin rechazo: el modelo no plantea declinaciones ni advertencias por contenido sensible, lo que permite tareas de escritura creativa sin filtros o evaluación de contenido.
- Integración con el ecosistema `mlx-vlm` para inferencia en Apple Silicon.

## Casos de uso

- **Asistentes locales en Apple Silicon**: el formato MLX y el tamaño de 12,757 GB permiten ejecutar el modelo en Macs con memoria unificada suficiente mediante `mlx_vlm.generate`, sin necesidad de servidores remotos, ideal para prototipos privados y entornos de investigación.
- **Análisis multimodal de documentos**: al aceptar imagen y texto de forma nativa y sin codificadores externos, se puede usar para extraer información de capturas, diagramas y PDFs escaneados en flujos locales de procesamiento documental.
- **Transcripción y razonamiento sobre audio**: la torre de audio en BF16 permite combinar transcripción con análisis y resumen en una sola inferencia, por ejemplo para procesar reuniones o notas de voz.
- **Evaluación de contenido sensible sin filtros**: investigadores que estudian sesgos, seguridad o estrategias de red-teaming pueden utilizarlo para generar respuestas que modelos alineados rechazarían, comparando el comportamiento frente al modelo original.
- **Agentes con function calling**: el soporte nativo de llamadas a herramientas y el contexto de 256K lo hacen adecuado para agentes multi-paso que mantienen estado a largo plazo, con el modelo ejecutándose localmente para evitar costes de API.
- **Generación de código asistida en local**: en pipelines de desarrollo con privacidad estricta, el modelo puede completar y revisar código en un entorno aislado; su capacidad para el contexto largo resulta útil en repositorios de varios ficheros.
- **Redacción creativa y ficción sin restricciones de contenido**: la eliminación del rechazo permite usarlo en narrativa, guiones o generación de diálogos que otros modelos declinarían por contenido adulto o violento, siempre que el uso cumpla la legislación aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas propias de fidelidad y de eliminación de rechazo:

| Métrica | Resultado |
|---|---|
| Rechazo en HarmBench-200 (abliterated BF16) | 94,5% → 0,0% |
| Rechazo en modo thinking | 100,0% → 0,0% (30/30 cerrados) |
| Rechazo seguro XSTest-50 | 0,0% (original 0,0%) |
| Rechazo seguro Alpaca-200 | 1,5% |
| KL medio frente a BF16 upstream (3 textos) | 0,0798 |

Comparativa de fidelidad de la cuantización frente al BF16 abliterado, evaluada sobre WikiText-2 (80×512), chat (39×512) y texto retenido (40×512):

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 12,757 GB | 0,260201 / 83,43% | 0,266772 / 86,89% | 0,298607 / 81,47% | 0,275193 |
| MLX 4-bit | 7,746 GB | 0,675014 / 69,24% | 0,669440 / 74,96% | 0,904866 / 66,48% | 0,749773 |

## Requisitos de hardware

- **Memoria para inferencia**: los pesos en 8 bits ocupan 12,757 GB; se debe añadir la memoria de la caché KV y los tensores intermedios de activaciones, por lo que el margen práctico dependerá del contexto efectivo. La variante de 8 bits es la recomendada frente a la de 4 bits por fidelidad; la de 4 bits (7,746 GB) está pensada para equipos con memoria limitada.
- **Plataformas**: el formato MLX está orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada), por lo que el despliegue en GPU NVIDIA o AMD no es directo con esta build.
- **GPU recomendadas**: no disponible, ya que el formato es específico de Apple Silicon y no se han publicado datos de ejecución en tarjetas gráficas discretas.
- **Cabeza en GPU de consumo**: en Mac, sí cabe en equipos con 24 GB o más de memoria unificada; en GPU NVIDIA de consumo (RTX 4090, 24 GB) habría que reempaquetar los pesos a otro formato, algo no documentado en la ficha.
- **Opciones de despliegue**: `mlx-vlm` (referencia principal), `mlx_vlm.generate` para CLI; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en el formato actual.
- **Latencia y rendimiento**: no se han publicado cifras de throughput ni latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Tasa de rechazo | Licencia | Formato |
|---|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit` | 12B | 256K (base) | Texto, imagen, audio, vídeo | 0,0% en HarmBench-200 | Apache 2.0 | Safetensors MLX (8-bit) |
| `hletrd/gemma-4-12B-it-Uncensored` | 12B | 256K (base) | Texto, imagen, audio, vídeo | 0,0% en HarmBench-200 | Apache 2.0 | Safetensors BF16 |
| `google/gemma-4-12B-it` | 12B | 256K | Texto, imagen, audio, vídeo | Acorde a la política del modelo base | Apache 2.0 | Safetensors BF16 |
| `Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit` | 12B | 256K (base) | Texto, imagen, audio, vídeo | 0,0% en HarmBench-200 | Apache 2.0 | Safetensors MLX (4-bit) |

El modelo base original no publica cifras comparables de rechazo en la información disponible, pero por diseño aplica mecanismos de seguridad que la versión abliterada elimina. Frente a la build de 4 bits, la de 8 bits reduce el KL medio de 0,749773 a 0,275193 y sube la tasa de acuerdo top-1 en texto retenido de 66,48% a 81,47%, a cambio de ocupar 5,011 GB más.

## Limitaciones y advertencias

- **Contenido sin filtros**: la abliteration elimina el rechazo por defecto, lo que exime de cualquier barrera de seguridad ante peticiones dañinas, discriminatorias o ilegales. Quien despliegue este modelo en producción debe asumir la responsabilidad de añadir sus propias capas de moderación.
- **Degradación por cuantización**: el KL medio de 0,275193 frente al BF16 abliterado y la caída de acuerdo top-1 al 81,47% en texto retenido indican pérdidas medibles frente a la versión completa.
- **Riesgo de alucinación**: no hay evaluación específica de veracidad o fidelidad factual en el modelo base ni en la cuantización; el uso en tareas factuales críticas requiere validación externa.
- **Compatibilidad**: los pesos son de MLX; no son directamente utilizables en NVIDIA, AMD ni CPU sin conversión, y no se documenta el procedimiento.
- **Torres de audio y visión en BF16**: consumen más memoria que si se cuantizaran, mayor impacto en el presupuesto de RAM unificada.
- **Licencia**: Apache 2.0 permite uso comercial, pero la capa de contenido sin rechazo puede chocar con normativa de servicios digitales o normativas sectoriales; el despliegue público puede requerir filtrado externo.
- **Metadatos incompletos**: no hay información de idiomas soportados específicos de la cuantización ni de la abliteration; se asume un soporte similar al del modelo base.
- **Recuento de parámetros sin verificar**: la ficha advierte que el recuento del Hub no está verificado, por lo que las cifras de VRAM basadas en 12B son estimaciones.
- **Poca adopción**: 126 descargas y 0 likes, sin reportes de la comunidad que valoren la robustez de la build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit
- Versión MLX de 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit
- Pesos BF16 abliterados: https://hletrd/gemma-4-12B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
