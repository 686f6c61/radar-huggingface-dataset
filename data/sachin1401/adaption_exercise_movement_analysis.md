# sachin1401/adaption_exercise_movement_analysis

## Resumen

`adaption_exercise_movement_analysis` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, un transformer de tipo mixture-of-experts (MoE) de 35 mil millones de parametros totales. Lo desarrolla el usuario `sachin1401` utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs, y esta especializado en el analisis de movimiento aplicado al ejercicio fisico y al ambito deportivo-sanitario.

El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3.6-35B-A3B y aplicar los pesos LoRA sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj). El entrenamiento se realizo sobre 28.672 filas de datos en formato chat, con una distribucion de dominios dominada por fitness-sports (30%) y medical (21%), seguida de sports (14%) y science (10%), lo que orienta el modelo hacia tareas de interpretacion de movimientos, recomendaciones de ejercicio y contexto biomedico deportivo.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un adaptador muy reciente (publicado el 11 de diciembre de 2026), sin descargas ni likes, y con una unica metrica de evaluacion publicada (win rate del 33% frente al modelo base en dominio general). Sirve como ejemplo de especializacion ligera sobre un MoE grande mediante LoRA, pero no debe considerarse un modelo listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3.6-35B-A3B |
| Parametros totales | 35B (modelo base); el adaptador LoRA es de rango 32 |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (bitsandbytes) referenciado en tags; no se detallan otras |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 32 (alpha 64, dropout 0.05) |
| Modulos entrenados | q_proj, k_proj, v_proj, o_proj |
| Epocas | 3 |
| Learning rate | 1,5e-4 (cosine, warmup 5%) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-35B-A3B, un modelo base de tipo mixture-of-experts con 35B parametros totales. El entrenamiento se realizo con SFT (supervised fine-tuning) en formato chat, con `train_on_inputs: false`, tres epocas, batch size maximo y un scheduler coseno con `scheduler_num_cycles` de 0,5, ratio minimo de learning rate de 0,1 y weight decay de 0,01. El LoRA tiene rango 32, alpha 64 y dropout 0,05, aplicado exclusivamente a las proyecciones de atencion (q, k, v, o), no a las capas MLP ni a los expertos del MoE.

El dataset de entrenamiento consta de 28.672 filas con la siguiente distribucion: fitness-sports 30%, medical 21%, sports 14%, science 10%, code 7%, how-to 3%, technology 3%, personal-growth 3%, academic-education 3% y writing-editing-communication 3%. No se especifica el numero total de tokens ni la composicion exacta de las muestras. La evaluacion se realizo sobre un conjunto de test held-out in-distribution y un conjunto mas amplio especifico de dominio para medir generalizacion. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del uso de AutoScientist para la orquestacion del entrenamiento.

## Capacidades

- Generacion de texto especializada en analisis de movimiento y ejercicio fisico.
- Razonamiento aplicado a dominios fitness-sports, medical y sports.
- Soporte de conversacion multi-turno en formato chat (heredado del modelo base).
- Capacidad de codigo limitada (7% del dataset de entrenamiento), no es su foco principal.
- Capacidad multilingue restringida al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning.
- No se documenta vision, audio ni modo thinking.
- Capacidades heredadas del modelo base Qwen3.6-35B-A3B no verificadas en este adaptador.

## Casos de uso

- Analisis de tecnica de ejercicio: el adaptador puede recibir descripciones textuales de movimientos y generar correcciones o recomendaciones de forma, aprovechando el 30% de datos de fitness-sports y el 14% de sports.
- Asistencia en rehabilitacion deportiva: con el 21% de datos medicos, puede apoyar la redaccion de notas o recomendaciones generales sobre movimiento y recuperacion, siempre bajo supervision profesional.
- Generacion de rutinas personalizadas: dado un perfil textual de usuario, el modelo puede proponer planes de ejercicio estructurados en lenguaje natural.
- Educacion y divulgacion deportiva: redaccion de explicaciones sobre biomecanica basica o prevencion de lesiones para publicos no expertos.
- Soporte a entrenadores personales: generacion de resumenes o feedback textual a partir de descripciones de sesiones de entrenamiento.
- Prototipado de asistentes conversacionales de fitness: al ser un adaptador LoRA ligero, permite experimentar con un asistente especializado sin reentrenar el modelo base completo.
- Analisis de literatura cientifica deportiva: con el 10% de datos de science, puede resumir o interpretar estudios relacionados con movimiento y ejercicio.

## Benchmarks y rendimiento

Unica metrica publicada en la model card:

| Dominio | Win rate frente al modelo base |
|---|---|
| general | 33% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 33% en dominio general indica que el adaptador pierde frente al modelo base en la mayoria de comparaciones generales, lo que sugiere una especializacion estrecha con coste en capacidades generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo base es de 35B parametros, por lo que en FP16 requeriria del orden de 70 GB, y en 4-bit (bitsandbytes, segun tags) aproximadamente 18-20 GB, estimacion orientativa no confirmada por el autor.
- GPU recomendadas: para el modelo base en precision completa, A100 80GB o H100; para cuantizacion 4-bit, una RTX 4090 (24 GB) podria ser suficiente de forma ajustada, aunque no esta verificado.
- Cabe en GPU consumer: probablemente en RTX 4090 o RTX 3090 con cuantizacion 4-bit, sin confirmacion oficial.
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card), con posibilidad de fusionar el adaptador mediante `merge_and_unload()`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_exercise_movement_analysis | 35B (base) + LoRA r=32 | no disponible | other | Hugging Face (0 descargas) | Adaptador especializado en fitness/salud |
| Qwen/Qwen3.6-35B-A3B (base) | 35B MoE | no disponible | segun Qwen | Hugging Face | Modelo generalista sin especializar |
| Otros adaptadores LoRA sobre Qwen | variable | variable | variable | Hugging Face | Segun caso de uso; no hay comparativa directa publicada |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El win rate del 33% frente al modelo base en dominio general indica degradacion de capacidades generales tras el ajuste.
- Solo soporta ingles; no se garantiza calidad en castellano ni otros idiomas.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se especifica si permite uso comercial.
- No se documenta el numero de tokens de entrenamiento ni la calidad de las 28.672 filas del dataset.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en el 21% de contenido medico, donde las recomendaciones pueden ser incorrectas o peligrosas.
- No hay validacion clinica ni deportiva independiente; no debe usarse como sustituto de profesionales sanitarios o entrenadores cualificados.
- Sin descargas ni likes: ausencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos, pero el dataset esta sesgado hacia fitness-sports y medical en ingles.
- El repositorio tiene 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar completamente subidos o son de tamano minimo; conviene verificar la integridad antes de usarlo.
- No se documenta soporte de tool calling ni agentes, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sachin1401/adaption_exercise_movement_analysis
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Plataforma Adaption: https://adaptionlabs.ai
- Documentacion de PEFT: https://huggingface.co/docs/peft
