# Tonic/halo-kernel-w-sft-gemma4e2b

## Resumen

`Tonic/halo-kernel-w-sft-gemma4e2b` es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `google/gemma-4-E2B-it`. Lo publica el usuario Tonic como parte de la White Circle Halo Competition (track `ft-hf`, fecha limite 10 de diciembre de 2026), con el objetivo de especializar el modelo en la escritura de kernels (kernel-writer). El adaptador se entrenó con el framework Halo (`scripts/training/sft.py`) durante 1,0 época en precisión bf16, con rango LoRA r=64 y tasa de aprendizaje 1e-4, sobre 1955 filas verificadas del conjunto `Tonic/halo-kernel-traj-v2/sft.jsonl`.

El repositorio ocupa 0,2 GB y se distribuye en formato PEFT/safetensors, por lo que no contiene pesos completos sino únicamente los del adaptador. No se han publicado resultados de evaluación ni métricas de rendimiento en la información disponible; la model card indica que el entrenamiento y la evaluación estaban en curso en el momento de la publicación. La licencia declarada es Apache 2.0.

Su relevancia es acotada: se trata de una contribución experimental de competición, útil como referencia de metodología de SFT con LoRA sobre modelos Gemma de última generación, pero sin evidencias públicas de calidad que permitan recomendarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `google/gemma-4-E2B-it` (transformer, arquitectura del modelo base) |
| Parametros totales | No disponible (adaptador LoRA de r=64; el modelo base es Gemma 4 E2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA; requiere el modelo base) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 añadido a `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en su variante E2B (orientada a eficiencia). El adaptador se entrenó con el framework Halo mediante el script `scripts/training/sft.py`, con tasa de aprendizaje 1e-4, 1,0 época y el modelo base en bf16. El conjunto de entrenamiento son 1955 filas verificadas de `Tonic/halo-kernel-traj-v2/sft.jsonl`, orientadas a tareas de escritura de kernels.

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni sobre el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá del propio proceso de SFT con LoRA. El entrenamiento se realizó en una RTX 4090 en la plataforma Daytona, según la model card.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `google/gemma-4-E2B-it`.
- Especialización declarada en escritura de kernels (kernel-writer), objetivo del ajuste SFT.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación asistida de kernels para competiciones de programación: el adaptador se entrenó específicamente sobre trayectorias de escritura de kernels, por lo que puede emplearse como punto de partida para experimentos de generación de código de bajo nivel en el contexto de la Halo Competition.
- Investigación en SFT con LoRA: sirve como ejemplo reproducible de ajuste supervisado de un modelo Gemma 4 E2B con r=64, lr 1e-4 y una época, útil para comparar hiperparámetros en experimentos académicos.
- Evaluación de metodologías de adaptación eficiente: al ocupar solo 0,2 GB, permite probar técnicas de PEFT en entornos con recursos limitados antes de escalar a modelos mayores.
- Prototipado de asistentes de código especializados: puede integrarse en un pipeline de generación de kernels para experimentar con sugerencias de código, siempre que se valide la calidad de salida, no publicada.
- Benchmarking interno de competición: el repositorio está etiquetado para la White Circle Halo Competition, por lo que puede usarse como submission de referencia en la track `ft-hf`.
- Docencia y formación en ajuste fino: su tamaño reducido y su configuración documentada lo hacen adecuado como caso práctico para enseñar LoRA y SFT sobre modelos Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el entrenamiento y la evaluación estaban en curso y que los resultados se actualizarían automáticamente desde `Tonic/halo-demo-v1`, pero no se incluyen métricas en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base `google/gemma-4-E2B-it` y de la cuantizacion elegida; el adaptador en sí ocupa aproximadamente 0,2 GB.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una RTX 4090, lo que sugiere que el ajuste cabe en GPU de consumo, pero no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del adaptador y la variante E2B del modelo base, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `google/gemma-4-E2B-it` sería el punto de comparación natural, pero no se dispone de sus especificaciones ni de las de otros adaptadores LoRA de la misma competición.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación, por lo que se desconoce la calidad real del ajuste.
- El adaptador requiere cargar el modelo base `google/gemma-4-E2B-it`; no es un modelo autónomo.
- El conjunto de entrenamiento es pequeño (1955 filas), lo que limita la generalización fuera del dominio de escritura de kernels.
- No se documentan sesgos conocidos, pero al heredar el comportamiento del modelo base pueden persistir los sesgos de este.
- Riesgo de alucinación: no evaluado; en tareas de generación de código de bajo nivel puede producir kernels incorrectos o inseguros.
- Restricciones de licencia: Apache 2.0 declarada para el adaptador, pero el uso comercial está sujeto también a la licencia del modelo base, no detallada aquí.
- El repositorio es una contribución de competición con 62 descargas y 0 likes; no hay evidencia de uso en producción.
- La model card contiene etiquetas de competición y avisos de resultados en curso; conviene verificar el estado actual antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gemma4e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Demo de resultados: https://huggingface.co/Tonic/halo-demo-v1
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados devueltos corresponden a entidades no relacionadas con el proyecto).
