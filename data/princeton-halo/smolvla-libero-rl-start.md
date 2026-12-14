# princeton-halo/smolvla-libero-rl-start

## Resumen

SmolVLA LIBERO RL start es un checkpoint derivado de HuggingFaceVLA/smolvla_libero, un modelo de visión-lenguaje-acción (VLA) orientado a robótica manipulativa. Lo publica el usuario princeton-halo en el contexto de la White Circle Halo Competition, una competición de entrenamiento por refuerzo sobre políticas robóticas. El modelo no ha recibido entrenamiento adicional: es el checkpoint base de SmolVLA LIBERO con el experto de acción y sus proyecciones convertidos a FP32 y el backbone mantenido en BF16, tal y como lo genera el script `prepare_flow_rl.py` de Halo.

Su función es servir de punto de partida (baseline) de una ejecución de GRPO (Group Relative Policy Optimization) con Flow-SDE sobre tareas LIBERO, y de referencia pareada para la evaluación en ese mismo benchmark. Resulta relevante porque expone públicamente el estado exacto previo al ajuste por refuerzo, lo que permite reproducir la comparación entre el modelo sin entrenar y la versión entrenada (`princeton-halo/smolvla-libero-spatial-flow-sde-grpo`).

El checkpoint tiene 557.624.416 parámetros totales según los metadatos del Hub, con un repositorio de 1,3 GB en formato safetensors. La arquitectura subyacente es SmolVLA, un modelo VLA compacto que combina un backbone de visión-lenguaje con un experto de acción para generar comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion): backbone VLM en BF16 + experto de accion con proyecciones en FP32 |
| Parametros totales | 557.624.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16/FP32 mixto) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Parametros del experto de accion (FP32) | 97.451.872 |
| Parametros del backbone (BF16) | 460.172.544 |
| Tamano del repositorio | 1,3 GB |
| Modelo base | HuggingFaceVLA/smolvla_libero |

## Arquitectura y entrenamiento

El modelo es un SmolVLA, una política de visión-lenguaje-acción que procesa observaciones visuales junto con una instrucción en lenguaje natural y emite acciones motoras. La particularidad de este checkpoint es la mezcla de precisiones: el backbone (460.172.544 parámetros) permanece en BF16, mientras que el experto de acción y sus proyecciones (97.451.872 parámetros) se convierten a FP32. Este formato es el que produce el script `prepare_flow_rl.py --policy smolvla` de Halo y está pensado para el ajuste fino con Flow-SDE y GRPO.

No se ha aplicado ningún entrenamiento adicional sobre el modelo base: la model card indica explícitamente que el checkpoint "no recibió entrenamiento". Por tanto, no hay datos sobre tokens de entrenamiento, composición del dataset, RLHF o DPO en la información disponible. La innovación técnica relevante no está en el modelo en sí, sino en su preparación: la separación de precisiones facilita el cálculo de gradientes y la estabilidad numérica durante el ajuste por refuerzo con métodos de flujo (Flow-SDE), manteniendo el backbone en BF16 para ahorrar memoria.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales e instrucciones en lenguaje natural.
- Ejecución de tareas del benchmark LIBERO (manipulación de objetos en entornos simulados).
- Punto de partida para ajuste por refuerzo con GRPO y Flow-SDE.
- Baseline de evaluación pareada frente al checkpoint entrenado de la misma serie.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de RL: sirve como estado inicial exacto para lanzar una ejecución de GRPO con Flow-SDE y comparar la curva de aprendizaje frente al checkpoint final.
- Evaluación baseline en LIBERO: se puntúa con `evaluate_libero.py --policy smolvla` para obtener la referencia sin entrenar contra la que medir la mejora del modelo ajustado.
- Investigación en políticas VLA: permite estudiar el efecto del ajuste por refuerzo sobre un modelo de visión-lenguaje-acción sin partir de cero.
- Desarrollo de pipelines de robótica simulada: integrable en entornos LIBERO para probar recetas de entrenamiento antes de escalar a otros dominios.
- Comparación de métodos de RL: al ser un checkpoint fijo y público, facilita la comparación entre algoritmos (GRPO frente a alternativas) sobre la misma base.
- Docencia y divulgación: ejemplo reproducible de preparación de un modelo VLA para RL, con separación de precisiones documentada y scripts públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cómo puntuar el modelo con el script de evaluación de Halo, pero no incluye cifras de éxito en LIBERO ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,3 GB en disco; en memoria, con backbone BF16 y experto de acción FP32, se estima un consumo en torno a 1,5-2 GB, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder cargarlo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint, aunque no se confirma en la documentación.
- Opciones de despliegue: la model card referencia los scripts de Halo (`prepare_flow_rl.py`, `evaluate_libero.py`) para preparación y evaluación; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| princeton-halo/smolvla-libero-rl-start | 557.624.416 | no disponible | VLA / robotica LIBERO | apache-2.0 | Hugging Face |
| HuggingFaceVLA/smolvla_libero | no disponible | no disponible | VLA / robotica LIBERO | no disponible | Hugging Face |
| princeton-halo/smolvla-libero-spatial-flow-sde-grpo | no disponible | no disponible | VLA / robotica LIBERO tras GRPO | no disponible | Hugging Face |

La comparación se limita a los modelos de la misma serie; no se dispone de datos de benchmarks ni de especificaciones completas de las alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: es un estado de partida, no un modelo listo para producción.
- Solo está validado, según la model card, para el benchmark LIBERO y el pipeline de Halo; su uso fuera de ese contexto no está documentado.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento fuera de distribución.
- La mezcla de precisiones (FP32 en el experto de acción, BF16 en el backbone) puede requerir código específico para cargar y ejecutar el modelo correctamente.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base HuggingFaceVLA/smolvla_libero.
- No hay datos de rendimiento que permitan estimar su calidad frente a alternativas; no debe asumirse que supera a otros modelos VLA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/princeton-halo/smolvla-libero-rl-start
- Modelo base: https://huggingface.co/HuggingFaceVLA/smolvla_libero/tree/6721902bc4d61e50a3bfdb11dfb4cb626f05d102
- Checkpoint entrenado de la serie: https://huggingface.co/princeton-halo/smolvla-libero-spatial-flow-sde-grpo
- Repositorio Halo: https://github.com/whitecircle/halo
