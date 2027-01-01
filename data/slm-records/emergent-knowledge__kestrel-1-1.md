# SLM-Records/Emergent-Knowledge__kestrel-1.1

## Resumen

Kestrel 1.1 es un modelo de lenguaje base en inglés de 98,6 millones de parámetros entrenado desde cero por Emergent Knowledge. Emplea una arquitectura híbrida recurrente de 24 capas que combina capas Gated DeltaNet-2 con capas de atención con query agrupada, y está pensado exclusivamente para completado de texto mediante predicción del siguiente token, sin ajuste de instrucciones.

La versión 1.1 comparte arquitectura, tokenizador y los primeros 90.000 millones de tokens brutos de entrenamiento con Kestrel original, pero prolonga la fase de enfriamiento hasta 50.000 millones de tokens (frente a 20.000 millones en la versión anterior). El resultado es una mejora en los tres componentes públicos del Open SLM Intelligence Index, que pasa de 26,45 a 28,45 puntos.

Su relevancia radica en demostrar hasta qué punto un modelo por debajo de los 100 millones de parámetros puede mejorar ampliando la fase de cooldown y revisando la mezcla de datos, con una ventana de contexto de 2.048 tokens y una licencia Apache 2.0 que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido recurrente: 24 capas, mezcla 3:1 de Gated DeltaNet-2 y atención GQA |
| Parametros totales | 98.631.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32, safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con custom_code) |

Detalles adicionales de la arquitectura publicados por el autor:

| Componente | Especificacion |
|---|---|
| Anchura oculta | 576 |
| Capas recurrentes | 18, con 4 cabezas de anchura 128 |
| Capas de atencion | 6, con 9 cabezas de consulta y 3 de clave/valor de anchura 64 |
| Capas feed-forward | SwiGLU con anchura intermedia de 1.088 |
| Residuales | Block Attention Residuals en 8 bloques de 3 capas |
| Memoria | TN-gram de órdenes 2-5, rango 224, antes de las capas 2 y 18 |
| Tokenizador | BPE de 4.100 tokens, ampliado a 4.160 filas |
| Peso en FP32 | ~395 MB |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido recurrente: cada grupo de cuatro capas combina tres capas Gated DeltaNet-2 (recurrentes con estado lineal) con una capa de atención con query agrupada. Las embeddings de entrada se reutilizan como pesos de salida (weight tying). Además incorpora Block Attention Residuals en 8 bloques de 3 capas, memorias TN-gram de órdenes 2 a 5 con rango 224 aplicadas antes de las capas 2 y 18, y un tokenizador BPE de vocabulario pequeño (4.100 tokens).

El entrenamiento procesó 140.000 millones de tokens brutos distribuidos en 73.890 millones de posiciones forward. En la primera etapa se aplicó superposición de tokens (token superposition), reduciendo progresivamente el tamaño de grupo de siete tokens a dos para procesar varios tokens por posición. En la segunda etapa cada token ocupó una posición y se redujo la tasa de aprendizaje a lo largo de 50.000 millones de tokens, frente a los 20.000 millones de la versión original. También se revisó la mezcla de datos, por lo que la comparación con Kestrel mide el efecto combinado de ambos cambios. Las fuentes y proporciones de muestreo no se han hecho públicas.

El optimizador empleado fue MuonEq-R junto con AdamW, sobre una GPU RTX PRO 6000 Blackwell. Los pesos publicados corresponden al paso final de preentrenamiento (218.305), con una pérdida de validación retenida de 1,9528 nats por token.

## Capacidades

- Generación de texto mediante completado de pasajes (predicción del siguiente token).
- Razonamiento básico y conocimiento general de nivel reducido, evaluado en ARC-Easy, ARC-Challenge, HellaSwag y PIQA.
- Aritmética elemental, evaluada con ArithMark-3 (45,30%).
- Modelado de secuencias largas dentro de su ventana de 2.048 tokens, con memoria recurrente y TN-gram.
- Solo inglés; no hay soporte multilingüe declarado.
- No dispone de modo de razonamiento (thinking), visión, audio ni capacidades multimodales.
- No soporta tool calling ni function calling: es un modelo base sin ajuste de instrucciones.
- No está orientado a uso agéntico ni a razonamiento multi-paso supervisado.

## Casos de uso

- Completado de texto en aplicaciones de escritura asistida: el modelo puede continuar pasajes en inglés con prompts de contexto, útil para autocompletado de párrafos en editores o generadores de texto donde no se requiere diálogo.
- Prototipado de investigación en arquitecturas híbridas: al combinar Gated DeltaNet-2, Attention Residuals y TN-gram en un modelo pequeño, sirve para reproducir y estudiar estas técnicas con recursos limitados.
- Experimentos de destilación y ajuste fino: con 98,6 millones de parámetros y licencia Apache 2.0, es una base asequible para fine-tuning supervisado en dominios concretos (por ejemplo, clasificación de texto o generación especializada) antes de escalar a modelos mayores.
- Evaluación comparativa de recetas de entrenamiento: permite medir el impacto de fases de cooldown más largas y mezclas de datos revisadas sobre benchmarks estandarizados como HellaSwag o PIQA.
- Generación de datos sintéticos en pipelines internos: su bajo coste de inferencia permite producir continuaciones de texto para aumentar datasets de entrenamiento o validación en inglés.
- Despliegue en entornos con recursos muy limitados: al ocupar unos 395 MB en FP32 y un tamaño de repositorio de 0,4 GB, puede ejecutarse en CPU o en GPU de gama baja para tareas de generación de texto sin requisitos de baja latencia estrictos.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con `lm-eval` 0.4.12 en configuración zero-shot y con la misma puntuación para ambos modelos:

| Benchmark | Kestrel | Kestrel 1.1 |
|---|---:|---:|
| ARC-Easy | 56,86% | 57,79% |
| ARC-Challenge | 28,67% | 28,75% |
| HellaSwag | 41,93% | 43,40% |
| PIQA | 66,54% | 68,23% |
| ArithMark-3 | 42,00% | 45,30% |
| Intelligence Index (3-bench) | 26,45 | 28,45 |

Notas metodológicas del autor: el índice promedia tres puntuaciones ajustadas por azar de HellaSwag, PIQA y ARC (que combina Easy y Challenge con el mismo peso); ArithMark-3 se reporta por separado. La puntuación oficial del leaderboard puede diferir porque el equipo del leaderboard retiene ArithMark-4.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (98.631.096 parámetros), más el estado de la caché recurrente y de atención para 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo se entrenó en una RTX PRO 6000 Blackwell, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU, dado su tamaño inferior a 100 millones de parámetros.
- Opciones de despliegue: PyTorch con `transformers` (requiere `trust_remote_code=True` por el código personalizado); no se han publicado conversiones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte de que la generación recalcula el prefijo en cada paso, por lo que las completaciones más cortas son más rápidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Kestrel 1.1 | 98,6 M | 2.048 | Apache 2.0 | Hugging Face (SLM-Records / Emergent-Knowledge) |
| Kestrel | 98,6 M (misma arquitectura) | 2.048 | Apache 2.0 | Hugging Face (Emergent-Knowledge/kestrel) |
| Alternativas de <150 M parámetros | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

Dentro de la familia, Kestrel 1.1 supera a Kestrel en todos los benchmarks publicados (HellaSwag 43,40% frente a 41,93%; PIQA 68,23% frente a 66,54%; ArithMark-3 45,30% frente a 42,00%) con el mismo número de parámetros y el mismo tokenizador. No se han aportado comparaciones con modelos de otros laboratorios.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones ni mantiene diálogo; el autor recomienda usarlo solo para completar texto a partir de un inicio de pasaje.
- Riesgo de alucinación: el autor advierte explícitamente de que el texto generado puede contener errores factuales.
- Solo inglés: no hay soporte multilingüe declarado; el vocabulario BPE de 4.100 tokens está orientado al inglés.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Rendimiento académico bajo en tareas de razonamiento: ARC-Challenge en 28,75% y HellaSwag en 43,40%, propios de un modelo de menos de 100 millones de parámetros.
- Requiere `trust_remote_code=True` por el código personalizado (Gated DeltaNet-2, Attention Residuals, TN-gram); el autor recomienda revisar el código antes de habilitarlo.
- Generación ineficiente por recálculo del prefijo en cada paso.
- Mezcla de datos de entrenamiento no pública, lo que dificulta auditar sesgos o contaminación.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero no hay garantías adicionales por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Emergent-Knowledge__kestrel-1.1
- Modelo original Kestrel: https://huggingface.co/Emergent-Knowledge/kestrel
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Attention Residuals: https://arxiv.org/abs/2603.15031
- TN-gram: https://arxiv.org/abs/2606.08347
- Token-Superposition Training: https://arxiv.org/abs/2605.06546
- MuonEq: https://arxiv.org/abs/2603.28254
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
