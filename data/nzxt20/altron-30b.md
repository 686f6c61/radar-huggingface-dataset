# nzxt20/altron-30b

## Resumen
Altron 30B PUB1 es un ajuste fino (LoRA) del modelo MoE Qwen3-30B-A3B-Instruct-2507 de Alibaba, desarrollado por nzxt20 como cerebro offline de un asistente personal para Mac denominado Altron. El objetivo principal del ajuste no es mejorar las capacidades generales, sino calibrar la abstención: cuando la respuesta no está en el texto proporcionado, el modelo lo declara con mucha más frecuencia que la versión base en lugar de inventarla (55% a 83% en pruebas propias). Con 30.532.122.624 parámetros totales y una ventana de contexto heredada de la familia Qwen3-30B-A3B, se distribuye en un único GGUF Q4_K_M de 18,6 GB orientado a Ollama y a Mac Apple Silicon con 32 GB de RAM o más. Es relevante porque demostrar que un ajuste LoRA de rango 16 con 1684 ejemplos y menos de 1000 pasos puede corregir un comportamiento de fiabilidad específico en un MoE de 30B, lo que abarata el entrenamiento de asistentes locales orientados a agentes con uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3-30B-A3B-Instruct-2507) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (el modelo base Qwen3-30B-A3B activa ~3B, dato no confirmado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicación) |
| Idiomas soportados | ru, en, uz |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`altron-30b-pub1.gguf`) |

## Arquitectura y entrenamiento
El modelo es un fine-tune por LoRA de rango 16 (escala 2.0, learning rate 1e-5) del Qwen3-30B-A3B-Instruct-2507, ejecutado con MLX sobre un Mac M2 Max durante 842 pasos sobre 1684 ejemplos. Posteriormente se fusionaron los adaptadores y se cuantizó a Q4_K_M. No se reporta entrenamiento por refuerzo (RLHF/DPO); el ajuste es supervisado sobre datos abiertos.

Los datos de entrenamiento se componen de: SQuAD v2 (920 ejemplos, respuestas presentes y ausentes, CC BY-SA 4.0), textos de lectura de HotpotQA y TyDi QA con respuestas del modelo base verificadas contra la clave (192 ejemplos, CC BY-SA 4.0 / Apache-2.0), problemas de MATH con soluciones del modelo base verificadas contra la clave (366 ejemplos, MIT) y ejemplos de código de self-oss-instruct-sc2-exec-filter-50k (257 ejemplos, ODC-BY). Los recuentos incluyen 50 ejemplos de validación. No se emplearon datos personales ni salidas de modelos cerrados.

## Capacidades
- Generación de texto en conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y lectura comprensiva sobre contextos largos heredados del modelo base.
- Respuestas con abstención explícita cuando la información no aparece en el texto fuente.
- Resolución de problemas matemáticos y generación de código, con verificación de respuestas durante el entrenamiento.
- Soporte de tool calling / function calling (etiqueta `tool-use`), que en la distribución Altron permite delegar cálculos en Python, búsqueda y lectura de archivos, creación de documentos y Wikipedia offline opcional.
- Capacidades multilingües en ruso, inglés y uzbeko.
- Operación completamente offline en Mac Apple Silicon.
- Compatibilidad con Ollama y con el entorno de Claude Code (instalación guiada del cerebro Altron).

## Casos de uso
- Asistente personal offline en Mac: el modelo actúa como cerebro de Altron, respondiendo en local sin conexión a internet y con integración de herramientas locales mediante el instalador `zsh install.sh` (requiere 32 GB de RAM y ~40 GB de disco).
- Sistemas RAG con detección de contexto insuficiente: el principal logro del ajuste (83% de abstenciones correctas frente al 55% base) lo hace útil para pipelines donde es preferible decir "no está en los documentos" antes que alucinar una respuesta.
- Automatización de tareas con tool calling: integrado en agentes que delegan aritmética de números grandes en Python, leen o buscan archivos y crean documentos, gracias a que la distribución Altron incluye estas herramientas.
- Atención o asistencia en ruso y uzbeko: el modelo cubre ambos idiomas junto con inglés, lo que lo hace apto para productos multilingües en esos mercados; no obstante, el propio autor reporta debilidad en uzbeko (36% en el examen cerrado sin herramientas).
- Generación y asistencia de código local: el ajuste incluye 257 ejemplos de self-oss-instruct-sc2-exec-filter-50k y mantiene el rendimiento base en tareas de código dentro de un examen mixto (86,5% frente a 85,4% base).
- Educación y tutoría sobre textos fuente: útil para responder preguntas sobre documentos proporcionados donde la corrección de la abstención reduce respuestas inventadas en material didáctico.
- Investigación de agentes con presupuesto reducido: como caso de estudio reproducible de un LoRA de rango 16 sobre un MoE de 30B entrenado íntegramente en un Mac M2 Max con datos abiertos.

## Benchmarks y rendimiento
El autor publica únicamente evaluaciones propias a temperatura 0, mismas preguntas para modelo base y ajustado, ambos en Q4_K_M y sin herramientas:

| Test | Base | Altron 30B PUB1 |
|---|---|---|
| Dice "no está en el texto" cuando falta la respuesta (200 preguntas SQuAD v2 fuera de entrenamiento) | 55,0% | 83,0% |
| Examen cerrado mixto (1000) | 68,2% | 68,0% |
| Examen mixto: matemáticas, código, lógica, lectura, historia, instrucciones (993) | 85,4% | 86,5% |
| Habilidades previas conservadas (250) | 83,6% | 83,6% |

El autor indica que solo la primera diferencia es estadísticamente significativa. En el examen cerrado se reportan debilidades concretas sin herramientas: planificación 24%, uzbeko 36% y tareas de agente 41%. Cuando la respuesta sí está en el texto, la encuentra en el 77% de los 200 casos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el GGUF Q4_K_M ocupa 18,6 GB en disco; en Apple Silicon con memoria unificada el autor recomienda 32 GB de RAM o más y unos 40 GB de disco libre.
- GPU recomendadas: el desarrollo y la inferencia de referencia están pensados para Apple Silicon (probado en Mac M2 Max); para CUDA no se publican recomendaciones específicas, pero por tamaño serían necesarias GPU con al menos 24 GB (RTX 4090, A6000) o GPUs de datacenter (A100, H100) para mayor margen y contexto.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 de 24 GB con la cuantización Q4_K_M y contexto moderado; también en Macs con memoria unificada de 32 GB o superior.
- Opciones de despliegue: Ollama (`ollama create altron-30b-pub1 -f Modelfile`), llama.cpp/GGUF, MLX en Apple Silicon y el instalador propio del proyecto Altron; vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Altron 30B PUB1 (este) | 30,53B (MoE) | no disponible | 83% abstención correcta en SQuAD v2 (test propio); 68% examen cerrado mixto | Apache-2.0 | GGUF Q4_K_M en HF y Ollama |
| Qwen3-30B-A3B-Instruct-2507 (base) | 30,53B (MoE) | no disponible | 55% abstención correcta; 68,2% examen cerrado mixto | Apache-2.0 | safetensors + cuantizaciones en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: no se reportan sesgos específicos; al entrenarse solo con datos abiertos y sin salidas de modelos cerrados, se reducen sesgos heredados de terceros, pero se mantienen los del modelo base.
- Alucinación: el ajuste mejora la abstención pero no elimina errores; el modelo aún puede equivocarse y no conoce eventos recientes. El autor recomienda verificar respuestas importantes.
- Falsos negativos de abstención: con la respuesta presente, encuentra la respuesta en el 77% de los casos; a veces dice erróneamente "no está en el texto".
- Contexto e idioma: ventana de contexto no publicada; cubre ru, en y uz, con debilidad notable en uzbeko (36% en el examen cerrado sin herramientas). No está orientado a otros idiomas.
- Aritmética: sin herramientas puede fallar con números grandes; la distribución Altron deriva estas operaciones a Python.
- Restricciones de licencia: Apache-2.0 permite uso comercial, aunque el modelo base y los datasets tienen licencias propias (Apache-2.0, CC BY-SA 4.0, MIT, ODC-BY) que conviene revisar para redistribución.
- Caveat de producción: los benchmarks son propios, con muestras pequeñas (200, 250, 993 y 1000 preguntas) y el autor solo considera significativa la mejora en abstención; el rendimiento en el resto de tareas es prácticamente idéntico al base.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente con escasa validación externa.

## Enlaces
- Hugging Face: https://huggingface.co/nzxt20/altron-30b
- Repositorio Altron: https://github.com/Nzxt20/altron
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Datasets utilizados:
  - https://huggingface.co/datasets/rajpurkar/squad_v2
  - https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
  - https://huggingface.co/datasets/hotpotqa/hotpot_qa
  - https://huggingface.co/datasets/google-research-datasets/tydiqa
