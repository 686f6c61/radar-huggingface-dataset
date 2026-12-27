# ultimate-1113/OkiAI-Sarashina-3B

## Resumen

OkiAI Sarashina 3B es un ajuste fino de tipo instructivo del modelo japonés sbintuitions/sarashina2.2-3b-instruct-v0.1, desarrollado por el usuario ultimate-1113. El modelo está especializado en responder preguntas de un solo turno, en japonés y de forma breve, sobre la configuración ficticia de la "Wplace沖ノ鳥島Wiki", incluyendo datos como nombres de estaciones, fechas de apertura y resultados de carreras. No utiliza búsqueda en el wiki ni conjuntos de QA externos durante la inferencia: toda la información relevante se incorporó mediante ajuste fino supervisado sobre el modelo base.

Se distribuye en formato BF16 (~6,71 GB) junto con variantes cuantizadas en MLX de 8 y 4 bits y en GGUF, lo que permite ejecutarlo en GPUs de consumo y en equipos con memoria limitada. La relevancia actual es limitada fuera de su nicho: es un ejemplo de adaptación de un modelo japonés de 3,3 mil millones de parámetros a un corpus cerrado mediante QLoRA, con una evaluación granular y honesta de su exactitud en tareas de recuperación de hechos. Incluye advertencia explícita de que contiene información ficticia y no debe usarse para consultar hechos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base: Sarashina 2.2 3B Instruct) |
| Parametros totales | 3.355.609.600 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (evaluación BF16 con hasta 256 tokens; MLX/GGUF hasta 96 tokens) |
| Tipos de cuantizacion | BF16, MLX 8-bit, MLX 4-bit, GGUF |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16); MLX y GGUF en repositorios derivados |
| Modelo base | sbintuitions/sarashina2.2-3b-instruct-v0.1 |
| Vocabulario | Unigram (SentencePiece); tokenizer_class configurado como PreTrainedTokenizerFast |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

El modelo parte de Sarashina 2.2 3B Instruct de SB Intuitions, un transformer denso de 3.355.609.600 de parámetros con arquitectura de estilo Llama y vocabulario Unigram. El ajuste se realizó con QLoRA de rango 32 y alpha 64, actualizando 224 capas de proyección en 32 bloques; las actualizaciones se integraron en los pesos BF16 del modelo base.

El corpus de entrenamiento proviene de la "Wplace沖ノ鳥島Wiki" capturada el 27 de diciembre de 2026: 469 artículos divididos en 963 fragmentos. El procedimiento incluyó dos épocas de continuación preentrenada sobre el texto del wiki y 15 épocas de ajuste supervisado sobre pares pregunta-respuesta. El conjunto de QA se generó con Codex GPT-6 a partir de tablas y artículos originales, con verificación de que la respuesta fuera un fragmento literal del texto; de 18.132 pares, 17.413 se usaron para entrenamiento. No hubo revisión humana completa. Las etiquetas think propias del modelo base se mantienen dentro del chat template de Sarashina.

## Capacidades

- Respuesta breve a preguntas de un solo turno sobre la configuración ficticia del wiki, con foco en entidades, fechas, cifras y resultados.
- Capacidad conversacional en japonés heredada del modelo base sarashina2.2-3b-instruct.
- Explicación de texto en japonés y generación de texto general derivada del ajuste instructivo original.
- Soporte de chat template de Sarashina (incluye etiquetas think en el template heredado).
- No dispone de búsqueda en el wiki ni de recuperación externa durante la inferencia: todas las respuestas se basan en pesos ajustados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Consulta puntual de datos del wiki: el modelo responde a preguntas del tipo "¿qué fecha de apertura tiene X estación?" usando un prompt con la instrucción de responder según la configuración del wiki; apto para chatbots específicos del wiki.
- Automatización de FAQ para proyectos de worldbuilding: sirve como backend de preguntas frecuentes sobre entradas del wiki, con respuestas concisas listas para insertar en interfaces.
- Evaluación interna de pipelines de QA: por su evaluación exacta de respuesta literal, es útil como modelo de referencia en experimentos de ajuste fino de dominio.
- Asistente de juego o narrativa interactiva: en contextos donde los jugadores preguntan por datos de un universo ficticio, el modelo puede responder de forma consistente con la wiki.
- Inferencia local en portátiles Apple con MLX 4-bit: útil para pruebas en dispositivos de memoria moderada sin dependencia de la nube.
- Prototipado de agentes para wikis temáticos: encoder de peticiones de un turno en japonés que puede usarse en cadenas de herramientas antes de un agente más grande.
- Ejemplo didáctico de ajuste QLoRA en japonés: su documentación detallada del proceso y de la evaluación lo hace útil como caso de estudio reproducible.

## Benchmarks y rendimiento

Evaluación del autor: aciertos con coincidencia exacta (sin espacios externos) frente a la respuesta extraída del wiki, incluyendo números, unidades, nombres propios y puntuación.

| Formato | Preguntas coloquiales | Otra forma de preguntar | Parafraseo retenido | Valores actualizados |
|---|---:|---:|---:|---:|
| BF16 | 79 / 100 | 17 / 20 | 227 / 228 | 16 / 16 |

Evaluación adicional en un conjunto fijo: BF16 obtuvo 52/60 en parafraseo de hechos aprendidos, 3/20 en artículos cuyo texto solo se vio en la continuación preentrenada, 11/25 al marcar como desconocidos ítems sin confirmar y 1/9 al indicar que no se puede confirmar un hecho real a partir del material. Los tres últimos resultados usaron juicio automatizado de Codex GPT-6. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- BF16: pesos de unos 6,71 GB, más memoria de activaciones y caché KV; requiere aproximadamente 12-16 GB de VRAM en una GPU moderna para inferencia cómoda.
- MLX 8-bit y 4-bit: pensados para equipos Apple Silicon; el 4-bit reduce la huella a aproximadamente un cuarto del BF16 y puede caber en Macs de 16 GB o menos.
- GGUF: permite ejecución en CPU y en GPUs de consumo mediante llama.cpp u Ollama, ajustando la cuantización según memoria disponible.
- GPU recomendadas: RTX 3090/4090 (24 GB) o A100/H100 para BF16; GPUs de 8-12 GB para variantes cuantizadas.
- Opciones de despliegue: transformers con PyTorch (BF16/SDPA), MLX en Apple Silicon, llama.cpp/Ollama con GGUF y text-generation-inference (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| OkiAI Sarashina 3B | 3,36 B | no disponible | QA breve sobre configuración del wiki en japonés | MIT |
| Sarashina 2.2 3B Instruct | 3,36 B | no disponible en la información | Instructivo japonés general | MIT |
| Otros modelos japoneses de 3B | no disponible | no disponible | Instructivos generales | no disponible |

La comparativa con otros modelos de la misma clase no está documentada en la información proporcionada; el único punto de referencia fiable es el modelo base, del que este ajuste hereda arquitectura, vocabulario y licencia, añadiendo un corpus de dominio cerrado.

## Limitaciones y advertencias

- Contiene información ficticia: no debe emplearse para consultar hechos reales; el propio autor advierte de que confunde el texto del wiki con la realidad.
- Puede afirmar valores que no están en los artículos: está documentado en la model card.
- Bajo rendimiento en artículos vistos solo en la continuación preentrenada (3/20), por lo que no generaliza bien fuera del patrón de QA aprendido.
- No maneja bien las conversaciones multi-turno: la evaluación se realizó con una pregunta nueva por entrada y contexto de hasta 256 tokens.
- La evaluación del modelo base y de la auto-verificación dependió en parte de juicio por IA (Codex GPT-6), sin revisión humana completa del conjunto de QA.
- La wiki no se actualiza automáticamente: los pesos reflejan la captura del 27 de diciembre de 2026.
- La evaluación de actualizaciones cuenta con solapamiento con otros conjuntos (12 de 16 preguntas sobre carreras de caballos), lo que reduce su independencia.
- Licencia MIT para el modelo y el ajuste; conviene revisar los archivos LICENSE y LICENSE-Sarashina.txt para más detalles.
- No hay datos sobre sesgos específicos del ajuste, pero el modelo hereda los del corpus japonés del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B
- Variante MLX 8-bit: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-4bit
- Variante GGUF: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-GGUF
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1
- Wiki fuente: https://tech.wplaceoki.com/product/database/okidev/wiki/okinotorist/overview.md
- Licencia MIT del ajuste: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B/blob/main/LICENSE
- Licencia del modelo base: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B/blob/main/LICENSE-Sarashina.txt
- Checksums: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B/blob/main/SHA256SUMS
