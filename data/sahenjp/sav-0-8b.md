# sahenjp/Sav-0.8B

## Resumen

Sav-0.8B es un modelo de decisión ligero y calibrado desarrollado por sahenjp, obtenido mediante fine-tuning de Qwen/Qwen3.5-0.8B. Su propósito no es la generación libre de texto, sino responder preguntas estructuradas de tipo sí/no (etiquetadas como "Noul"), elección múltiple ("Choice") y numéricas ("Score") en un único paso forward, devolviendo probabilidades calibradas. Está pensado para ejecutarse de forma autónoma en CPU o en GPUs pequeñas, o como primera etapa rápida dentro de una cascada 0.8B -> 4B junto a su modelo companion Sav-4B.

Con 752 millones de parámetros y un tamaño de repositorio de 1,4 GB, el modelo se distribuye principalmente en formato GGUF (cuantizaciones Q8_0 y Q4_K_M) y está orientado a servir mediante llama.cpp. Su relevancia radica en ofrecer un clasificador de decisiones de baja latencia (77,8 ms de mediana en GPU local) con requisitos mínimos de hardware (2 GB de VRAM o CPU con 1 GB de RAM), lo que lo hace adecuado para filtrado previo, enrutamiento o evaluación rápida de hipótesis en pipelines.

La licencia es Apache-2.0, tanto del modelo como del modelo base, lo que facilita su uso comercial. Los idiomas declarados son inglés y japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder fine-tuneado de Qwen/Qwen3.5-0.8B (detalles de atención no disponibles) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (774 MiB, por defecto) y Q4_K_M (510 MiB) |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (principal); carpeta `merged/` con tokenizer, chat template y parámetros de calibración (~12 MiB) |

## Arquitectura y entrenamiento

Sav-0.8B parte de Qwen/Qwen3.5-0.8B, un transformer decoder de 752 millones de parámetros, y se fine-tunea como modelo de decisión de un solo paso forward. La innovación principal es la calibración de probabilidades para tres formatos de pregunta estructurada: sí/no ("Noul"), elección múltiple ("Choice") y puntuación numérica ("Score"). La carpeta `merged/` incluye los parámetros de calibración junto con el tokenizer y la plantilla de chat, lo que sugiere que la calibración se aplica en post-procesado sobre las salidas del modelo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla si el fine-tuning fue supervisado, por preferencias o mediante destilación. El modelo está empaquetado para inferencia con llama.cpp a través de un servidor compatible con endpoints, y el repositorio de código incluye scripts de configuración, descarga y servicio (`setup_llama_server.sh`, `download_models.sh`, `serve_gguf.sh`).

## Capacidades

- Clasificación de decisiones binarias sí/no con etiqueta "Noul" y probabilidad calibrada.
- Respuesta a preguntas de elección múltiple ("Choice") en un único paso forward.
- Producción de puntuaciones numéricas ("Score") calibradas.
- Ejecución en CPU o GPU pequeña con requisitos mínimos (1 GB de RAM en CPU, 2 GB de VRAM en GPU).
- Integración como primera etapa de una cascada 0.8B -> 4B con Sav-4B.
- Servicio mediante llama.cpp con endpoints compatibles y cliente Python (`SavClient`).
- Soporte de conversación (tag `conversational` en Hugging Face).
- Idiomas: inglés y japonés.
- No se documentan capacidades de generación libre, código, matemáticas avanzadas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Filtrado previo en pipelines de moderación: el modelo evalúa en un solo paso si un contenido cumple una política binaria, con latencia de decenas de milisegundos, lo que permite descartar casos triviales antes de llamar a un modelo mayor.
- Enrutamiento de consultas: dado un conjunto de categorías, el modelo responde en formato "Choice" qué ruta corresponde a cada entrada, actuando como clasificador de bajo coste en un sistema de atención al cliente.
- Primera etapa de una cascada de razonamiento: combinado con Sav-4B, resuelve las decisiones fáciles con el modelo de 0,8B y deriva al de 4B solo los casos de baja confianza, reduciendo el coste medio por consulta.
- Evaluación automática de hipótesis: puntúa afirmaciones con el formato "Score" para tareas de validación de hechos o scoring de respuestas en pipelines de anotación.
- Clasificación de tickets o correos: asigna etiquetas binarias o categóricas a mensajes entrantes en inglés o japonés, con despliegue en CPU en servidores sin GPU.
- Experimentación académica en calibración: al publicarse los parámetros de calibración en `merged/`, sirve como referencia para estudiar la calibración de probabilidades en modelos pequeños de decisión.
- Servicio local en entornos con recursos limitados: al caber en 2 GB de VRAM o en CPU con 1 GB de RAM, puede desplegarse en dispositivos edge o portátiles para decisiones interactivas.

## Benchmarks y rendimiento

| Métrica | Sav-0.8B (Q8_0) |
|---|---|
| JevBench-231 (suite de 231 decisiones estructuradas) | 69,3% |
| Latencia P50 en GPU local | 77,8 ms |
| Hardware mínimo | 2 GB de VRAM o CPU (1 GB de RAM) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB con Q4_K_M (510 MiB de pesos) y unos 1,5 GB con Q8_0 (774 MiB de pesos), más overhead del servidor llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; el autor indica 2 GB de VRAM como mínimo. No se especifican modelos concretos (RTX 4090, A100, H100) en la información disponible.
- CPU: funciona en CPU con 1 GB de RAM como mínimo.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: llama.cpp mediante el servidor incluido en el repositorio (`serve_gguf.sh`), con endpoints compatibles y cliente Python `SavClient`. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia: P50 de 77,8 ms en GPU local con Q8_0. No se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sav-0.8B | 752 M | no disponible | Decisión estructurada calibrada (sí/no, choice, score) | Apache-2.0 | GGUF en Hugging Face, código en GitHub |
| Sav-4B | no disponible | no disponible | Decisión estructurada, etapa superior de la cascada | no disponible | Hugging Face (sahenjp/Sav-4B) |
| Qwen/Qwen3.5-0.8B | 0,8 B (aprox.) | no disponible | Modelo base generativo | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de decisión calibrada en la misma categoría. La comparación con Sav-4B se limita a su papel como etapa superior de la cascada, sin datos de parámetros ni rendimiento.

## Limitaciones y advertencias

- El modelo está diseñado para decisiones estructuradas, no para generación libre de texto; usarlo como modelo conversacional general produciría resultados pobres.
- Solo se declaran inglés y japonés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni evaluación de robustez fuera de JevBench-231.
- La longitud de contexto no está publicada, lo que impide planificar su uso con entradas largas.
- La calibración de probabilidades está entrenada para los formatos "Noul", "Choice" y "Score"; aplicar el modelo a otros formatos de pregunta invalida la calibración.
- El 69,3% en JevBench-231 implica que aproximadamente un tercio de las decisiones de la suite son incorrectas; no debe usarse como único mecanismo en decisiones críticas.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B, también Apache-2.0 según la información disponible.
- El soporte de despliegue documentado se limita a llama.cpp; no hay evidencia de compatibilidad con vLLM, TGI u otros servidores de inferencia.
- La fecha de creación del repositorio (2026-12-05) y el modelo base Qwen3.5 no permiten verificar en esta ficha la madurez del ecosistema asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahenjp/Sav-0.8B
- Modelo companion Sav-4B: https://huggingface.co/sahenjp/Sav-4B
- Repositorio de código y servidor API: https://github.com/sahenjp/sav
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
