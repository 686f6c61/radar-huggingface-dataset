# nzxt20/altron-14b

## Resumen

Altron 14B es un ajuste fino mediante LoRA del modelo Qwen3-14B (Apache-2.0), desarrollado por el usuario nzxt20 como cerebro local del asistente de voz personal Altron para macOS. El modelo cuenta con 14.768.307.200 parámetros (14,77 B, de los cuales 13,99 B corresponden al modelo sin embeddings) y está entrenado exclusivamente con datos abiertos sobre una arquitectura transformer de Qwen3-14B.

El objetivo es ofrecer un modelo ligero y local que responda de forma breve y directa, al estilo de un asistente de voz, en ruso (y en uzbeko cuando la pregunta se formula en uzbeko, e inglés cuando se pregunta en inglés). La relevancia de este lanzamiento radica en su enfoque de privacidad y despliegue local: se distribuye en cuantizaciones optimizadas para Mac de 16 GB de RAM (Q4 y MLX 4-bit), sin depender de servicios en la nube.

El modelo se publica bajo licencia Apache-2.0 y su entrenamiento se realizó íntegramente en un Mac con MLX, lo que lo convierte en un ejemplo de ajuste fino reproducible sobre hardware de consumo con datos y recetas documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-14B) con adaptadores LoRA fusionados |
| Parametros totales | 14.768.307.200 (14,77 B); 13,99 B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, matrices ajustadas en Q8_0) y MLX 4-bit |
| Idiomas soportados | Ruso (ru), uzbeko (uz), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con Modelfile para Ollama) y MLX (directorio mlx-4bit/) |

## Arquitectura y entrenamiento

Altron 14B es un ajuste fino LoRA de Qwen3-14B, un modelo transformer denso de 14,77 B de parámetros. La receta de entrenamiento emplea rango LoRA 32, escala 2.0, adaptadores en las proyecciones q/k/v/o y mlp.down_proj de las 40 capas, tasa de aprendizaje 1e-4 con decaimiento coseno, tamaño de lote 2 y longitud máxima de 768 tokens. El entrenamiento se ejecutó con `mlx_lm lora` sobre Qwen3-14B en cuantización q8, y el mejor checkpoint según pérdida de validación se fusionó al 50 % de fuerza (escala 1.0). El script de entrenamiento (`tools/own_brain_public.py`) está disponible en el repositorio de Altron.

Los datos de entrenamiento son exclusivamente abiertos: aproximadamente 700 tareas de razonamiento de BIG-bench resueltas por Qwen3-14B local, unas 260 de TruthfulQA, unas 1800 parejas de preguntas y respuestas de artículos de Wikipedia en ruso generadas por Qwen3, unas 370 parejas de frases uzbeko-ruso de Tatoeba, unas 370 instrucciones de código de bigcode/self-oss-instruct-sc2 y nvidia/OpenCodeInstruct, unas 300 respuestas de modelos maestros abiertos (NVIDIA Nemotron, Qwen), unas 100 preguntas y respuestas generales de Qwen3-8B local y unas 550 filas de identidad de Altron, comandos de voz y plantillas aritméticas. No se usaron datos personales ni salidas de Claude, GPT/ChatGPT/Codex, Gemini o Grok. Cada fila fue escaneada para detectar nombres, correos, teléfonos, rutas, claves y nombres de modelos en la nube, con 0 coincidencias.

## Capacidades

- Generación de texto breve y directa, con estilo de asistente de voz.
- Razonamiento y resolución de tareas lógicas (entrenado con tareas de BIG-bench).
- Conocimiento factual en ruso (derivado de Wikipedia en ruso).
- Veracidad mejorada (entrenado con TruthfulQA).
- Generación de código a partir de instrucciones (datos de bigcode y NVIDIA OpenCodeInstruct).
- Traducción y respuesta en uzbeko y ruso (pares de Tatoeba).
- Plantillas aritméticas con respuestas calculadas por código.
- Multiidioma: ruso, uzbeko e inglés, respondiendo en el idioma de la pregunta.
- Capacidades de asistente de voz: identidad de Altron y comandos de voz.
- No se ha documentado soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de voz local en macOS: el modelo actúa como cerebro del asistente Altron, gestionando comandos de voz y respuestas breves en ruso, uzbeko o inglés, con despliegue local en un Mac de 16 GB mediante Ollama o MLX.
- Atención al cliente en ruso y uzbeko: puede gestionar conversaciones multi-turno breves en ambos idiomas, aprovechando el entrenamiento con pares de Tatoeba para usuarios de Asia Central.
- Generación de código en entornos locales: las instrucciones de código de bigcode y NVIDIA OpenCodeInstruct permiten asistir en tareas de programación dentro de un Mac sin conexión a la nube.
- Privacidad y cumplimiento normativo: al ejecutarse íntegramente en local y no enviar datos a servicios externos, es adecuado para entornos donde los datos no pueden salir del dispositivo.
- Educación y consultas factuales en ruso: el conocimiento extraído de Wikipedia en ruso permite responder preguntas factuales con atribución CC BY-SA 4.0 si se redistribuye el dataset.
- Prototipado de asistentes de voz: la receta LoRA documentada y el script de entrenamiento permiten reproducir y adaptar el ajuste fino a otros dominios o idiomas con hardware de consumo.
- Tareas aritméticas y de razonamiento: las plantillas aritméticas calculadas por código y las tareas de BIG-bench lo hacen útil para consultas numéricas y lógicas sencillas.

## Benchmarks y rendimiento

Se han publicado resultados parciales en la model card, medidos en el mismo Mac con un juez local `qwen3:14b` (puntuación 0–10 por respuesta) y con preguntas que no están en el conjunto de entrenamiento. La tabla publicada muestra los resultados de Qwen3-14B base en el banco de lógica (968 de 1140, 85 %), pero los valores de Altron 14B aparecen como marcadores de posición (`GENERAL_PUB` y `LOGIC_PUB`) sin cifras concretas.

| Modelo | Banco general (232 preguntas, /2320) | Banco de lógica (114 tareas, /1140) |
|---|---|---|
| Qwen3-14B (base) | No disponible | 968 (85 %) |
| altron-14b-public | No disponible (marcador GENERAL_PUB) | No disponible (marcador LOGIC_PUB) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para la versión GGUF Q4_K_M (con matrices ajustadas en Q8_0) y aproximadamente 8 GB para la versión MLX 4-bit.
- GPU recomendadas: Apple Silicon (Mac con 16 GB de RAM para Q4; se anuncia una versión Q8 para Mac de 32 GB o más). No se especifican GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: sí, en Mac con 16 GB de memoria unificada mediante la versión Q4; la versión MLX 4-bit ocupa unos 8 GB.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp (formato GGUF) y MLX (mlx-lm) en Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Altron 14B | 14,77 B (denso) | No disponible | Banco de lógica: no disponible (marcador); banco general: no disponible | Apache-2.0 | GGUF y MLX en Hugging Face |
| Qwen3-14B (base) | 14,77 B (denso) | No disponible | Banco de lógica: 968/1140 (85 %) | Apache-2.0 | Hugging Face |
| Qwen3-8B (usado como generador de datos) | 8 B (denso) | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de 14 B, puede equivocarse, especialmente en eventos recientes y cifras exactas.
- Está orientado a respuestas breves de asistente de voz; no está diseñado para respuestas extensas o razonamiento profundo.
- La longitud de contexto no está documentada en la información disponible.
- El conocimiento factual proviene de Wikipedia en ruso bajo licencia CC BY-SA 4.0: si se redistribuye el dataset, deben mantenerse la atribución y la misma licencia. Los pesos del modelo se publican bajo Apache-2.0.
- Los resultados de benchmarks de Altron 14B no están completos (marcadores sin cifras), por lo que no se puede verificar su rendimiento frente a la base.
- El modelo aprende de las peticiones del usuario solo en local (opcional y desactivable); nada se envía al repositorio.
- No se ha documentado soporte de tool calling, agentes ni visión en la información disponible.
- El soporte multilingüe se limita a ruso, uzbeko e inglés; otros idiomas no están cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nzxt20/altron-14b
- Repositorio del proyecto Altron: https://github.com/nzxt20
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- BIG-bench: https://github.com/google/BIG-bench
- TruthfulQA: https://github.com/sylinrl/TruthfulQA
- Tatoeba: https://tatoeba.org
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Wikipedia en ruso: https://ru.wikipedia.org
