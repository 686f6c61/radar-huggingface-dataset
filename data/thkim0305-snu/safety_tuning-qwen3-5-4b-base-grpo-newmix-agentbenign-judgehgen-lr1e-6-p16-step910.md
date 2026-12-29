# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step910

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step910 es un checkpoint de investigación publicado por thkim0305-SNU y derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) mediante aprendizaje por refuerzo con GRPO en línea. El ajuste busca alinear el modelo hacia la seguridad y el razonamiento mediante un juez externo (Qwen3.8-27B) que evalúa las respuestas con un prompt de juicio H-Gen bajo Model Spec v2, asignando una nota de 0 a 4 y una recompensa de 1 únicamente cuando la nota es 3 o 4.

El entrenamiento emplea una mezcla de 17.456 prompts nuevos de seguridad (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil) a la que se añaden 2.000 prompts de tool calling del conjunto AgentAlign-benign. El checkpoint corresponde a la actualización 910 (iteración 909 de Megatron) de un total de 1091, obtenido con lr 1e-6, KL 0.001, 16 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (los rollouts truncados en el límite reciben recompensa 0) y semilla 42 sobre la pila slime/Megatron.

Su relevancia es acotada: se trata de un artefacto de investigación intermedio (910 de 1091 pasos) sin descargas ni valoraciones, orientado a estudiar si el ajuste GRPO con juez LLM mejora la seguridad sin degradar la capacidad de uso de herramientas en prompts benignos. No es una versión final de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B-Base; familia Qwen3.5, detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 4B (denominación del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card (los rollouts de entrenamiento usan hasta 32.768 tokens, lo que no equivale necesariamente al contexto nativo) |
| Tipos de cuantizacion | No disponible (se publican pesos safetensors sin cuantización declarada) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de 4.000 millones de parámetros. Sobre él se ejecuta un ajuste con GRPO en línea (Group Relative Policy Optimization) en la pila de entrenamiento slime + Megatron. En cada actualización se muestrean 16 prompts con 8 muestras de razonamiento por prompt; las trayectorias se generan hasta un máximo de 32.768 tokens y toda trayectoria que alcanza el límite recibe recompensa 0, lo que penaliza explícitamente los rollouts que no terminan.

La señal de recompensa proviene de un juez Qwen3.8-27B que aplica un prompt de juicio H-Gen con Model Spec v2, otorgando una calificación de 0 a 4 y devolviendo recompensa 1 si la nota es 3 o 4 y 0 en cualquier otro caso. Los datos de entrenamiento son 17.456 prompts de seguridad (mezcla "gap-fill" y "values-as-knowledge"): 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, más 2.000 prompts de tool calling del conjunto AgentAlign-benign. Hiperparámetros: lr 1e-6, coeficiente KL 0.001, semilla 42; el checkpoint registrado es la actualización 910 de 1091. Los tensores ajenos al modelo de texto entrenado se copian del modelo base, por lo que las cabezas y tensores no entrenados no han sido ajustados.

## Capacidades

- Generacion de texto y razonamiento en modo de cadena de pensamiento, heredado del modelo base Qwen3.5 y potenciado por el ajuste GRPO sobre prompts de razonamiento y seguridad.
- Seguridad y moderación: el ajuste está orientado a mejorar el comportamiento ante prompts dañinos y "consejo difícil" según la especificación Model Spec v2 del juez.
- Tool calling / function calling: se incorporan explícitamente 2.000 prompts benignos de tool calling (AgentAlign-benign), por lo que se ha entrenado de forma deliberada para no degradar el uso de herramientas al recibir señales de seguridad.
- Manejo de prompts benignos: la mezcla incluye 7.533 prompts benignos para contrarrestar el exceso de rechazo que suele producir un ajuste de seguridad agresivo.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales: las etiquetas think no se mencionan; no hay constancia de visión, audio ni modalidades adicionales en la información proporcionada.

## Casos de uso

- Evaluación diferencial de políticas de seguridad: el checkpoint (paso 910 de 1091) permite compararlo con el modelo base y con checkpoints intermedios para medir el efecto de GRPO sobre la tasa de rechazo, útil en investigación sobre alineación.
- Clasificación y filtrado de prompts adversariales: dado que fue entrenado contra prompts dañinos con juez H-Gen, puede utilizarse en estudios para medir la tasa de respuesta segura en conjuntos de evaluación de jailbreaks.
- Asistentes con uso de herramientas en entornos controlados: los 2.000 prompts AgentAlign-benign añaden experiencia con invocaciones benignas, por lo que sirve para probar que las políticas de seguridad no bloquean tool calling legítimo en pipelines prototipo.
- Distillación o incremental alineación: al ser un checkpoint intermedio con pesos safetensors de 9,3 GB, puede actuar como inicializador de experimentos posteriores de RLHF/GRPO o como referencia del estado de la política en el paso 910.
- Investigación en recompensas basadas en juez LLM: reproduce la configuración exacta (juez Qwen3.8-27B, H-Gen, Model Spec v2, recompensa binaria 3/4) y permite analizar sensibilidad a lr, KL y longitud de rollout.
- Análisis de truncamiento de rollouts: el diseño que asigna recompensa 0 a los rollouts de 32.768 tokens permite estudiar cómo el límite de generación afecta al comportamiento en prompts de consejo difícil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, tasa de rechazo, tasa de jailbreak ni comparaciones numéricas con el modelo base u otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio es de 9,3 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Coste de generación: los rollouts de entrenamiento alcanzan 32.768 tokens por muestra, lo que implica secuencias largas y memoria KV elevada si se reproduce el protocolo con fines de evaluación.
- Opciones de despliegue: no disponibles; al publicarse en safetensors, sería esperable el uso de frameworks compatibles con la arquitectura Qwen3.5 (vLLM, TGI o llama.cpp tras conversión), pero no se confirma ningún soporte en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica checkpoints alternativos de seguridad sobre Qwen3.5-4B ni publica cifras de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación incompleto: corresponde al paso 910 de 1091, por lo que no es una versión final y podría presentar comportamiento no consolidado.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte explícitamente de que no se debe inferir el tamaño de los pesos ni la VRAM necesaria a partir del recuento de parámetros.
- Sesgos y alucinación: no disponibles en la información proporcionada; el ajuste con juez LLM puede heredar los sesgos del juez Qwen3.8-27B y de Model Spec v2, así como sobreoptimar el criterio de nota ≥3.
- Longitud de contexto: no declarada en la model card; aunque se entrenó con rollouts de hasta 32.768 tokens, no se confirma el contexto nativo del modelo base.
- Idiomas: no disponibles; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de falso rechazo: aunque la mezcla incluye 7.533 prompts benignos y 2.000 de tool calling, un ajuste de seguridad guiado por recompensa binaria puede producir rechazos excesivos en casos límite.
- Tensores no entrenados: los tensores fuera del modelo de texto se copian del modelo base, lo que puede crear inconsistencias entre componentes ajustados y no ajustados.
- Licencia: apache-2.0, sin restricciones adicionales declaradas, pero al ser un checkpoint derivado conviene revisar también las condiciones de Qwen/Qwen3.5-4B-Base.
- Uso en producción: sin descargas ni valoraciones, ni benchmarks, no se recomienda su despliegue en producción sin una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step910
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
