# Xylolabs/gemma-4-12B-MLX-3bit

## Resumen
Xylolabs/gemma-4-12B-MLX-3bit es la versión cuantizada a 3 bits y formato MLX de google/gemma-4-12B, publicada por Xylolabs el 8 de diciembre de 2026. Se trata de un paquete de pesos derivado del modelo multimodal Gemma 4 12B Unified de Google DeepMind, convertido y cuantizado tras el checkpoint `1a2c77293925`, que ocupa 6,0 GB en el repositorio y se carga mediante la librería `mlx` (MLX-LM) para ejecución en Apple Silicon. El modelo resuelve el problema de ejecutar un modelo de 12B con entrada de texto e imagen en equipos con memoria unificada limitada, a costa de una degradación medible de calidad frente al original en BF16.

La relevancia de esta ficha reside en que el modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, ventana de contexto de hasta 256K tokens en los modelos medianos, soporte multilingüe en más de 140 idiomas, modo de razonamiento configurable con etiquetas think, multimodalidad nativa de imagen, vídeo y audio, y llamada nativa a funciones. La cuantización 3-bit de Xylolabs reduce el peso a 5,98 GB y cae por debajo de los 4,5 bits por peso, lo que la model card recomienda explícitamente para escenarios con memoria restringida. El pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (etiqueta del repo: `gemma4_unified`); el modelo base pertenece a la familia Gemma 4 |
| Parametros totales | 12B segun el identificador del modelo base; el recuento del repo no esta verificado y no se infiere del tamano de pesos |
| Parametros activos | No disponible |
| Longitud de contexto | 256K tokens segun la documentacion de Gemma 4 para modelos medianos (128K en modelos pequenos) |
| Tipos de cuantizacion | 3-bit MLX (esta variante); la familia de cuantizaciones de Xylolabs incluye tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion del modelo base; el campo `language` del repo no declara listado |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, librarian `mlx-lm`) |

## Arquitectura y entrenamiento
El modelo es una conversión cuantizada: Xylolabs toma los pesos instruct de `google/gemma-4-12B` y los convierte a MLX aplicando una cuantización de 3 bits, con un tamaño de 5,98 GB. El modelo original es un transformer multimodal de Google DeepMind integrado en la familia Gemma 4, que incluye variantes densas y MoE en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). En el modelo base, Gemma 4 12B Unified es "encoder-free": procesa texto, imagen, vídeo y audio con encoders nativos en lugar de módulos externos, mantiene soporte nativo del rol `system` y ofrece modos de razonamiento configurables con etiquetas think.

No se han divulgado en la información disponible los detalles concretos de datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO) ni la innovación especifica de la cuantización 3-bit de Xylolabs. Las métricas publicadas de cuantización se midieron con `mlx-lm` en NVIDIA H200 frente a BF16 sobre WikiText-2, chat y texto retenido; la 3-bit obtiene KL 0,179380 con top-1 del 85,35% en WikiText-2, KL 0,119189 con top-1 del 87,04% en chat y KL 0,208921 con top-1 del 83,25% en held-out.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento configurable (etiquetas think) en el modelo base.
- Entrada de imagen con soporte de relación de aspecto y resolución variable; el pipeline del repo es `image-text-to-text`.
- Entrada de audio y vídeo en el modelo base Gemma 4 12B Unified.
- Generación de código y capacidades agénticas mejoradas en la familia Gemma 4, con soporte nativo de función/llamada a herramientas.
- Soporte multilingüe en más de 140 idiomas según la documentación del modelo base.
- Soporte nativo del rol `system` para conversaciones más estructuradas.
- Ejecución local en Apple Silicon mediante MLX-LM.

## Casos de uso
- Inferencia local en portátiles Apple Silicon: el formato MLX de 5,98 GB permite cargar el modelo en MacBook con memoria unificada de 16-32 GB y usar `mlx_lm.generate` para generación interactiva sin GPU dedicada.
- Descripción y análisis de imágenes en dispositivos: el pipeline `image-text-to-text` permite tareas de captioning, extracción de información de capturas o imágenes escaneadas en flujos locales, ajustando la ventana de contexto disponible.
- Asistente de código con memoria restringida: en un entorno con poca VRAM o memoria unificada, la 3-bit ofrece un modelo de 12B con las capacidades de programación de Gemma 4 a costa de la pérdida de calidad tabulada (top-1 del 83-87% frente a BF16).
- Agentes y llamada a funciones: el soporte nativo de function calling y rol `system` del modelo base permite construir flujos agénticos de varios pasos; en producción conviene validar la tasa de acierto en herramientas por la cuantización agresiva.
- Procesamiento de documentos largos: con la ventana de 256K tokens del modelo base, se pueden resumir o consultar documentos extensos en local, siempre que el presupuesto de memoria permita instanciar el contexto.
- Prototipado y evaluación antes de desplegar el 4-bit o 8-bit: la 3-bit sirve para validar pipelines de MLX y estimar rendimiento, y luego cambiar a cuantizaciones de mayor precisión según la tolerancia a errores.

## Benchmarks y rendimiento
La model card publica métricas de fidelidad de cuantización frente a BF16 medidas en NVIDIA H200 con `mlx-lm`, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K no están disponibles).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,98 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% |
| Xylolabs MLX 4-bit | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% |
| Xylolabs MLX 6-bit | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% |
| Xylolabs MLX 8-bit | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% |

## Requisitos de hardware
- Tamaño de pesos de la variante 3-bit: 5,98 GB (6,0 GB en el repo), por debajo de 4,5 bits por peso; la model card la recomienda para uso con memoria limitada.
- Ejecución prevista en Apple Silicon mediante `mlx-lm`; no se especifican GPU compatibles concretas en la información disponible.
- No se han publicado estimaciones de VRAM por GPU (A100, H100, RTX 4090) ni de latencia o throughput para esta variante.
- Las métricas de cuantización se midieron en NVIDIA H200, pero la librería de despliegue declarada es MLX, no una pila de servidor CUDA.
- Opciones de despliegue: `mlx_lm.generate` con `mlx-lm`; los pesos son safetensors en formato MLX y no se declaran versiones GGUF ni compatibilidad con vLLM, TGI, Ollama o llama.cpp.
- Guía de ejecución específica disponible en el Model Zoo de Xylolabs.

## Comparativa con modelos similares

| Modelo | Peso repo | Contexto | Rendimiento (fidelidad vs BF16) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-3bit | 6,0 GB | 256K (base) | Top-1 83,25-87,04%; KL 0,12-0,21 | apache-2.0 | Hugging Face (304 descargas) |
| Xylolabs/gemma-4-12B-MLX-4bit | 6,90 GB | 256K (base) | Top-1 88,82-92,49%; KL 0,036-0,075 | apache-2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-MLX-8bit | 12,65 GB | 256K (base) | Top-1 97,16-98,00%; KL 0,0026-0,0068 | apache-2.0 | Hugging Face |
| google/gemma-4-12B (BF16, base) | No disponible | 256K | Referencia BF16 | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento en benchmarks de tareas estandar para comparar con modelos de otros fabricantes; la comparativa se limita a las cuantizaciones de la misma familia.

## Limitaciones y advertencias
- La cuantización 3-bit degrada de forma sustancial la fidelidad frente a BF16: KL en WikiText-2 de 0,179380 y top-1 del 85,35%, frente a 0,004251 y 97,52% de la 8-bit. No es apta cuando se requiera máxima precisión.
- Los benchmarks de tareas (razonamiento, código, matemáticas, multimodal) no están publicados en esta ficha; no hay evidencia numérica del rendimiento real en aplicaciones.
- El listado de idiomas no está declarado en el repo; el soporte de más de 140 idiomas proviene de la documentación del modelo base y puede no preservarse íntegramente tras la cuantización.
- Riesgo de alucinación propio de modelos generativos; se agrava con una cuantización agresiva y debe mitigarse con RAG o validación en producción.
- El rol `system`, la multimodalidad y el modo de razonamiento pertenecen al modelo base; no hay verificación específica de que la cuantización 3-bit preserve todas estas capacidades con calidad nominal.
- Licencia apache-2.0 en el repo, coherente con la documentación de Gemma 4; las condiciones completas de uso deben consultarse en la licencia oficial de Gemma 4 y en el archivo LICENSE del repositorio.
- Los pesos están en formato MLX; su uso fuera de Apple Silicon o de `mlx-lm` no está soportado en la información disponible.
- El recuento de parámetros del repo no está verificado y la ficha no infiere tamaño de pesos ni VRAM a partir de él.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-3bit/
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
