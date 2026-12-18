# PeerReveal/PeerReveal

## Resumen

PeerReveal es un detector de texto especializado en revisión por pares (peer review) que clasifica una reseña en tres categorías: escritura humana, reescritura con IA o generación íntegra con IA. Lo desarrolla el grupo LeiLiLab (autores Zi Li, André V. Duarte y Lei Li) y se publica bajo licencia Apache 2.0. El modelo aborda un problema creciente en la integridad científica: la proliferación de revisiones generadas o asistidas por modelos de lenguaje en conferencias y revistas.

El repositorio contiene dos checkpoints en formato PyTorch (`.pt`): `peerreveal.pt`, entrenado con entrenamiento regular más adversarial, y `peerreveal_base.pt`, con entrenamiento regular únicamente. La tarea es de clasificación de texto en inglés, con pipeline `text-classification`.

La relevancia actual radica en su enfoque de generalización: el paper asociado (arXiv:2611.33555) propone aprender a generalizar en la detección de reseñas generadas por IA, un escenario donde los detectores genéricos suelen degradarse ante dominios, estilos o modelos generadores no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del backbone, el número de parámetros ni el volumen de datos de entrenamiento. Sí indica que existen dos variantes: `peerreveal.pt`, entrenada con entrenamiento regular más adversarial, y `peerreveal_base.pt`, entrenada solo con entrenamiento regular. La diferencia de rendimiento entre ambas (82,40 frente a 70,52 de Macro-F1 en tres clases sobre PeerShift) sugiere que el componente adversarial es clave para la generalización.

El paper asociado, "PeerReveal: Learning to Generalize in AI Peer Review Detection", se centra explícitamente en la generalización más allá de los datos de entrenamiento. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de RLHF o DPO (poco habituales en un clasificador de texto).

## Capacidades

- Clasificación de reseñas de revisión por pares en tres clases: humana, reescrita con IA y generada íntegramente con IA.
- Detección orientada a generalización en dominios y estilos no vistos durante el entrenamiento.
- Entrada multimodal en el flujo de inferencia: el script `detect.py` acepta un PDF del artículo, el texto de la reseña, el dominio (`--domain ml`) y la valoración (`--rating "Weak Accept"`), lo que indica que el modelo puede condicionarse al contexto del paper y a metadatos de la revisión.
- Soporte de evaluación reproducible mediante `scripts/reproduce_eval.sh` sobre el conjunto PeerShift.
- Idioma: únicamente inglés.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación de revisiones en conferencias: clasificar automáticamente las reseñas recibidas para marcar posibles casos de generación íntegra con IA antes de la discusión del comité de programa.
- Auditoría editorial de revistas científicas: filtrar reseñas sospechosas en flujos de revisión por pares de revistas, usando el PDF del artículo y los metadatos de la reseña como contexto.
- Detección de reescritura con IA: distinguir reseñas humanas reescritas por modelos de lenguaje de reseñas originales, un caso más difícil que la detección de texto puramente generado.
- Investigación en integridad científica: analizar corpus históricos de revisiones para estimar la prevalencia de asistencia por IA por dominio y año.
- Sistemas de alerta temprana en plataformas de preprint: integrar el detector en pipelines que revisan reseñas públicas antes de su publicación.
- Evaluación comparativa de detectores: usar PeerReveal como referencia en estudios que comparen detectores de texto generado por IA en el dominio académico, gracias a su evaluación sobre PeerShift.

## Benchmarks y rendimiento

| Modelo | PeerShift tres clases (Macro-F1) |
|---|---|
| PeerReveal (regular + adversarial) | 82,40 |
| PeerReveal-Base (regular) | 70,52 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparativas con detectores externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo).
- GPU recomendadas: no disponible.
- No se indica si cabe en GPU de consumo; al tratarse de un clasificador de texto, es plausible que sea ligero, pero no hay datos confirmados.
- Opciones de despliegue: el repositorio proporciona scripts de Python (`scripts/detect.py`, `scripts/reproduce_eval.sh`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Los detectores genéricos de texto generado por IA (por ejemplo, clasificadores basados en RoBERTa o detectores comerciales) no aparecen citados en la model card ni en los metadatos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeerReveal | no disponible | no disponible | 82,40 Macro-F1 (PeerShift) | Apache 2.0 | Hugging Face |
| PeerReveal-Base | no disponible | no disponible | 70,52 Macro-F1 (PeerShift) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés; las reseñas en otros idiomas quedan fuera de su ámbito.
- No se documentan sesgos conocidos, pero al ser un detector de IA puede producir falsos positivos sobre reseñas humanas con estilo muy formal o repetitivo.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificación errónea: la distinción entre humano y reescrito con IA es intrínsecamente ruidosa.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni condiciones de atribución más allá de las de la propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el repositorio está recién creado; conviene verificar la disponibilidad real de los checkpoints antes de usarlo en producción.
- No se especifica el backbone ni el tamaño, lo que dificulta estimar coste de despliegue y latencia.
- El identificador arXiv (2611.33555) y las fechas de creación (2026-12-18) son posteriores a la fecha habitual de publicación; verificar la vigencia del paper antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/PeerReveal/PeerReveal
- Paper: https://arxiv.org/abs/2611.33555
- Repositorio de código: https://github.com/LeiLiLab/PeerReveal-AI-Text-Detection
