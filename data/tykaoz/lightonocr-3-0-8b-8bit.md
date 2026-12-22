# TyKaoz/LightOnOCR-3-0.8B-8bit

## Resumen

LightOnOCR-3-0.8B-8bit es una cuantización en 8 bits del modelo de reconocimiento óptico de caracteres (OCR) LightOnOCR-3-0.8B de LightOn AI, publicada por TyKaoz para su uso en Apple Silicon mediante la librería MLX. El modelo convierte imágenes de páginas en texto Markdown estructurado, incluyendo tablas representadas en HTML, y está orientado a la transcripción de documentos con un flujo de trabajo muy concreto: imagen de la página y prompt vacío.

La relevancia de esta variante radica en su tamaño reducido (~980 MB en el repositorio) y en su integración nativa con MLX y mlx-vlm, lo que permite ejecutar OCR de calidad en portátiles y equipos Mac con Apple Silicon sin depender de servicios en la nube. El modelo hereda la licencia Apache 2.0 del modelo base y soporta inglés y francés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` en la model card) |
| Parámetros totales | 0,8B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits, group size 64 (MLX) |
| Idiomas soportados | inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. La model card etiqueta el modelo con `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, aunque no se especifica si se trata de un transformer estándar o de una variante multimodal con codificador visual. Tampoco se indican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La variante publicada por TyKaoz es una cuantización de 8 bits con tamaño de grupo 64 realizada con MLX, que reduce el modelo base a aproximadamente 980 MB. La model card recomienda desactivar el modo de razonamiento (`--no-enable-thinking`), lo que indica que el modelo base incorpora etiquetas think, y sugiere renderizar las páginas a unos 2.048 px en el lado largo para obtener mejores resultados.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas.
- Generación de salida en Markdown estructurado.
- Conversión de tablas a HTML.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`).
- Soporte multilingüe limitado a inglés y francés.
- Modo conversacional según las etiquetas del repositorio.
- No se ha documentado soporte de tool calling, agentes, visión general, audio ni matemáticas avanzadas.

## Casos de uso

- Digitalización de documentos escaneados: el modelo convierte imágenes de páginas en Markdown listo para indexar o archivar, con tablas preservadas en HTML, lo que facilita su posterior procesado en pipelines de extracción de datos.
- Extracción de tablas financieras o administrativas: al generar HTML para las tablas, permite alimentar bases de datos o hojas de cálculo sin post-procesado manual complejo.
- Procesamiento local en macOS: gracias a MLX y a su tamaño de ~980 MB, puede ejecutarse en un Mac con Apple Silicon para OCR confidencial sin enviar documentos a la nube.
- Digitalización de documentación en inglés y francés: adecuado para archivos bilingües europeos, aunque no cubre otros idiomas.
- Integración en flujos de trabajo de investigación: permite transcribir artículos o informes escaneados a Markdown para su uso en herramientas de notas o repositorios de conocimiento.
- Preprocesado para RAG: la salida Markdown estructurada se puede trocear y vectorizar directamente para sistemas de recuperación aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 980 MB de pesos en 8 bits; el consumo real en memoria unificada será algo superior por el contexto y las activaciones.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no se documenta soporte para GPU NVIDIA en esta variante.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no se indica compatibilidad con GPU consumer NVIDIA en este formato.
- Opciones de despliegue: `mlx-vlm` (versión 0.8.5 recomendada en la model card) mediante `python -m mlx_vlm.generate`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TyKaoz/LightOnOCR-3-0.8B-8bit | 0,8B (no verificado) | no disponible | Apache 2.0 | MLX safetensors (8 bits) | Hugging Face, 24 descargas |
| lightonai/LightOnOCR-3-0.8B | 0,8B | no disponible | Apache 2.0 | no disponible | Hugging Face (modelo base) |
| Otros modelos OCR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base `lightonai/LightOnOCR-3-0.8B`, del que esta variante es una cuantización de 8 bits para MLX. No se dispone de datos de benchmarks ni de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y francés; no se ha documentado rendimiento en otros idiomas.
- El modelo está pensado para un uso muy específico: imagen de página con prompt vacío y modo de razonamiento desactivado. Usarlo con prompts complejos o con thinking activado puede degradar los resultados.
- Al ser una cuantización de 8 bits, puede presentar pequeñas pérdidas de precisión frente al modelo base, especialmente en tablas densas o texto pequeño.
- Requiere renderizar las páginas a unos 2.048 px en el lado largo; resoluciones muy distintas pueden afectar la calidad.
- Riesgo de alucinación en documentos con baja calidad de escaneo, manuscritos o layouts muy complejos; no se han publicado evaluaciones al respecto.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos del modelo original.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se documenta soporte para GPU NVIDIA ni para frameworks distintos de MLX, lo que limita su despliegue fuera de Apple Silicon.

## Enlaces

- [TyKaoz/LightOnOCR-3-0.8B-8bit en Hugging Face](https://huggingface.co/TyKaoz/LightOnOCR-3-0.8B-8bit)
- [Modelo base lightonai/LightOnOCR-3-0.8B](https://huggingface.co/lightonai/LightOnOCR-3-0.8B)
- [Repositorio MLX](https://github.com/ml-explore/mlx)
- [Sitio del autor TyKaoz](https://www.tykaoz.bzh)
