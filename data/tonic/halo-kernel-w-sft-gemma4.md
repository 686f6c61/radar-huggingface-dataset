# Tonic/halo-kernel-w-sft-gemma4

## Resumen

halo-kernel-w-sft-gemma4 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base google/gemma-4-26B-A4B-it, desarrollado por el usuario Tonic para la competición White Circle Halo Competition (pista ft-hf, con fecha de corte el 10 de diciembre de 2026). El adaptador está especializado en la escritura de kernels (kernel-writer) dentro del contexto de dicha competición, y se entrenó sobre 1955 filas verificadas del conjunto de datos Tonic/halo-kernel-traj-v2/sft.jsonl.

El modelo se distribuye como un repositorio PEFT de 0,2 GB que contiene únicamente los pesos del adaptador, no los del modelo base. Para utilizarlo es necesario cargar primero google/gemma-4-26B-A4B-it y aplicar después el adaptador mediante la librería PEFT. El entrenamiento se realizó con rango r=64, tasa de aprendizaje 1e-4, una época y el modelo base cuantizado en 4 bits NF4, sobre una GPU RTX 4090 en la plataforma Daytona.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin model card extendida ni resultados de benchmarks publicados. Su interés principal radica en documentar la técnica de SFT con LoRA en 4 bits sobre un modelo base grande (26B totales, 4B activos) para una tarea vertical muy concreta como es la generación de kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | no disponible (el adaptador LoRA tiene r=64; el modelo base declara 26B en su nombre) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 4B activos, sin confirmar en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base entrenado en 4-bit NF4; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 aplicado mediante SFT sobre el modelo base google/gemma-4-26B-A4B-it. El entrenamiento se ejecutó con el script scripts/training/sft.py del proyecto Halo, con tasa de aprendizaje 1e-4, una única época y el modelo base cargado en cuantización 4-bit NF4. El conjunto de entrenamiento consta de 1955 filas verificadas extraídas de Tonic/halo-kernel-traj-v2/sft.jsonl, orientadas a la generación de kernels. No se dispone de información sobre la composición detallada del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO posteriores.

La innovación técnica del artefacto no reside en la arquitectura del modelo base, sino en el procedimiento: ajuste eficiente en parámetros sobre un modelo de gran tamaño cuantizado en 4 bits, ejecutado en una única RTX 4090, lo que demuestra la viabilidad de especializar modelos MoE de decenas de miles de millones de parámetros con hardware de consumo. No se han documentado innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de kernels: el adaptador está especializado en la escritura de kernels dentro del contexto de la competición Halo.
- Ajuste sobre un modelo base conversacional e instructivo (gemma-4-26B-A4B-it), por lo que hereda las capacidades generales del base, aunque no se documentan explícitamente.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de kernels para competición: el adaptador se entrenó específicamente sobre trayectorias verificadas de escritura de kernels, por lo que su uso previsto es producir soluciones de kernel en el marco de la White Circle Halo Competition.
- Especialización vertical sobre modelo base grande: sirve como ejemplo reproducible de cómo ajustar un modelo de 26B parámetros con LoRA en 4 bits sobre una sola RTX 4090 para una tarea concreta.
- Investigación en SFT de bajo coste: el artefacto documenta hiperparámetros (r=64, lr 1e-4, 1 época, NF4) que pueden reutilizarse como punto de partida en experimentos de ajuste eficiente.
- Evaluación de adaptadores PEFT: útil para probar pipelines de carga de adaptadores sobre modelos MoE cuantizados en 4 bits con la librería PEFT.
- Reproducción de resultados de competición: permite verificar el procedimiento de entrenamiento descrito en la model card sobre el dataset Tonic/halo-kernel-traj-v2.
- Docencia y divulgación: caso práctico de ajuste supervisado con LoRA sobre un modelo base grande para una tarea de generación de código de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base requiere cargar google/gemma-4-26B-A4B-it, cuyo consumo exacto no se detalla en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090, lo que indica que el ajuste en 4 bits NF4 cabe en 24 GB de VRAM.
- Cabe en GPU de consumo: sí, según la model card el entrenamiento se ejecutó en una RTX 4090.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tonic/halo-kernel-w-sft-gemma4 | Adaptador LoRA r=64 sobre base de 26B | no disponible | apache-2.0 | Hugging Face (0 descargas) | Especializado en kernel-writer para competición Halo |
| google/gemma-4-26B-A4B-it | 26B totales (4B activos según nombre) | no disponible | no disponible | Hugging Face | Modelo base sin ajuste específico |
| Alternativas de ajuste LoRA para código | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables directos en la información proporcionada |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar y cargar google/gemma-4-26B-A4B-it para funcionar.
- Especialización muy estrecha: entrenado sobre 1955 filas de una única tarea (escritura de kernels), por lo que su rendimiento fuera de ese dominio no está validado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad ni comparaciones con alternativas.
- Artefacto de competición: creado para la White Circle Halo Competition con fecha de corte el 10 de diciembre de 2026; su mantenimiento y soporte no están garantizados.
- Cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.
- Idiomas soportados no documentados: se desconoce el comportamiento multilingüe del adaptador.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0 declarada para el adaptador, pero deben verificarse las condiciones del modelo base para uso comercial en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gemma4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de búsqueda web: no relevantes (las búsquedas devolvieron páginas sobre agua tónica y una aplicación médica homónima, sin relación con el modelo).
