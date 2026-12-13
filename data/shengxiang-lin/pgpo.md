# Shengxiang-Lin/PGPO

## Resumen

PGPO es un adaptador LoRA publicado por Shengxiang-Lin que implementa el método descrito en el artículo "PGPO: Prototype-Guided Progressive Obfuscation for Privacy-Preserving LLM-Enhanced Recommendation". No se trata de un modelo de propósito general, sino de un componente especializado que aprende ofuscaciones basadas en palabras prototipo, conscientes de la topología del grafo de ítems, para permitir recomendaciones asistidas por LLM sin exponer los identificadores originales de los ítems. El adaptador se entrena sobre Qwen3-4B-Base, un transformer denso de 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba.

La relevancia del proyecto reside en el problema que aborda: los sistemas de recomendación que envían historiales de interacción a un LLM externo filtran información sensible sobre preferencias del usuario. PGPO propone sustituir los ítems por prototipos ofuscados que preservan las relaciones semánticas entre ellos, de modo que el LLM pueda seguir razonando sobre el historial sin recibir los identificadores reales. El adaptador se entrena con GRPO (Group Relative Policy Optimization) usando TRL y Unsloth, lo que lo sitúa en la familia de métodos de aprendizaje por refuerzo aplicados a la generación de texto.

El repositorio tiene un tamaño de 2,2 GB, coherente con un adaptador LoRA en safetensors sobre una base de 4B. La licencia es MIT y la librería declarada es PEFT. No se declaran idiomas soportados ni se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Base |
| Parametros totales | 4.000 millones (modelo base); rango y tamaño del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only denso de 4.000 millones de parámetros. PGPO no modifica la arquitectura del base: añade módulos LoRA entrenados mediante PEFT. El entrenamiento utiliza GRPO, un algoritmo de optimización por política relativa a grupos que se emplea habitualmente para ajustar modelos generativos con recompensas basadas en reglas o verificadores, en lugar de con pares de preferencia etiquetados. La implementación se apoya en TRL para el bucle de RL y en Unsloth para acelerar y reducir el consumo de memoria del ajuste.

El objetivo del entrenamiento es que el modelo genere sustituciones de ítems por palabras prototipo que mantengan la estructura topológica del grafo de interacciones. Es decir, dos ítems relacionados deben mapearse a prototipos semánticamente próximos, de forma que el LLM pueda razonar sobre el historial ofuscado sin perder señal útil para la recomendación. El artículo describe el proceso como "ofuscación progresiva", lo que sugiere un esquema por etapas, aunque el detalle de las etapas, el volumen de datos de entrenamiento y la composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto condicionada a la tarea de ofuscación de ítems para recomendación.
- Producción de palabras prototipo que preservan relaciones semánticas y topológicas entre ítems.
- Razonamiento sobre historiales de interacción ofuscados, orientado a mejorar la recomendación asistida por LLM.
- Entrenamiento con GRPO, lo que implica capacidad de seguir recompensas definidas por el investigador en la generación.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Recomendación con privacidad reforzada en producción: el adaptador transforma el historial de ítems de un usuario en prototipos ofuscados antes de enviarlo a un LLM, de modo que el proveedor del modelo no recibe identificadores reales de producto ni preferencias explícitas.
- Investigación en privacidad diferencial aplicada a sistemas de recomendación: sirve como referencia reproducible para comparar esquemas de ofuscación basados en prototipos frente a seudonimización simple o eliminación de atributos.
- Despliegue de recomendadores sobre LLM de terceros: al reducir la información sensible del prompt, facilita cumplir requisitos internos de minimización de datos cuando el LLM se consume como API externa.
- Experimentación con GRPO sobre modelos pequeños: el adaptador y el código asociado permiten estudiar cómo se comporta el ajuste por refuerzo en una base de 4B para tareas de generación estructurada.
- Integración en pipelines de e-commerce con catálogos grandes: la preservación de relaciones entre ítems permite que el LLM distinga categorías y afinidades aunque los nombres reales estén sustituidos, manteniendo la calidad de la recomendación.
- Evaluación académica de compromisos privacidad-utilidad: útil para medir la pérdida de precisión de recomendación a medida que aumenta el grado de ofuscación aplicado al historial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 2,2 GB en el repositorio; requiere cargar además el modelo base Qwen3-4B-Base.
- VRAM estimada para inferencia en FP16/BF16: en torno a 8-9 GB para el base de 4B más overhead de activaciones y del adaptador.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB; en 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: A100 o H100 para lotes grandes y despliegue concurrente; RTX 4090, RTX 3090 o L40S para inferencia y ajuste con Unsloth.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores con cuantización; en 4 bits también en GPUs de 8 GB.
- Opciones de despliegue: PEFT + Transformers, vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGPO (este) | 4B base + LoRA | no disponible | Ofuscación de ítems para recomendación con privacidad | MIT | Hugging Face, 0 descargas |
| Qwen3-4B-Base | 4B | no disponible en la informacion | Modelo base generalista | Apache 2.0 (según el base) | Hugging Face, ampliamente usado |
| Adaptadores LoRA de recomendación con LLM | variable | variable | Ajuste supervisado o RL para ranking | variable | Repositorios de investigación |
| Esquemas de seudonimización clásicos | no aplica | no aplica | Sustitución de identificadores sin modelo | no aplica | Bibliotecas de privacidad |

La comparación directa con otros adaptadores de privacidad en recomendación no está disponible en la información proporcionada, ya que no se han publicado métricas ni se identifican alternativas equivalentes en la model card.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: sin el base Qwen3-4B-Base no funciona.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- No hay benchmarks publicados, por lo que no puede verificarse la calidad de la ofuscación ni la preservación de utilidad en recomendación.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Riesgo de alucinación inherente al modelo base: los prototipos generados pueden no corresponder a relaciones semánticas reales del catálogo.
- La privacidad no está garantizada formalmente: la ofuscación por prototipos no equivale a privacidad diferencial con garantías matemáticas, y podría ser vulnerable a ataques de inferencia sobre el historial.
- Licencia MIT: permite uso comercial, pero conviene revisar también la licencia del modelo base Qwen3-4B-Base, que puede imponer condiciones adicionales.
- El tamaño del adaptador (2,2 GB) sugiere un rango LoRA relativamente alto; el consumo de memoria en inferencia puede ser mayor de lo habitual para un adaptador.
- No hay información sobre el dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura de dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shengxiang-Lin/PGPO
- Artículo: https://huggingface.co/papers/2611.23236
- Código: https://github.com/Shengxiang-Lin/PGPO
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Base
