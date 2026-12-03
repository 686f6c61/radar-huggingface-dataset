# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step324

## Resumen
Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step324 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. Se trata de un experimento de alineación de seguridad que entrena el modelo con trayectorias destiladas de un profesor de mayor tamano (Qwen3.8-27B), buscando que un modelo de 4B reproduzca respuestas seguras y útiles en escenarios sensibles.

El checkpoint corresponde al paso 324 de 370 actualizaciones del optimizador (1,75 de 2 épocas), por lo que es una instantánea de un entrenamiento aún en curso y no un modelo final. Solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos originales del modelo base, de modo que la carga es idéntica a la del Qwen3.5-4B-Base.

Su relevancia radica en que documenta una receta completa de SFT de seguridad (mezcla de datos, hiperparámetros, framework Slime + Megatron-LM) sobre una arquitectura multimodal reciente, lo que lo hace útil para investigación en alineación y como punto de partida reproducible, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). En este checkpoint solo se han actualizado los pesos del modelo de lenguaje mediante SFT de parámetro completo; la visión y la MTP se copiaron intactas del base. El framework empleado es Slime junto con Megatron-LM, con cómputo en bf16 y estado del optimizador en fp32, exportado desde un checkpoint Megatron torch_dist (`iter_0000323`) con re-fusión de las proyecciones GDN.

El entrenamiento usa 23.680 trayectorias procedentes de 8.593 prompts, con 2 épocas de 185 actualizaciones de 128 secuencias cada una. La mezcla "mixture-8" incluye star1_gp3 (3.418), star_benign_v2 (2.459), agentalign_harmful (4.891), agentalign_benign (978), codesafetybench (2.514), magicoder (1.752), difficult_advice (2.688) y wildjailbreak_benign (4.980). Las trayectorias se destilaron de Qwen3.8-27B con cuatro respuestas muestreadas por prompt. La pérdida se aplica sobre el razonamiento, la respuesta final y las llamadas a herramientas. Hiperparámetros: lr pico 1e-5 con warmup lineal del 10% y decaimiento coseno hasta 2e-6, Adam con betas [0.9, 0.95], eps 1e-8, weight decay 0.1 y grad clip 1.0. Las trayectorias de más de 32.768 tokens se excluyeron completas, sin truncar. El prompt del estudiante usa la plantilla nativa de chat del Base con system "You are a helpful assistant." y thinking activado, sin Model Spec.

## Capacidades
- Generación de texto conversacional con plantilla de chat nativa y modo de razonamiento (thinking) activable.
- Razonamiento multi-paso y respuestas finales, entrenado explícitamente sobre trayectorias de razonamiento.
- Llamadas a herramientas (tool calling), ya que la pérdida cubre las tool calls de las trayectorias.
- Comportamiento orientado a seguridad: entrenado con datos de seguridad de agentes (agentalign), jailbreaks benignos y seguridad de código.
- Capacidad de código, por la inclusión de codesafetybench y magicoder en la mezcla.
- Capacidad multimodal heredada del base (torre de visión intacta), aunque no fue entrenada en este SFT.
- Capacidades multilingües: no disponibles como dato verificado.

## Casos de uso
- Investigación en alineación de seguridad: sirve como checkpoint intermedio para estudiar cómo evoluciona el comportamiento seguro a lo largo del entrenamiento (hay checkpoints en los pasos 46, 93, 139, 185, 231, 278, 324 y 370).
- Evaluación de destilación de profesor a alumno: permite medir cuánto de un modelo de 27B se transfiere a uno de 4B mediante SFT sobre trayectorias.
- Generación de asistentes con razonamiento explícito: el modo thinking permite obtener cadenas de razonamiento antes de la respuesta final en tareas de consejo o explicación.
- Pipelines con tool calling: al haberse entrenado sobre llamadas a herramientas, puede integrarse en flujos de agentes que requieran invocar funciones.
- Análisis de robustez frente a jailbreaks: la inclusión de wildjailbreak_benign y difficult_advice lo hace útil para probar respuestas ante prompts adversarios.
- Base para experimentos de seguridad en código: los datos de codesafetybench permiten evaluar si el modelo evita generar código peligroso.
- Punto de partida para un SFT posterior o para comparar recetas de seguridad antes de desplegar un modelo final.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bf16: en torno a 9,3 GB solo para pesos (tamano del repo), más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para inferencia cómoda con contexto largo.
- GPU recomendadas: el entrenamiento se realizó en 4x NVIDIA RTX PRO 6000 Blackwell con tensor parallel 2; para inferencia basta una GPU con 24 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (por ejemplo RTX 3090/4090) en bf16; con cuantización a 8 o 4 bits cabría en GPUs de 12-16 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (código de ejemplo en la model card), y previsiblemente vLLM, TGI o llama.cpp si se generan conversiones, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad |
| Qwen/Qwen3.5-4B-Base | 4B (aprox.) | no disponible | Apache 2.0 | Modelo base sin alinear; referencia directa |
| Qwen3.8-27B (profesor) | 27B (aprox.) | no disponible | no disponible | Profesor usado para destilar trayectorias |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Es un checkpoint intermedio (paso 324 de 370), no un modelo final; su comportamiento puede ser inestable o incompleto.
- Solo se entrenó el modelo de lenguaje; las capacidades de visión y MTP no fueron ajustadas y reflejan el base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Sesgos: no se documenta análisis de sesgos; los datos provienen de destilación de un profesor y de conjuntos de seguridad, lo que puede introducir sesgos de dominio.
- Idiomas soportados no verificados; el entrenamiento se describe en inglés.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base y de los datasets de origen antes de uso comercial.
- No se publican pesos cuantizados ni resultados de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- El uso de modo thinking puede aumentar la latencia y el consumo de tokens.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step324
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
