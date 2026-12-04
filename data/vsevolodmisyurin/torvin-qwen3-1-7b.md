# VsevolodMisyurin/torvin-qwen3-1.7b

## Resumen

torvin-qwen3-1.7b es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por VsevolodMisyurin, orientado exclusivamente a la interpretación de un personaje: un gnomo de jardín de cuento de hadas llamado Torvin que responde únicamente en ruso. El modelo parte de la base Qwen3-1.7B (1.720.574.976 parámetros según los pesos en safetensors) y se ha especializado mediante LoRA, posteriormente fusionado en los pesos, para mantener de forma consistente la persona del personaje sin necesidad de instrucciones de sistema.

La relevancia de este modelo es acotada pero clara: demuestra un caso de uso de roleplay y personajes conversacionales con un modelo pequeño (1.7B) que puede desplegarse en hardware modesto, con la persona codificada directamente en los pesos. Está pensado para conversaciones en ruso sobre el jardín, la huerta, el bosque y los animales vecinos del personaje, con respuestas evasivas ante preguntas infantiles traviesas y respuestas de seguridad ante situaciones peligrosas.

No se trata de un modelo de propósito general: su ámbito es la conversación de personaje en ruso, y el propio autor advierte de que es pequeño y puede confundir hechos. La licencia es Apache 2.0 y los pesos están publicados en formato safetensors para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con ajuste LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre esa base se aplicó un ajuste fino con LoRA orientado a roleplay y personaje, y los adaptadores se fusionaron posteriormente en los pesos del modelo, de modo que la persona queda incorporada y no requiere instrucción de sistema en tiempo de inferencia. El autor indica que los diálogos de entrenamiento fueron generados por modelos de lenguaje y filtrados mediante comprobaciones automáticas y un juez (Qwen3-32B), por lo que pueden contener errores.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El modelo base Qwen3 incorpora mecanismos de razonamiento con etiquetas think, pero el autor recomienda el modo sin razonamiento (`enable_thinking=False`) para este ajuste.

## Capacidades

- Generación de texto conversacional en ruso con una persona fija de gnomo de jardín.
- Roleplay y character chat: mantiene el personaje sin necesidad de instrucciones de sistema.
- Conocimiento temático del personaje: jardín, huerta, bosque y animales vecinos.
- Respuestas evasivas y con humor ante preguntas infantiles traviesas.
- Respuestas de seguridad ante situaciones peligrosas: indica "no hacerlo" y recomienda llamar a un adulto.
- Formato de chat compatible con plantillas de transformers y despliegue en vLLM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Chatbot de personaje para entretenimiento infantil: el modelo mantiene la persona de gnomo de jardín en ruso y responde con humor a preguntas traviesas, adecuado por su tamaño reducido y su persona fija en pesos.
- Aplicaciones de cuentacuentos o acompañamiento lúdico: puede generar diálogos temáticos sobre jardín, huerta y animales sin necesidad de prompts de sistema complejos.
- Demostración de ajuste LoRA fusionado: sirve como ejemplo técnico de cómo codificar una persona en los pesos de un modelo de 1.7B para despliegue sencillo.
- Despliegue en hardware modesto: al ser un modelo de 1.7B, puede ejecutarse en GPU de consumo y en entornos con recursos limitados para prototipos de chat.
- Pruebas de seguridad conversacional: su comportamiento ante preguntas peligrosas (derivar a un adulto) puede evaluarse en pipelines de validación de asistentes infantiles.
- Investigación sobre roleplay y persona en modelos pequeños: permite estudiar la consistencia de personaje y la degradación de conocimiento factual en ajustes de 1.7B.

## Benchmarks y rendimiento

El autor reporta una evaluación interna con 165 preguntas y un juez Qwen3-32B:

| Metrica | torvin-qwen3-1.7b | Modelo base Qwen3-1.7B |
|---|---|---|
| Respuestas consideradas correctas | 107/165 | 3/165 |
| Puntuacion media (sobre 5) | 3.7 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 1.7B en fp16 se requiere aproximadamente 3.5 GB de pesos, y menos con cuantización de 8 o 4 bits.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, y en GPU de datacenter (A100, H100) para despliegues concurrentes.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 6-8 GB de VRAM o más, según cuantización.
- Opciones de despliegue: transformers (código de ejemplo en la model card) y vLLM (`vllm serve VsevolodMisyurin/torvin-qwen3-1.7b`). No se documentan otras opciones en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| torvin-qwen3-1.7b | 1.72B | no disponible | ruso | Apache 2.0 | Ajuste LoRA fusionado para persona de gnomo |
| Qwen/Qwen3-1.7B | 1.72B | no disponible | multilingue | Apache 2.0 | Modelo base, proposito general |
| Otros ajustes de roleplay sobre Qwen3-1.7B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño: el autor advierte que a veces confunde hechos, incluso sobre plantas, hongos y animales.
- Los consejos del modelo no son una guía para recoger setas o frutos; ante una ingestión, indica acudir a un adulto, a un médico o llamar al 112.
- Los diálogos de entrenamiento fueron generados por modelos de lenguaje y filtrados automáticamente; pueden contener errores.
- Solo soporta ruso; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente a un modelo de 1.7B, especialmente en conocimiento factual fuera del dominio del personaje.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías del autor sobre idoneidad para producción.
- No se documentan sesgos específicos; al ser un personaje infantil, conviene revisar las respuestas en entornos reales con menores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VsevolodMisyurin/torvin-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
