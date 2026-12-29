# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step780

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step780 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino por aprendizaje por refuerzo (GRPO en línea) del modelo base Qwen/Qwen3.5-4B-Base, orientado a alinear el comportamiento de seguridad del modelo en conversaciones con uso de herramientas y en peticiones benignas de agentes.

El entrenamiento emplea una mezcla de 17.456 prompts de seguridad (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil) a la que se añaden 2.000 prompts benignos de llamada a herramientas del conjunto AgentAlign. La recompensa la otorga un juez Qwen3.8-27B con un prompt de evaluación H-Gen y Model Spec v2, que puntúa de 0 a 4 y asigna recompensa 1 si la nota es 3 o 4.

El checkpoint corresponde a la actualización 780 de 1.091 del proceso de entrenamiento (iteración Megatron 779) y es un punto intermedio, no un modelo final. Por su naturaleza de investigación y por su ajuste específico de seguridad, es relevante para quienes estudian alineación con RL, seguridad en agentes con tool calling y evaluación automática mediante modelos juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; familia Qwen) |
| Parametros totales | no disponible (el ID indica 4B; el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y aplica GRPO en línea con el framework slime sobre Megatron. La configuración de entrenamiento indicada en la model card es: tasa de aprendizaje 1e-6, coeficiente KL de 0,001, 16 prompts por actualización con 8 muestras por prompt, rollouts de 32.768 tokens (un rollout truncado al alcanzar el límite recibe recompensa 0) y semilla 42.

La señal de recompensa proviene de un juez Qwen3.8-27B que utiliza el prompt de evaluación H-Gen con Model Spec v2, con escala de notas 0 a 4 y recompensa binaria (1 si la nota es 3 o 4). La mezcla de prompts combina seguridad general (relleno de huecos y valores como conocimiento), peticiones benignas y consejo difícil, además de 2.000 prompts de llamada a herramientas benignos de AgentAlign. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detalla la arquitectura interna del modelo base ni el número de tokens de preentrenamiento.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B.
- Ajuste específico de seguridad para reducir respuestas dañinas y mejorar el manejo de peticiones benignas y de consejo difícil.
- Soporte de llamada a herramientas (tool calling), reforzado mediante los 2.000 prompts benignos de AgentAlign incluidos en la mezcla.
- Capacidad de razonamiento con rollouts largos (hasta 32.768 tokens durante el entrenamiento).
- Capacidades multilingües: no disponibles (los idiomas no se especifican en la model card).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación en alineación con RL: el checkpoint sirve como punto de estudio para analizar cómo evoluciona la seguridad de un modelo de 4B bajo GRPO con recompensa de juez LLM a lo largo de 780 actualizaciones.
- Evaluación de seguridad con modelos juez: útil para reproducir o comparar el esquema de recompensa H-Gen con Model Spec v2 y estudiar su efecto en el comportamiento del modelo.
- Desarrollo de agentes con tool calling: el ajuste con prompts benignos de AgentAlign lo hace adecuado para prototipos de agentes que deben invocar herramientas sin disparar rechazos excesivos en tareas legítimas.
- Sistemas de consejo y atención al usuario: la inclusión de 3.182 prompts de consejo difícil permite probar respuestas ante consultas sensibles o ambiguas en entornos controlados.
- Análisis de equilibrio entre seguridad y utilidad: el conjunto mixto (dañino, benigno y difícil) permite medir tasas de rechazo falso positivo frente a respuestas inseguras.
- Base para experimentos de continuación del entrenamiento: al ser la actualización 780 de 1.091, puede usarse como punto de partida para estudiar la dinámica de la curva de recompensa o para comparar checkpoints intermedios.
- Evaluación de jueces LLM: el modelo puede servir como sujeto de prueba para validar la fiabilidad de jueces automáticos de seguridad en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 9,3 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp16), pero no se confirma el formato ni el número exacto de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; con un modelo de la familia 4B en bf16 cabría previsiblemente en GPUs de consumo con 16-24 GB, pero es una estimación no verificada.
- Opciones de despliegue: no disponibles en la model card; al ser pesos safetensors de un modelo Qwen, serían aplicables las herramientas habituales de la familia (vLLM, TGI, llama.cpp tras conversión), sin confirmación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información suficiente para comparar este checkpoint con alternativas concretas. Como referencia estructural, el modelo base es Qwen/Qwen3.5-4B-Base, con licencia apache-2.0; no se dispone de comparativas publicadas frente a otros checkpoints de seguridad de tamaño similar.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio (actualización 780 de 1.091): no es un modelo final y su comportamiento puede no estar estabilizado.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en tareas de seguridad y utilidad es desconocido.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados; el ajuste con un juez LLM puede heredar los sesgos del juez Qwen3.8-27B y del Model Spec v2.
- Idiomas soportados no especificados; el comportamiento multilingüe no está garantizado.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas en la model card.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0 durante el entrenamiento, lo que puede sesgar el comportamiento en contextos muy largos.
- No se especifican requisitos de hardware ni formatos de cuantización; la cuantización del checkpoint no está validada por el autor.
- El pipeline de la ficha de Hugging Face figura como no disponible, por lo que la integración directa con pipelines automáticos no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step780
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
