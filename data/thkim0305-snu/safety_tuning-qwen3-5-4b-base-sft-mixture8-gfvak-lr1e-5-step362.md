# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step362

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step362 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado sobre un conjunto de datos de seguridad ("mixture-8") destilado a partir de un profesor de mayor tamano (Qwen/Qwen3.8-27B), con el objetivo de alinear el comportamiento del modelo en materia de seguridad sin sacrificar capacidades de razonamiento y codigo.

Se trata de una instantanea parcial: el entrenamiento se detuvo en la actualizacion 362 de 964 (0,751 de 2 epocas), por lo que no es un modelo final. Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos originales del modelo base, de modo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base.

El modelo tiene 4.659.865.088 parametros y se distribuye en formato safetensors (bf16) bajo licencia Apache 2.0. Es relevante para investigadores que estudien tecnicas de safety tuning, destilacion de trayectorias y recetas de SFT con Megatron-LM y Slime, aunque su naturaleza de snapshot intermedio limita su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se ha ajustado el modelo de lenguaje mediante SFT de parametros completos; la torre de vision y la cabeza MTP conservan los pesos originales del base. El entrenamiento se realizo con el framework Slime junto a Megatron-LM, con computo en bf16 y estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB.

La receta de entrenamiento emplea 61.625 trayectorias procedentes de 15.454 prompts, con 2 epocas y 482 actualizaciones de 128 secuencias cada una. La tasa de aprendizaje tiene un pico de 1e-05, calentamiento lineal del 10 % y decaimiento coseno hasta 2e-06, con Adam (betas 0,9 y 0,95, eps 1e-08), weight decay de 0,1 y recorte de gradiente de 1,0. El contexto de entrenamiento es de 32.768 tokens y las trayectorias mas largas se excluyeron completas, nunca se truncaron. Los datos (mixture-8) se destilaron de Qwen/Qwen3.8-27B generando cuatro respuestas muestreadas por prompt y conservando todas las validas; la perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. El conjunto combina fuentes como star41k_new, gapfill_harmful, wildjailbreak_benign, difficult_advice, codesafetybench, magicoder, star_benign_v2, star1_gp3, gapfill_benign y values_as_knowledge.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa y modo de razonamiento activable mediante etiquetas think.
- Razonamiento multi-paso y cadenas de pensamiento entrenadas sobre trayectorias del profesor.
- Generacion de codigo, con datos de magicoder y codesafetybench en el conjunto de entrenamiento.
- Soporte de tool calling y function calling (la perdida cubre las llamadas a herramientas).
- Capacidades multimodales heredadas del base (torre de vision sin ajustar), con pipeline image-text-to-text.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas y manejo de prompt adversarios (wildjailbreak, gapfill_harmful).
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Investigacion en safety tuning: sirve como punto de partida o referencia para estudiar el efecto del SFT sobre la seguridad en modelos de 4B, comparando con checkpoints posteriores del mismo run.
- Evaluacion de destilacion de trayectorias: permite analizar como un profesor de 27B transfiere razonamiento y llamadas a herramientas a un alumno de 4B.
- Clasificacion y filtrado de contenido sensible: el ajuste sobre wildjailbreak y gapfill_harmful lo hace util para experimentar con deteccion de peticiones daninas en pipelines de moderacion.
- Generacion de codigo asistida con controles de seguridad: gracias a los datos de codesafetybench y magicoder, adecuado para prototipos que requieran codigo con sesgo hacia practicas seguras.
- Agentes conversacionales con tool calling: el entrenamiento sobre llamadas a herramientas permite probar flujos de agente multi-paso en entornos de investigacion.
- Experimentacion multimodal ligera: al conservar la torre de vision del base, puede emplearse para tareas image-text-to-text en pruebas controladas, aunque la vision no se haya ajustado.
- Base para comparativas de checkpoints intermedios: util para medir la evolucion de metricas de seguridad a lo largo de las actualizaciones del run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda entre 12 y 16 GB para contexto moderado.
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento o contextos largos; para inferencia basta una GPU con 16-24 GB.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5090) usando bf16 o cuantizacion; en 12 GB requeriria cuantizacion (no se publican pesos cuantizados).
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM y TGI para servir; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, vision sin ajustar |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; referencia directa |
| Qwen/Qwen3.8-27B (profesor) | no disponible | no disponible | no disponible | Profesor usado para destilar trayectorias; mayor tamano |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 362 de 964), no un modelo final; su comportamiento puede ser inestable o incompleto.
- Solo se ha entrenado el modelo de lenguaje: la torre de vision y la cabeza MTP no estan ajustadas, por lo que las capacidades multimodales no reflejan el ajuste de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no disponible; los sesgos del profesor pueden haberse transferido al alumno via destilacion.
- Idiomas soportados: no disponible; no se garantiza un comportamiento multilingue consistente.
- Licencia Apache 2.0 permite uso comercial, pero al ser un snapshot de investigacion no se recomienda su despliegue en produccion sin validacion adicional.
- El contexto de entrenamiento es de 32.768 tokens; entradas mas largas no estan cubiertas por el entrenamiento.
- El modelo esta pensado para investigacion en seguridad; su uso como filtro de seguridad en produccion requiere evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step362
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referencia): Qwen/Qwen3.8-27B (no se proporciona URL directa en la informacion disponible)
