# shanto1410/fire_tariff_qwen35

## Resumen

fire_tariff_qwen35 es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base unsloth/Qwen3.5-2B. Lo publica el usuario shanto1410 en Hugging Face y su nombre interno en la model card es marine_fire_tariff_qwen35, lo que sugiere un ajuste orientado a un dominio muy concreto (posiblemente tarifas de seguros marítimos o de incendios). No es un modelo completo, sino un conjunto de pesos delta que debe cargarse junto al modelo base para funcionar.

El modelo resuelve el problema de especializar un LLM pequeño (2B parámetros) en una tarea vertical sin necesidad de reentrenar desde cero, algo habitual en despliegues con recursos limitados. Su relevancia es limitada: el repositorio tiene 0 descargas y 0 likes, la model card es prácticamente la plantilla automática generada por TRL y no aporta información sobre el dataset, la licencia ni los idiomas.

La información disponible es escasa. Se desconocen los datos de entrenamiento, el número exacto de pasos, el rango del adaptador, la licencia y los benchmarks. Cualquier evaluación de su calidad real requeriría probarlo contra el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en el repo; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no confirmada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-2B) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica "licence: license" sin concretar) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre unsloth/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros. El método es LoRA con SFT (supervised fine-tuning) gestionado por TRL 1.15.0 y PEFT 0.22.0, con Unsloth como framework de aceleración. Las versiones declaradas son Transformers 5.17.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

No se especifican el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del adaptador, la tasa de aprendizaje ni si hubo fases de RLHF o DPO. La model card no incluye hiperparámetros ni curvas de pérdida. El nombre "fire_tariff" apunta a un corpus de dominio específico, pero no hay evidencia publicada que lo confirme.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-2B.
- Especialización presumible en un dominio concreto (tarifas de incendios/marítimas), no verificada.
- Soporte de tool calling: no confirmado para el adaptador; depende del modelo base.
- Razonamiento multi-paso y agentes: no confirmado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.
- Al ser un adaptador LoRA, sus capacidades efectivas son las del base más el sesgo del ajuste fino; no añade arquitectura nueva.

## Casos de uso

- Clasificación y extracción de datos de pólizas o tarifas de seguros: el adaptador podría usarse para estructurar texto no estructurado en campos concretos, aprovechando el ajuste de dominio. Requiere validación previa contra el base.
- Generación de respuestas de atención al cliente en un vertical específico: con 2B parámetros cabe en GPUs de consumo y permite despliegues de bajo coste, aunque la calidad conversacional general será inferior a modelos mayores.
- Prototipado rápido de asistentes de dominio: al ser un LoRA, se puede cargar y descargar sobre el base sin duplicar pesos, lo que facilita experimentar con varias especializaciones.
- Fine-tuning iterativo: sirve como punto de partida para seguir ajustando con nuevos datos del mismo dominio usando PEFT.
- Evaluación comparativa base vs. adaptador: útil en investigación para medir el efecto de un SFT pequeño sobre un modelo de 2B.
- Despliegue en edge o entornos con poca VRAM: el base de 2B cuantizado a 4 bits ocupa aproximadamente 1,5 GB, lo que permite ejecutarlo en portátiles y dispositivos con GPU integrada.
- No se recomienda para producción crítica sin una evaluación rigurosa, dado que no hay benchmarks ni documentación del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un overhead mínimo; el base de 2B en FP16 requiere unos 4-5 GB, en 8 bits unos 2,5 GB y en 4 bits unos 1,5-2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A10G, L4 o A100 para lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM usando cuantización de 4 bits (RTX 3050, GTX 1660, etc.).
- Opciones de despliegue: transformers + PEFT, vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp y Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles. En una RTX 4090 se puede esperar un throughput del orden de cientos de tokens por segundo para un modelo de 2B, pero no hay medición publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fire_tariff_qwen35 (este) | 2B + LoRA | No disponible | No disponible | Hugging Face, 0 descargas |
| unsloth/Qwen3.5-2B (base) | 2B | No disponible | Según Qwen | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Hugging Face, muy extendido |
| Llama 3.2 1B Instruct | 1B | 128K | Llama 3.2 Community | Hugging Face, muy extendido |

La comparación de rendimiento no es posible: no hay benchmarks publicados para este adaptador y el modelo base Qwen3.5-2B no aparece documentado en la información proporcionada.

## Limitaciones y advertencias

- No hay información sobre sesgos del dataset de entrenamiento ni sobre su composición.
- Riesgo de alucinación alto en dominios regulados (seguros, tarifas) si el ajuste no cubre todos los casos; sin evaluación no se puede descartar.
- El adaptador puede degradar capacidades generales del base (olvido catastrófico) al haberse entrenado con SFT sobre un dominio estrecho.
- Licencia no especificada: no se puede garantizar el uso comercial. La model card indica "licence: license" sin concretar, lo que es ambiguo.
- Idiomas soportados no declarados; probablemente herede los del base, pero sin confirmación.
- Contexto máximo no documentado; no asumir la ventana del base sin verificar.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de calidad.
- La model card es la plantilla automática de TRL y no aporta información sustantiva sobre el entrenamiento.
- El ejemplo de "quick start" de la model card contiene un placeholder (`model="None"`) y una pregunta genérica, no representativa del dominio.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/shanto1410/fire_tariff_qwen35
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
