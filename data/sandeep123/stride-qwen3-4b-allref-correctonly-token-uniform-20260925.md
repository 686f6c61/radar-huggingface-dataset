# sandeep123/stride-qwen3-4b-allref-correctonly-token-uniform-20260925

## Resumen

STRIDE Qwen3-4B es un adaptador LoRA de investigación publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo entrenado desde cero, sino de un experimento de aprendizaje por refuerzo (RL) centrado en matemáticas, en el que se aplica una variante propia denominada STRIDE sobre el algoritmo GRPO. El objetivo declarado es investigar la estabilidad del entrenamiento mediante token-uniform bonus, warmup lineal y una penalización KL, no demostrar superioridad frente a otros modelos.

El adaptador se entrena explícitamente en modo no-thinking (se renderiza la plantilla de chat con `enable_thinking=False`), de modo que el modelo produce respuestas directas sin las etiquetas think que Qwen3 activa por defecto. El repositorio conserva todos los checkpoints publicados, incluido el paso cero (adaptador inicial sin entrenar), con metadatos, manifiestos SHA256 y estado de reanudación completo.

Por su naturaleza, es un artefacto de investigación reproducible más que un modelo listo para producción: no incluye evaluación, no emite ninguna afirmación de rendimiento y su licencia no está especificada. Resulta relevante para quienes estudian metodologías de RL aplicadas a modelos pequeños (4B) con contexto de 8.192 tokens y para reproducir experimentos de ajuste fino con PEFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parámetros totales | 4B (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA no especifica recuento propio |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite de prompt + respuesta durante el entrenamiento) |
| Tipos de cuantización | No disponible (el repositorio publica pesos PEFT en safetensors; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se inicializa desde el checkpoint fijado de Qwen3-4B-Instruct-2507 (`cdbee75f17c01a7cc42f958dc650907174af0554`) con un LoRA nuevo, no como continuación de un adaptador previo. La configuración LoRA usa rango 16, alpha 32, dropout 0, sin bias, y se aplica a las proyecciones q/k/v/o y gate/up/down. El entrenamiento emplea GRPO con la variante STRIDE: todos los rollouts elegibles definen la novedad, pero solo los correctos reciben un bonus uniforme por token que preserva la masa. El STRIDE alpha es 1, independiente del alpha 32 de LoRA.

El plan de entrenamiento contempla 4 épocas sobre un split de 2.048 preguntas, con un batch global de 64 preguntas y 8 rollouts cada una (512 respuestas por actualización), lo que da 32 actualizaciones por época y 128 previstas. La tasa de aprendizaje máxima es 2e-5 con 10 actualizaciones de warmup lineal y después constante; se aplica una penalización KL de 0,01 con el estimador k3 original de GRPO (sin corrección por ratio de importancia), agregada sobre el mismo denominador global de tokens generados que la pérdida de política. La semilla es 42 y el contexto se limita a 8.192 tokens. El modo thinking se desactiva explícitamente en el renderizado de la plantilla.

## Capacidades

- Generación de texto y resolución de problemas matemáticos, entrenado específicamente sobre preguntas de matemáticas.
- Modo no-thinking: respuestas directas sin etiquetas think, con la plantilla de chat renderizada con `enable_thinking=False`.
- Ajuste fino mediante PEFT/LoRA: los adaptadores son portables para inferencia y, con `is_trainable=True`, permiten seguir entrenando con un optimizador nuevo.
- Reanudación exacta del entrenamiento: el repositorio incluye estado del optimizador Adam, RNG por rango, contrato científico y hashes del código fuente congelado en `latest-resume/`.
- Trazabilidad de checkpoints: cada carpeta `checkpoint-NNNNNN/` incluye pesos, configuración, tokenizador, plantilla de chat, metadatos y manifiesto SHA256.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas en la información disponible.

## Casos de uso

- Investigación en RL para matemáticas: reproducir el experimento STRIDE y comparar la estabilidad del entrenamiento con GRPO estándar usando los checkpoints publicados y el contrato científico.
- Estudio de estabilidad de entrenamiento: analizar el efecto del warmup lineal, la tasa 2e-5 y la penalización KL de 0,01 sobre la deriva respecto a la política base congelada.
- Reproducibilidad de experimentos: descargar un checkpoint concreto por su commit inmutable, verificar hashes y reanudar con el mismo entorno, modelo base, datos y topología de cuatro aprendices.
- Evaluación de metodologías de bonus por token: comparar el bonus uniforme que preserva la masa con otras variantes de asignación de recompensa en tareas de razonamiento matemático.
- Ajuste fino posterior sobre dominio propio: partir del adaptador con `is_trainable=True` y un optimizador nuevo para adaptar el modelo a un corpus matemático específico.
- Docencia y formación: usar los checkpoints intermedios para ilustrar cómo evoluciona un adaptador LoRA a lo largo de las actualizaciones del optimizador.
- Inferencia de respuestas matemáticas directas: desplegar el adaptador sobre Qwen3-4B-Instruct-2507 en modo no-thinking para obtener soluciones concisas sin razonamiento extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se emite ninguna afirmación de evaluación ni de superioridad.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 4B parámetros; en bfloat16 requiere aproximadamente 8-9 GB, y el adaptador LoRA añade una sobrecarga pequeña (rango 16). En cuantización de 8 bits cabría en torno a 5-6 GB y en 4 bits alrededor de 3-4 GB, aunque estas cifras son estimaciones y no están publicadas en el repositorio.
- GPU recomendadas: A100 o H100 para entrenamiento o reanudación con la topología de cuatro aprendices; RTX 4090 o similar para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 (por ejemplo RTX 3060 Ti/4060 Ti de 8 GB o superiores) y en configuraciones de 4 bits en GPUs con 4-6 GB.
- Opciones de despliegue: transformers con PEFT (flujo documentado por el autor), y potencialmente vLLM, TGI o llama.cpp con el adaptador fusionado, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STRIDE Qwen3-4B (este) | 4B + LoRA | 8.192 tokens | Adaptador RL para matemáticas, modo no-thinking | No disponible | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en esta ficha | Modelo instructivo generalista | No disponible en esta ficha | Hugging Face, modelo oficial de Qwen |
| Otros adaptadores GRPO sobre Qwen3-4B | 4B + LoRA | Variable | RL para razonamiento | Variable | No disponible |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones: el autor declara explícitamente que no se emite ninguna afirmación de superioridad ni de rendimiento.
- Las respuestas correctas finales no verifican cada paso intermedio de la demostración; el modelo puede producir razonamientos con pasos inválidos que acaben en una respuesta correcta.
- Entrenado exclusivamente sobre un split de 2.048 preguntas matemáticas, lo que limita su generalización fuera de ese dominio.
- Modo no-thinking forzado: no se ha entrenado para producir cadenas de razonamiento extendidas con etiquetas think, por lo que su uso con thinking activado no está respaldado por el experimento.
- La licencia no está especificada, lo que impide determinar las restricciones de uso comercial; además, el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe consultarse por separado.
- El repositorio no incluye el código de entrenamiento, lo que dificulta la reproducción completa sin acceso a los archivos locales de estado del optimizador y RNG.
- La reanudación exacta exige el mismo entorno, modelo base, datos y topología de cuatro aprendices; extender el plan más allá de 4 épocas requiere `--allow-epoch-extension`.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de 4B ajustado sobre un corpus matemático limitado.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sandeep123/stride-qwen3-4b-allref-correctonly-token-uniform-20260925
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de transformers: https://github.com/huggingface/transformers
