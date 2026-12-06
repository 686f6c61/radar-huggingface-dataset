# tarat122/inkling-selfspec-p1-draft

## Resumen

inkling-selfspec-p1-draft es un adaptador LoRA de decodificación especulativa (speculative decoding) diseñado para acelerar la inferencia de Inkling-2-Mini, un transformer con arquitectura de bucles (looped transformer) desarrollado por Thinking Machines. El adaptador, publicado por el usuario tarat122 bajo licencia Apache-2.0, no es un modelo autónomo: es una pieza de un sistema de decodificación especulativa auto-referencial (self-speculative decoding) en el que el mismo checkpoint, ejecutado con un solo bucle en lugar de tres, actúa como modelo borrador (draft) barato, mientras que la versión original de tres bucles verifica cada token propuesto.

El problema que resuelve es el coste computacional de la inferencia en modelos con bucles de profundidad: Inkling-2-Mini ejecuta las capas 6 a 17 tres veces por token, lo que triplica el coste de esas capas. Con este adaptador fusionado, el mismo modelo ejecutado a un solo bucle genera borradores de hasta 12 tokens, y el modelo original a tres bucles los verifica en un único forward pass, conservando únicamente la elección greedy del verificador. El resultado reportado es una aceleración de 1,93 veces en preguntas de razonamiento, matemáticas y código, y de 1,54 veces en conversación cotidiana, sin pérdida de precisión más allá de la numeración en bf16.

La relevancia actual reside en que propone una vía de aceleración sin necesidad de un segundo modelo borrador independiente, reutilizando la estructura de bucles del propio modelo base. El adaptador tiene 30.867.456 parámetros y se distribuye en formato safetensors mediante la librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer con bucles (looped transformer); adaptador para decodificación especulativa |
| Parametros totales | 30.867.456 (adaptador LoRA r64, alpha 128, dropout 0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Inkling-2-Mini, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se usa en bf16 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre los 120 módulos de atención de la torre de texto del modelo base: q_proj, k_proj, v_proj, relative_position_bias y o_proj, cada uno con su proyección lineal, en las 24 capas. Almacena únicamente tensores LoRA de pesos (weight-only) y está diseñado para fusionarse en el checkpoint de Inkling-2-Mini en la revisión fcd43a4241eb71e9f56f5f4d4bb125438cc613d9, ejecutándose con loop_num_passes = 1. No debe fusionarse en el verificador de tres bucles.

El entrenamiento consiste en destilación de pasadas (pass distillation) del mismo modelo: el profesor es Inkling-2-Mini original a tres bucles con el adaptador desactivado, y el estudiante es el mismo modelo a un bucle con este LoRA. La función de pérdida combina la divergencia KL forward hacia el profesor con la entropía cruzada de etiquetas (alpha 0,5, temperatura 1,0) sobre un corpus congelado de trazas de razonamiento verificadas por un evaluador. El proceso tuvo dos fases: tres épocas (450 pasos) sobre 1.237 trazas de hasta 1.024 tokens, seleccionando el mejor KL en validación (época 2), y un anneal de una época a tasa de aprendizaje 3e-5 sobre 536 trazas de hasta 512 tokens, que es el checkpoint publicado. El corpus cubre matemáticas, razonamiento de código, tareas procedimentales y trazas generales, y se congeló y verificó contra los conjuntos de evaluación y test antes del entrenamiento. El resultado medido es que, forzado por el profesor sobre 132.402 tokens del conjunto de calibración, el adaptador coincide con la elección greedy del modelo de tres bucles el 89,3 % de las veces; una época adicional de KL pura solo elevó esta cifra al 89,38 % y no se publicó (NO-GO pre-registrado).

## Capacidades

- Generación de borradores de hasta 12 tokens para decodificación especulativa en Inkling-2-Mini a un bucle.
- Copia gratuita de hasta 15 tokens cuando la secuencia de 4 a 2 tokens anteriores ya apareció en el prompt o la salida.
- Parada temprana del borrador cuando el margen entre el logit top-1 y top-2 cae por debajo de 3,0.
- Verificación por el modelo original a tres bucles en un único forward pass, conservando el prefijo coincidente más un token del verificador.
- No soporta tool calling, agentes, visión ni audio por sí mismo: es un componente de inferencia, no un modelo conversacional.
- Capacidades multilingües: no disponibles (heredadas del modelo base, no documentadas).

## Casos de uso

- Aceleración de inferencia en producción de Inkling-2-Mini: desplegar el par draft-verificador para reducir el tiempo por respuesta en un 48,2 % en cargas de razonamiento, matemáticas y código, manteniendo la precisión del modelo original.
- Servicio de chat interactivo: usar el router con copia gratuita y borrador LoRA para bajar el tiempo por respuesta de 172 s a 112 s en prompts conversacionales, mejorando la experiencia en batch 1.
- Investigación en decodificación adaptativa por profundidad: emplear el adaptador como banco de pruebas para estudiar cómo varía la coincidencia greedy entre el modelo a un bucle y a tres bucles en distintos dominios.
- Evaluación de sistemas de decodificación especulativa: integrar el adaptador en harnesses de benchmark (el script inkling2_specdec.py del fork Halo) para medir aceleraciones con intervalos de confianza bootstrap.
- Generación de código asistida en local: aprovechar la aceleración en tareas de razonamiento de código donde el modelo base rinde al 84-85 % de precisión, reduciendo el coste por consulta.
- Prototipado de pipelines de razonamiento multi-paso: usar el sistema para iterar sobre trazas largas de matemáticas y tareas procedimentales con menor latencia antes de escalar a producción.

## Benchmarks y rendimiento

| Conjunto | Stock Inkling-2-Mini (3 bucles) | Con el router (draft + verificador) |
|---|---|---|
| 75 preguntas nuevas de razonamiento, matemáticas y código | 126 s por respuesta · 84,0 % | 65 s por respuesta · 85,3 % (1,93× más rápido; 48,2 % menos tiempo, IC 95 % [43,5; 52,4]) |
| 30 prompts de chat cotidiano | 172 s por respuesta | 112 s por respuesta (1,54× más rápido; 35,0 % menos tiempo, IC 95 % [24,6; 43,7]) |
| Conjunto de test sellado (300) | pendiente de actualización | pendiente de actualización |

Mediciones pareadas en la misma GPU (H200), batch 1, decodificación greedy, en un harness eager de Hugging Face. Coincidencia del adaptador con la elección greedy del modelo de tres bucles: 89,3 % sobre 132.402 tokens forzados por el profesor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 0,1 GB y se fusiona en el modelo base, por lo que el requisito dominante es el de Inkling-2-Mini completo en bf16.
- GPU recomendadas: H200 según la model card (mediciones realizadas en esta GPU); no se documentan otras.
- Cabe en GPU de consumo: no disponible; depende del tamaño del modelo base, no especificado.
- Opciones de despliegue: PEFT con el harness eager de Hugging Face y el script inkling2_specdec.py del fork Halo (rama specdec-v3, commit 06eb2130); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 65 s por respuesta en razonamiento (frente a 126 s) y 112 s en chat (frente a 172 s), a batch 1 y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-selfspec-p1-draft | LoRA draft para decodificación especulativa | 30,9 M (adaptador) | no disponible | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (stock) | Looped transformer base | no disponible | no disponible | Apache-2.0 | Hugging Face (thinkingmachines) |
| Modelos draft independientes (p. ej. EAGLE, Medusa) | Cabezas o modelos borrador | variable | no disponible | variable | no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: a un bucle con este adaptador, Inkling-2-Mini produce respuestas menos precisas que el original; solo debe usarse bajo verificación a tres bucles.
- Vinculado al checkpoint exacto de Inkling-2-Mini (revisión fcd43a4241eb71e9f56f5f4d4bb125438cc613d9) y a su estructura de bucles; no funciona con otras revisiones.
- Las aceleraciones se midieron solo en batch 1 con un harness eager de Hugging Face; las ganancias se reducen en serving con lotes grandes.
- La exactitud es equivalente a las decisiones greedy del modelo original solo hasta la numeración en bf16, no bit a bit.
- Rendimiento irregular en chat: 7 de 30 respuestas conversacionales fueron más lentas que con el modelo original.
- No debe fusionarse en el verificador de tres bucles.
- Sesgos conocidos y riesgo de alucinación: no documentados específicamente para el adaptador; heredados del modelo base.
- Restricciones de licencia: Apache-2.0, siguiendo el modelo base; no se documentan restricciones adicionales para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/tarat122/inkling-selfspec-p1-draft
- Repositorio del proyecto: https://github.com/TarunTomar122/inkling-selfspec
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork Halo con el script de decodificación: HALO_FORK_URL, rama specdec-v3, commit 06eb2130 (referencia en la model card; URL completa no disponible)
- Paper del protocolo de evaluación: referenciado en el README del repositorio; URL no disponible
