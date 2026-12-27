# yyuanuw/PEAR-LIBERO-negatives-naive-tail-step17

## Resumen

PEAR-LIBERO-negatives-naive-tail-step17 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw, obtenido mediante fine-tuning completo de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (un modelo de la familia Qwen3.5 de 27.356.728.560 parámetros). El modelo se enmarca en la línea de trabajo PEAR (robótica con aprendizaje de observaciones basado en relaciones entre objetos) aplicada al benchmark LIBERO, y explora el uso directo de fallos como señal de entrenamiento mediante negativos off-policy y NLL negativa sobre tokens de fallo («naive push-down») en una formulación estándar de un solo optimizador.

Es relevante porque documenta un modo de colapso durante el entrenamiento: el checkpoint se continúa más allá de su parada de colapso registrada (reanudado desde el step 15) hasta el step 17, donde la cross-entropy de los tokens de éxito empieza a explotar (5,9 en el step 18, 11,5 en el 20 y ~55 en el 25). El propio autor advierte de que no es una política utilizable más allá del step 16. Se trata, por tanto, de un artefacto de investigación para estudiar estabilidad de entrenamiento, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, tag qwen3_5; transformer según la nomenclatura del modelo base) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de 27,36 mil millones de parámetros de la familia Qwen3.5 especializado en robótica sobre LIBERO. El fine-tuning es completo (no LoRA), en bf16, con SFT offline sobre 12.719 rollouts propios (de los cuales 2.815 son éxitos), hiperparámetros de learning rate 1,67e-6, batch de 32 y semilla 1234. No se usaron datos de LIBERO-Plus ni de PRO en el entrenamiento.

La innovación técnica del experimento es el uso directo de fallos: refuerzo de señal («RS») más un empuje hacia abajo ingenuo (NLL negativa sobre tokens de fallo) en su forma estándar de un solo optimizador. El checkpoint del step 17 continúa un entrenamiento que ya había alcanzado su parada de colapso registrada en el step 15, y evidencia la inestabilidad del esquema: la cross-entropy de los tokens de éxito crece de forma abrupta a partir del step 18.

## Capacidades

- Control robótico y predicción de acciones en entornos LIBERO, heredadas del modelo base y del ajuste sobre rollouts propios.
- Generación de texto en formato de política para decisiones de manipulación (pipeline declarado: robotics).
- Aprendizaje de observaciones con relaciones entre objetos (enfoque PEAR), según el tag y la descripción del modelo base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de estabilidad de entrenamiento: el checkpoint permite reproducir el inicio del colapso de la cross-entropy de tokens de éxito entre los steps 15 y 17, y analizar su progresión (5,9 en el 18, 11,5 en el 20, ~55 en el 25) para diseñar diagnósticos y umbrales de parada.
- Investigación sobre negativos off-policy: sirve como referencia experimental para evaluar formulaciones alternativas de pérdidas con tokens de fallo (por ejemplo, con dos optimizadores en lugar de uno, como sugiere el comentario «standard one-optimiser form»).
- Análisis de ablación de datos: al haberse entrenado sobre 12.719 rollouts propios con 2.815 éxitos y sin datos de LIBERO-Plus/PRO, permite comparar la contribución de datos generados propios frente a datasets ampliados.
- Reproducción de pipelines de SFT robótico: documenta hiperparámetros concretos (lr 1,67e-6, batch 32, seed 1234) útiles para diseñar réplicas de fine-tuning completo sobre el modelo base.
- Comparación con el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only para medir el efecto del entrenamiento adicional con negativos.
- Diagnóstico de fallos en políticas: los tokens de fallo y su pérdida asociada pueden usarse para estudiar qué patrones de acción conducen a errores en LIBERO.
- Uso como política desplegada en robots reales o simulados: no recomendado; el autor lo desaconseja explícitamente más allá del step 16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de rendimiento es la evolución de la pérdida de tokens de éxito durante el entrenamiento, que documenta el colapso:

| Step | Cross-entropy de tokens de éxito |
|---|---|
| 18 | 5,9 |
| 20 | 11,5 |
| 25 | ~55 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible en la información proporcionada. Como referencia de orden de magnitud, 27,36 mil millones de parámetros en bf16 ocupan aproximadamente 54,7 GB en disco, que coincide con el tamaño del repositorio.
- GPU recomendadas: no disponible. Por tamaño de pesos, el modelo no cabe holgadamente en una RTX 4090 (24 GB) en bf16; requeriría GPUs de 80 GB o cuantización, pero no hay datos confirmados en la información proporcionada.
- Cabe en consumer GPU: no disponible (requiere cuantización para GPUs de 24 GB o inferiores, y no se especifican los formatos soportados).
- Opciones de despliegue: no disponible (formato safetensors; no se anuncian integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-naive-tail-step17 | 27.356.728.560 | no disponible | Checkpoint de colapso documentado (no utilizable más allá del step 16) | no disponible | Hugging Face, 0 descargas, 0 likes |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | no disponible | no disponible | Modelo base de robótica LIBERO | no disponible | Hugging Face (referenciado como base_model) |
| yyuanuw/PEAR-LIBERO-negatives-naive-step15 | no disponible | no disponible | Checkpoint previo (steps 1-15) | no disponible | Hugging Face (referenciado en la model card) |

## Limitaciones y advertencias

- El autor indica explícitamente que no es una política usable más allá del step 16; este checkpoint (step 17) ya se encuentra dentro del régimen de colapso.
- El checkpoint se continúa más allá de su parada de colapso registrada, por lo que su pérdida de éxito está inestable y creciente.
- No se dispone de licencia declarada, lo que impide confirmar condiciones de uso comercial o de redistribución.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas ni limitaciones de contexto.
- Al entrenarse solo con 12.719 rollouts propios (2.815 éxitos) y sin datos de LIBERO-Plus/PRO, la cobertura del espacio de tareas puede ser limitada, aunque no hay mediciones publicadas.
- Es un artefacto de investigación con 0 descargas y 0 likes; no existe evidencia pública de validación externa.
- Los tags de la model card son «robotics», «libero» y «pear»; no se documentan capacidades adicionales fuera de ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-naive-tail-step17
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Checkpoint previo (steps 1-15): https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-naive-step15
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
