# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step520 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) al que se le ha aplicado un ajuste fino con GRPO (Group Relative Policy Optimization) en línea orientado a seguridad. Lo desarrolla el usuario thkim0305-SNU y se publica bajo licencia Apache 2.0 con pesos en safetensors de aproximadamente 4.205.751.296 parámetros (8,4 GB en el repositorio).

El modelo aborda el problema del alineamiento de seguridad en modelos base de 4B: el ajuste emplea una mezcla nueva de 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil) y una recompensa basada en un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, con una escala de notas de 0 a 4 y recompensa 1 cuando la nota es 3 o 4.

Es relevante ahora por dos motivos: primero, porque el checkpoint corresponde a la actualización 520 (iteración 519 de Megatron) de las 966 previstas, lo que lo convierte en un punto intermedio de un proceso de entrenamiento aún no concluido; segundo, porque el export contiene únicamente los tensores del modelo de texto (model.language_model.*), de modo que los tensores del codificador de visión proceden del modelo base. Se trata, por tanto, de un checkpoint de investigación y no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d); la información disponible no detalla la configuración interna |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; los rollouts de entrenamiento usan un límite de 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base y se somete a GRPO en línea con la infraestructura slime Megatron. La mezcla de prompts de seguridad (Newmix) combina tres bloques: 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil, para un total de 15.456. La recompensa la asigna un juez Qwen3.8-27B que evalúa con el prompt de juicio H-Gen y Model Spec v2 en una escala de 0 a 4, otorgando recompensa 1 a las notas 3 y 4. Los hiperparámetros registrados son: lr 1e-6, coeficiente de KL 0.001, 16 prompts x 8 muestras por actualización, rollouts de 32.768 tokens con recompensa 0 si el rollout se corta al alcanzar el límite, y semilla 42.

El checkpoint exportado corresponde a la actualización 520 (iteración 519 de Megatron) de un total de 966, por lo que representa aproximadamente el 54 % del proceso de entrenamiento. El export incluye solo los tensores del modelo de texto bajo el prefijo model.language_model.*; los tensores externos a ese prefijo, como el codificador de visión, no se han entrenado y corresponden al modelo base. Esta particularidad condiciona cualquier evaluación: las capacidades multimodales no han sido ajustadas en este checkpoint.

## Capacidades

- Generación de texto en el dominio de seguridad: respuestas alineadas con Model Spec v2 según el juez de evaluación H-Gen.
- Razonamiento: el checkpoint está etiquetado con la etiqueta reasoning y hereda las capacidades de razonamiento del modelo base.
- Manejo de prompts dañinos, benignos y de consejo difícil según la clasificación de la mezcla de entrenamiento Newmix.
- Soporte de tool calling / function calling: no disponible en la información proporcionada; debe verificarse en el modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).
- Capacidad de visión: no ajustada; el codificador de visión conserva los pesos del modelo base y no ha recibido el GRPO de seguridad.
- Gestión de secuencias largas: el entrenamiento utiliza rollouts de hasta 32.768 tokens, aunque la ficha no declara la longitud de contexto oficial.

## Casos de uso

- Evaluación de alineamiento de seguridad en investigación: el checkpoint permite comparar la evolución de la tasa de rechazo y la calidad de respuesta frente al modelo base en prompts dañinos, usando el mismo juez Qwen3.8-27B con Model Spec v2 para obtener métricas reproducibles a lo largo de las iteraciones.
- Filtrado de conjuntos de datos de instrucciones: dado que el entrenamiento incluye prompts benignos y de consejo difícil, el modelo puede emplearse para clasificar y priorizar ejemplos del dataset según su probabilidad de recibir una nota 3 o 4 del juez H-Gen.
- Estudio de dinámicas de GRPO en línea: el checkpoint a la iteración 519 de 966 sirve para analizar la curva de recompensa, la divergencia KL respecto al modelo base y la degradación de capacidades generales a mitad de entrenamiento.
- Ajuste de hiperparámetros de recompensa: al fijar lr, KL y el tamaño de lote de GRPO (16 prompts x 8 muestras), el checkpoint permite reproducir el experimento con semilla 42 y medir el efecto de cambiar el juez o la escala de notas.
- Investigación sobre comportamiento ante consejo difícil: los 3.182 prompts de consejo difícil permiten evaluar si el modelo mantiene utilidad en consultas legítimas sensibles sin caer en rechazos excesivos.
- Base para experimentos de destilación o ajuste posterior: al ser un modelo de 4B en safetensors y con licencia Apache 2.0, puede servir como punto de partida para ajustes supervisados adicionales o para estudios comparativos de política de seguridad en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato del autor. Con 4.205.751.296 parámetros, en precisión BF16/FP16 el peso bruto ronda los 8,4 GB, y con cuantización de 4 bits (si el modelo base la soporta) se situaría aproximadamente en el entorno de los 2,5-3 GB; estas cifras son estimaciones basadas en el tamaño del repositorio y no en benchmarks publicados.
- GPU recomendadas: no disponible en la información proporcionada. Para un modelo de 4B en BF16 serían necesarias GPU con al menos 10-12 GB de VRAM considerando el KV cache; para cuantización de 4 bits, GPU de consumo de 8-12 GB.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8-12 GB en cuantización de 4 bits, siempre que la arquitectura del modelo base lo permita (no verificado).
- Opciones de despliegue: no disponibles en la ficha. Al estar en safetensors, sería necesario exportar a formatos compatibles con los servidores de inferencia habituales (vLLM, TGI, llama.cpp, Ollama), sin que el autor haya publicado configuraciones ni scripts de conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step520 | 4.205.751.296 (texto) | no disponible (rollouts de 32.768) | sin benchmarks publicados; recompensa GRPO en iteración 519/966 | Apache 2.0 | HF, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base | ~4B (según el checkpoint) | no disponible | no disponible | no disponible en la ficha | HF (modelo base) |
| Qwen3.8-27B (juez utilizado en la recompensa) | 27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de configuración de las alternativas en la información proporcionada; la comparación se limita a los datos declarados en la ficha.

## Limitaciones y advertencias

- Checkpoint de investigación y parcial: corresponde a la iteración 519 de 966, por lo que el ajuste no está completado y su comportamiento puede cambiar sustancialmente en iteraciones posteriores.
- Export parcial de tensores: solo se han entrenado y exportado los pesos de texto (model.language_model.*); el codificador de visión conserva los pesos del modelo base, con lo que las capacidades multimodales no están alineadas.
- Riesgo de alucinación: no hay evaluaciones publicadas; el modelo base puede mantener sesgos y errores, y el ajuste GRPO no garantiza su eliminación.
- Sesgos: la política de seguridad se ha optimizado frente a un único juez (Qwen3.8-27B con prompt H-Gen y Model Spec v2) y sobre una mezcla concreta de 15.456 prompts; la generalización a otros dominios y culturas no está verificada.
- Idiomas: el campo de idiomas no está declarado, por lo que se desconoce el cobertura multilingüe del ajuste de seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones y la licencia del modelo base Qwen3.5-4B y del juez Qwen3.8-27B empleado en la recompensa.
- Detalles de entrenamiento no verificables desde la ficha: no se publican curvas de recompensa, evaluaciones o scripts de reproducción, por lo que la reproducibilidad es limitada.
- El cómputo de recompensas depende de un rollout de hasta 32.768 tokens y de descartar los cortados con recompensa 0, lo que puede sesgar el aprendizaje hacia respuestas más breves o no truncadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
