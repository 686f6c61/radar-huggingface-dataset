# saurabh4269/Prism-4B-Nimbus-1213

## Resumen

Prism-4B-Nimbus-1213 es un ajuste fino del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario saurabh4269 y publicado bajo licencia Apache 2.0. Se trata de una adaptación orientada a la extracción de texto estructurado, entrenada mediante LoRA con enmascaramiento de pérdida únicamente en los tokens de completación (completion-only) sobre un conjunto de 24 documentos sintéticos. El modelo conserva congelados los pesos de visión del modelo base, por lo que hereda la capacidad image-text-to-text de Qwen3.5-4B.

El modelo está pensado para generar salidas JSON de forma greedy, con el modo de razonamiento (thinking) desactivado por defecto y con soporte opcional de aritmética documental a través de la plantilla de chat. Dado que el ajuste se realizó sobre un corpus sintético muy reducido y que el propio autor advierte que las respuestas numéricas pueden ser erróneas, debe considerarse un experimento de adaptación más que un modelo listo para producción.

Con 4.539.265.536 parámetros totales y un repositorio de 9,1 GB, el modelo se distribuye en formato safetensors para la librería transformers. Es relevante ahora como ejemplo de especialización ligera sobre un modelo multimodal compacto, útil para quienes exploran pipelines de extracción de información a partir de documentos con imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal que procesa entradas de imagen y texto. Sobre ese modelo base se aplicó un ajuste fino con LoRA de tipo completion-only, es decir, calculando la pérdida únicamente sobre los tokens generados por el modelo y no sobre el prompt. Los pesos de visión permanecieron congelados durante el entrenamiento, de modo que las capacidades de percepción visual son las del modelo original sin modificar.

El conjunto de entrenamiento consistió en 24 documentos sintéticos, y el autor indica explícitamente que no se usaron registros de SOB ni de competiciones de práctica. La generación se plantea en modo greedy para producir JSON, con el modo de razonamiento desactivado por defecto; la aritmética documental es una función opcional que se activa a través de la plantilla de chat. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Extracción de texto estructurado a partir de documentos, con salida en formato JSON generada de forma greedy.
- Procesamiento de entradas image-text-to-text heredado del modelo base Qwen3.5-4B.
- Generación de texto conversacional, según la etiqueta conversational del repositorio.
- Aritmética documental opcional activable mediante la plantilla de chat.
- Modo de razonamiento (etiquetas think) desactivado por defecto, activable de forma opcional.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos estructurados de facturas y recibos: el modelo puede recibir la imagen de un documento y devolver un JSON con los campos relevantes, aprovechando su entrenamiento específico en extracción de texto y su herencia multimodal.
- Digitalización de formularios escaneados: útil para convertir formularios en papel o PDF renderizados a imagen en registros JSON manejables por sistemas posteriores, gracias a la generación greedy que favorece salidas deterministas.
- Procesamiento de documentos administrativos en lotes: al estar ajustado sobre documentos sintéticos, puede emplearse como base para prototipos de pipelines de ingesta documental antes de escalar a corpus reales.
- Experimentación con adaptaciones LoRA multimodales: sirve como referencia para investigadores que quieran replicar un ajuste completion-only sobre Qwen3.5-4B con pesos de visión congelados.
- Extracción de tablas o totales con aritmética documental: la función opcional de aritmética vía plantilla de chat permite calcular sumas o totales sobre los datos extraídos, aunque con la advertencia de posibles errores numéricos.
- Generación de JSON para integración en APIs: al producir salidas JSON de forma controlada, puede conectarse a servicios que consuman datos estructurados extraídos de imágenes de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 9 GB solo para los pesos, más memoria para el procesador de visión y el contexto; en cuantización de 8 bits bajaría a unos 4,5-5 GB y en 4 bits a unos 2,5-3 GB, aunque el repositorio no ofrece versiones cuantizadas.
- GPU recomendadas: A100 o H100 para despliegues de producción en fp16; RTX 4090 (24 GB) para inferencia en fp16 con margen suficiente; RTX 3090 o RTX 4080 (16 GB) para fp16 ajustado o cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en fp16, y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits, siempre que se genere la cuantización a partir de los safetensors originales.
- Opciones de despliegue: transformers (librería indicada en el repositorio); vLLM, llama.cpp, Ollama y TGI no están confirmados para este modelo concreto y requerirían verificación, especialmente por el componente de visión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prism-4B-Nimbus-1213 | 4.539.265.536 | no disponible | Apache 2.0 | Hugging Face (saurabh4269) |
| Qwen/Qwen3.5-4B (modelo base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (Qwen) |
| Alternativas de extraccion documental multimodal de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones completas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se realizó sobre solo 24 documentos sintéticos, lo que limita la generalización a documentos reales y diversos.
- El propio autor advierte que las respuestas numéricas pueden ser erróneas, especialmente en la aritmética documental opcional.
- Riesgo de alucinación en la extracción de campos: al ser un ajuste pequeño, puede inventar valores ausentes o malformar el JSON.
- Los pesos de visión están congelados, por lo que la calidad de percepción visual depende enteramente del modelo base.
- No se especifican los idiomas soportados; se desconoce si el ajuste conserva el multilingüismo del modelo base.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento en tareas de extracción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (13 de diciembre de 2026), lo que sugiere que no ha sido validado por la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluación y el entrenamiento sobre datos sintéticos desaconsejan su uso en producción sin una validación exhaustiva previa.
- No se ofrecen versiones cuantizadas (GGUF, AWQ, GPTQ), lo que obliga a generarlas a partir de los safetensors si se necesita reducir memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Nimbus-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Qwen en Hugging Face: https://huggingface.co/Qwen
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
