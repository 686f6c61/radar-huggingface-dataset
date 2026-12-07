# reaperdoesntknow/DeepReasoning_1R

## Resumen

DeepReasoning_1R es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se presenta como un modelo de generación de texto orientado al razonamiento y a la conversación, entrenado sobre el dataset HumanLLMs/Human-Like-DPO-Dataset partiendo del modelo instructivo de 0,5 mil millones de parámetros de la familia Qwen2.5 de Alibaba. Con 494 millones de parámetros reales en pesos safetensors y un repositorio de 1,0 GB, se trata de un modelo compacto pensado para ejecución en hardware modesto.

El modelo se enmarca en el llamado marco Discrepancy Calculus (DISC) que el autor describe en su documentación, un enfoque teórico sobre la medición de la brecha entre la salida esperada y la observada durante el entrenamiento. No obstante, la model card no aporta detalles técnicos verificables sobre hiperparámetros, número de tokens de entrenamiento ni metodología concreta de ajuste más allá de la referencia al dataset de preferencias humanas.

La relevancia de este modelo es limitada y fundamentalmente experimental: se trata de un derivado comunitario de un modelo base pequeño, con muy poca tracción (1 like, 1.924 descargas) y sin benchmarks publicados. Resulta útil como ejemplo de ajuste fino sobre Qwen2.5-0.5B para tareas conversacionales, pero no debe considerarse un modelo de razonamiento de propósito general ni competir con modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2, segun tag `qwen2`) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF publicado para este modelo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 1,0 GB |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de ajuste | HumanLLMs/Human-Like-DPO-Dataset |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención por ventanas deslizantes y atención completa combinadas, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), tal como corresponde a la familia Qwen2. La etiqueta `qwen2` del repositorio confirma esta base. El modelo tiene 494 millones de parámetros, lo que lo sitúa en la gama ultraligera.

El entrenamiento consistió en un ajuste fino sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, un conjunto de pares de preferencias orientado a hacer que las respuestas de los modelos resulten más naturales y humanas. La model card no especifica el número de tokens, la composición exacta del dataset, ni si se aplicó DPO, SFT u otra técnica; tampoco detalla hiperparámetros, duración del entrenamiento ni hardware utilizado. El autor menciona el marco teórico Discrepancy Calculus (DISC) con conceptos como "operador de discrepancia" y "ghost imprinting", pero no se aportan resultados empíricos que permitan validar estas afirmaciones. No se documentan innovaciones técnicas verificables como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instructivo.
- Razonamiento básico de cadena de pensamiento, según la orientación declarada del autor hacia el "reasoning", aunque sin benchmarks que lo respalden.
- Generación de código y respuestas a preguntas simples, limitada por el tamaño de 0,5B parámetros.
- Soporte de tool calling / function calling: no documentado explícitamente; el modelo base Qwen2.5-0.5B-Instruct lo soporta parcialmente, pero no se confirma para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles; el modelo base Qwen2.5 es multilingüe, pero la model card no lo confirma para este ajuste.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: al ser un modelo de 0,5B parámetros, puede ejecutarse en CPU o GPU de gama baja para validar flujos de diálogo antes de migrar a modelos mayores.
- Experimentación académica con ajuste fino: sirve como caso de estudio de cómo un dataset de preferencias humanas modifica el comportamiento de un modelo instructivo pequeño.
- Generación de respuestas en entornos con recursos limitados: útil en dispositivos embebidos o entornos sin GPU dedicada donde un modelo mayor no cabría.
- Filtrado y clasificación de texto simple: tareas de etiquetado o resumen corto donde la latencia importa más que la precisión máxima.
- Educación y demostraciones: ejemplo didáctico de pipeline transformers con safetensors y despliegue ligero.
- Base para nuevos ajustes comunitarios: punto de partida para fine-tunings específicos de dominio sobre Qwen2.5-0.5B.
- No se recomienda para producción crítica, razonamiento complejo, código de alta calidad ni tareas que requieran contexto largo verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1 GB de pesos más overhead de activaciones y KV cache; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 0,5-0,7 GB; en 4 bits, alrededor de 0,3-0,4 GB (estimaciones por tamaño, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso GPUs integradas o CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU con llama.cpp u Ollama si se generan pesos GGUF (no publicados para este modelo).
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM (compatible con arquitectura Qwen2), llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; por el tamaño, se espera alta velocidad en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepReasoning_1R | 494 M | no disponible | no disponible | Hugging Face | Ajuste comunitario sobre Qwen2.5-0.5B-Instruct |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 (modelo base) | Hugging Face, Ollama, vLLM | Modelo oficial de Alibaba, benchmarks publicados |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ultraligera de Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Ollama | Mayor tamaño y contexto, requiere aceptar licencia |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct y ajustarse sobre un dataset de preferencias, puede heredar sesgos del modelo base y del dataset.
- Riesgo de alucinación: alto en proporción a su tamaño; un modelo de 0,5B parámetros tiene capacidad limitada de razonamiento factual y tiende a inventar datos en tareas complejas.
- Limitaciones de contexto o idioma: la model card no confirma la ventana de contexto ni los idiomas soportados; no asumir los 32.768 tokens del modelo base sin verificación.
- Restricciones de licencia: la licencia no está especificada en el repositorio, lo que impide confirmar si el uso comercial está permitido; el modelo base Qwen2.5 es Apache 2.0, pero el ajuste no declara licencia propia.
- Caveat para producción: sin benchmarks, sin evaluación de seguridad y con muy poca tracción comunitaria (1 like), no es adecuado para despliegues en producción sin una evaluación exhaustiva previa.
- La documentación del autor incluye afirmaciones teóricas (Discrepancy Calculus, ghost imprinting) sin validación empírica publicada; tratarlas con escepticismo.
- No hay pesos GGUF publicados para este modelo concreto, lo que limita el despliegue en CPU sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documentación Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Metodología Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Metodología Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
