# Offlin33er/SmolLM2-1.7B-telegram-chats-GGUF

## Resumen

SmolLM2-1.7B-telegram-chats es un ajuste fino supervisado (SFT) del modelo base SmolLM2-1.7B de Hugging Face, desarrollado por el usuario Offlin33er. El modelo ha sido entrenado sobre 3.000 conversaciones sintéticas con formato de exportación de Telegram Desktop, con el objetivo específico de generar historiales de chat en el formato `result.json` que emplea dicha aplicación. No se trata de un asistente conversacional de propósito general, sino de un generador especializado de datos sintéticos de chat.

La relevancia de este modelo es acotada y muy concreta: sirve para producir datasets sintéticos de conversaciones con estructura de Telegram, útiles para probar pipelines de renderizado de chats, validar importadores de exportaciones o generar corpus de entrenamiento adicionales. Con 1.711.376.384 parámetros (aproximadamente 1,7 mil millones) y una licencia Apache 2.0, se distribuye únicamente en formato GGUF, lo que lo hace ejecutable en CPU y en hardware de consumo.

El modelo se publica en dos cuantizaciones (f16 y Q4_K_M) y cuenta con una demo en vivo alojada en un Space gratuito de CPU. Su ámbito lingüístico declarado es exclusivamente el inglés. Es importante subrayar que no es un modelo de chat generalista: su comportamiento esperado es continuar o completar estructuras de exportación de Telegram, no mantener una conversación convencional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B); detalles específicos no disponibles en la información proporcionada |
| Parámetros totales | 1.711.376.384 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la del modelo base SmolLM2-1.7B es de 8.192 tokens, según conocimiento general, no confirmado en esta ficha) |
| Tipos de cuantización | f16 (3,4 GB) y Q4_K_M (1,1 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parámetros desarrollado por Hugging Face. Sobre esa base se aplicó un ajuste fino supervisado completo (full SFT, no LoRA) utilizando la librería TRL de Hugging Face. El dataset de entrenamiento es `Offlin33er/telegram-chat-export-synthetic`, compuesto por 3.000 conversaciones sintéticas con el formato de exportación de Telegram Desktop.

La innovación técnica no reside en la arquitectura, que se mantiene intacta, sino en la especialización del formato de salida: el modelo aprende a producir estructuras JSON compatibles con el esquema `result.json` de Telegram Desktop, incluyendo metadatos de mensajes, remitentes y marcas temporales. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO posteriores al SFT. La model card remite a la del modelo de precisión completa para los detalles del procedimiento y las versiones del framework.

## Capacidades

- Generación de historiales de chat en formato de exportación de Telegram Desktop (`result.json`).
- Generación de datos sintéticos de conversación para entrenamiento o pruebas.
- Completado de estructuras JSON con metadatos de mensajes y remitentes.
- Generación de texto en inglés exclusivamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Generación de datasets sintéticos de chat: el modelo produce conversaciones con estructura de exportación de Telegram que pueden usarse para ampliar corpus de entrenamiento o evaluación de modelos conversacionales.
- Pruebas de pipelines de renderizado: los historiales generados permiten validar cómo una aplicación de mensajería o un visor de chats interpreta y muestra los datos importados.
- Validación de importadores de exportaciones: sirve para crear ficheros `result.json` de prueba con distintas longitudes y estructuras antes de probar herramientas de migración de historiales.
- Test de integración en aplicaciones de mensajería: genera cargas de datos realistas para pruebas de carga y de compatibilidad de esquemas en sistemas que consumen exportaciones de Telegram.
- Generación de datos de aumento (data augmentation) para tareas de NLP conversacional: al producir diálogos con formato controlado, facilita la creación de pares de ejemplo para fine-tuning de clasificadores o extractores de información.
- Demostraciones y material docente: la demo en CPU y las cuantizaciones ligeras permiten mostrar en entornos con recursos limitados cómo funciona un modelo especializado en un formato estructurado concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantización Q4_K_M (fichero de 1,1 GB más overhead de contexto); en torno a 4 GB con f16 (fichero de 3,4 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; para f16 se recomienda al menos 6 GB. Funciona igualmente en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runner compatible con GGUF. La model card menciona explícitamente LM Studio y llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La demo oficial funciona en un Space gratuito de CPU con el fichero Q4_K_M, lo que indica que es viable en entornos sin GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| SmolLM2-1.7B-telegram-chats (este) | 1,71 B | no disponible | Apache 2.0 | GGUF | Generación de exportaciones de Telegram |
| SmolLM2-1.7B (base) | 1,71 B | 8.192 (según conocimiento general, no confirmado aquí) | Apache 2.0 | safetensors, GGUF | Propósito general, texto |
| Qwen2.5-1.5B | 1,54 B | 32.768 (según conocimiento general) | Apache 2.0 | safetensors, GGUF | Propósito general, multilingüe, código |
| Llama 3.2-1B | 1,24 B | 128.000 (según conocimiento general) | Llama 3.2 Community License | safetensors, GGUF | Propósito general, multilingüe |

La comparación con alternativas de propósito general es poco significativa en tareas abiertas, dado que este modelo está especializado en un formato concreto y no se han publicado benchmarks. Frente al modelo base, la diferencia es la especialización en el formato de exportación de Telegram; frente a Qwen2.5-1.5B o Llama 3.2-1B, la ventaja es la fidelidad al esquema `result.json`, a costa de renunciar a capacidades generales y al multilingüismo.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un asistente conversacional de propósito general; fuera de la generación de exportaciones de Telegram su utilidad es limitada.
- Idiomas: solo inglés declarado; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación: al ser un modelo pequeño entrenado sobre datos sintéticos, puede generar estructuras JSON inválidas o incoherentes, y no hay garantía de validez del esquema en todas las generaciones.
- Sesgos: los datos de entrenamiento son sintéticos y generados por el propio autor; no se documenta ningún análisis de sesgos.
- Contexto: la longitud de contexto no se detalla en la información disponible; conviene verificar la del modelo base antes de usarlo con historiales largos.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base SmolLM2-1.7B y del dataset sintético utilizado.
- Producción: sin benchmarks publicados ni métricas de calidad del formato generado, no se recomienda su uso en producción sin una validación previa del esquema de salida.
- Adopción muy baja (284 descargas, 0 likes), lo que reduce la probabilidad de que los problemas estén documentados por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Offlin33er/SmolLM2-1.7B-telegram-chats-GGUF
- Modelo de precisión completa: https://huggingface.co/Offlin33er/SmolLM2-1.7B-telegram-chats
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/Offlin33er/telegram-chat-export-synthetic
- Demo en vivo: https://huggingface.co/spaces/Offlin33er/telegram-chat-generator
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- LM Studio: https://lmstudio.ai
