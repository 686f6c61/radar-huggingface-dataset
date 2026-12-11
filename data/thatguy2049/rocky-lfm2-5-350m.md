# thatguy2049/rocky-lfm2.5-350m

## Resumen

Rocky es un ajuste fino del modelo LFM2.5-350M de LiquidAI, desarrollado por el usuario thatguy2049. Se trata de un modelo de lenguaje de 354 millones de parámetros que actúa como guía conversacional dentro de la sala de pixel-art de un sitio web de portafolio personal. El modelo se ejecuta directamente en el navegador del visitante mediante wllama, lo que condiciona fuertemente su diseño: debe ser lo bastante pequeño y estar suficientemente cuantizado para correr en el cliente sin infraestructura de servidor.

El ajuste consiste en un adaptador LoRA de rango 8 entrenado durante dos pasadas sobre 811 ejemplos, orientado a reproducir el estilo de habla de Rocky y el conocimiento que el sitio expone sobre su autor. El adaptador se fusionó en los pesos del modelo base, y el resultado se convirtió a GGUF y se cuantizó a Q4_K_M. No se trata de un modelo de propósito general: el propio autor advierte que falla en conocimiento general y aritmética, y que el sitio web verifica sus respuestas antes de mostrarlas.

Su relevancia es limitada y muy específica: sirve como ejemplo de despliegue de un LLM pequeño en el navegador para una función conversacional acotada, no como modelo para tareas generales de razonamiento, código o matemáticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM2.5-350M; no se detalla en la información) |
| Parámetros totales | 354.483.968 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); adaptador LoRA en rango 8 antes de la fusión |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (cuantizado Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base LiquidAI/LFM2.5-350M, que no se describe en la información proporcionada; no se dispone de detalles sobre si emplea transformer estándar, atención lineal u otra variante. El proceso de ajuste documentado es un LoRA de rango 8 entrenado durante dos pasadas sobre 811 ejemplos, centrado en el estilo conversacional de Rocky y en el contenido del sitio sobre su autor. El adaptador se fusionó en los pesos del modelo base y el conjunto se convirtió a GGUF con cuantización Q4_K_M.

No se indica el número de tokens de entrenamiento, la composición del dataset más allá de los 811 ejemplos, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias; el valor técnico del artefacto está en el pipeline de ajuste, fusión y cuantización para despliegue en navegador.

## Capacidades

- Generación de texto conversacional en inglés, orientada a un personaje concreto (Rocky).
- Respuestas sobre el contenido del sitio web del autor (perfil, información del portafolio).
- Ejecución en el navegador del cliente mediante wllama, sin backend.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüe: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Conocimiento general y aritmética: explícitamente deficientes según el autor.

## Casos de uso

- Guía conversacional en un portafolio web: el modelo atiende a los visitantes dentro de la sala de pixel-art del sitio, respondiendo sobre el autor y su trabajo; su tamaño y cuantización Q4_K_M permiten cargarlo en el navegador vía wllama.
- Demostración de LLM en el cliente: sirve como referencia técnica para equipos que quieran desplegar un modelo conversacional sin servidor, mostrando el pipeline LoRA + fusión + GGUF Q4_K_M.
- Personajes con voz propia en experiencias interactivas: el ajuste sobre 811 ejemplos ilustra cómo dotar a un modelo pequeño de un estilo de habla consistente para un personaje.
- Asistente de onboarding en sitios estáticos: puede responder preguntas frecuentes sobre un proyecto o autor con contexto acotado, siempre con verificación de respuestas en el frontend.
- Prototipado rápido de chatbots de nicho: el bajo coste de entrenamiento (LoRA rango 8, dos pasadas) lo hace adecuado para experimentar con dominios muy pequeños.
- Base para ajustes posteriores: al ser un modelo de 354 M parámetros con licencia LFM v1.0, puede servir de punto de partida para otros LoRA de dominio específico, sujeto a los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 354 M parámetros en Q4_K_M el peso de los pesos ronda las décimas de GB (el repo completo ocupa 0,2 GB).
- GPU recomendadas: no aplica en su caso de uso principal, ya que se ejecuta en el navegador del visitante (CPU/GPU del cliente vía WebAssembly/WebGPU con wllama).
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU de consumo moderna puede alojarlo, aunque no se documentan requisitos concretos.
- Opciones de despliegue: wllama (navegador); al ser GGUF, es compatible con llama.cpp y potencialmente con Ollama, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rocky (LFM2.5-350M fine-tuned) | 354 M | no disponible | LFM v1.0 | Hugging Face (GGUF Q4_K_M) |
| LiquidAI/LFM2.5-350M (base) | 350 M (aprox.) | no disponible | LFM v1.0 | Hugging Face |
| Alternativas de ~350 M para navegador | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento general y aritmética deficientes, según reconoce el propio autor; no es apto para tareas de razonamiento o cálculo.
- Riesgo de alucinación alto en dominios fuera del sitio del autor; el sitio web verifica las respuestas antes de mostrarlas.
- Solo soporta inglés.
- Entrenado sobre un dataset muy pequeño (811 ejemplos, dos pasadas), lo que limita su generalización.
- Licencia LFM Open License v1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Longitud de contexto no documentada; no se recomienda para conversaciones largas sin verificación.
- Desarrollado por un autor individual, sin proceso de evaluación publicado ni benchmarks.
- El identificador de licencia en Hugging Face aparece como "other" con nombre "lfm1.0"; conviene consultar el archivo LICENSE del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thatguy2049/rocky-lfm2.5-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- wllama (runtime en navegador): no disponible en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
