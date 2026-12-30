# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step260

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step260 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d), publicado por thkim0305-SNU. Consiste en un ajuste fino de seguridad mediante aprendizaje por refuerzo (online GRPO) sobre una mezcla nueva de prompts de seguridad, con recompensa proporcionada por un juez Qwen3.8-27B que emplea el prompt de evaluacion H-Gen con Model Spec v2.

El entrenamiento utiliza 15.456 prompts (6.741 daninos, 5.533 benignos y 3.182 de consejo dificil), un learning rate de 1e-6, coeficiente KL de 0.001, 16 prompts x 8 muestras por actualizacion, rollouts de hasta 32.768 tokens (con recompensa 0 si se agota el limite) y semilla 43, ejecutado con slime Megatron. Este checkpoint corresponde a la actualizacion 260 (iteracion 259 de Megatron) de un total de 966.

Su relevancia es metodologica: documenta un pipeline reproducible de safety tuning con RL sobre un modelo base de 4B, lo que permite estudiar el equilibrio entre utilidad y seguridad en modelos de razonamiento de tamano medio. Al ser un checkpoint intermedio de investigacion, no esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles adicionales no disponibles) |
| Parametros totales | No disponible (el ID sugiere 4B, dato no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se aplica un ajuste fino con GRPO online. La senal de recompensa proviene de un juez Qwen3.8-27B que evalua con el prompt H-Gen bajo Model Spec v2: se asigna una nota de 0 a 4 y la recompensa es 1 si la nota es 3 o 4, y 0 en caso contrario. Los rollouts tienen un limite de 32.768 tokens; si un rollout se corta al alcanzar el limite, recibe recompensa 0.

La mezcla de prompts combina tres categorias: relleno de huecos (gap-fill), valores como conocimiento (values-as-knowledge) y consejo dificil, con 6.741 prompts daninos, 5.533 benignos y 3.182 de consejo dificil. Los hiperparametros son lr 1e-6, KL 0.001, 16 prompts x 8 muestras por actualizacion, semilla 43 y entrenamiento con slime Megatron. El checkpoint publicado es la actualizacion 260 (iteracion 259 de Megatron) de 966. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Comportamiento de seguridad afinado: rechazo o manejo seguro de peticiones daninas segun el criterio del juez H-Gen con Model Spec v2.
- Capacidad de consejo responsable en consultas de consejo dificil.
- Preservacion esperada (no garantizada) de la utilidad en peticiones benignas, al incluir 5.533 prompts benignos en la mezcla.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en safety tuning: sirve como punto de comparacion intermedio (update 260 de 966) para estudiar la dinamica de GRPO con recompensa de juez LLM y el equilibrio seguridad-utilidad.
- Reproducibilidad de pipelines de RL: el checkpoint permite validar configuraciones concretas (lr 1e-6, KL 0.001, semilla 43, rollouts de 32.768 tokens) en experimentos posteriores.
- Evaluacion de jueces LLM como recompensa: util para analizar el comportamiento del juez Qwen3.8-27B con Model Spec v2 frente a prompts daninos, benignos y de consejo dificil.
- Estudio de deriva de seguridad por paso de entrenamiento: al ser un checkpoint intermedio con iteracion conocida, permite trazar la evolucion de metricas de seguridad y utilidad a lo largo del entrenamiento.
- Base para ablaciones de mezcla de datos: la mezcla Newmix (gap-fill, values-as-knowledge, consejo dificil) puede compararse con otras mezclas usando este checkpoint como referencia.
- Analisis de coste computacional de rollouts largos: el limite de 32.768 tokens con recompensa 0 al truncar permite estudiar el impacto del truncamiento en la senal de aprendizaje.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni despliegue real: es un checkpoint de investigacion sin evaluacion de seguridad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El ID sugiere un modelo de 4B, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El tamano del repositorio es de 9,3 GB, lo que puede orientar sobre el almacenamiento necesario, no sobre la VRAM de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato de pesos es safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step260 | No disponible (el ID sugiere 4B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de safety tuning de 4B | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

Solo se dispone de datos verificables del checkpoint y de su modelo base; no hay informacion suficiente para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de investigacion intermedio (update 260 de 966): no es un modelo final y no cuenta con evaluacion de seguridad publicada.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B-Base puede heredar los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluado.
- Idiomas y contexto maximo: no disponibles.
- Licencia Apache 2.0: permite uso comercial segun la licencia, pero al ser un checkpoint de investigacion sin garantias, su uso en produccion no esta respaldado por evaluaciones.
- La recompensa depende de un juez LLM (Qwen3.8-27B) con un prompt concreto (H-Gen, Model Spec v2); puede existir sobreajuste al juez y al formato de evaluacion.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede sesgar el aprendizaje en tareas que requieren razonamiento muy largo.
- Los tensores fuera del modelo de texto entrenado se copian del modelo base; no se detalla que componentes quedan sin actualizar.
- El recuento de parametros no esta verificado: no debe inferirse tamano de pesos ni requisitos de VRAM a partir del nombre del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step260
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio slime Megatron: no disponible en la informacion proporcionada
- Paper o blog del metodo GRPO/H-Gen: no disponible en la informacion proporcionada
