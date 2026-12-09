# nkpz/Qwen4-BaseRP-0.1-LoRA

## Resumen

Qwen4-BaseRP-0.1-LoRA es un adaptador LoRA de rol (roleplay) desarrollado por el usuario nkpz para el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es convertir el modelo base en una base versátil de roleplay sin recurrir a fine-tuning tradicional con retropropagación, distribuyendo únicamente un adaptador ligero de aproximadamente 36 MB en lugar de checkpoints completos de más de 34 GB. El adaptador se distribuye en formato GGUF y está pensado para cargarse o fusionarse con llama.cpp.

La innovación principal es el método de destilación de prompts en forma cerrada (closed-form prompt distillation): en lugar de entrenar con gradientes, captura activaciones de una pasada "profesor" (con prefijo de condicionamiento y ejemplos multi-turno) y una pasada "estudiante" (sin prefijo), resuelve un problema de mínimos cuadrados regularizado por ridge y descompone el resultado en matrices LoRA estándar. El adaptador se pliega algebraicamente en las proyecciones lineales de atención y en las capas recurrentes Gated-DeltaNet del modelo base.

El adaptador busca eliminar la rigidez de "voz de asistente", aportar textura sensorial y psicológica en la narración, mantener un ritmo de roleplay limpio sin clichés melodramáticos y preservar la inteligencia base del modelo (razonamiento y lógica no relacionados con roleplay). Los datos disponibles sobre el adaptador son escasos: no hay información sobre licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido con capas de atención y capas recurrentes Gated-DeltaNet (modelo base Qwen4-35B-A3B) |
| Parametros totales | 18.087.936 (adaptador LoRA); el modelo base Qwen4-35B-A3B tiene 35B totales con aproximadamente 3B activos (MoE) |
| Parametros activos | No disponible para el adaptador; el modelo base es MoE con aproximadamente 3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el adaptador se distribuye en GGUF); cuantizaciones específicas no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (LoRA en formato stock compatible con llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen4-35B-A3B, un modelo base con arquitectura híbrida que combina capas de atención con capas recurrentes Gated-DeltaNet (SSM). El LoRA se aplica en las proyecciones `attn_output` de las capas de atención y en las proyecciones `ssm_out` de las capas recurrentes, con rango r = 128. El método no usa retropropagación, optimizadores ni datasets de entrenamiento en GPU: en su lugar, ejecuta dos pasadas forward (profesor con prefijo de condicionamiento y estudiante sin él) sobre 24 prompts de escena de roleplay, captura las activaciones en cada capa objetivo y resuelve un problema de mínimos cuadrados regularizado por ridge (λ = 0.05). La matriz resultante se descompone vía SVD en las matrices A y B del LoRA.

El proceso incluye varias técnicas de refinamiento: ajuste secuencial en bloques de 4 capas (las capas anteriores se activan al recapturar el estudiante para que las posteriores aprendan solo el delta residual), ensamblado de paráfrasis (6 paráfrasis independientes por habilidad, cada una con 2 escenas multi-turno únicas, promediadas mediante compresión QR-SVD exacta a rango 128 reteniendo más del 98% de la energía de Frobenius), sustracción de contraste multi-turno neutro (se destila una línea base neutral de 6 paráfrasis con estructura de 4 mensajes y longitud de tokens idéntica, y se resta su proyección ortogonal con factor 0.45, reduciendo la similitud coseno contra la línea base neutral de +0.42 a +0.06) y limitación espectral por capa con bandas de capas. El razonamiento con etiquetas think permanece activo durante toda la destilación para que el adaptador no aprenda a suprimir ni cerrar prematuramente los bloques de pensamiento.

## Capacidades

- Generación de texto orientada a roleplay con presencia de personaje fundamentada y agencia independiente.
- Narración sensorial y psicológica enriquecida: monólogo interior natural, lenguaje corporal sutil, detalles de apariencia y pausas ambientales pausadas.
- Ritmo de roleplay limpio, evitando clichés melodramáticos y fórmulas repetitivas.
- Alta flexibilidad de formato: por defecto usa narración en cursiva con diálogo hablado, pero obedece instrucciones explícitas de formato (diálogo entrecomillado o sin comillas, pensamientos entre backticks, prosa en tercera persona sin asteriscos, acciones entre corchetes).
- Preservación de la inteligencia base: razonamiento y lógica no relacionados con roleplay se mantienen intactos.
- Mantiene el modo de razonamiento con etiquetas think del modelo base.
- Soporte de conversaciones multi-turno nativas mediante la plantilla de chat del modelo base.

## Casos de uso

- Roleplay conversacional de personajes: el adaptador permite mantener personajes con voz propia y agencia independiente en conversaciones multi-turno, evitando la rigidez de asistente y los clichés, lo que lo hace adecuado para aplicaciones de entretenimiento interactivo y ficción colaborativa.
- Escritura creativa asistida: generación de narrativa en prosa con textura sensorial y psicológica, útil para autores que necesitan borradores de escenas con monólogo interior y lenguaje corporal detallado.
- Simulación de personajes para videojuegos: integración en motores de diálogo donde se requiere un tono de personaje consistente y flexible en formato, con capacidad de obedecer instrucciones de formato específicas del motor.
- Plataformas de chat de rol: despliegue en servicios de chat donde el adaptador ligero (36 MB) se carga sobre el modelo base en llama.cpp sin necesidad de checkpoints completos, reduciendo costes de almacenamiento y distribución.
- Generación de ficción interactiva: el modelo puede alternar entre narración en tercera persona y diálogo según las instrucciones del usuario, lo que facilita la producción de ramas narrativas con formato controlado.
- Investigación en técnicas de destilación sin gradientes: el adaptador sirve como caso de estudio reproducible del método de destilación de prompts en forma cerrada, útil para investigadores que exploran alternativas al fine-tuning tradicional.
- Prototipado rápido de personajes: al ser un adaptador ligero y de carga rápida, permite iterar sobre variantes de personalidad sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 36 MB en formato GGUF, por lo que su almacenamiento es trivial.
- El modelo base Qwen4-35B-A3B requiere hardware capaz de ejecutar un MoE de 35B parámetros totales con aproximadamente 3B activos; la VRAM estimada depende de la cuantización y no está disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, se requerirían GPUs de gama alta (A100, H100) o configuraciones multi-GPU para precisión completa, y GPUs consumer de gama alta (RTX 4090) para cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp (el adaptador es un LoRA GGUF estándar compatible con la carga y fusión de llama.cpp). Otras opciones como vLLM, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible.

## Limitaciones y advertencias

- No se dispone de información sobre la licencia del adaptador, lo que impide confirmar si su uso comercial está permitido.
- No se especifican los idiomas soportados; el adaptador se ha destilado con prompts en inglés, por lo que su comportamiento en otros idiomas es incierto.
- El adaptador está diseñado específicamente para roleplay; su uso en tareas de razonamiento o código no está validado más allá de la preservación de la inteligencia base del modelo.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo mitiga.
- El método de destilación sin gradientes puede introducir sesgos derivados de los 24 prompts de escena y las paráfrasis utilizadas, cuya composición no se detalla.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con conversaciones largas.
- El adaptador se distribuye en GGUF y está pensado para llama.cpp; otros runtimes pueden no ser compatibles sin conversión.
- No hay resultados de benchmarks que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/nkpz/Qwen4-BaseRP-0.1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de comparación citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/630455a90547362a22a9d213/rcJgK8Tuh84ECoFoF3OIz.png
