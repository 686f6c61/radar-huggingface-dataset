# Outlier-Ai/Outlier-Nano-1.7B-MLX-4bit

## Resumen

Outlier-Nano-1.7B-MLX-4bit es una cuantización en 4 bits, en formato MLX, del modelo Qwen3-1.7B de Qwen (Alibaba). La publica el usuario Outlier-Ai y está pensada para ejecución local en Apple Silicon (chips de la serie M de Apple) mediante el framework MLX, con el objetivo de ofrecer inferencia offline en Mac sin depender de la nube.

El propio autor la describe como un artefacto de investigación de una línea anterior de modelos Outlier, ya superada por modelos más recientes de la misma familia (Nano 4B, Lite 9B, Quick 26B, Core 27B). La model card indica explícitamente que no se distribuye en la aplicación Outlier y que no es la descarga recomendada, por lo que debe tratarse como material de reproducibilidad histórica más que como opción de producción.

Por su tamaño (1,7B parámetros en el modelo base) y su cuantización a 4 bits, el interés práctico está en la inferencia en dispositivos con memoria unificada limitada, con soporte declarado para generación de texto, conversación, function calling y 15 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 1,7B (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); los tags mencionan también "awq", sin detalle del esquema exacto |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen3-1.7B: no se indican número de capas, tipo de atención, tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO. Lo único confirmado es que se trata de una cuantización a 4 bits realizada por Outlier-Ai sobre los pesos de Qwen/Qwen3-1.7B, con relación `quantized` respecto al modelo base y empaquetada para la librería MLX.

La model card advierte de que este repositorio es un artefacto de investigación que puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final, y pide tratar como provisionales las afirmaciones técnicas de revisiones anteriores de la ficha. No se documenta ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tags `conversational`, `chat`, `instruct`).
- Soporte declarado de function calling y tool use (tags `function-calling`, `tool-use`).
- Capacidad multilingüe en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline en Apple Silicon mediante MLX (tags `on-device`, `edge-ai`, `offline`, `apple-silicon`).
- No se declaran capacidades de visión, audio, modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno completamente offline mediante MLX, lo que resulta adecuado para escenarios con requisitos de privacidad en los que no se quiere enviar datos a la nube.
- Automatización con function calling en flujos locales: los tags de tool use permiten integrarlo en scripts o agentes que invoquen herramientas locales (sistema de archivos, APIs internas) sin conexión.
- Resumen y reescritura de documentos en el escritorio: por su tamaño reducido y su ventana de contexto (no disponible), es viable para tareas de resumen de textos cortos o medianos en un portátil con memoria unificada.
- Prototipado de aplicaciones de IA en Apple Silicon: sirve para validar pipelines MLX y comparar el efecto de la cuantización a 4 bits frente al modelo base Qwen3-1.7B antes de pasar a modelos mayores de la familia Outlier.
- Soporte multilingüe en herramientas internas: con 15 idiomas declarados, puede emplearse en asistentes de atención interna o traducción aproximada para equipos con documentación en varios idiomas.
- Reproducibilidad de experimentos: al ser un checkpoint de investigación preservado, es útil para reproducir resultados históricos de la línea Outlier Nano y documentar diferencias entre versiones.
- Clasificación y extracción de información estructurada: su tamaño permite ejecutar tareas de etiquetado o extracción de campos en lotes pequeños sobre hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los números de experimentos internos no corresponden a tests de release y no se incluyen en el repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no se proporciona una cifra oficial; el repositorio ocupa 1,9 GB, por lo que el peso en disco y la huella de memoria en inferencia serán del orden de esa magnitud, sin dato verificado.
- GPU recomendadas: Apple Silicon de la serie M (M1, M2, M3, M4), según los tags del repositorio; no se declara soporte para GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo: sí, está diseñado para Mac con chips de la serie M; no se especifica el mínimo de memoria unificada.
- Opciones de despliegue: librería MLX (formato nativo del repositorio). No se declaran conversiones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-Nano-1.7B-MLX-4bit | 1,7B (base) | No disponible | MLX 4-bit (safetensors) | Apache 2.0 | Artefacto de investigación, superado |
| Qwen/Qwen3-1.7B | 1,7B | No disponible | safetensors | Apache 2.0 | Modelo base original |
| Outlier-Nano-4B-MLX-4bit | 4B | No disponible | MLX 4-bit | No disponible en la información | Modelo distribuido en la app Outlier |
| Outlier-Lite-9B-MLX-4bit | 9B | No disponible | MLX 4-bit | No disponible en la información | Modelo distribuido en la app Outlier |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo superado: la propia model card indica que este repositorio es un artefacto de investigación de una línea anterior y que no es la descarga recomendada.
- No incluido en la aplicación Outlier: no forma parte de los modelos que se distribuyen en el producto.
- Posibles componentes experimentales: la ficha advierte de adaptadores, overlays o variantes de cuantización que no llegaron al producto final.
- Riesgo de alucinación: no se documenta evaluación de fiabilidad en la información disponible.
- Idiomas: aunque se declaran 15 idiomas, no hay datos de calidad por idioma.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar usos con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B también es Apache 2.0 según los metadatos; no se añaden restricciones adicionales en la información disponible.
- Plataforma: orientado exclusivamente a Apple Silicon con MLX; no hay soporte declarado para CUDA ni para otros formatos de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelos sucesores citados en la model card:
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
- Resultados de búsqueda web relacionados con "Outlier" (red de expertos y juegos de palabras, sin relación confirmada con este modelo): https://outlier.ai/, https://app.outlier.ai/login, https://app.outlier.ai/opportunities, https://playoutlier.com/, https://clipsie.app/play/
