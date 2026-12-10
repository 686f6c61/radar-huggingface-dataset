# open-athena/tinker-qwen3.5-9b-native-opd-step-1-from-sft-400

## Resumen

Tinker-qwen3.5-9b-native-opd-step-1-from-sft-400 es un adaptador LoRA de tipo PEFT publicado por open-athena, un colectivo vinculado a la comunidad Marin. No es un modelo completo, sino un adaptador que debe cargarse sobre el checkpoint base Qwen/Qwen3.5-9B-Base (revision 68c46c4b3498877f3ef123c856ecfde50c39f404). Su proposito es demostrar un unico paso de optimizacion mediante destilacion on-policy (OPD) con reverse-KL sobre tokens elegidos, partiendo del adaptador SFT nativo de Axolotl en el paso 400, no del checkpoint SFT final.

El adaptador se genera con MarinSkyRL, un entorno de entrenamiento por refuerzo, y utiliza como profesor al modelo completo Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a). El estudiante genero cuatro respuestas por cada uno de los 512 prompts de DeepMath, con un maximo de 16.384 tokens nuevos por respuesta. El entrenamiento empleo cuatro GPU de politica con FSDP2, dos H100 para inferencia del estudiante y dos H100 para la del profesor, con una tasa de aprendizaje de 1e-4 y un rango LoRA de 128.

La relevancia de esta publicacion es metodologica: sirve como prueba de concepto de que un solo paso de destilacion on-policy puede mejorar de forma medible el rendimiento en razonamiento matematico. En una evaluacion independiente de 30 preguntas de AIME 2024, el adaptador obtuvo 26/30 aciertos frente a los 19/30 del punto de partida SFT, aunque dos respuestas alcanzaron el limite de longitud, por lo que el autor advierte que no es un resultado de benchmark plenamente comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B-Base); adaptador LoRA de rango 128 |
| Parametros totales | 9B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso hasta 16.384 tokens nuevos por respuesta) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B-Base, un transformer decoder-only de 9.000 millones de parametros. La innovacion no reside en la arquitectura del modelo base, sino en el procedimiento de destilacion: un unico update del optimizador con reverse-KL sobre tokens elegidos, en el que el estudiante muestrea cuatro respuestas por prompt y el profesor puntua token a token. Se usaron 512 prompts de DeepMath y un maximo de 16.384 tokens generados por respuesta, con el mismo tokenizador en profesor y estudiante. El entrenamiento se distribuyo en cuatro GPU de politica con FSDP2 y cuatro H100 adicionales para inferencia (dos para el estudiante, dos para el profesor).

El autor especifica que este trabajo es una demostracion de objetivo de puntuacion, no una reproduccion de la trayectoria de 200 pasos de la receta de Thinking Machines; la receta publicada inicia la OPD tras 3.000 pasos de SFT, mientras que aqui se parte del paso 400. Tampoco se retuvieron los tensores historicos de puntuacion por token del profesor ni los rollouts de entrenamiento del estudiante. Se incluyen hashes SHA-256 de los artefactos y un bundle de reproduccion con las trazas de evaluacion.

## Capacidades

- Generacion de texto y razonamiento matematico, con mejoria demostrada en problemas de competicion (AIME 2024).
- Razonamiento multi-paso orientado a la resolucion de problemas de matematicas (entrenado sobre DeepMath).
- Destilacion on-policy: el adaptador esta optimizado para alinearse con las distribuciones del profesor Qwen3.5-9B en tareas de razonamiento.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion on-policy: el adaptador sirve como referencia reproducible para estudiar el efecto de un unico paso de reverse-KL sobre tokens elegidos, partiendo de un SFT intermedio. Es adecuado porque el autor documenta hiperparametros, hardware y hashes de los artefactos.
- Experimentos de razonamiento matematico: se puede evaluar la mejoria en problemas tipo AIME o DeepMath comparando el adaptador con su punto de partida SFT paso 400, usando el bundle de trazas de evaluacion publicado.
- Reproduccion de recetas de RLHF/destilacion: util para validar pipelines de MarinSkyRL con FSDP2 y configuraciones de inferencia separadas para profesor y estudiante en clusters con H100.
- Fine-tuning incremental sobre Qwen3.5-9B-Base: el adaptador puede servir como inicializacion para continuar el entrenamiento con mas pasos de OPD o SFT, dado su bajo coste de almacenamiento (1,6 GB).
- Benchmarking de metodologias de destilacion: permite comparar la eficacia de un solo paso de OPD frente a recetas de muchas etapas, con un protocolo local de 30 preguntas documentado.
- Docencia y formacion tecnica: ejemplo practico de adaptador PEFT con licencia Apache 2.0 para explicar LoRA, reverse-KL y destilacion on-policy en cursos de IA.

## Benchmarks y rendimiento

| Benchmark | Adaptador OPD paso 1 | Punto de partida SFT paso 400 |
|---|---|---|
| AIME 2024 (30 preguntas, protocolo local) | 26/30 correctas | 19/30 correctas |

Nota del autor: dos respuestas del adaptador alcanzaron el limite de longitud, por lo que el resultado no es plenamente comparable con benchmarks estandar. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargarse sobre un modelo base de 9B, requiere la VRAM del base mas el adaptador LoRA (1,6 GB en disco). En precision completa, un 9B ronda los 18 GB en bf16; en cuantizacion de 4 bits, alrededor de 5-6 GB, aunque estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: el entrenamiento uso H100 (cuatro GPU de politica con FSDP2 y cuatro H100 para inferencia de estudiante y profesor). Para inferencia del adaptador, se puede usar el mismo hardware o GPUs con VRAM suficiente para el base.
- Cabe en GPU de consumo: no confirmado por el autor; dependeria de la cuantizacion del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre el base Qwen3.5-9B-Base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinker-qwen3.5-9b-native-opd-step-1-from-sft-400 | 9B (base) + LoRA r128 | no disponible | 26/30 en AIME 2024 (protocolo local) | apache-2.0 | Hugging Face, 9 descargas |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| tinker-qwen3.5-9b-native-sft-step-400 | 9B (base) + LoRA | no disponible | 19/30 en AIME 2024 (protocolo local) | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse sobre el checkpoint exacto Qwen/Qwen3.5-9B-Base en la revision 68c46c4b3498877f3ef123c856ecfde50c39f404; usar otra revision puede invalidar el adaptador.
- El resultado de AIME 2024 no es plenamente comparable: dos respuestas alcanzaron el limite de longitud y el protocolo es local (30 preguntas), no el estandar oficial.
- No es una reproduccion de la receta de Thinking Machines: parte del paso 400 de SFT en lugar de los 3.000 pasos de la receta publicada, y no se retuvieron tensores de puntuacion ni rollouts.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de razonamiento matematico, es esperable en dominios fuera de su entrenamiento, pero no hay datos.
- Limitaciones de contexto o idioma: no disponible; el autor no documenta la ventana de contexto del base ni los idiomas soportados.
- Uso comercial: la licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B-Base, cuya licencia no se detalla en la informacion proporcionada.
- Madurez: solo 9 descargas y 0 likes; es un artefacto de investigacion, no un modelo listo para produccion.
- El autor declara que es una demostracion de objetivo de puntuacion, no un resultado de benchmark plenamente validado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/open-athena/tinker-qwen3.5-9b-native-opd-step-1-from-sft-400
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Profesor: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador SFT paso 400 de partida: https://huggingface.co/open-athena/tinker-qwen3.5-9b-native-sft-step-400
- Bundle de evaluacion: https://huggingface.co/datasets/open-athena/tinker-qwen3.5-9b-native-eval-traces
- Receta de destilacion de Thinking Machines: https://tinker-docs.thinkingmachines.ai/cookbook/recipes/distillation/
