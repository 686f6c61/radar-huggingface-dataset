# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step422

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step422 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo se entrena con trayectorias destiladas de un profesor de mayor tamano (Qwen/Qwen3.8-27B) sobre un conjunto de datos orientado a seguridad denominado "mixture-8". Se trata de una instantanea del entrenamiento en el paso 422 de 964 actualizaciones del optimizador (0,876 de 2 epocas), por lo que no es un modelo final.

El objetivo del proyecto es el alineamiento de seguridad: ensenar al modelo a razonar sobre peticiones benignas y potencialmente daninas, manteniendo la capacidad de generar respuestas utiles y seguras. La arquitectura subyacente es la del modelo base Qwen3.5-4B, un transformer multimodal (image-text-to-text) con torre de vision y cabeza MTP, aunque en este checkpoint solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos originales intactos.

Con 4.659.865.088 parametros y un contexto de entrenamiento de 32.768 tokens, este checkpoint resulta relevante para investigadores que estudian la dinamica del alineamiento de seguridad en modelos de ~4B, la destilacion de trayectorias desde profesores mayores y el efecto de las distintas mezclas de datos de seguridad. Su licencia Apache 2.0 facilita su uso experimental y su integracion en pipelines de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (torre de vision + cabeza MTP + modelo de lenguaje); solo se entrena el LM |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot 1001bb4d826a) y se ajusta mediante SFT de parametros completos sobre trayectorias generadas por el profesor Qwen/Qwen3.8-27B (snapshot 1d4bf0f2ff60), con cuatro respuestas muestreadas por prompt y conservando todas las respuestas validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. El prompt del estudiante usa la plantilla nativa de chat del modelo Base, con system "You are a helpful assistant.", thinking activado y sin Model Spec.

El entrenamiento se realizo con el framework Slime + Megatron-LM, computo en bf16 con estado del optimizador en fp32, en 4x H100 80GB. Se usaron 61.625 trayectorias provenientes de 15.454 prompts, con 2 epocas x 482 actualizaciones de 128 secuencias. La tasa de aprendizaje tiene un pico de 1e-05, calentamiento lineal del 10 %, decaimiento coseno hasta 2e-06, Adam con betas [0,9, 0,95], eps 1e-08, weight decay 0,1 y grad clip 1,0. Las trayectorias mas largas de 32.768 tokens se excluyeron por completo, nunca se truncaron. La mezcla de datos "mixture-8" incluye fuentes como star1_gp3 (3.998 trayectorias), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El checkpoint se exporto desde el iter_0000421 de Megatron torch_dist, refusionando las proyecciones GDN y copiando los pesos de vision/MTP del base.

## Capacidades

- Generacion de texto conversacional y razonamiento con thinking activado (modo de razonamiento explicito).
- Generacion de codigo y tareas de programacion, con datos de magicoder y codesafetybench en el entrenamiento.
- Llamadas a herramientas (tool calling / function calling): la perdida se calcula sobre las llamadas a herramientas, por lo que el modelo esta entrenado para emitirlas.
- Razonamiento multi-paso y agentes: las trayectorias del profesor incluyen razonamiento encadenado.
- Capacidades de seguridad: entrenado para responder de forma segura a peticiones daninas y benignas (gapfill_harmful, wildjailbreak_benign, values_as_knowledge).
- Capacidades multimodales heredadas del base (image-text-to-text), aunque la torre de vision no se ha entrenado en este checkpoint.
- Capacidades multilingues: no disponible (no se documentan idiomas).

## Casos de uso

- Evaluacion de alineamiento de seguridad: usar el checkpoint para medir como evoluciona la tasa de rechazo y la utilidad a lo largo de los pasos de entrenamiento (60, 121, 181... 964), comparando checkpoints intermedios.
- Investigacion sobre destilacion de trayectorias: analizar como un modelo de 4B aprende el estilo de razonamiento de un profesor de 27B en tareas de seguridad y codigo.
- Generacion de codigo seguro: el modelo puede generar codigo y ser evaluado en benchmarks de seguridad de codigo (codesafetybench) para detectar vulnerabilidades.
- Clasificacion y filtrado de contenido: usar el modelo para etiquetar peticiones como benignas o daninas en pipelines de moderacion, gracias a su entrenamiento en gapfill_harmful y wildjailbreak_benign.
- Agentes con tool calling: integrar el modelo en flujos de agente que requieran llamadas a funciones, aprovechando que la perdida cubre las llamadas a herramientas.
- Estudio de la dinamica de SFT: comparar checkpoints intermedios para entender el olvido catastrofico y la estabilidad del entrenamiento en modelos de ~4B.
- Baseline para experimentos de RLHF/DPO: usar este checkpoint SFT como punto de partida para etapas posteriores de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 9,3 GB (4.659.865.088 parametros x 2 bytes); el repo completo pesa 9,3 GB. Con cuantizacion a 8 bits se reduciria a ~4,7 GB y a 4 bits a ~2,3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80GB; para inferencia basta una GPU con al menos 12-16 GB de VRAM en bf16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) en bf16; en GPUs de 8 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (libreria indicada), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no documentado). El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, destilado de Qwen3.8-27B |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; punto de partida |
| Qwen/Qwen3.8-27B | ~27B | no disponible | no disponible | Profesor usado para generar las trayectorias; mayor capacidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 422 de 964, 0,876 de 2 epocas): el entrenamiento sigue en curso y el modelo no esta finalizado; su calidad puede ser inferior a la de un checkpoint final.
- Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos del base, por lo que las capacidades multimodales no estan ajustadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del profesor.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se realizo con la plantilla de chat nativa, presumiblemente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen3.5-4B y del profesor.
- El modelo esta orientado a seguridad pero no garantiza respuestas seguras en todos los casos; requiere evaluacion adicional antes de produccion.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step422
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): Qwen/Qwen3.8-27B (snapshot 1d4bf0f2ff60)
- Framework Slime: no disponible
- Megatron-LM: no disponible
