# ovi-distill/finish-critic-study

## Resumen

Finish-critic study es una coleccion de checkpoints intermedios publicados por el usuario ovi-distill como resultado de un estudio sobre destilacion on-policy con un critico de finalizacion aprendido ("finish critic"). No se trata de un modelo base entrenado desde cero, sino de adaptadores LoRA (PEFT) y criticos de valor entrenados sobre modelos preexistentes de Qwen y Mistral. El objetivo del estudio es evaluar si una funcion de valor que predice la probabilidad de que una rollout termine correctamente (EOS con respuesta en `\boxed{}`) mejora la destilacion densa frente a variantes sin critico y frente a GKD.

El repositorio cubre dos pares estudiante-maestro: Qwen2.5-1.5B-Instruct destilado de Qwen2.5-14B-Instruct, y Ministral-3-3B-Base destilado de Ministral-3-14B-Instruct, ambos sobre el dataset MATH. Los adaptadores usan LoRA de rango 32 y alpha 64 sobre todas las capas lineales de los bloques del transformer, con los pesos base congelados. El resultado principal reportado es que en Ministral el critico con lambda 10 aporta unos 4 puntos de mejora en decodificacion greedy frente a OVI densa y un control sin critico a 30 pasos, mientras que en Qwen2.5-1.5B el critico no aporta nada.

Es relevante ahora porque documenta de forma reproducible una tecnica concreta de destilacion con funciones de valor auxiliares, e incluye los adaptadores intermedios evaluados (pasos 30-140) y todos los criticos entrenados, lo que permite reproducir el estudio sin reentrenar. El tamano del repositorio (18,8 GB) refleja que contiene multiples checkpoints y estados de optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers densos (Qwen2.5 y Ministral-3); critico de valor como LoRA + cabeza sobre estado oculto |
| Parametros totales | No disponible (depende del modelo base: 1.5B, 3B; los adaptadores LoRA son de rango 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (presupuesto de entrenamiento de 4.096 tokens por rollout) |
| Tipos de cuantizacion | No disponible (adaptadores en fp32; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors en fp32; value_critic.safetensors y value_critic.pt) |

## Arquitectura y entrenamiento

El estudio parte de dos modelos base densos: Qwen2.5-1.5B-Instruct y una copia solo-texto de Ministral-3-3B-Base (revision 6f9c4b12a95b139af68670a6713616b757923735), construida eliminando la torre de vision y el proyector y renombrando tensores byte a byte. Sobre ellos se entrenan adaptadores LoRA de rango 32 y alpha 64 en todas las capas lineales de los bloques del transformer, con los pesos base congelados. El entrenamiento se realiza con codigo basado en verl (commit 998aaeb, no publico aun) y el dataset es MATH.

La innovacion central es el "finish critic": una funcion de valor que predice un logit z(s, a) de que la rollout termine (EOS dentro del presupuesto de 4.096 tokens, con respuesta en `\boxed{}`) tras el token a en el estado s. El critico es un LoRA de rango 16 y alpha 32 sobre el estudiante congelado mas una cabeza pequena sobre el estado oculto, entrenado con etiquetas Monte Carlo. En OVI densa entra en el objetivo como Q~(s, a) = log nu(a|s) + lambda * sigma(z(s, a)). Se evaluan valores de lambda de 0, 1, 3, 10 y 30 a 30 pasos, y lambda 10 a 150 pasos con 3 semillas. Los adaptadores se guardan en fp32 tal como se entrenaron y la reconstruccion con merge_and_unload reproduce los checkpoints fusionados bit a bit (verificado en un paso de Qwen y otro de Ministral).

## Capacidades

- Destilacion on-policy de un estudiante pequeno a partir de un maestro grande sobre razonamiento matematico (MATH).
- Generacion de razonamiento matematico con formato de respuesta en `\boxed{}` (segun el presupuesto de entrenamiento).
- Critico de valor para estimar la probabilidad de finalizacion correcta de una rollout, utilizable como funcion auxiliar en RL o destilacion.
- Reconstruccion reproducible de checkpoints fusionados mediante PEFT (merge_and_unload).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en destilacion on-policy: usar los adaptadores intermedios y criticos para reproducir el estudio y comparar OVI densa, OVI con critico y GKD sin reentrenar.
- Desarrollo de funciones de valor para RL: el critico entrenado (LoRA rango 16 + cabeza) sirve como inicializacion para experimentos de reward shaping o filtrado de rollouts.
- Filtrado de respuestas en pipelines de matematicas: el critico puede puntuar la probabilidad de que una generacion termine con respuesta valida y descartar rollouts truncadas.
- Estudio de escalado de criticos: los checkpoints a distintos valores de lambda y semillas permiten analizar sensibilidad hiperparametrica en un entorno controlado.
- Benchmarking de tecnicas de destilacion: comparar el comportamiento de Qwen2.5-1.5B y Ministral-3B bajo el mismo protocolo sobre MATH.
- Base para experimentos de decodificacion guiada: integrar el critico como senal auxiliar en la seleccion de candidatos durante la generacion.
- Reproduccion de resultados: reconstruir los modelos fusionados bit a bit para verificar pipelines de entrenamiento propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente resultados relativos del estudio: en Ministral, lambda 10 esta aproximadamente 4 puntos de precision greedy por encima de OVI densa y del control sin critico a 30 pasos en todas las semillas; supera a GKD con unas 2 GPU-h pero no a pleno computo. En Qwen2.5-1.5B el critico no aporta mejora sobre OVI densa. No se proporcionan cifras absolutas de MMLU, GSM8K, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base. Los adaptadores LoRA son ligeros, pero el base en fp32 (1.5B o 3B) requiere almacenamiento y memoria considerables; el repositorio completo ocupa 18,8 GB.
- GPU recomendadas: no especificadas. Para el base de 1.5B o 3B en fp32 se recomienda al menos una GPU con 16-24 GB (RTX 4090, A100); para entrenamiento o evaluacion con multiples checkpoints, A100 o H100.
- Cabe en GPU consumer: probablemente si para el base de 1.5B-3B con cuantizacion, aunque no se documenta soporte de cuantizacion.
- Opciones de despliegue: transformers + PEFT (merge_and_unload). La model card menciona vLLM para el caso de Ministral (config con rope_parameters.apply_yarn_scaling: false). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finish-critic study (este repo) | Adaptadores sobre 1.5B y 3B | No disponible | Destilacion con critico de finalizacion sobre MATH | Apache-2.0 | Hugging Face (adaptadores y criticos) |
| Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Modelo instruct generalista | Apache-2.0 | Hugging Face |
| Ministral-3B-Base | 3B | No disponible en esta ficha | Modelo base (copia solo-texto) | No disponible en esta ficha | Hugging Face |
| GKD (metodo de destilacion) | No aplica | No aplica | Destilacion on-policy sin critico | No aplica | Referencia en el estudio |

La comparativa con alternativas de la misma categoria (estudios de destilacion con funciones de valor) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base correspondiente (Qwen2.5-1.5B-Instruct o la copia solo-texto de Ministral-3-3B-Base) para funcionar.
- Entrenado exclusivamente sobre MATH; el rendimiento fuera de ese dominio no esta documentado.
- El critico no aporta mejora en el par Qwen2.5-1.5B, lo que limita su valor como tecnica general.
- El codigo de entrenamiento (commit 998aaeb) no es publico, lo que dificulta la reproduccion completa del pipeline.
- La model card no documenta sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingue.
- Licencia Apache-2.0 permite uso comercial de los adaptadores, pero el uso del modelo base queda sujeto a su propia licencia (no detallada aqui para Ministral).
- Los checkpoints son intermedios (pasos 30-140) y no representan necesariamente el mejor estado del entrenamiento.
- El repositorio incluye estados de optimizador (AdamW) en value_critic.pt, lo que incrementa el tamano y no es necesario para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/ovi-distill/finish-critic-study
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Ministral-3-3B-Base-2512 (revision 6f9c4b12a95b139af68670a6713616b757923735): https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Proyecto verl (framework de entrenamiento): https://github.com/volcengine/verl
- Paper de GKD (mencionado en el estudio): no disponible en la informacion proporcionada
- Informe del proyecto (§4.2t): no disponible en la informacion proporcionada
