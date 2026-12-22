# Poyrax/Daevrim-RP-Gemma3-12B-TR

## Resumen

Daevrim RP — Gemma 3 12B (Türkçe) es un ajuste fino mediante LoRA sobre google/gemma-3-12b-it, desarrollado por Poyrax para tareas de rol (roleplay) y dirección de juego (game master) en turco. El modelo está diseñado para narrar escenas sin decidir por el jugador, dar voz a personajes no jugadores (NPC) con personalidades propias y llevar el seguimiento de resultados y del paso del tiempo en partidas de rol de mesa o videojuegos narrativos.

El ajuste se realizó con QLoRA sobre 20.187 ejemplos durante 1 época, empleando una mezcla de conjuntos de datos abiertos en turco (instrucciones, historias, personas sintéticas, diálogos) más un corpus privado generado a partir de una campaña del propio autor. El resultado se distribuye en dos formatos: el adaptador PEFT (rank 16, alpha 32) y una versión fusionada y cuantizada en Q4_K_M (~7,3 GB) lista para Ollama.

Su relevancia radica en ser un modelo especializado en una tarea concreta y en un idioma con poca cobertura de ajustes finos de calidad: rol narrativo en turco. No obstante, es un modelo de 12B parámetros con limitaciones explícitas (sin function calling, solo turco, tendencia a la alucinación de cifras en conversaciones largas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino mediante LoRA/PEFT |
| Parametros totales | 12B (modelo base google/gemma-3-12b-it); el adaptador LoRA añade un conjunto reducido de parámetros entrenables (rank 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; la configuración de Ollama sugerida usa num_ctx 16384 |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~7,3 GB); el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Turco (tr), ajustado exclusivamente para este idioma |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador LoRA en `lora/`) y GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-12b-it, un transformer decoder-only de 12B parámetros de la familia Gemma 3 de Google. Sobre él se aplicó un ajuste fino con QLoRA (base cuantizada a 4 bits), con rango 16 y alpha 32, aplicado a todas las capas de atención y MLP (q/k/v/o/gate/up/down). El entrenamiento usó 20.187 ejemplos durante 1 época, con tasa de aprendizaje 1e-4 y longitud máxima de 2048 tokens. La pérdida de evaluación descendió de 1,83 a 0,59.

Los datos de entrenamiento combinan varios conjuntos abiertos en turco (zonay/turkish-instruct-50k, esat-krky/TinyStories_Turkish, kesimeg/Turkish-synthetic-personas, MarulAI/Marul-SFT-TR, Enes Deniz Turkish Daily Dialogues 5K y ceyyyh/turkce_masallar_extended) junto con un corpus privado generado a partir de una campaña del autor. Las tareas cubiertas incluyen narración de resultados, voz de NPC, lectura de intenciones, transiciones temporales, comercio, testimonios, noticias y prosa. El contenido sexual fue filtrado del conjunto de entrenamiento.

## Capacidades

- Generación de texto narrativo en turco para rol y dirección de juego.
- Narración de escenas sin tomar decisiones por el jugador.
- Interpretación de NPC con voces y personalidades diferenciadas.
- Seguimiento de resultados, transiciones temporales y registro de eventos de partida.
- Gestión de mecánicas ligeras: comercio, testimonios, noticias dentro de la ficción.
- Formato de entrada estructurado: texto plano para diálogo, `*...*` para acciones y `(...)` para intervenciones fuera de personaje (OOC).
- Plantilla de chat de Gemma 3 (uso de `<end_of_turn>` como token de parada).
- No soporta tool calling ni function calling.
- No tiene modo de razonamiento explícito ni capacidades multimodales (aunque el base Gemma 3 sí las tiene, este ajuste está orientado a texto).
- Monolingüe en turco: no está ajustado para otros idiomas.

## Casos de uso

- Dirección de juego en partidas de rol de mesa: el modelo actúa como master narrando escenas y gestionando NPC, usando el sistema de formato (texto plano, `*...*`, `(...)`) para separar diálogo, acción y OOC.
- Motor narrativo para videojuegos o aventuras conversacionales en turco: integrado mediante Ollama o llama.cpp, genera descripciones de escena y respuestas de NPC en tiempo real con latencia propia de un 12B cuantizado a Q4_K_M.
- Generación de contenido para campañas: creación de trasfondos, descripciones de localizaciones, diálogos de personajes secundarios y eventos de mundo en turco.
- Prototipado de asistentes narrativos locales: al ejecutarse en Ollama con un Modelfile, permite iterar sobre prompts de sistema que definen mundo, personajes y reglas sin depender de APIs externas.
- Herramienta educativa o de escritura creativa: apoyo a autores turcos para desarrollar diálogos y escenas con consistencia de personaje.
- Evaluación de ajustes finos en idiomas de bajos recursos: sirve como referencia reproducible (adaptador LoRA + GGUF) para investigar QLoRA sobre Gemma 3 en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo de entrenamiento reportado es la pérdida de evaluación, que descendió de 1,83 a 0,59. No hay métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de rol o de turco.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa ~7,3 GB en disco; en inferencia se necesita aproximadamente esa cifra más overhead de contexto (con num_ctx 16384 el consumo de KV cache añade varios GB adicionales, dependiendo de la implementación).
- GPU recomendadas: para Q4_K_M con contexto amplio, una GPU con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090) permite ejecución cómoda; para contexto 16384 completo conviene 16 GB o más. En A100/H100 sobra capacidad y se puede servir en paralelo.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más con Q4_K_M y contexto moderado; en GPUs de 8 GB habría que reducir contexto o cuantizar más agresivamente.
- Opciones de despliegue: Ollama (la model card incluye Modelfile de ejemplo), llama.cpp (formato GGUF), y en general cualquier runtime compatible con GGUF. El adaptador PEFT puede cargarse con la librería `peft` sobre el base en transformers si se prefiere safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daevrim RP Gemma3 12B TR | 12B | No disponible (config sugerida 16384) | Rol/GM en turco | Gemma | Hugging Face (PEFT + GGUF) |
| google/gemma-3-12b-it | 12B | No disponible en la información | Instrucciones generales, multimodal | Gemma | Hugging Face |
| Otros ajustes de rol en turco sobre Gemma/Llama | No disponible | No disponible | Rol en turco | Variable | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas frente a alternativas equivalentes en la información proporcionada. La comparación más directa es con el modelo base google/gemma-3-12b-it: Daevrim hereda su tamaño y arquitectura, pero está especializado en rol en turco y ha perdido (o no ha sido ajustado para) capacidades multimodales y de function calling.

## Limitaciones y advertencias

- Alucinación de cifras y registros: el autor advierte que el modelo puede inventar números y datos de seguimiento en conversaciones largas.
- Deriva estilística: tendencia ocasional a un registro poético no deseado en contextos de juego.
- Consistencia limitada en conversaciones extensas: siendo un 12B, su coherencia a largo plazo queda por debajo de modelos API de mayor tamaño.
- Sin soporte de tool calling ni function calling: no es adecuado para pipelines que requieran invocar herramientas.
- Monolingüe en turco: no está ajustado para castellano ni otros idiomas; su uso fuera del turco degradará la calidad.
- Sesgo de dominio: parte del corpus de entrenamiento proviene de una única campaña del autor, por lo que el modelo puede inclinarse hacia el tono y la ambientación de ese mundo.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google; es necesario revisar ambas antes de desplegar en producción.
- Contenido sexual filtrado del entrenamiento, pero no hay garantía de que el modelo no genere contenido inapropiado en contextos de rol.
- Sin benchmarks públicos: no hay evidencia cuantitativa de rendimiento más allá de la pérdida de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Poyrax/Daevrim-RP-Gemma3-12B-TR
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Datasets citados:
  - https://huggingface.co/datasets/zonay/turkish-instruct-50k
  - https://huggingface.co/datasets/esat-krky/TinyStories_Turkish
  - https://huggingface.co/datasets/kesimeg/Turkish-synthetic-personas
  - https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
  - https://huggingface.co/datasets/ceyyyh/turkce_masallar_extended
