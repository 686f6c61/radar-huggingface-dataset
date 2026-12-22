# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un ajuste fino (SFT) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, publicado por el usuario reaperdoesntknow en el marco de la colección DistilQwen de Convergent Intelligence LLC (Research Division). Se trata de un modelo de generación de texto de aproximadamente 2.031 millones de parámetros (unos 2,03 B) derivado de la familia Qwen3, destilado a partir de un profesor mayor (Qwen3-30B-A3B, según la model card) y orientado a despliegue en entornos de borde ("edge").

El modelo se presenta como el nodo "refinado con DISC" (Discrepancy Calculus) de una cadena de destilación, con entrenamiento supervisado (SFT) realizado mediante TRL 0.29.1 sobre Transformers 5.0.0 y PyTorch 2.10.0. Su interés práctico reside en ofrecer un modelo conversacional de tamaño reducido, publicable en safetensors y compatible con text-generation-inference y endpoints, lo que facilita su integración en pipelines existentes. La información pública disponible es escasa: no se declaran licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles de capas y atención no disponibles) |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no declaradas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license" sin especificar términos) |
| Formato de pesos | safetensors |
| Modelo base | reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored |
| Libreria / pipeline | transformers, text-generation |
| Tamano del repositorio | 4,1 GB |
| Descargas / likes | 2.108 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT de DiStil-Qwen3-1.7B-uncensored, que a su vez pertenece a una cadena de destilación de conocimiento ("knowledge-distillation") desde Qwen3-30B-A3B hacia modelos de 1,7 B y 0,6 B. La model card no detalla el número de capas, la configuración de atención ni la longitud de contexto heredada de Qwen3, por lo que estos datos deben considerarse no disponibles.

El entrenamiento se realizó con TRL 0.29.1 (SFT), Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2. La model card describe un marco matemático propio denominado Discrepancy Calculus (DISC), basado en un operador de discrepancia y en la descomposición "Mesh Fundamental Identity" (parte absolutamente continua, saltos y parte de Cantor) aplicada al espacio de pesos, con la afirmación de que preserva fronteras estructurales que el ajuste fino clásico difumina. Esta descripción proviene del autor y no cuenta con validación independiente en la información disponible; el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no se indican.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card incluye un ejemplo con `pipeline` y mensajes con roles user/assistant).
- Ajuste por SFT sobre un modelo base destilado, orientado a respuestas conversacionales.
- Etiquetas declaradas que apuntan a destilación de conocimiento y a despliegue en borde ("edge").
- Compatibilidad con text-generation-inference y endpoints.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional en dispositivos de borde: con ~2 B de parámetros y pesos safetensors de 4,1 GB, el modelo puede ejecutarse en hardware modesto (GPU de consumo o CPU con cuantización) para responder consultas de un solo turno o pocos turnos, tal como muestra el ejemplo de la model card.
- Prototipado rápido de aplicaciones de chat: la integración directa con `transformers.pipeline` y con text-generation-inference permite montar un servicio de generación de texto en minutos sin infraestructura especializada.
- Evaluación de técnicas de destilación: investigadores interesados en la cadena DistilQwen pueden usar este nodo para comparar el efecto del refinamiento DISC frente al modelo base DiStil-Qwen3-1.7B-uncensored.
- Generación de texto en pipelines de CI o pruebas automatizadas: su tamaño reducido permite incluirlo en entornos de integración continua con GPU pequeñas para validar prompts y formatos de salida.
- Fine-tuning posterior como punto de partida: al ser un modelo SFT de 2 B con licencia no especificada, puede servir de base para ajustes específicos de dominio, siempre que se aclaren antes los términos de licencia.
- Despliegue en entornos con restricciones de memoria: modelos de ~2 B caben en GPUs de 8-12 GB en BF16/FP16 y en GPUs de 4-6 GB con cuantización de 4 bits, lo que facilita su uso en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en BF16/FP16 (2,03 B parámetros × 2 bytes más overhead de KV cache); en torno a 1,5-2,5 GB con cuantización de 4 bits (estimación basada en el tamaño de parámetros, no en mediciones publicadas).
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100.
- GPU de consumo: sí, cabe en GPUs de consumo con 6-8 GB o más en BF16 y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (pipeline), text-generation-inference y endpoints compatibles según las etiquetas del Hub; vLLM, llama.cpp u Ollama no están declarados explícitamente, aunque la arquitectura Qwen3 suele ser compatible con ellos (no confirmado para estos pesos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Disctil-Qwen3-1.7B | ~2,03 B | no disponible | no disponible | Hugging Face (safetensors) |
| DiStil-Qwen3-1.7B-uncensored (modelo base) | ~2 B (no confirmado) | no disponible | no disponible | Hugging Face |
| Qwen3-1.7B (modelo original de la familia) | ~1,7 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen3-1.7B-Coder-Distilled-SFT (misma colección) | ~1,7 B | no disponible | no disponible | Hugging Face (508 descargas según la model card) |

La comparación de rendimiento entre estos modelos no está disponible porque no se han publicado benchmarks en la información proporcionada. Las diferencias conocidas se limitan a la cadena de destilación y al ajuste SFT: Disctil-Qwen3-1.7B se describe como el nodo refinado con DISC de la serie, mientras que los demás son nodos previos o variantes de la misma colección.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "licence: license" sin términos concretos, por lo que el uso comercial no está claramente autorizado y debe consultarse con el autor antes de producción.
- Idiomas no declarados: no hay garantía de cobertura multilingüe ni de calidad fuera del idioma de entrenamiento, que no se detalla.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuración del tokenizador y del modelo.
- Riesgo de alucinación: como modelo conversacional de ~2 B destilado, es esperable una tasa de alucinación mayor que la de modelos de mayor tamaño; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponibles; el modelo base lleva la etiqueta "uncensored", lo que sugiere un ajuste que reduce las restricciones de seguridad, con el consiguiente riesgo de generar contenido inapropiado.
- Afirmaciones matemáticas no verificadas: el marco DISC y el "Meta-Discrepancy Theorem" provienen exclusivamente de la documentación del autor y no cuentan con validación independiente en la información disponible.
- Sin benchmarks: no hay datos públicos de MMLU, HumanEval, GSM8K ni similares para este modelo.
- Metadatos incompletos: la model card no detalla datos de entrenamiento, composición del dataset ni hiperparámetros, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Qwen3-1.7B-Distilled-30B-A3B: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Paper "Structure Over Scale" (DOI 10.57967/hf/8165): https://doi.org/10.57967/hf/8165
- Paper "Three Teachers to Dual Cognition" (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Discrepancy Calculus" (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Repositorio TRL: https://github.com/huggingface/trl
