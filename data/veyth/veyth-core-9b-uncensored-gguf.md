# Veyth/Veyth-Core-9B-Uncensored-GGUF

## Resumen

Veyth Core 9B Uncensored es una variante "abliterated" (sin los mecanismos de rechazo habituales) del modelo Qwen3.5-9B de Alibaba, publicada por el usuario Veyth en formato GGUF para ejecución local con llama.cpp. El modelo conserva la arquitectura y el conocimiento del modelo base, pero se han modificado los pesos mediante la herramienta Heretic 1.4.0 para eliminar las capas de censura, orientándolo a conversación sin filtros, escritura creativa y exploración de temas controvertidos.

El modelo tiene aproximadamente 8.953 millones de parámetros (unos 8,95 mil millones) y se distribuye en cuantización Q4_K_M (5,68 GB) junto con un "compañero de visión" opcional en BF16 (922 MB) que añade entrada de imágenes, lo que permite hacer preguntas sobre capturas de pantalla, documentos escaneados o fotografías. El prompt de sistema admite modo de razonamiento desactivable mediante el parámetro `--reasoning off`.

Aunque la licencia declarada es Apache 2.0, el autor no publica información sobre los datos de entrenamiento ni sobre el proceso de abliteración, y el modelo no tiene descargas ni likes en el momento de la publicación, por lo que debe tratarse como un artefacto experimental sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), no disponible el detalle de capas/atención |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración de referencia en la model card; no se confirma máximo nativo) |
| Tipos de cuantizacion | Q4_K_M (texto); BF16 para el compañero de visión (`mmproj`) |
| Idiomas soportados | No disponible (heredados de Qwen3.5-9B, no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (standalone) |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K_M del Qwen3.5-9B original, realizada con llama.cpp, y una modificación previa de los pesos mediante abliteración con Heretic 1.4.0. La abliteración elimina la dirección de activación asociada al rechazo, de modo que el modelo deja de negarse a responder solicitudes que el modelo base consideraría inapropiadas. El modelo base Qwen3.5-9B es un transformer denso de aproximadamente 8,95 mil millones de parámetros; no se detalla en la información disponible el número de capas, la configuración de cabezas de atención ni si utiliza atención lineal o algún esquema híbrido.

No se publica información sobre el dataset de entrenamiento, el número de tokens, la composición del corpus, ni si hubo fases de RLHF o DPO. El proceso de abliteración se documenta únicamente mediante la referencia a Heretic 1.4.0 y un aviso de cambios (`NOTICE`). No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El componente de visión se distribuye como un proyector multimodal `mmproj` en BF16 que se carga junto al modelo de texto y permite entrada de imágenes con un mínimo de 1.024 tokens visuales por imagen.

## Capacidades

- Generación de texto conversacional multi-turno sin filtros de rechazo (abliterated).
- Escritura creativa y de opinión sobre temas controvertidos, incluida la defensa de puntos de vista poco populares.
- Entrada multimodal opcional: descripción y lectura de imágenes, capturas de pantalla y documentos escaneados mediante el archivo `mmproj`.
- Procesamiento de imágenes con al menos 1.024 tokens visuales dedicados, lo que permite leer detalles finos (por ejemplo, números de billete o texto en pantalla).
- Modo de razonamiento configurable: puede desactivarse con `--reasoning off` para respuestas directas.
- Contexto de hasta 8.192 tokens en la configuración de referencia.
- Soporte de chat template y tokenizer incluidos en el propio GGUF.
- Ejecución completamente local y sin conexión (`--offline`), apta para entornos privados.
- No se documentan capacidades de tool calling, function calling, uso de agentes ni multi-step reasoning.

## Casos de uso

- Conversación local privada sin filtros: el modelo está diseñado para mantener diálogos sobre temas que otros modelos rechazarían, ejecutándose íntegramente en la máquina del usuario sin enviar datos a servidores externos.
- Escritura creativa y ensayística: la abliteración permite generar textos con puntos de vista impopulares o controvertidos sin que el modelo añada matices moralizantes; útil para guiones, artículos de opinión o narrativa.
- Lectura de capturas de pantalla y documentos: con el compañero de visión (922 MB), se puede subir una imagen (por ejemplo, un billete de tren o una factura) y preguntar por datos concretos como hora, estación o número de referencia; el ajuste `--image-min-tokens 1024` garantiza suficiente resolución visual.
- Investigación sobre seguridad y alineación: para investigadores que quieran estudiar el comportamiento de modelos abliterated frente a modelos alineados, este artefacto sirve como objeto de estudio reproducible con pesos públicos y checksums.
- Asistente offline en equipos con recursos limitados: con 5,61 GiB de VRAM en carga (Q4_K_M, texto), cabe en GPUs de consumo de gama media-alta y permite un asistente personal sin dependencia de la nube.
- Generación de texto en pipelines locales con llama.cpp: mediante `llama-cli` o `llama-server` se puede integrar como endpoint local compatible con la API de llama.cpp para tareas de generación de texto por lotes.
- Exploración de temas tabú en contexto educativo o de análisis de discurso: al no activar rechazos, el modelo puede generar contraargumentos o simulaciones de opiniones radicales que luego se analizan críticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (texto, Q4_K_M): 5,61 GiB al cargar; el autor recomienda dejar margen para la conversación y otras aplicaciones.
- VRAM estimada (texto + visión, Q4_K_M + BF16 `mmproj`): 6,75 GiB al cargar; el archivo de visión añade 922 MB.
- Medición de referencia: realizada en una NVIDIA L40S con llama.cpp b13874 y contexto de 8.192 tokens.
- GPU de consumo: cabe en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti 8 GB, RTX 4060 Ti 8 GB, RTX 3070 8 GB, RTX 4070 12 GB, RTX 4090 24 GB), siempre que se deje margen para el contexto; en GPUs de 6 GB no cabría la combinación texto + visión.
- GPU recomendadas: L40S (referencia del autor), A100, H100 para servidor; RTX 3090/4090 o superiores para estación de trabajo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, y compatibles como Ollama o LM Studio al ser GGUF), con soporte de `--mmproj` para visión y `--reasoning off` para desactivar el razonamiento.
- Latencia y throughput: no disponibles (no se publican cifras de tokens por segundo).
- Descarga: 6,60 GB en total para texto + visión; 5,68 GB solo texto; 922 MB solo el compañero de visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Veyth Core 9B Uncensored | ~8,95B | 8.192 (referencia) | GGUF Q4_K_M + mmproj BF16 | Apache 2.0 | Abliterated con Heretic 1.4.0; visión opcional; sin descargas ni validación pública |
| Qwen/Qwen3.5-9B (base) | ~8,95B | No disponible | Safetensors original | No disponible | Modelo base alineado; el autor enlaza el commit c202236... |
| Otros modelos abliterated de ~9B (familia Qwen) | Variable | Variable | GGUF | Variable | Existen variantes comunitarias, pero no se dispone de datos verificados en esta búsqueda |

La única comparación directa posible con los datos disponibles es frente al Qwen3.5-9B original: misma arquitectura y tamaño, pero con pesos modificados para eliminar rechazos; el resto de alternativas abliterated de tamaño similar no cuentan con datos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o éticamente cuestionable sin advertencia; no debe exponerse a usuarios no supervisados.
- Riesgo elevado de alucinación: al no disponer de benchmarks ni de información sobre el proceso de alineación posterior, no hay garantías cuantificadas de fidelidad factual.
- No se dispone de información sobre sesgos; hereda los posibles sesgos del modelo base Qwen3.5-9B, pero el efecto de la abliteración sobre ellos no está documentado.
- El contexto de referencia es de 8.192 tokens; no se confirma que el modelo soporte ventanas más largas en GGUF.
- Los idiomas soportados no están declarados; no se puede asumir un rendimiento multilingüe verificado.
- Aunque la licencia declarada es Apache 2.0, el autor remite al archivo `LICENSE` del repositorio y no detalla restricciones adicionales; el uso comercial debería revisarse contra la licencia del modelo base Qwen3.5-9B.
- Artefacto recién publicado (0 descargas, 0 likes al momento de la consulta): sin validación comunitaria ni informes de robustez.
- La ejecución en producción requiere gestionar manualmente la advertencia de contenido sensible, el filtrado de salida y la verificación de integridad (checksums SHA256 proporcionados).
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en flujos automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Veyth/Veyth-Core-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Commit del modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Licencia: https://huggingface.co/Veyth/Veyth-Core-9B-Uncensored-GGUF/blob/main/licenses/LICENSE
- Aviso de cambios (NOTICE): https://huggingface.co/Veyth/Veyth-Core-9B-Uncensored-GGUF/blob/main/NOTICE
- Checksums SHA256: https://huggingface.co/Veyth/Veyth-Core-9B-Uncensored-GGUF/blob/main/SHA256SUMS
- Archivo de texto Q4_K_M: https://huggingface.co/Veyth/Veyth-Core-9B-Uncensored-GGUF/blob/main/Veyth-Core-9B-v1-Q4_K_M.gguf
- Compañero de visión BF16: https://huggingface.co/Veyth/Veyth-Core-9B-Uncensored-GGUF/blob/main/mmproj-Veyth-Core-9B-v1-BF16.gguf
- Heretic 1.4.0 (herramienta de abliteración): https://github.com/p-e-w/heretic/releases/tag/v1.4.0
- llama.cpp b13874: https://github.com/ggml-org/llama.cpp/releases/tag/b13874
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Aplicación y API de Veyth: https://veyth.app
