# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step845

## Resumen

Este repositorio contiene un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), desarrollado por el usuario thkim0305-SNU. Consiste en un ajuste fino de seguridad mediante GRPO (Group Relative Policy Optimization) en modo online sobre una mezcla de 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil.

El entrenamiento emplea como recompensa a un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, con una escala de grados de 0 a 4 y recompensa 1 si el grado es 3 o 4. Se trata del paso 845 (iteración Megatron 844) de un total de 966, con rollouts de 32.768 tokens, lr 1e-6, KL 0,001, 16 prompts x 8 muestras por actualización y semilla 43, usando slime Megatron.

Su relevancia es la de un artefacto experimental para estudiar el ajuste de seguridad con RL sobre modelos base de la familia Qwen3.5 de 4B; los tensores ajenos al modelo de texto entrenado se copian del modelo base y el autor lo etiqueta explícitamente como checkpoint de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (safetensors, familia qwen3_5); detalles internos no disponibles |
| Parametros totales | No verificados; el sufijo del nombre indica 4B, dato no confirmado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; los rollouts de entrenamiento se truncaron a 32.768 tokens |
| Tipos de cuantizacion | No disponibles (repo en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen/Qwen3.5-4B-Base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen3.5-4B-Base. Sobre él se aplica ajuste fino con GRPO online usando el framework slime con Megatron. El dataset de prompts es una mezcla nueva de seguridad compuesta de 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, con dos componentes descritos como "gap-fill" y "valores como conocimiento".

La señal de recompensa proviene de un juez Qwen3.8-27B que aplica el prompt H-Gen con Model Spec v2. El juez gradúa las respuestas de 0 a 4 y la recompensa binaria es 1 únicamente si el grado es 3 o 4. Hiperparámetros: lr 1e-6, coeficiente KL 0,001, 16 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (un rollout cortado por el límite recibe recompensa 0) y semilla 43. Este checkpoint es la actualización 845 (iteración Megatron 844) de un ciclo de 966 actualizaciones. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto en el modelo base subyacente (herencia de Qwen/Qwen3.5-4B-Base); el autor etiqueta el modelo con "reasoning", aunque no se detalla el formato de razonamiento.
- Ajuste orientado a seguridad: comportamiento modulado por el juez H-Gen con Model Spec v2 en prompts dañinos, benignos y de consejo difícil.
- Etiquetas think mencionadas en las etiquetas del repositorio como parte del marco de razonamiento; no se documenta su manejo especifico en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion academica de ajuste de seguridad con RL: reproducir la configuracion GRPO con juez H-Gen (lr 1e-6, KL 0,001, 16x8 muestras) para estudiar su efecto sobre la tasa de respuestas con grado 3 o 4 frente al modelo base.
- Investigacion comparativa de politicas de seguridad: usar el checkpoint del paso 845 frente a otros pasos del mismo ciclo para medir la evolución de la recompensa del juez en prompts de consejo difícil.
- Analisis de "valores como conocimiento" en asistentes de 4B: exponer el modelo a las 3.182 categorias de consejo difícil con prompts estructurados y anotar las salidas con el mismo juez Qwen3.8-27B para mantener la consistencia de la medida.
- Prototipado de filtros de contenido: combinar el modelo con un clasificador posteriores para derivar heurísticos de rechazo en entornos de laboratorio donde no se requiere un modelo de produccion certificado.
- Diagnostico de alucinacion en contextos sensibles: probar con prompts benignos (5.533 del dataset) para caracterizar si el ajuste produce falsos positivos de rechazo.
- Estudio de grumos de recompensa (reward hacking): el uso de un juez de 27B como recompensa permite investigar comportamiento adversario y deriva de distribución en checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica publicada es el proceso de entrenamiento (paso 845 de 966 con recompensa binaria del juez H-Gen por grado 3 o 4); no se proporcionan tasas de rechazo, puntuaciones de seguridad ni resultados en MMLU, HumanEval o similares.

## Requisitos de hardware

- VRAM estimada: no disponible oficialmente. Como referencia orientativa, un modelo de 4B en bf16 ronda los 8-9 GB de pesos por copia; el repo pesa 9,3 GB, coherente con pesos en bf16 más ficheros adicionales. Las cifras de VRAM exactas dependen de la cuantizacion y no estan documentadas.
- GPU recomendadas: no disponible. Por tamano del repositorio (9,3 GB), una GPU de 16-24 GB (RTX 4090, L40S, A10) seria suficiente para inferencia en bf16, pero el autor no publica requisitos.
- ¿Cabe en GPU consumer? No disponible en la informacion proporcionada; el checkpoint en safetensors no incluye versiones GGUF ni cuantizaciones.
- Opciones de despliegue: no disponible; no se citan vLLM, llama.cpp, Ollama, TGI ni configuraciones de servidor en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix (este checkpoint) | GRPO de seguridad sobre Qwen3.5-4B-Base | El sufijo indica 4B; no verificado | No disponible (rollouts de 32.768 tok) | Seguridad con juez Qwen3.8-27B / H-Gen / Spec v2 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base (modelo base) | Modelo base | Segun el modelo base | No disponible | Generacion general | Apache 2.0 | Hugging Face (modelo oficial) |
| Otros checkpoints de la misma serie (pasos distintos) | Variantes GRPO de la misma receta | No disponible | Igual | Igual | Apuz 2.0 | No listados en la informacion proporcionada |
| Modelos de seguridad tipicos de 4B | No disponible | No disponible | No disponible | Ajuste de seguridad | Variable | No disponible |

No se dispone de datos de benchmark comparativos para establecer una comparativa de rendimiento frente a alternativas similares.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta explicitamente como "research checkpoint", no como modelo de produccion.
- Entrenamiento incompleto: es el paso 845 de 966; el modelo puede no haber convergido.
- Licencia Apache 2.0: permitida para uso comercial segun los terminos de la licencia, aunque el caracter experimental del checkpoint no garantiza idoneidad en produccion; el modelo base debe cumplir igualmente su licencia.
- Idiomas no declarados: no se especifica que idiomas maneja el ajuste; las capacidades multilingues heredadas del modelo base no estan documentadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasa de errores.
- Sesgos: no se documentan sesgos conocidos; el entrenamiento con juez Qwen3.8-27B introduce dependencia de las preferencias de ese juez.
- Recompensa binaria con umbral de grado 3/4: el modelo puede especializarse en satisfacer el prompt H-Gen en lugar de aprender una nocion de seguridad generalizable (riesgo de reward hacking).
- Un rollout cortado en el limite de 32.768 tokens recibe recompensa 0; respuestas muy largas pueden penalizarse en entrenamiento sin relacion con su seguridad.
- Tamano del repo de 9,3 GB sin cuantizaciones publicadas: la huella de memoria exacta en inferencia no esta garantizada.
- No se publican benchmarks; el rendimiento en tareas generales no puede verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step845
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repos o demos).
