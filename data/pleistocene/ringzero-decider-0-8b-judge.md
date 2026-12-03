# Pleistocene/ringzero-decider-0.8b-judge

## Resumen

ringzero-decider-0.8b-judge es un ajuste fino por LoRA de Mapika/decider-0.8b, un modelo de 752 millones de parámetros construido sobre la familia Qwen3.5. Lo desarrolla el autor de ringzero (tcsenpai), un sistema operativo experimental x86-64 cuyo modelo de lenguaje se ejecuta en ring 0. Su función es muy concreta: actúa como juez de fin de turno dentro de un bucle de agente, lee un turno (petición del usuario, llamadas a herramientas con sus resultados y posibles intercambios y/N) y clasifica el estado en una de cinco opciones: done, not run yet, wrong tool, looping o only asked or answered.

El modelo no genera texto libre ni código: es un clasificador de decisión que estima la probabilidad de que se haya alcanzado el objetivo, calculada como P(done) + P(only asked or answered). Esta especialización lo hace relevante para quienes construyen agentes con bucles de herramientas y necesitan un mecanismo barato y local de detección de fallo, en lugar de depender de un LLM grande como árbitro.

El repositorio incluye el modelo fusionado en bf16 y el adaptador LoRA recuperado (rango 16, alpha 32, sobre las 186 matrices lineales de los 24 bloques, 10,8 M de parámetros). La licencia es Apache-2.0 y el modelo se distribuye también convertido a Q8_0 dentro de las ISOs de ringzero, aunque desactivado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5_text) con ajuste LoRA |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la exportación a Q8_0 (tools/export_weights.py --max-seq-len 2048); contexto nativo del base no disponible |
| Tipos de cuantizacion | bf16 (modelo fusionado), Q8_0 (formato del motor ringzero, judge.asmbin), LoRA PEFT en el repo |
| Idiomas soportados | inglés e italiano (aproximadamente mitad y mitad en entrenamiento); otros idiomas no evaluados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado), adaptador PEFT en lora/, binario Q8_0 para ringzero |

## Arquitectura y entrenamiento

El modelo parte de Mapika/decider-0.8b, un transformer decoder-only de 752 M de parámetros de la familia Qwen3.5, y se ajusta mediante LoRA de rango 16 y alpha 32 aplicado a las 186 capas lineales de los 24 bloques (10,8 M de parámetros entrenables). El entrenamiento usa AdamW con learning rate 2e-4, 30 pasos de calentamiento y decaimiento coseno, durante 3 épocas de 125 lotes de unos 8k tokens, con entropía cruzada sobre la letra de la opción. El checkpoint elegido es la época 3, la de mejor AUROC de validación (0,932).

Los datos no están publicados. Se usaron 3.768 filas: 1.508 turnos reales de ringzero etiquetados a partir de los veredictos de evaluación de llamadas a herramientas del propio sistema operativo, y 2.260 ejemplos sintéticos construidos a partir de turnos correctos manipulados (acción eliminada, sustituida por otra herramienta o repetida) para equilibrar las cinco clases. La validación usa 408 turnos reales de otras familias de peticiones y el split se hace por familia de petición. La innovación principal no es arquitectónica sino de propósito: un juez de 0,8 B que sustituye a un LLM grande como evaluador de éxito dentro del bucle del agente, con formato de estado y lista de opciones fijos.

## Capacidades

- Clasificación de estado de un turno de agente en cinco categorías: done, not run yet, wrong tool, looping, only asked or answered.
- Cálculo de P(goal reached) como suma de las probabilidades de done y only asked or answered.
- Lectura de trazas con llamadas a herramientas y sus resultados, además de intercambios y/N.
- Detección de bucles y de uso de herramienta incorrecta en el bucle del agente.
- Soporte de tool calling implícito: consume las trazas de herramientas, no las invoca.
- Capacidades multilingües limitadas a inglés e italiano.
- No dispone de modo thinking, visión ni audio.
- No está diseñado para generación de texto libre, código ni matemáticas.

## Casos de uso

- Detección de bucles en agentes: integrado tras cada ronda de herramientas, el modelo marca el turno como looping y el orquestador puede cortar o replanificar antes de gastar más llamadas.
- Reintento selectivo de turnos fallidos: con umbrales de 0,35 (agente 4B) y 0,75 (agente 2B), el kernel muestra una pista y concede hasta 2 rondas adicionales de herramientas; útil en pipelines donde el coste de un reintento es bajo.
- Enrutado a revisión humana: los turnos con probabilidad baja de objetivo cumplido se derivan a un operador, lo que reduce la carga de revisión manual en flujos de atención al cliente con herramientas.
- Control de calidad offline de trazas: procesar lotes de trazas ya registradas para etiquetar automáticamente turnos fallidos y construir datasets de evaluación de agentes.
- Sustituto barato de un LLM juez: en despliegues con presupuesto de cómputo ajustado, 0,65 s por turno juzgado en 8 núcleos de invitado frente al coste de un modelo grande como árbitro.
- Investigación en sistemas operativos con LLM en ring 0: componente de referencia para experimentos sobre bucles de agente dentro del kernel, con formato Q8_0 listo para ringzero.
- Filtrado previo en pipelines de CI de agentes: marcar turnos sospechosos antes de ejecutar evaluaciones más caras.

## Benchmarks y rendimiento

Evaluación sobre turnos retenidos del conjunto de evaluación de producción (195 por modelo de agente; 29 turnos fallidos del 4B y 57 del 2B), con umbral que mantiene los falsos "no" en turnos correctos en torno al 5 %:

| Modelo | AUROC, turnos 4B | AUROC, turnos 2B | Recall, turnos 4B | Recall, turnos 2B |
|---|---:|---:|---:|---:|
| decider-0.8b, stock | 0,56 | 0,70 | 7 % | 26 % |
| ringzero-decider-0.8b-judge | 0,92 | 0,96 | 55-57 % con 5 % de falsos no | 79 % con 4-6 % de falsos no |

Dentro del sistema operativo (Q8_0, 380 peticiones por modelo): mismo veredicto que el modelo de Hugging Face en 40 de 40 estados de paridad, unos 0,65 s por turno juzgado con 8 núcleos de invitado, 16 de 23 turnos fallidos del 4B y 53 de 57 del 2B marcados. Como disparador de reintento el beneficio es marginal: los turnos completamente correctos suben 0,3 puntos en cada modelo, porque el agente rara vez corrige un turno marcado.

## Requisitos de hardware

- VRAM estimada: unos 1,5 GB en bf16 para el modelo fusionado; en Q8_0 aproximadamente 0,8 GB de pesos más overhead de contexto.
- Cabe en cualquier GPU de consumo con 4 GB o más (RTX 3050, RTX 4060, RTX 4090) y en CPU para inferencia por lotes.
- GPU recomendadas para producción: no se especifican; por tamaño, cualquier GPU moderna sirve, y el despliegue real en ringzero es en CPU con 8 núcleos de invitado.
- Opciones de despliegue: transformers (carga directa del modelo fusionado o del adaptador PEFT), exportación a Q8_0 con tools/export_weights.py para el motor de ringzero. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: alrededor de 0,65 s por turno juzgado en la configuración de ringzero (8 núcleos, Q8_0). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero-decider-0.8b-judge | 752 M | 2048 (exportación Q8_0) | Juez de objetivo en 5 clases | Apache-2.0 | Hugging Face y binario en ringzero |
| Mapika/decider-0.8b (base) | 752 M | no disponible | Decisor genérico | Apache-2.0 | Hugging Face |
| LLM juez de gran tamano (p. ej. 7B-70B) | 7.000 M-70.000 M | variable | Evaluación generalista | variable | Hugging Face o API |

El modelo base decider-0.8b, sin ajuste, obtiene AUROC de 0,56 y 0,70 en los mismos turnos, muy por debajo del juez ajustado. Frente a un LLM juez grande, este modelo ofrece latencia de submilisegundo por token y un coste de cómputo mínimo, a cambio de una tarea única y un dominio restringido a trazas de ringzero. No se dispone de comparaciones publicadas con otros jueces especializados.

## Limitaciones y advertencias

- Calibrado sobre turnos de los agentes Qwen3.5 estándar; ringzero 0.1.2 distribuye los agentes systemist, cuyos fallos son menos frecuentes y pueden tener otra forma, y no se ha vuelto a medir con ellos.
- Los turnos fallidos en inglés se detectan peor (4 de 11 o 12) que los italianos (12 de 17).
- Los intervalos de recall son amplios por el tamaño de muestra (29 y 57 turnos fallidos): el 55 % en el 4B equivale a un intervalo de 38 a 72 %.
- Un solo entrenamiento y una sola semilla; no hay validación cruzada.
- Comportamiento fuera de ringzero no probado: el modelo espera el formato de estado y la lista de opciones concretos del sistema.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto libre), pero sí de clasificación errónea en trazas fuera de distribución.
- Como disparador de reintento el beneficio medido es de solo 0,3 puntos, por lo que se distribuye desactivado por defecto.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no publicados condicionan la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-decider-0.8b-judge
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Repositorio de ringzero: https://github.com/tcsenpai/ringzero
- Pesos Q8_0 para el motor: https://huggingface.co/Pleistocene/ringzero
- Cita: tcsenpai, ringzero: an x86-64 operating system with its language model in ring 0, 2026.
