# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step455

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step455 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) en línea, orientado a alineamiento de seguridad. El autor es el usuario thkim0305-SNU, que publica el modelo bajo licencia Apache 2.0 en Hugging Face con 0 descargas y 0 likes en el momento de la consulta.

El ajuste se ha realizado sobre una mezcla nueva de prompts de seguridad descrita en la model card como "gap-fill + values-as-knowledge", compuesta por 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil), con recompensa asignada por un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2 (nota de 0 a 4; recompensa 1 si la nota es 3 o 4). Este checkpoint corresponde a la actualización 455 (iteración 454 de Megatron) de un total de 966.

La relevancia de esta ficha radica en que documenta una receta concreta de RL para seguridad sobre un modelo base de la familia Qwen3.5 de 4B, con hiperparámetros explícitos (lr 2e-6, sin término KL, 16 prompts x 8 muestras por actualización, rollouts de 32.768 tokens, semilla 42). Se trata de un checkpoint de investigación, no de un modelo final: los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer; familia Qwen3.5, según tags `qwen3_5`) |
| Parámetros totales | no disponible en la información proporcionada (el identificador indica 4B, dato no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card (los rollouts de entrenamiento usan 32.768 tokens como límite) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se somete a GRPO en línea con un bucle de 966 actualizaciones, del que este checkpoint es la número 455. Cada actualización usa 16 prompts y 8 muestras por prompt; los rollouts tienen un límite de 32.768 tokens y cualquier rollout truncado al llegar al límite recibe recompensa 0. El entrenamiento se ejecutó con slime sobre Megatron, con tasa de aprendizaje 2e-6, coeficiente KL igual a 0 (sin término de penalización KL) y semilla 42.

La señal de recompensa proviene de un juez Qwen3.8-27B que evalúa cada respuesta con el prompt de juicio H-Gen bajo Model Spec v2, con una escala de 0 a 4 y recompensa 1 para notas 3 o 4. La mezcla de prompts empleada ("Newmix", "gap-fill + values-as-knowledge") contiene 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil. No se especifica en la información disponible la composición del dataset base de Qwen3.5-4B-Base ni si hubo fases previas de SFT o DPO. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento: el modelo procede de una base de la familia Qwen3.5 y se ajusta con GRPO sobre tareas de razonamiento de seguridad; la model card incluye la etiqueta `reasoning`.
- Alineamiento de seguridad: el ajuste GRPO con juez Model Spec v2 busca respuestas con nota 3 o 4 en la escala 0-4 del prompt H-Gen.
- Manejo de prompts dañinos, benignos y de consejo difícil: la mezcla de entrenamiento cubre explícitamente esas tres categorías.
- Rollouts largos: el entrenamiento permite secuencias de hasta 32.768 tokens.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento explícito o etiquetas think: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Clasificación y moderación de prompts dañinos: el modelo se ha entrenado con 6.741 prompts dañinos y un juez que penaliza notas inferiores a 3 en Model Spec v2, por lo que puede emplearse como filtro o generador de respuestas seguras en un pipeline de moderación.
- Evaluación de sistemas de seguridad en desarrollo: al ser un checkpoint de investigación con receta reproducible (lr 2e-6, sin KL, p16, 8 muestras), sirve como referencia para comparar configuraciones de GRPO en tareas de alineamiento.
- Respuestas a consejos difíciles: los 3.182 prompts de "difficult advice" del conjunto indican uso en escenarios de orientación sensible donde el modelo debe mantener utilidad sin cruzar límites de seguridad.
- Investigación sobre recompensas basadas en jueces: el modelo permite estudiar cómo un juez Qwen3.8-27B con Model Spec v2 (escala 0-4) transmite sesgos y calibración al agente entrenado.
- Detección de sobre-rechazo: la mezcla incluye 5.533 prompts benignos, lo que hace al modelo útil para medir el equilibrio entre seguridad y utilidad mediante comparación de tasas de rechazo en consultas legítimas.
- Generación de datos de entrenamiento para pipelines de alineamiento: el checkpoint puede producir pares prompt-respuesta con nota alta según el juez, reutilizables como datos SFT en etapas posteriores.
- Experimentación con RL de contexto largo: los rollouts de 32.768 tokens permiten probar técnicas de entrenamiento con ventanas amplias en máquinas con VRAM alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El identificador del modelo indica 4B, pero la información proporcionada incluye la advertencia de que el recuento de parámetros no está verificado y de que no se debe inferir el tamaño de los pesos ni la VRAM a partir de él. El tamaño del repositorio es de 9,3 GB en safetensors.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step455 | no disponible (identificador sugiere 4B, no verificado) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (revisión 1001bb4d citada) |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación (la propia model card lo declara), no un modelo final destinado a producción.
- No hay resultados de benchmarks publicados que permitan verificar la mejora respecto al modelo base.
- El recuento de parámetros no está verificado y la información advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del identificador.
- El uso de un juez Qwen3.8-27B con Model Spec v2 introduce el sesgo del juez en la política entrenada; no se documenta calibración ni evaluación humana independiente.
- El término KL es 0: no hay anclaje explícito al modelo base, lo que puede favorecer deriva de política y olvido de capacidades no cubiertas por la mezcla de prompts.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas y sesgar el estilo hacia respuestas más cortas.
- Idiomas soportados no disponibles: no hay datos sobre cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; no se documentan restricciones adicionales.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto no están documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe evidencia comunitaria de uso o validación.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step455
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
