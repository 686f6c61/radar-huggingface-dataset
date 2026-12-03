# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step278

## Resumen
Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step278 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU. El modelo está especializado en alineamiento de seguridad: se entrena sobre trayectorias destiladas de un profesor mayor (Qwen3.8-27B) que cubren razonamiento, respuesta final y llamadas a herramientas, con pérdida aplicada a las tres partes. No es un modelo final: corresponde a la actualización de optimizador 278 de 370 (1,5 de 2 épocas), por lo que su entrenamiento seguía en curso en el momento de la exportación.

Arquitectura multimodal de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con 4.659.865.088 parámetros totales en bf16 y una ventana de contexto de 32.768 tokens durante el entrenamiento. Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos base sin tocar, de modo que el checkpoint se carga exactamente igual que el modelo original.

Su relevancia es doble: por un lado, es un ejemplo reproducible de receta de safety tuning a escala 4B con destilación desde un profesor de 27B; por otro, al ser un snapshot intermedio con checkpoints en múltiples pasos (46, 93, 139, 185, 231, 278, 324, 370), permite estudiar la evolución del alineamiento de seguridad a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), torre de visión y cabeza MTP del modelo base |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, compatible con transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). El ajuste se realizó con Slime + Megatron-LM en bf16 con estado del optimizador en fp32, usando paralelismo tensorial 2 sobre 4 GPU NVIDIA RTX PRO 6000 Blackwell. Se trata de un SFT de parámetros completos sobre trayectorias del profesor Qwen3.8-27B (snapshot `1d4bf0f2ff60`), con cuatro respuestas muestreadas por prompt y conservando todas las válidas.

El conjunto de datos "mixture-8" contiene 23.680 trayectorias procedentes de 8.593 prompts, con dos épocas y 185 actualizaciones de 128 secuencias por época. La composición incluye star1_gp3 (3.418), star_benign_v2 (2.459), agentalign_harmful (4.891), agentalign_benign (978), codesafetybench (2.514), magicoder (1.752), difficult_advice (2.688) y wildjailbreak_benign (4.980). Hiperparámetros: learning rate 1e-5 con warmup lineal del 10 % y decaimiento coseno hasta 2e-6, Adam con betas [0.9, 0.95], eps 1e-8, weight decay 0.1 y grad clip 1.0. Las trayectorias que superaban los 32.768 tokens se excluyeron completas, nunca se truncaron. La pérdida se aplica sobre el razonamiento, la respuesta final y las llamadas a herramientas. El prompt del estudiante usa la plantilla nativa de chat de Base con system "You are a helpful assistant." y modo thinking activado, sin Model Spec.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat nativa.
- Razonamiento con modo thinking (etiquetas think) activable mediante `enable_thinking=True`.
- Llamadas a herramientas (tool calling / function calling), ya que la pérdida de entrenamiento cubre explícitamente las tool calls.
- Comportamiento agéntico y razonamiento multi-paso, derivado de los conjuntos agentalign_harmful y agentalign_benign.
- Generación de código, con datos de codesafetybench y magicoder en el entrenamiento.
- Capacidad de entrada image-text-to-text heredada de la arquitectura base (torre de visión intacta, aunque no fue entrenada en este SFT).
- Alineamiento de seguridad: rechazo de peticiones dañinas y manejo de jailbreaks benignos (wildjailbreak_benign).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre safety tuning: el checkpoint intermedio (paso 278 de 370) permite comparar la evolución del comportamiento seguro frente a checkpoints anteriores (46, 93, 139, 185, 231) y posteriores, aislando el efecto de cada fase del entrenamiento.
- Filtrado y moderación de contenido en pipelines: el modelo puede clasificar y reformular respuestas ante prompts dañinos, aprovechando los datos agentalign_harmful y difficult_advice del entrenamiento.
- Agentes conversacionales con tool calling: al haberse entrenado con pérdida sobre llamadas a herramientas, es adecuado para prototipos de asistentes que invocan APIs en flujos multi-paso.
- Evaluación de robustez frente a jailbreaks: los datos wildjailbreak_benign permiten probar cómo responde el modelo a intentos de evasión de seguridad manteniendo utilidad en peticiones legítimas.
- Generación de código asistida con sesgo de seguridad: útil en entornos donde se requiere que el modelo señale prácticas inseguras en el código generado (codesafetybench), con contexto de hasta 32.768 tokens.
- Destilación y reproducción de recetas: la model card documenta framework (Slime + Megatron-LM), hiperparámetros y procedencia, lo que facilita replicar el pipeline con otros modelos base.
- Base para fine-tuning posterior: al cargarse exactamente como Qwen3.5-4B-Base, puede servir como punto de partida para SFT específico de dominio conservando el alineamiento de seguridad adquirido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos (el tamaño del repo es de 9,3 GB), más overhead de activaciones y caché KV; en la práctica, entre 12 y 16 GB para inferencia con contexto moderado.
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB (estimación, no verificada en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX PRO 6000 Blackwell para entrenamiento e inferencia a contexto completo; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización, en GPUs de 12-16 GB.
- Opciones de despliegue: transformers (receta oficial en la model card), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput: no disponibles. El entrenamiento se realizó con tensor parallel 2 sobre 4 GPU RTX PRO 6000 Blackwell, lo que da una idea del coste de cómputo del SFT, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio de SFT de seguridad, profesor Qwen3.8-27B |
| Qwen/Qwen3.5-4B-Base | 4,66B (no confirmado en la informacion) | no disponible | Apache 2.0 | Modelo base sin alineamiento de seguridad específico |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | Profesor usado para destilar las trayectorias; tamaño muy superior |
| Alternativas de safety tuning a escala 4B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- Es un checkpoint intermedio (paso 278 de 370, 1,5 de 2 épocas): no debe tratarse como modelo final ni desplegarse en producción sin evaluación adicional.
- Al estar entrenado solo el modelo de lenguaje, la torre de visión conserva los pesos base y no ha recibido alineamiento de seguridad; el comportamiento multimodal seguro no está garantizado.
- Riesgo de alucinación inherente a un modelo de 4,66B, especialmente en razonamiento multi-paso y tool calling.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe equivalente al del modelo base.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; el dataset incluye fuentes de seguridad y código, pero no se detalla su composición demográfica o cultural.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo base Qwen3.5 tiene su propia licencia enlazada; conviene revisar ambas.
- El modo thinking está activado por defecto en la receta de uso; desactivarlo puede degradar el rendimiento en tareas que requieren razonamiento.
- No se publican benchmarks ni evaluaciones de seguridad cuantitativas, por lo que el grado real de alineamiento es desconocido.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-method2-basescore1-lr1e-5-step278
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referenciado en la model card): Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
