# nithinn23/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-0.5B-Instruct`, desarrollado por Nithin Nallabothula en el laboratorio de formación del curso Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didáctico, no de un servicio oficial de la institución, cuyo objetivo es demostrar el flujo completo de entrenamiento con LoRA sobre un modelo pequeño de la familia Qwen2.5.

El modelo emplea la técnica de adaptación de bajo rango (LoRA, r=16, alpha=32) aplicada mediante la librería Unsloth sobre el transformer de 0,5 mil millones de parámetros de Qwen2.5-Instruct. El resultado se distribuye en dos formatos: un adaptador PEFT independiente y una versión fusionada cuantizada en GGUF (Q8_0) lista para su uso en LM Studio o llama.cpp.

Por su tamaño (494 millones de parámetros), su relevancia práctica es limitada en producción, pero resulta útil como referencia para quienes quieran reproducir un pipeline de SFT con Unsloth, evaluar el comportamiento de un modelo de 0,5B tras un ajuste ligero o desplegar un asistente conversacional básico en hardware muy modesto. La licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5), ajuste LoRA sobre el modelo base |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; no confirmada en la informacion) |
| Tipos de cuantizacion | GGUF Q8_0 (version fusionada); adaptador LoRA en safetensors |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5 con 494 millones de parámetros. Sobre él se aplica un ajuste fino supervisado (SFT) mediante LoRA con rango r=16 y alpha=32, usando la librería Unsloth, que optimiza el entrenamiento de adaptadores de bajo rango reduciendo el uso de memoria y acelerando el proceso.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. El autor indica que se trata de un ejercicio de laboratorio y proporciona un `trainer_state.json` con el registro de entrenamiento, además de una puntuación de desarrollo de 12/13. No se documentan innovaciones técnicas más allá del uso de LoRA y Unsloth.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo (0,5B).
- Soporte de idiomas inglés y alemán, según los metadatos declarados.
- Capacidad de ajuste adicional: al distribuirse el adaptador LoRA por separado, permite cargarlo sobre el modelo base con PEFT o Unsloth y continuar el entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Reproducción de un pipeline de SFT con LoRA y Unsloth: el repositorio incluye el adaptador y el `trainer_state.json`, lo que permite estudiar la configuración de entrenamiento y replicarla en un entorno docente.
- Asistente conversacional ligero en local: la versión GGUF Q8_0 puede cargarse en LM Studio o llama.cpp para probar respuestas conversacionales en inglés y alemán sin conexión a internet.
- Despliegue en hardware de gama baja: con 494M parámetros, el modelo cabe en equipos con poca VRAM o incluso en CPU, lo que lo hace adecuado para demostraciones y prototipos.
- Base para experimentos de ajuste incremental: al disponer del adaptador LoRA, se puede continuar el entrenamiento con nuevos datos sin partir del modelo completo.
- Evaluación comparativa de técnicas de cuantización: la versión Q8_0 permite medir la degradación de calidad frente al adaptador sin cuantizar.
- Material didáctico para cursos de IA: sirve como ejemplo completo de extremo a extremo (entrenamiento, fusión, cuantización y publicación) en un contexto académico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una puntuación de desarrollo de 12/13, sin especificar el conjunto de evaluación ni la métrica empleada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP16 para los pesos del modelo base; alrededor de 0,6 GB para la versión GGUF Q8_0.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, etc.); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, e incluso en Raspberry Pi o equipos sin GPU dedicada mediante llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (convirtiendo el GGUF), PEFT/Unsloth para cargar el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDH Assistant (este modelo) | 494M | no disponible | Dev score 12/13 (sin detalle) | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible | no disponible | no disponible | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparación con modelos de mayor tamaño; propenso a errores en tareas complejas.
- Riesgo de alucinación elevado, especialmente en dominios especializados o preguntas que requieran conocimiento actualizado.
- El ajuste LoRA se realizó sobre un dataset no documentado; el comportamiento puede desviarse del modelo base de formas no caracterizadas.
- Idiomas limitados a inglés y alemán según los metadatos; el rendimiento en otros idiomas no está garantizado.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; se recomienda contactar con el autor antes de cualquier despliegue en producción.
- Proyecto académico y didáctico: no cuenta con mantenimiento, soporte ni garantías de calidad; el autor lo describe explícitamente como un ejercicio de enseñanza.
- Longitud de contexto no confirmada en la información disponible; no asumir la ventana del modelo base sin verificarla.
- Sin datos de evaluación reproducibles más allá de la puntuación de desarrollo reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nithinn23/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Librería Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
