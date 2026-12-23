# yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch4

## Resumen

PEAR-LIBERO-negatives-outcome-conditioned-epoch4 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) en precisión bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, orientado a la manipulación robótica en el entorno de simulación LIBERO mediante aprendizaje supervisado offline (SFT) condicionado por el resultado de la trayectoria.

El modelo incorpora en el prompt un token de resultado (éxito o fracaso) y se entrena con datos propios generados por el propio agente: 12.719 rollouts, de los cuales 2.815 son éxitos. La propuesta metodológica, denominada PEAR (off-policy negatives via object-relation observation learning), busca aprovechar también las trayectorias fallidas como señal de aprendizaje, algo poco habitual en el ajuste supervisado clásico de políticas robóticas.

El checkpoint corresponde a la época 4 (final) del entrenamiento, con un tamaño de pesos de aproximadamente 27.360 millones de parámetros y un repositorio de 54,7 GB en formato safetensors. Es relevante ahora como evidencia experimental de aprendizaje con negativos fuera de política en robótica, aunque su naturaleza de checkpoint de investigación y la ausencia de datos públicos de evaluación limitan su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiqueta `qwen3_5` del Hub); detalles internos no disponibles |
| Parámetros totales | 27.356.728.560 (≈27,36 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Tamaño del repositorio | 54,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, que a su vez deriva de la familia Qwen3.5 según la etiqueta del Hub. No se dispone de información detallada sobre el número de capas, cabezas de atención, mecanismos de atención o si incorpora componentes específicos para robótica (como cabezas de acción o tokens discretizados). El ajuste se realizó como full fine-tune en bf16 sobre los pesos completos del modelo base.

El entrenamiento es un SFT offline condicionado por resultado: el prompt incluye un token que indica si la trayectoria es un éxito o un fracaso, de modo que el modelo aprende tanto de rollouts exitosos como fallidos. Según la model card, se usaron 12.719 rollouts propios (2.815 éxitos), con tasa de aprendizaje 1,67e-6, tamaño de lote 32 y semilla 1234. No se emplearon datos de LIBERO-Plus ni de PRO durante el entrenamiento. El checkpoint publicado corresponde a la época 4, la última del proceso.

## Capacidades

- Generación de texto y razonamiento en el dominio del modelo base Qwen3.5, no evaluado específicamente en esta ficha.
- Control robótico en el entorno LIBERO mediante condicionamiento por token de resultado (éxito o fracaso) en el prompt.
- Aprendizaje de políticas a partir de trayectorias negativas (off-policy negatives), según la metodología PEAR descrita por el autor.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación con datos fallidos: el checkpoint permite reproducir experimentos de SFT condicionado por resultado en LIBERO y comparar el efecto de incorporar negativos fuera de política frente a entrenar solo con éxitos.
- Evaluación de políticas robóticas en simulación: puede cargarse como política base en pipelines de evaluación de LIBERO para medir tasas de éxito en tareas de manipulación, siempre que se disponga del entorno y del protocolo de observación del modelo base.
- Estudio de condicionamiento por token de resultado: útil para analizar cómo el modelo modifica su comportamiento según la etiqueta de éxito o fracaso incluida en el prompt, por ejemplo en análisis de atribución o ablaciones.
- Generación de datos sintéticos de trayectorias: en un bucle de auto-mejora, el modelo puede proponer acciones condicionadas a un resultado deseado para ampliar el conjunto de rollouts de entrenamiento.
- Línea base para métodos de aprendizaje con refuerzo o preferencias: al ser un checkpoint de época 4 con negativos explícitos, sirve como punto de partida para comparar con DPO, RLHF o variantes de PEAR en robótica.
- Reproducibilidad de experimentos académicos: los hiperparámetros publicados (lr, batch, semilla, número de rollouts) permiten replicar el ajuste y validar resultados en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros a 2 bytes), más memoria para activaciones y caché KV; en la práctica se recomienda al menos 64-80 GB.
- Cuantización: no se han publicado versiones cuantizadas; con cuantización a 8 bits se estimarían unos 27-30 GB y a 4 bits unos 14-16 GB, pero son estimaciones no verificadas.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; en GPUs de consumo (RTX 4090 de 24 GB) solo sería viable con cuantización agresiva, no publicada.
- Opciones de despliegue: vLLM o TGI para servido en bf16 en GPU de 80 GB; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-outcome-conditioned-epoch4 | ≈27,36 mil millones | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) | Checkpoint de investigación, época 4, SFT con negativos |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | ≈27 mil millones (según nombre) | no disponible | no disponible | Hugging Face | Modelo base del que deriva este checkpoint |
| Qwen3.5 (familia base) | no disponible | no disponible | no disponible | Hugging Face | Arquitectura de referencia según la etiqueta del Hub |
| Otros modelos de robótica LIBERO | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta explícitamente como "research checkpoint"; no hay evidencia de validación en producción ni de evaluación pública.
- Sin datos de benchmarks: no se han publicado tasas de éxito en LIBERO ni métricas de ningún tipo en la información disponible.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Idiomas no disponibles: no se especifica el soporte multilingüe del modelo.
- Sesgos y alucinaciones: no evaluados; al ser un modelo de 27 mil millones de parámetros con base de lenguaje, puede presentar los sesgos y errores del modelo base, aunque su uso previsto es robótico y no conversacional.
- Dependencia del entorno: el condicionamiento por token de resultado y la metodología PEAR están diseñados para LIBERO; su transferencia a otros entornos o robots reales no está demostrada.
- Datos de entrenamiento limitados: 12.719 rollouts propios, de los cuales solo 2.815 son éxitos; el desequilibrio entre éxitos y fracasos puede sesgar la política hacia ciertos patrones.
- Repositorio grande (54,7 GB) y sin cuantizaciones publicadas, lo que dificulta su despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-outcome-conditioned-epoch4
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
