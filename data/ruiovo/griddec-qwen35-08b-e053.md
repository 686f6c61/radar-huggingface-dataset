# RUIOVO/griddec-qwen35-08b-e053

## Resumen

GridDec Qwen3.5 0.8B e053 es un modelo de clasificación de texto de tipo "decision index" desarrollado por RUIOVO. Se construye sobre el backbone de Qwen3.5-0.8B, al que se le añade un adaptador LoRA y una cabeza de lectura de opciones ("option readout") que devuelve probabilidades para un conjunto de opciones suministradas por el usuario. No es un modelo generativo al uso, sino un clasificador tipado orientado a la toma de decisiones entre alternativas discretas.

El modelo tiene 852.985.920 parámetros totales (backbone, adaptador y readout incluidos) y se distribuye en formato safetensors con licencia Apache 2.0. El entrenamiento se realizó sobre 181.422 grupos de decisión y 50.379.079 tokens de entrada, con exclusión previa de ítems de benchmarks públicos conocidos y derivados detectados, y verificación independiente del conjunto de datos congelado.

La relevancia del modelo es acotada: se trata de un artefacto experimental de autor único con cero descargas y cero likes en el momento de la ficha, orientado a un pipeline propietario (Decision Index 0.3) y no a un uso general. Su interés técnico reside en el enfoque de clasificación por opciones con lectura de probabilidades y en el límite de 16.384 tokens por campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-0.8B) con adaptador LoRA y cabeza de lectura de opciones (option readout) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por campo (límite del motor de inferencia; el contexto nativo del backbone no se especifica) |
| Tipos de cuantizacion | no disponible (el autor reporta ejecución en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye backbone, readout y adaptador) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3.5-0.8B, al que se añade un adaptador LoRA y una cabeza de lectura que produce probabilidades sobre las opciones proporcionadas. El motor de inferencia realiza un único forward pass por campo, con un límite de 16.384 tokens por campo; las entradas que exceden ese límite se reportan como no soportadas. Los pesos publicados incluyen el backbone, el readout y el adaptador.

El entrenamiento utilizó 181.422 grupos de decisión y 50.379.079 tokens de entrada. Antes del entrenamiento se excluyeron ítems de benchmarks públicos conocidos y derivados detectados, y un revisor independiente verificó los datos congelados y la codificación. El autor reporta una mejora de +15,57 puntos porcentuales en la puntuación de confirmación sobre 7.181 grupos retenidos con pesos de fuente equilibrados. No se detalla la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto con retorno de probabilidades sobre un conjunto de opciones suministradas por el usuario.
- Toma de decisiones tipada ("typed decision") entre alternativas discretas.
- Procesamiento de entradas de hasta 16.384 tokens por campo en un único forward pass.
- Reporte explícito de entradas no soportadas cuando exceden el límite de tokens.
- No se documentan capacidades de generación de texto, razonamiento abierto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de tickets de soporte por categoría predefinida: el modelo devuelve probabilidades sobre un conjunto cerrado de etiquetas, útil para enrutado automático en mesas de ayuda.
- Moderación de contenido con taxonomía fija: dado un texto y un conjunto de categorías de riesgo, el readout produce una distribución de probabilidad que puede umbralizarse para decisiones binarias o multinomiales.
- Etiquetado de datos a escala en pipelines de anotación: con 16.384 tokens por campo, puede procesar documentos largos en una sola pasada y asignar una etiqueta entre opciones predefinidas.
- Selección entre acciones en flujos de decisión automatizados: el modelo está diseñado para devolver probabilidades sobre opciones suministradas, lo que encaja en sistemas de decisión con alternativas discretas y umbrales configurables.
- Filtrado previo en pipelines de recuperación: clasificar pares consulta-documento como relevante o no relevante entre opciones cerradas antes de un reranking más costoso.
- Evaluación comparativa de modelos de decisión: el pipeline Decision Index 0.3 permite reproducir la ejecución pública y comparar la puntuación del modelo frente a otras variantes del mismo índice.

## Benchmarks y rendimiento

El autor reporta métricas internas del pipeline Decision Index 0.3, no benchmarks estándar de la comunidad:

| Metrica | Resultado |
|---|---|
| Puntuacion Decision Index 0.3 (run publico) | 19,3 |
| Solicitudes completadas | 140.620 |
| Respuestas exitosas | 140.377 |
| Solicitudes no soportadas | 243 |
| Mejora en puntuacion de confirmacion (7.181 grupos retenidos) | +15,57 puntos porcentuales |
| Tasa de acierto en ambas decisiones (250 casos emparejados) | de 6,37% a 2,37% |
| Recall de respuesta directa | de 24,75% a 5,94% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor ejecutó el modelo en BF16 sobre una única NVIDIA RTX 4090. Con 852,98 millones de parámetros, los pesos en BF16 ocupan aproximadamente 1,7 GB, más el overhead del runtime.
- GPU recomendadas: NVIDIA RTX 4090 (configuración reportada por el autor). Cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para BF16, aunque no se ha verificado.
- Cabe en GPU de consumo: sí, según la ejecución reportada en una RTX 4090.
- Opciones de despliegue: el autor documenta un motor propio (`readout_engine:ReadoutEngine`) con PyTorch 2.14.1+cu130, Transformers 5.17.0, PEFT 0.21.3 y FLA 0.6.0, con SDPA como atención. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reporta una ejecución de 140.620 solicitudes en el run público, pero sin cifras de latencia por petición.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (clasificadores de decisión con readout de opciones sobre backbone Qwen3.5). El modelo base Qwen3.5-0.8B es la referencia más directa, pero no se han publicado métricas comparativas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GridDec Qwen3.5 0.8B e053 | 852.985.920 | 16.384 tokens por campo (motor) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Alternativas de clasificacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental de autor único, con cero descargas y cero likes en el momento de la ficha; no hay evidencia de uso en producción por terceros.
- El pipeline de inferencia depende de un repositorio propietario (Decision Index, commit 25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d) y de un motor propio; no es un modelo plug-and-play con las herramientas estándar de Hugging Face.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- El límite de 16.384 tokens por campo es una restricción del motor, no necesariamente del backbone; las entradas que lo exceden se reportan como no soportadas.
- No se documentan sesgos conocidos, pero al ser un clasificador entrenado sobre un dataset no descrito en composición, el riesgo de sesgo por distribución de entrenamiento no puede evaluarse.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de calibración deficiente en las probabilidades de opciones; el autor reporta caídas en recall de respuesta directa (de 24,75% a 5,94%), lo que sugiere un comportamiento conservador que debe validarse por caso de uso.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento limita la evaluación de riesgos legales y de cumplimiento.
- Las métricas reportadas son internas del pipeline Decision Index y no comparables con benchmarks estándar de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RUIOVO/griddec-qwen35-08b-e053
- Resultados del run público: https://huggingface.co/datasets/RUIOVO/griddec-qwen35-08b-e053-results/tree/main/runs/griddec-qwen35-08b-e053
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
