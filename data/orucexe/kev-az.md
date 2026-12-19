# orucexe/kev-az

## Resumen

Kev-AZ es un modelo de decisión en azerbaiyano desarrollado por el usuario orucexe, consistente en un adaptador LoRA y una cabeza de decisión Kev entrenados sobre el backbone Qwen3.5 de 0,8B parámetros (publicado por jaredpalmer como Kev-0.8B). A diferencia de un modelo generativo, Kev-AZ recibe un estado textual y una pregunta con opciones predefinidas, y devuelve una distribución de probabilidad sobre las respuestas permitidas.

El modelo resuelve tareas de clasificación y enrutamiento estructurado en azerbaiyano mediante tres tipos de decisión: `choice` (probabilidades sobre opciones con nombre), `noul` (probabilidades sí/no) y `score` (probabilidades sobre niveles ordenados). Con 0,8B parámetros, su relevancia radica en ofrecer un clasificador ligero y desplegable en CPU para un idioma con escasa cobertura en el ecosistema de modelos abiertos.

Se trata de una versión experimental de investigación, según advierte el propio autor, por lo que debe validarse con datos propios antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.5-0.8B-Base) con adaptador LoRA y cabeza de decisión Kev |
| Parametros totales | 0,8B (backbone) más adaptador LoRA y cabeza de decisión |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye pesos ONNX y safetensors) |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (adaptador PEFT) |

## Arquitectura y entrenamiento

Kev-AZ se construye sobre el backbone Qwen3.5-0.8B-Base, un transformer decoder-only de 0,8B parámetros. Sobre él se aplica un adaptador LoRA y una cabeza de decisión específica del framework Kev, que transforma la salida del modelo en distribuciones de probabilidad sobre opciones, pares sí/no o niveles ordinales. El repositorio se distribuye como adaptador PEFT con pesos en safetensors y ONNX, y el runtime de Kev carga el backbone fijado en una revisión concreta.

El ajuste fino se realizó sobre 49.200 registros del split de entrenamiento del dataset `orucexe/azerbaijani-decision` (el 40,3% de los 121.965 registros totales del split). Los registros se repartieron en dos ejecuciones: 27.037 en la ejecución inicial y 22.163 en la continuación, con identificadores distintos entre ambos subconjuntos. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de texto en azerbaiyano mediante distribuciones de probabilidad sobre opciones.
- Decisiones de tipo `choice`: enrutamiento de mensajes a categorías con nombre (por ejemplo, departamentos de atención al cliente).
- Decisiones de tipo `noul`: verificación de si un pasaje respalda una afirmación (sí/no).
- Decisiones de tipo `score`: evaluación de solicitudes frente a escalas ordenadas de urgencia o severidad.
- Salida calibrada como distribución de probabilidad, lo que permite umbrales de confianza y abstención.
- Ejecución en CPU mediante el runtime de Kev, sin necesidad de GPU.
- No dispone de generación de texto libre, tool calling, capacidades de agente ni multimodalidad.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el texto del mensaje y una pregunta de tipo `choice` con los departamentos disponibles (entrega, facturación, acceso), y devuelve la probabilidad de cada uno para asignar el ticket al equipo correcto.
- Verificación de afirmaciones en azerbaiyano: con decisiones `noul`, se evalúa si un pasaje de documentación respalda una afirmación concreta, útil en pipelines de control de calidad de contenido.
- Triaje de urgencia: mediante decisiones `score`, se clasifican solicitudes entrantes en niveles ordenados (baja, media, alta) para priorizar colas de soporte.
- Moderación y clasificación de contenido: el modelo puede etiquetar textos breves en azerbaiyano según categorías predefinidas, con la ventaja de ejecutarse en CPU en entornos con recursos limitados.
- Clasificación de feedback de usuarios: análisis de encuestas o reseñas en azerbaiyano para extraer categorías de queja o satisfacción con probabilidades asociadas.
- Servicio local de decisiones: el runtime de Kev expone un endpoint HTTP (`/v1/systemone`) que permite integrar el modelo en servicios internos sin dependencias de nube ni GPU.
- Filtrado previo en pipelines de datos: descarte o etiquetado rápido de registros en azerbaiyano antes de procesos más costosos, aprovechando su bajo coste de inferencia.

## Benchmarks y rendimiento

El autor publica resultados en un benchmark propio de decisiones en azerbaiyano con 554 preguntas (200 de elección, 200 de sí/no y 154 ordinales). Todos los modelos recibieron las mismas preguntas, textos y orden de opciones, y se puntuaron con una clave de respuestas separada.

| Modelo | Parámetros | Choice (200) | Yes/No (200) | Ordinal score (154) | Overall (554) |
|---|---:|---:|---:|---:|---:|
| Kev-AZ | 0,8B | 59,50% | 62,00% | 57,14% | 59,75% |
| THX-02 | 4,54B | 66,00% | 69,50% | 32,47% | 57,94% |
| Perplexity Decider Flash | 4,54B | 65,00% | 68,50% | 34,42% | 57,76% |
| Kev-4B | 4B | 61,50% | 65,00% | 30,52% | 54,15% |
| Strands Decider 2B | 2B | 56,00% | 64,50% | 31,82% | 52,35% |
| Mapika Decider 2B | 1,88B | 55,00% | 60,50% | 29,22% | 49,82% |
| THX-01 | 322M | 38,50% | 54,50% | 16,88% | 38,27% |
| Laya Multilingual | 322M | 38,00% | 52,00% | 13,64% | 36,28% |

Kev-AZ obtiene la mejor precisión global (59,75%, 331/554) y el mejor resultado en decisiones ordinales (57,14%, 88/154), con 22,73 puntos porcentuales de ventaja sobre el siguiente modelo en esa categoría. THX-02 lidera en elección y sí/no. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 0,8B parámetros requiere aproximadamente 1,6 GB en fp16 y alrededor de 0,5-0,8 GB en cuantizaciones de 4 bits; el repositorio completo ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria compartida.
- Ejecución en CPU: soportada de forma nativa por el runtime de Kev (`--device cpu`), con Python 3.12 o 3.13 y `uv`.
- Opciones de despliegue: runtime de Kev con servidor HTTP integrado (`python -m kev.serve`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión global (benchmark azerbaiyano) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Kev-AZ | 0,8B | 59,75% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| THX-02 | 4,54B | 57,94% | no disponible | no disponible |
| Perplexity Decider Flash | 4,54B | 57,76% | no disponible | no disponible |
| Kev-4B | 4B | 54,15% | no disponible | no disponible |
| Strands Decider 2B | 2B | 52,35% | no disponible | no disponible |
| Mapika Decider 2B | 1,88B | 49,82% | no disponible | no disponible |

Kev-AZ es el modelo con menos parámetros de los que superan el 50% de precisión global en el benchmark del autor, y el único con ventaja clara en decisiones ordinales. Los modelos comparables de mayor tamaño (THX-02, Perplexity Decider Flash) obtienen mejores resultados en elección y sí/no, pero peores en ordinales.

## Limitaciones y advertencias

- Versión experimental: el autor la describe como prototipo temprano de investigación; sus resultados reflejan únicamente los benchmarks descritos y deben validarse con datos propios antes de usarla en producción.
- Cobertura lingüística limitada al azerbaiyano; no se garantiza rendimiento en otros idiomas.
- Riesgo de calibración deficiente: las probabilidades de salida no están verificadas fuera del benchmark publicado.
- Solo realiza tareas de decisión estructurada; no genera texto libre ni mantiene conversaciones multi-turno.
- No se documentan sesgos conocidos, pero el entrenamiento con el 40,3% de un split de dataset puede introducir sesgos de muestreo.
- Longitud de contexto no documentada, lo que limita el diseño de entradas largas.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del modelo desaconseja su uso directo en producción sin evaluación previa.
- Dependencia del runtime de Kev en una revisión concreta del repositorio (`65b1e763943ace53fd3a4aae00d8d08dbd849772`) y de una versión fijada del backbone Qwen3.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orucexe/kev-az
- Modelo base Kev-0.8B: https://huggingface.co/jaredpalmer/kev-0.8b
- Backbone Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Runtime de Kev: https://github.com/jaredpalmer/kev
- Dataset de entrenamiento: https://huggingface.co/datasets/orucexe/azerbaijani-decision
- Playground web: https://kev-az.orucs.net
- Manifiesto de evaluación: benchmark/manifest.json (en el repositorio del modelo)
- Desglose de puntuaciones: benchmark/scores.csv (en el repositorio del modelo)
