# wiltodelta/ai-text-humanizer

## Resumen

AI Text Humanizer 12B es una cuantización GGUF oficial del modelo de reescritura de estilo `wiltodelta/raiw-text-rewriter-12b`, afinado sobre `google/gemma-4-12B-it` (licencia Apache-2.0) y publicado por el desarrollador independiente wiltodelta. Su función es la transferencia de estilo factual: reescribir texto generado por IA para que suene a prosa humana concreta, preservando los hechos, las cifras y las listas que contiene el original.

El modelo va dirigido a un problema muy específico: reducir las marcas estilísticas de los textos sintéticos (construcciones plantilla, giros redundantes, ritmo uniforme) sin alterar la información verificable. El autor lo etiqueta explícitamente para tareas de "eliminación de marcas de agua de IA" y lo evalúa frente al detector GPTZero, algo que conviene leer con cautela respecto a las implicaciones éticas y de plataforma.

Es relevante ahora por tres motivos: es un modelo de 11,9 billones de parámetros de pesos completos disponible en cuantizaciones GGUF listas para `llama.cpp` y Ollama, cubre nueve idiomas (inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano) y su licencia Apache-2.0 permite uso comercial sin restricciones de peso. El tamaño de la longitud de contexto no está documentado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de `google/gemma-4-12B-it`, etiqueta `gemma4`) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits) publicadas en el repositorio; existe además variante MLX 4-bit por separado |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`raiw-text-rewriter-12b-v11-Q4_K_M.gguf`, `11.8 GiB` Q8_0, `6.9 GiB` Q4_K_M); checkpoint base en bf16 en repositorio aparte, MLX 4-bit |

## Arquitectura y entrenamiento

No hay documentación pública en la información proporcionada sobre la arquitectura interna (tipo exacto de atención, capas, configuración de contexto). Se sabe que el modelo deriva de `google/gemma-4-12B-it` y que el checkpoint concreto usado se identifica como `gemma4-12b-v11-2-dpo`, lo que sugiere un ajuste adicional con optimización de preferencias directa (DPO) sobre la base instructiva original. No constan datos sobre volumen de tokens, composición del dataset de entrenamiento ni si hubo etapas de RLHF adicionales.

Sí consta que el autor mantiene un conjunto de evaluación propio, la "RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11)", que mezcla 28 textos para evaluación head-to-head y una suite de 18 documentos para comprobar la preservación exacta de números y listas. Es decir, la línea de trabajo se centra en el equilibrio entre reescritura estilística y fidelidad factual, no en ampliar capacidades generales.

## Capacidades

- Generación de texto y reescritura de estilo en modo conversacional.
- Transferencia de estilo factual: conserva nombres, fechas, cifras y listas mientras modifica la redacción.
- Preservación exacta de datos numéricos y listas en modo API (la model card declara un 100 % en la suite de 18 documentos).
- Multilingüe en nueve idiomas, con evaluación bidireccional no inglesa mediante un clasificador NLI basado en mDeBERTa-v3.
- Compatible con `llama.cpp`, Ollama y LM Studio mediante GGUF, incluido un `Modelfile` que usa Q4_K_M.
- Etiquetas de tarea orientadas a parafraseo, paráfrasis y reescritura de marca de agua de IA.
- No se mencionan capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reescritura de borradores generados por modelos: tomar un texto asistido por IA y convertirlo en prosa humana manteniendo las cifras del original, limitando las construcciones de plantilla.
- Traducción de estilo entre registros: a partir de un texto formal o técnico en inglés, generar una variante más natural y coloquial conservando datos y listas.
- Edición de documentos con muchas cifras: informes financieros, notas de prensa o resúmenes de datos, donde la suite oficial comprueba que los números sobreviven intactos.
- Generación de material de marketing o copy para blogs: reescritura de párrafos generados por IA en nueve idiomas, con un `ollama run` en el flujo de trabajo del redactor.
- Evaluación de sistemas anti-detección: el propio autor lo usa contra GPTZero (50 % de tasa humana en 12 publicaciones reales), lo que sirve como banco de pruebas para estudiar cómo se detecta el texto sintético.
- Procesos internos de normalización de textos: convertir respuestas mecánicas de un asistente en variantes con estilo editorial antes de publicarlas en un CMS.
- Investigación sobre detección de IA: el modelo y el dataset `wiltodelta/ai-text-humanizer-bench` permiten entrenar o calibrar clasificadores y estudiar la robustez de los detectores.
- Prototipado de interfaces de reescritura: mediante Quants Q4_K_M y un `Modelfile` listo para Ollama, se puede integrar en un editor o en una CLI de reescritura sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Tarea | Metrica | Valor |
|---|---|---:|
| Humanización factual en 9 idiomas | Non-EN Bidirectional NLI (mDeBERTa-v3) | 99.1 % |
| Preservación de números y listas en modo API (N=18) | Exact Numeric & List Preservation | 100 % |
| Tasa humana ante GPTZero 5.0b (publicaciones largas y blogs reales, N=12) | Human Rate | 50 % |

No se han publicado otros resultados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Q4_K_M (4 bits, 6.9 GiB): unos 10 GB de RAM/VRAM recomendados por el autor.
- Q8_0 (8 bits, 11.8 GiB): al menos 16 GB de RAM/VRAM.
- GPU recomendadas: no especificadas. Por tamaño, cabe en tarjetas consumer con 12-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070 Ti Super/4080 16 GB) usando Q4_K_M; con 8 GB, el autor recomienda el modelo 4B (`wiltodelta/raiw-text-rewriter-4b`).
- Despliegue: `llama.cpp`, Ollama (`ollama run wiltodelta/ai-text-humanizer` y `hf.co/wiltodelta/ai-text-humanizer:Q4_K_M`), LM Studio; variante MLX 4-bit para Apple Silicon; demo en Spaces con ZeroGPU.
- Latencia y throughput: no disponibles.
- Consumo de red/almacenamiento: el repositorio completo ocupa 80,9 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `wiltodelta/ai-text-humanizer` (12B, GGUF) | ~11,9 B | no disponible | Reescritura estilística factual, 9 idiomas | Apache-2.0 | HF, Ollama, LM Studio, demo |
| `wiltodelta/raiw-text-rewriter-12b` (bf16) | ~11,9 B | no disponible | Mismo modelo en precisión completa | Apache-2.0 | HF |
| `wiltodelta/raiw-text-rewriter-4b` | ~4 B (no especificado) | no disponible | Versión compacta para equipos de 8 GB | no disponible | HF |
| `wiltodelta/raiw-text-rewriter-9b` (Qwen3.5-9B) | ~9 B (no especificado) | no disponible | Línea anterior para reproducir evaluaciones | no disponible | HF |

No constan otros modelos comparables de reescritura estilística factual en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como `verified: false` en el `model-index`; no hay terceros independientes.
- La tasa humana frente a GPTZero 5.0b es del 50 % en 12 muestras reales, es decir, la mitad de los textos sigue clasificándose como IA; no es un detector-irrelevante ni un garantía de bypass.
- Riesgo de pérdida de matiz semántico: el propio autor advierte que, aunque las cifras coincidan, el modelo puede alterar el significado (por ejemplo, convirtiendo una obligación futura en una acción ya realizada). Requiere revisión humana.
- Sesgos: no documentados explícitamente, aunque la reescritura hacia estilos "humanos" puede introducir variación estilística no controlada en textos técnicos o jurídicos.
- Advertencia de uso: la model card la presenta como herramienta de "eliminación de marcas de agua de IA"; su uso para ocultar el origen sintético de un texto puede violar políticas de plataformas, términos de servicio o normativa aplicable (transparencia sobre contenido generado con IA). Úsese bajo responsabilidad del usuario.
- Licencia Apache-2.0: permite uso comercial sin restricción de pesos, pero los modelos base (`gemma-4-12B-it`) están sujetos a las políticas de uso de Google asociadas, aunque el repo declara Apache-2.0.
- Tamaño del repositorio: 80,9 GB; en entornos con cuotas de almacenamiento hay que descargar solo los GGUF concretos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wiltodelta/ai-text-humanizer
- Modelo base en bf16: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Versión 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Versión 9B (Qwen3.5-9B): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Demo en Spaces: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Leaderboard: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Dataset: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Ollama Registry: https://ollama.com/wiltodelta/ai-text-humanizer
- GitHub (proyecto): https://github.com/wiltodelta/ai-text-humanizer
- GitHub (marcas de agua): https://github.com/wiltodelta/remove-ai-watermarks
- Página del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Sitio del proyecto: https://raiw.cc
