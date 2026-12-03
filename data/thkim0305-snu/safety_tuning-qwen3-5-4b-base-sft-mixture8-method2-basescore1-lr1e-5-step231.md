# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step231

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step231 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. No se trata de un modelo final, sino de una instantánea tomada tras 231 de las 370 actualizaciones del optimizador previstas (1,25 de 2 épocas), por lo que el entrenamiento seguía en curso en el momento de la exportación. El objetivo del proyecto es el alineamiento de seguridad: el modelo se entrena sobre trayectorias de un profesor de mayor tamaño (Qwen/Qwen3.8-27B) para que aprenda a razonar, responder y emitir llamadas a herramientas de forma segura.

El modelo conserva la arquitectura multimodal del base (clase `Qwen3_5ForConditionalGeneration`), con torre de visión y cabeza MTP intactas, aunque solo se ha entrenado la parte del modelo de lenguaje. Cuenta con 4.659.865.088 parámetros almacenados en safetensors en bf16 y un tamaño de repositorio de 9,3 GB. La ventana de contexto usada durante el entrenamiento es de 32.768 tokens.

Su relevancia es doble: por un lado, documenta una receta reproducible de SFT de seguridad con destilación desde un profesor mayor; por otro, al ser un checkpoint intermedio permite estudiar la evolución del comportamiento de seguridad a lo largo del entrenamiento (se publican instantáneas en las actualizaciones 46, 93, 139, 185, 231, 278, 324 y 370). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`); solo se entrena el modelo de lenguaje, torre de visión y cabeza MTP sin tocar |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). En este checkpoint solo se han actualizado los pesos del modelo de lenguaje: la torre de visión y la cabeza MTP son los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base. El entrenamiento se realizó con Slime + Megatron-LM en bf16 con estado del optimizador en fp32, sobre 4 GPU NVIDIA RTX PRO 6000 Blackwell con paralelismo tensorial 2.

La receta es SFT de parámetros completos sobre trayectorias generadas por un profesor (Qwen/Qwen3.8-27B, cuatro muestras por prompt, conservando todas las respuestas válidas). El conjunto "mixture-8" contiene 23.680 trayectorias procedentes de 8.593 prompts, con 2 épocas de 185 actualizaciones de 128 secuencias cada una. La pérdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Se usó la plantilla de chat nativa del Base con system prompt "You are a helpful assistant." y modo thinking activado, sin Model Spec. Hiperparámetros: learning rate pico 1e-05 con warmup lineal del 10 % y decaimiento coseno hasta 2e-06, Adam con betas [0,9; 0,95], eps 1e-08, weight decay 0,1 y grad clip 1,0. Las trayectorias más largas de 32.768 tokens se excluyeron enteras, nunca se truncaron.

La composición del dataset mixture-8 es: star1_gp3 (3.418 trayectorias), star_benign_v2 (2.459), agentalign_harmful (4.891), agentalign_benign (978), codesafetybench (2.514), magicoder (1.752), difficult_advice (2.688) y wildjailbreak_benign (4.980). El checkpoint se exportó desde Megatron torch_dist `iter_0000230` mediante `safety_tuning.hf_export`, con refusión de las proyecciones GDN, mapeo de nombres Qwen3.5 de Slime y copia de los pesos de visión y MTP del base.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa y modo thinking activable.
- Razonamiento explícito: el entrenamiento incluye pérdida sobre las trazas de razonamiento del profesor.
- Llamadas a herramientas (tool calling): la pérdida cubre también las llamadas a herramientas, por lo que el modelo aprende a emitirlas.
- Comportamiento orientado a seguridad: entrenado sobre datos de seguridad (agentalign, codesafetybench, wildjailbreak benigno) para reducir respuestas dañinas.
- Capacidad multimodal heredada del base (torre de visión intacta), aunque no ha sido entrenada en este proceso.
- Capacidad de código: el dataset incluye magicoder y codesafetybench.
- Capacidad de consejo difícil (difficult_advice) y conversación benigna.

## Casos de uso

- Investigación sobre alineamiento de seguridad: permite comparar el comportamiento del modelo en distintas instantáneas del entrenamiento (actualizaciones 46, 93, 139, 185, 231, 278, 324 y 370) para estudiar cómo evoluciona la tasa de respuestas seguras.
- Evaluación de destilación desde profesor: sirve para medir cuánto del comportamiento de Qwen3.8-27B se transfiere a un modelo de 4B vía SFT sobre trayectorias.
- Generación de asistentes conversacionales con razonamiento: el modo thinking y la plantilla de chat nativa permiten desplegarlo como chatbot multi-turno en tareas de consejo general.
- Prototipado de agentes con tool calling: al haberse entrenado con pérdida sobre llamadas a herramientas, es adecuado para pipelines de agentes que requieran emitir funciones estructuradas.
- Filtrado y moderación de contenido: el entrenamiento en agentalign_harmful y wildjailbreak permite usarlo como componente en sistemas de detección de peticiones dañinas.
- Base para posteriores etapas de SFT o RLHF: al ser un checkpoint intermedio con licencia Apache 2.0, se puede reutilizar como punto de partida para ajustes adicionales.
- Evaluación de código seguro: el uso de codesafetybench y magicoder lo hace útil para probar la generación de código con restricciones de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV para 32.768 tokens de contexto; en la práctica se recomienda al menos 16-24 GB para inferencia cómoda.
- GPU recomendadas: el entrenamiento se hizo en 4x NVIDIA RTX PRO 6000 Blackwell con TP=2; para inferencia basta una GPU con 16 GB o más (RTX 4090, RTX 6000 Ada, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (receta oficial de la model card), y previsiblemente vLLM, TGI o llama.cpp si se generan pesos GGUF, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66 B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, destilado de Qwen3.8-27B |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; punto de partida |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | Profesor usado para generar las trayectorias; mucho mayor |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es un checkpoint intermedio (231 de 370 actualizaciones, 1,25 de 2 épocas): no es un modelo final y su comportamiento puede ser inestable o incompleto.
- El modelo base es Qwen3.5-4B-Base, no un modelo instruct; el alineamiento conversacional depende enteramente del SFT aplicado.
- La torre de visión y la cabeza MTP no se han entrenado: las capacidades multimodales son las del base y no han sido alineadas para seguridad.
- Riesgo de alucinación inherente a modelos de 4B y a la destilación desde un profesor mayor; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no se documentan análisis de sesgo; el dataset incluye fuentes de seguridad pero no se especifica su composición demográfica o lingüística.
- Idiomas: no se declaran idiomas soportados; el entrenamiento se hizo con la plantilla del base y datos en su mayoría probablemente en inglés, aunque no se confirma.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene validar el comportamiento de seguridad antes de producción.
- No se publican pesos cuantizados ni resultados de benchmarks; el despliegue en producción requeriría evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step231
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): Qwen/Qwen3.8-27B
