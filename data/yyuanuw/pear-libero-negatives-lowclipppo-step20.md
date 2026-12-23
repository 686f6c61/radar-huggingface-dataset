# yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-step20

## Resumen

PEAR-LIBERO-negatives-lowclipPPO-step20 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) en precisión bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, que a su vez deriva de la familia Qwen3.8-27B. El modelo está orientado a la pipeline de robótica y al benchmark LIBERO, un conjunto de tareas de manipulación robótica de propósito general.

El checkpoint explora el uso directo de fallos (rollouts negativos) durante el entrenamiento: según la model card, se entrenó con SFT offline sobre 12.719 rollouts propios, de los cuales 2.815 fueron éxitos, aplicando un esquema de PPO con lower-clip ("push-down") en forma estándar de un solo optimizador, en el paso 20. No se incluyeron datos de LIBERO-Plus ni de PRO en el entrenamiento. Por su naturaleza de checkpoint de investigación en un paso temprano del proceso, su relevancia es experimental y no de producción.

El modelo tiene 27.356.728.560 parámetros (aproximadamente 27,36 mil millones) y un tamaño de repositorio de 54,7 GB, coherente con pesos en bf16. No se dispone de información sobre la longitud de contexto, los idiomas soportados ni la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 / Qwen3.8 (tag `qwen3_5`); detalles internos no disponibles |
| Parámetros totales | 27.356.728.560 (~27,36 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Pipeline | robotics |
| Tamaño del repositorio | 54,7 GB |
| Precisión de entrenamiento | bf16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3.8-27B, etiquetada en el Hub como `qwen3_5`, con 27,36 mil millones de parámetros. No se dispone de detalles sobre si emplea atención completa, atención lineal u otra variante, ni sobre el número de capas o cabezas. El checkpoint es un ajuste fino completo de todos los pesos del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, no un adaptador LoRA.

El entrenamiento consistió en SFT offline con tasa de aprendizaje 1,67e-6, tamaño de batch 32 y semilla 1234, sobre 12.719 rollouts propios generados por el propio agente, de los cuales 2.815 fueron éxitos. El nombre del checkpoint indica el uso de negativos (fallos) con un esquema de PPO de lower-clip ("push-down") en forma de un solo optimizador, en el paso 20 del proceso. La model card indica explícitamente que no se usaron datos de LIBERO-Plus ni de PRO durante el entrenamiento. Se trata de un checkpoint de investigación, no de un modelo final.

## Capacidades

- Control robótico orientado a tareas de manipulación del benchmark LIBERO.
- Aprendizaje a partir de rollouts propios, incluyendo el uso directo de trayectorias fallidas como señal de entrenamiento.
- Aprendizaje de observaciones basado en relaciones entre objetos (object-relation observation learning), según la descripción del autor.
- Capacidades de razonamiento y lenguaje heredadas del modelo base Qwen3.8-27B: no detalladas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo con negativos: el checkpoint sirve como punto de partida para estudiar cómo el uso de rollouts fallidos (2.815 éxitos frente a 9.904 fallos) afecta a la política aprendida en LIBERO, comparando con checkpoints entrenados solo con éxitos.
- Evaluación de esquemas PPO con lower-clip: permite reproducir y analizar el efecto del "push-down" sobre la política en el paso 20, con hiperparámetros documentados (lr 1,67e-6, batch 32, semilla 1234).
- Reproducción de experimentos de robótica: al estar publicados los datos de entrenamiento (12.719 rollouts) y la configuración, se puede replicar el ajuste fino desde el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only.
- Estudio de generalización fuera de distribución: al no incluir datos de LIBERO-Plus ni PRO en el entrenamiento, el checkpoint es útil para medir la transferencia a variantes no vistas del benchmark.
- Punto intermedio para currículos de entrenamiento: al ser el paso 20, puede usarse como inicialización para continuar el entrenamiento con más pasos o con datos adicionales.
- Análisis de estabilidad del entrenamiento: la comparación entre checkpoints de distintos pasos y configuraciones de clip permite estudiar la dinámica del optimizador en modelos de 27 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,36 B × 2 bytes), más memoria para activaciones y KV cache; no disponible el detalle exacto.
- VRAM estimada con cuantización a 8 bits: aproximadamente 28 GB para pesos; a 4 bits, aproximadamente 14 GB para pesos. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: no disponible en la información del modelo. Por tamaño, encajan GPU de centro de datos como A100 80 GB, H100 80 GB o H200; en consumer, una RTX 4090 de 24 GB solo sería viable con cuantización agresiva (4 bits) y no está confirmado.
- Opciones de despliegue: no disponible. El formato safetensors permite su carga con frameworks estándar, pero no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PEAR-LIBERO-negatives-lowclipPPO-step20 | 27,36 B | no disponible | no disponible | Hugging Face, 0 descargas |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | ~27 B (no confirmado) | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B (familia base) | ~27 B (no confirmado) | no disponible | no disponible | no disponible en la información |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación en el paso 20 de un proceso de entrenamiento; no está pensado para uso en producción.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validación por parte de la comunidad.
- La licencia no está disponible, lo que impide determinar si se permite el uso comercial.
- No se especifican los idiomas soportados ni la longitud de contexto.
- El entrenamiento se realizó únicamente sobre rollouts propios en LIBERO, sin datos de LIBERO-Plus ni PRO; el rendimiento fuera de esa distribución no está caracterizado.
- El uso de negativos y un esquema PPO con lower-clip en forma de un solo optimizador puede introducir comportamientos no deseados que no se han evaluado públicamente.
- No hay resultados de benchmarks publicados, por lo que no se puede verificar el rendimiento real.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El tamaño de 54,7 GB y los 27,36 B de parámetros implican requisitos de hardware elevados para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-lowclipPPO-step20
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
