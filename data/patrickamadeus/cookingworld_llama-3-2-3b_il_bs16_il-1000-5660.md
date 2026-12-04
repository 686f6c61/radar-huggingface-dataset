# patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.1000.5660

## Resumen

`cookingworld_Llama-3.2-3B_IL_bs16_IL.1000.5660` es un checkpoint intermedio de entrenamiento publicado por el usuario patrickamadeus sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. No es un modelo terminado: se trata del paso 1.000 de un plan de 5.660 pasos de ajuste supervisado (SFT) realizado con LlamaFactory, y el repositorio incluye tanto los pesos en ese punto del entrenamiento como el estado completo del entrenador (optimizador, planificador, estados RNG y `trainer_state.json`), de modo que el entrenamiento pueda reanudarse sin pérdida.

El modelo está pensado para experimentación en el marco del proyecto "imagined-experience" del autor, y se etiqueta con las categorías `cookingworld`, `early-experience` e `imagined-experience`. El dataset empleado es `twx_expert.jsonl` (45.278 filas), registrado en el repositorio `patrickamadeus/cookingworld-expert-sft`. Por su naturaleza de checkpoint reanudable, su interés es fundamentalmente de investigación y reproducibilidad, no de uso directo en producción.

Arquitectura y tamaño corresponden íntegramente a Llama 3.2 3B Instruct (3.212.749.824 parámetros según los safetensors), por lo que hereda las capacidades, la ventana de contexto y la licencia Llama 3.2 del modelo original. El repositorio ocupa 21,7 GB, coherente con pesos en precisión completa más los estados del entrenador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (+ optimizer.pt, scheduler.pt, rng_state.pth, trainer_state.json, training_args.bin) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura de Llama 3.2 3B, ajustado mediante SFT con LlamaFactory sobre el dataset `data/lf/twx/twx_expert.jsonl` (45.278 filas, sha256 `5cd54ad0c92c9bea8ae2368e5d8aa5f39ae0667a315c1af47c41c8bc78d5ca49`). La configuración exacta del entrenamiento se incluye en el repositorio (`resume/train_config.yaml`), y el checkpoint corresponde al paso 1.000 de 5.660, con tamaño de batch 16 (`bs16`) y brazo experimental `C_IL` del run `twx`, rama `repro/baseline` del repositorio github.com/patrickamadeus/imagined-experience (commit `e94cc6bd10d9a8f8c7520ed3ea79eb7569b5e8a6`).

El interés técnico no está en innovaciones arquitectónicas (no las hay: es un fine-tuning estándar de Llama 3.2 3B) sino en la infraestructura de reanudación: el repositorio conserva el estado del optimizador, del planificador, los estados RNG y el `trainer_state.json`, lo que permite retomar el entrenamiento de forma determinista mediante `python -I src/run.py hf_restore <repo>` con el mismo `NR_RUN`. No se documentan datos sobre volumen de tokens, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Generación de código y matemáticas básicas propias del modelo base.
- Soporte de instrucciones y conversaciones multi-turno (formato Instruct).
- Capacidades multilingües del modelo base (no verificadas en este checkpoint).
- No hay evidencia de que el checkpoint haya completado el entrenamiento, por lo que las capacidades finales del ajuste no están garantizadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Capacidades de agente y multi-step reasoning: no disponibles (dependen del estado final del entrenamiento).

## Casos de uso

- Reanudación de experimentos de investigación: cargar el checkpoint con `hf_restore` y continuar el entrenamiento desde el paso 1.000 sin perder estado del optimizador ni del planificador, útil para reproducir el run `twx` del proyecto imagined-experience.
- Estudio de dinámicas de entrenamiento: comparar los pesos del paso 1.000 con checkpoints posteriores para analizar cómo evoluciona el ajuste SFT sobre el dataset `twx_expert`.
- Auditoría de reproducibilidad: el repositorio incluye hashes del dataset, commit del código y versiones de paquetes, lo que permite verificar la cadena de procedencia del experimento.
- Punto de partida para fine-tuning propio: al ser un checkpoint intermedio, puede servir como inicialización para experimentos que quieran explorar el efecto de continuar el SFT con otros datos.
- Docencia y formación: ejemplo práctico de estructura de checkpoint reanudable con LlamaFactory y estados completos del entrenador.
- Evaluación de checkpoints intermedios: medir el rendimiento en el paso 1.000 frente al modelo base para estudiar la curva de aprendizaje en tareas del dominio cookingworld.
- No se recomienda su uso en aplicaciones de producción ni como modelo conversacional final, dado que el entrenamiento está incompleto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,5 GB solo para pesos (3,21 mil millones de parámetros), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y reanudación del run; RTX 4090, RTX 3090 o RTX 4080 para inferencia en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM para FP16, y en tarjetas de 4-6 GB si se cuantiza (siempre que se generen cuantizaciones a partir de los pesos, ya que el autor no las publica).
- Opciones de despliegue: llama.cpp, Ollama y vLLM para inferencia tras convertir los pesos; el flujo de reanudación oficial requiere el repositorio github.com/patrickamadeus/imagined-experience y LlamaFactory.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| cookingworld_Llama-3.2-3B_IL_bs16_IL.1000.5660 | 3,21 B | no disponible (heredado de Llama 3.2 3B) | llama3.2 | Checkpoint intermedio (paso 1.000/5.660) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | llama3.2 | Modelo final listo para uso |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (128K con YaRN) | Apache 2.0 | Modelo final listo para uso |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Modelo final listo para uso |

La comparación relevante es frente al propio modelo base: este checkpoint no ha completado su plan de entrenamiento, por lo que no es directamente comparable en calidad con los modelos finales de la tabla. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (Llama 3.2 frente a Apache 2.0 y MIT) y el estado de finalización.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.660): no es un modelo terminado y su calidad conversacional puede ser inferior a la del modelo base.
- El estado del entrenador incluido ocupa gran parte del repositorio (21,7 GB), lo que dificulta su uso como modelo de inferencia ligero.
- No se documentan sesgos específicos, pero hereda los del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje de este tamaño, agravado por el entrenamiento incompleto.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe correcto tras el ajuste.
- Licencia Llama 3.2: uso comercial permitido con condiciones (política de uso aceptable, atribución "Built with Llama" y restricciones para entidades con más de 700 millones de usuarios mensuales).
- No se han publicado evaluaciones de seguridad, sesgo o robustez para este checkpoint.
- El pipeline no está declarado en Hugging Face, por lo que la carga automática con `transformers` puede requerir configuración manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/cookingworld_Llama-3.2-3B_IL_bs16_IL.1000.5660
- Dataset de entrenamiento: https://huggingface.co/datasets/patrickamadeus/cookingworld-expert-sft
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
