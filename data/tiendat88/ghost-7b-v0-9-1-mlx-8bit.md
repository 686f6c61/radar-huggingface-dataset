# Tiendat88/ghost-7b-v0.9.1-mlx-8bit

## Resumen

`ghost-7b-v0.9.1-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo `ghost-x/ghost-7b-v0.9.1`, realizada por el usuario de la comunidad Tiendat88 para su ejecución en equipos con chips Apple Silicon mediante `mlx-lm`. El modelo base es un transformer de 7.000 millones de parámetros con arquitectura de tipo Mistral, orientado a generación de texto y conversación, y con soporte para inglés y vietnamita. La conversión no está afiliada a los autores originales del modelo base.

El artefacto ocupa 7,69 GB en disco (el repositorio completo en Hugging Face suma 7,7 GB), frente a los 14,48 GB de los pesos originales, lo que lo hace apto para equipos Apple con memoria unificada moderada. La utilidad principal es ejecutar localmente un asistente conversacional de 7B en Mac sin depender de GPUs con arquitectura CUDA.

La relevancia de la publicación es acotada: se trata de un modelo recién subido con cero descargas y cero *likes* en el momento de la consulta, sin *benchmark* de calidad publicados en la información disponible, y con evaluación de la cuantización limitada a métricas de deriva (perplejidad y divergencia KL) sobre texto vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Mistral (según etiquetas del repositorio; detalles internos no disponibles) |
| Parametros totales | 7B (según el nombre del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en formato MLX; existe también una variante de 6 bits publicada por la comunidad |
| Idiomas soportados | Inglés (en) y vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `mlx`, formato de cuantización MLX) |

## Arquitectura y entrenamiento

El modelo de origen es `ghost-x/ghost-7b-v0.9.1`, de 7.000 millones de parámetros. Las etiquetas del repositorio indican arquitectura Mistral, pero la información disponible no detalla el número de capas, cabezas de atención, dimensión de *embedding* ni si se emplea atención con ventana deslizante. Tampoco se publican en esta ficha los detalles de entrenamiento del modelo base: número de tokens, composición del *dataset*, ni si se utilizaron técnicas de alineación como RLHF o DPO. La *model card* remite expresamente a la página original para consultar los detalles de entrenamiento, las limitaciones y la citación.

La aportación de esta publicación es exclusivamente la cuantización a 8 bits mediante las herramientas de `mlx-lm` para Apple Silicon. El autor de la conversión reporta métricas de deriva medidas sobre 30.660 tokens de texto vietnamita procedentes de las frases de test de FLEURS: perplejidad de 4,80 (idéntica a la del modelo original), divergencia KL de 0,0016 y acuerdo *top-1* de predicción del 98,3%. Para la variante de 6 bits, también publicada por la comunidad, los valores son 5,88 GB en disco, perplejidad 4,84, KL 0,0108 y acuerdo *top-1* del 95,8%. El autor advierte explícitamente de que estas cifras miden la deriva respecto al original y no la calidad de las respuestas, y que no se han evaluado otros idiomas distintos del vietnamita.

## Capacidades

- Generación de texto y conversación en inglés y vietnamita, con plantilla de chat gestionada por `mlx-lm` (`apply_chat_template`).
- Ejecución local en Apple Silicon mediante la librería `mlx-lm`.
- No hay evidencia en la información disponible de soporte de *tool calling*, función *calling*, razonamiento en varios pasos, modo de razonamiento explícito, visión, audio ni capacidades de agente.
- No se publican capacidades específicas de generación de código o matemáticas para esta versión.
- Compatibilidad con el ecosistema MLX (cripta de pesos cuantizados y cabecera de modelo en safetensors).

## Casos de uso

- **Asistentes conversacionales locales en Mac**: ejecución mediante `mlx_lm.chat` en un Mac con Apple Silicon, aprovechando que los pesos cuantizados ocupan 7,69 GB y que el flujo de trabajo no requiere GPU CUDA.
- **Prototipado de aplicaciones en Python con `mlx_lm`**: integración en scripts con `load` y `generate` para generar respuestas de chat a partir de `apply_chat_template`, útil en equipos de desarrollo con chip Apple.
- **Procesamiento de texto en vietnamita en local**: la evaluación de deriva se realizó precisamente sobre texto vietnamita, por lo que el modelo es aplicable a tareas de generación y resumen en este idioma en un entorno de desarrollo personal.
- **Evaluación comparativa de esquemas de cuantización**: permite reproducir la comparación entre 8 bits (7,69 GB, KL 0,0016) y 6 bits (5,88 GB, KL 0,0108) para decidir el compromiso entre tamaño y fidelidad al modelo original.
- **Investigación en inferencia sobre silicio de Apple**: caso de estudio para medir rendimiento y perplejidad de una cuantización MLX frente al modelo original, dado que el autor publica las métricas de deriva sobre FLEURS.
- **Entornos con presupuesto limitado de memoria toda**: el peso de 7,69 GB cabe en equipos con 16 GB de memoria unificada si se deja margen para el contexto y el tokenizador, lo que facilita su uso en portátiles Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica las siguientes métricas de deriva de la cuantización frente al modelo original, medidas sobre 30.660 tokens de vietnamita de las frases de test de FLEURS:

| Modelo | Tamano en disco | Perplejidad (↓) | KL (↓) | Acuerdo top-1 (↑) |
|---|---|---|---|---|
| Original (`ghost-x/ghost-7b-v0.9.1`) | 14,48 GB | 4,80 | – | – |
| `ghost-7b-v0.9.1-mlx-8bit` | 7,69 GB | 4,80 | 0,0016 | 98,3% |
| `ghost-7b-v0.9.1-mlx-6bit` | 5,88 GB | 4,84 | 0,0108 | 95,8% |

El propio autor advierte de que estos valores miden la deriva respecto al original y no la calidad de las respuestas, y que no se han medido en idiomas distintos del vietnamita.

## Requisitos de hardware

- **VRAM/memoria estimada para inferencia**: el tamaño del repositorio y de los pesos es de 7,69 GB; en memoria unificada de Apple se requiere al menos esa cifra más el espacio de contexto y el tokenizador. El repositorio completo en Hugging Face ocupa 7,7 GB.
- **GPU recomendadas**: equipos Mac con Apple Silicon compatibles con MLX (los proporcionados en la información no especifican modelos concretos de chip). No está preparado para GPUs CUDA en su formato MLX.
- **¿Cabe en GPU de consumo?**: sí, en el sentido de que cabe en la memoria unificada de equipos Apple con 16 GB o más; no es utilizable de forma directa con GPUs NVIDIA de consumo por el formato de cuantización MLX (se requeriría reconvertir).
- **Opciones de despliegue**: `mlx-lm` (CLI con `mlx_lm.chat` y API de Python `load`/`generate`). No hay indicación de soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| `Tiendat88/ghost-7b-v0.9.1-mlx-8bit` | 7B (nombre) | No disponible | MIT | Repo MLX, 0 descargas | Cuantización 8-bit, 7,69 GB |
| `Tiendat88/ghost-7b-v0.9.1-mlx-6bit` | 7B (nombre) | No disponible | MIT | Repo MLX de la comunidad | 5,88 GB, KL 0,0108 |
| `ghost-x/ghost-7b-v0.9.1` | 7B | No disponible | MIT | Repo original | 14,48 GB, perplejidad 4,80 en vietnamita |

Alternativas fuera de la familia ghost o de otros formatos de cuantización: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no afiliada a los autores originales; no se garantiza paridad con las actualizaciones del modelo base.
- La evaluación de la cuantización solo cubre vietnamita (30.660 tokens de FLEURS); no hay medición de deriva en inglés ni en otras tareas.
- La conocida deriva inherente a la cuantización es baja en 8 bits (KL 0,0016; acuerdo *top-1* del 98,3%), pero el autor señala que estas métricas no equivalen a calidad de respuesta.
- No hay resultados de *benchmarks* académicos publicados para esta versión.
- Desconocidos: longitud de contexto, detalles de arquitectura interna, entrenamiento del modelo base, sesgos, riesgo de alucinación y restricciones adicionales de uso más allá de la licencia MIT.
- La licencia MIT del modelo original se mantiene según indica el autor de la conversión, pero no se detallan condiciones adicionales; verifique la página del modelo base antes de uso comercial.
- El formato MLX limita el despliegue a entornos Apple Silicon y a la librería `mlx-lm`; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 *likes* en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/ghost-7b-v0.9.1-mlx-8bit
- Modelo base original: https://huggingface.co/ghost-x/ghost-7b-v0.9.1
- Variante de 6 bits del mismo autor: https://huggingface.co/Tiendat88/ghost-7b-v0.9.1-mlx-6bit
- Librería `mlx-lm`: https://github.com/ml-explore/mlx-lm
