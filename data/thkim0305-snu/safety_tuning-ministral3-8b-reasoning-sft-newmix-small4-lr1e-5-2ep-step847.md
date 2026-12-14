# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step847

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step847 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512 (revision f92c85ca). Lo desarrolla el usuario thkim0305-SNU y su proposito es el entrenamiento en seguridad y razonamiento ("safety-reasoning") mediante trayectorias generadas por un modelo profesor, Mistral-Small-4. Se trata de un checkpoint de investigacion, no de un modelo final de produccion: corresponde al paso 847 de 968 (iteracion Megatron 846, epoca 1,75 de 2) de un mismo entrenamiento que tiene una version final en el paso 968.

El modelo conserva la arquitectura Mistral 3 del modelo base, con 8.918.026.240 parametros (aproximadamente 8,9 mil millones) y licencia Apache 2.0. El ajuste se realizo con learning rate 1e-5 y longitud maxima de secuencia de 16.000 tokens, usando el framework slime Megatron y el system prompt de "thinking" definido en el modelo base (SYSTEM_PROMPT.txt).

Su relevancia es acotada: al ser un checkpoint intermedio con cero descargas y sin resultados de benchmarks publicados, su interes es fundamentalmente de investigacion para estudiar la evolucion del entrenamiento en seguridad y razonamiento, o como punto de partida para experimentos propios. No debe confundirse con un modelo afinado y validado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer multimodal, clase Mistral3ForConditionalGeneration) |
| Parametros totales | 8.918.026.240 (aprox. 8,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion; el entrenamiento uso secuencias de hasta 16.000 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (consolidated.safetensors; model-base-extra.safetensors para vision/proyector) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer Mistral 3 de aproximadamente 8,9 mil millones de parametros con capacidad multimodal (torre de vision y proyector). En este checkpoint, la torre de vision y el proyector son los tensores originales sin modificar (fichero model-base-extra.safetensors, segun EXPORT.json); el ajuste se aplica sobre el resto del modelo. El formato de exportacion es Hugging Face transformers mediante la clase Mistral3ForConditionalGeneration.

El entrenamiento es un SFT sobre un dataset de seguridad y razonamiento ("newmix") con trayectorias generadas por el profesor Mistral-Small-4. Se uso learning rate 1e-5, longitud maxima de secuencia de 16.000 tokens, el framework slime Megatron y el system prompt de "thinking" del modelo base. El checkpoint corresponde al paso 847 de 968 (iteracion Megatron 846, epoca 1,75 de 2). No se documentan en la informacion disponible detalles sobre volumen de tokens, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Ministral-3-8B-Reasoning, orientado a tareas de razonamiento con modo "thinking" (etiquetas think).
- Ajuste especifico en seguridad: entrenado sobre datos de seguridad y razonamiento para modificar el comportamiento del modelo base en escenarios sensibles.
- Capacidad multimodal: conserva la torre de vision y el proyector del modelo base, por lo que mantiene potencial de entrada de imagenes (no validado en este checkpoint).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: usar el checkpoint para estudiar como evoluciona el comportamiento en seguridad entre el paso 847 y el paso 968 del mismo entrenamiento, comparando respuestas ante prompts sensibles.
- Analisis de trayectorias de destilacion: comparar las salidas del modelo con las trayectorias del profesor Mistral-Small-4 para evaluar la fidelidad de la destilacion en tareas de razonamiento.
- Punto de partida para ajuste propio: al ser un checkpoint intermedio con licencia Apache 2.0, sirve como inicializacion para experimentos de SFT adicionales en dominios especificos.
- Evaluacion de robustez en razonamiento: someter al modelo a tareas de razonamiento multi-paso y medir la degradacion respecto al modelo base, dado que el checkpoint esta a mitad de entrenamiento.
- Reproducibilidad de experimentos: permite reproducir y auditar la receta de entrenamiento (lr 1e-5, secuencias de 16.000 tokens, slime Megatron) descrita en la model card.
- Estudio de prompts de sistema: al haberse entrenado con el system prompt de "thinking" del modelo base, es util para analizar la sensibilidad del modelo a dicho prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de aprox. 8,9 B parametros, en precision completa (bf16) se necesitarian del orden de 18 GB solo para pesos, mas overhead de activaciones y cache KV; con cuantizacion de 8 bits o 4 bits el requisito baja sustancialmente, pero no se documentan cuantizaciones para este checkpoint.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar viabilidad en GPU de 24 GB o superiores en bf16, y en GPU consumer de gama alta con cuantizacion; sin datos oficiales.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion, no documentada.
- Opciones de despliegue: el autor indica que se evaluo servido en formato nativo Mistral (consolidated.safetensors convertido desde la exportacion). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step847 | 8,9 B | no disponible (entrenado a 16k) | Apache 2.0 | Checkpoint intermedio de investigacion, sin benchmarks |
| mistralai/Ministral-3-8B-Reasoning-2512 (modelo base) | 8,9 B | no disponible en la informacion | Apache 2.0 | Modelo base oficial; referencia de partida |
| Version final del mismo run (...-2ep-step968) | 8,9 B | no disponible (entrenado a 16k) | Apache 2.0 | Mismo entrenamiento, checkpoint final (paso 968) |

No se dispone de datos de rendimiento comparado para incluir en la tabla.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 847 de 968, epoca 1,75 de 2): su calidad y comportamiento no representan el resultado final del entrenamiento.
- No se han publicado benchmarks ni evaluaciones de seguridad formales; el efecto real del ajuste en seguridad no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no evaluado en este checkpoint.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Aunque la licencia es Apache 2.0, al derivar del modelo base conviene verificar las condiciones de este ultimo antes de uso comercial.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- La model card advierte explicitamente que es un checkpoint de investigacion; no se recomienda su uso en produccion sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step847
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
