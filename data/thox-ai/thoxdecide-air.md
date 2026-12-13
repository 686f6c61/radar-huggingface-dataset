# Thox-ai/ThoxDecide-Air

## Resumen

ThoxDecide-Air es un modelo de decisión y enrutamiento (routing) de aproximadamente 0,6 mil millones de parámetros desarrollado por Thox-ai, obtenido mediante fine-tuning de Qwen/Qwen3-0.6B. Su propósito no es la generación de texto libre, sino responder preguntas tipadas del contrato ThoxMind (noul, choice y score) devolviendo probabilidad por opción, confianza y entropía a partir de un único forward pass, de modo que en las rutas de decisión el número de tokens generados es cero. Está diseñado para ejecutarse en dispositivos de borde de la gama ThoxAir, con un suelo de 2 GB de RAM.

El modelo se distribuye principalmente como GGUF Q8_0 de 639 MB y está pensado para servirse con llama.cpp y Ollama detrás del servidor ThoxMind. Una sola instancia cubre tanto las decisiones como el chat en el nivel Air. Según la model card, el artefacto publicado es un baseline documentado y no promocionado: de las barreras pre-registradas del programa, cinco no se alcanzaron, todas en la familia de calibración/discriminación, y se publican explícitamente en la tabla de evaluación.

La relevancia actual reside en su enfoque: un modelo pequeño, con licencia Apache-2.0, orientado a latencia y consumo mínimos en hardware embebido (Allwinner A733, placas XIAO ESP32-S3 Sense, RV1103), que sustituye a un LLM generativo en tareas de clasificación y enrutamiento donde no hace falta producir texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parámetros totales | 751.632.384 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 (ThoxAir) / 32.768 (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantización | Q8_0 (GGUF); safetensors en el repo |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only estándar, sin modificaciones arquitectónicas propias: la model card indica que es un modelo de arquitectura estándar sin metadatos GGUF específicos de decisión. La lectura de decisiones se realiza mediante una capa de lectura compatible con systemone (`systemone_shim.py`), que renderiza cada pregunta con el formato `prompt.py` de la familia base y lee las log-probabilidades de los tokens de opción, el mismo renderizado con el que se entrenó el modelo.

El entrenamiento se realizó sobre el dataset privado `Thox-ai/thoxmind-decision-sft`, versión train v2, con 6.552 filas: 5.892 filas de decisión (choice 2.909, noul 2.157, score 826) repartidas entre familias de triaje, batería de routing, catálogo de rutas, guardarraíles, extracción, placement, escalado y límites de score, más 660 filas de preservación de chat. La model card menciona dos intentos de entrenamiento contra barreras pre-registradas: el intento 1 es el artefacto publicado y el intento 2 (destilación) se conserva como alternativo documentado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Respuesta a preguntas tipadas ThoxMind en formato noul, choice y score, con probabilidad por opción, confianza y entropía en un único forward pass.
- Rutas de decisión con cero tokens generados (`tokens_generated = 0`).
- Llamada a funciones (tool calling) en formato nativo: 65,8 % de llamada nativa y 34,2 % de coincidencia exacta sobre 146 prompts retenidos.
- Abstención correcta: 100 % de no-llamada cuando ninguna herramienta ofrecida aplica (100 preguntas).
- Razonamiento aritmético y matemático básico: GSM8K 30,7 %, MATH niveles 1–4 36,0 %.
- Razonamiento de sentido común y científico: ARC-Challenge 54,0 %.
- Preservación de chat conversacional, gracias a las 660 filas específicas del dataset de entrenamiento.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking activado durante la evaluación estándar de THOX.

## Casos de uso

- Enrutamiento de peticiones en el borde: clasificar cada consulta entrante en una de las rutas del catálogo (triaje, escalado, placement) sin generar texto, lo que reduce el coste a un forward pass y permite desplegarlo en el suelo de 2 GB de RAM de ThoxAir.
- Triaje y escalado en atención al cliente: decidir si una conversación se resuelve localmente o se escala a un modelo mayor o a un humano, usando la confianza y la entropía devueltas para fijar umbrales de escalado.
- Guardarraíles locales: evaluar si una petición cae dentro de las políticas permitidas (score/noul) antes de invocar herramientas o modelos externos, con abstención del 100 % cuando no aplica ninguna herramienta.
- Selección de herramientas en agentes: dado un conjunto de funciones ofrecidas, elegir la más adecuada (65,8 % de llamada nativa) en pipelines de agentes de varios pasos ejecutados en dispositivo.
- Extracción estructurada y placement: asignar campos o ubicaciones a partir de texto de entrada en flujos de formularios y dispositivos, aprovechando el formato tipado de salida.
- Chat local en dispositivos ThoxAir/ThoxMini: una única instancia GGUF sirve decisiones y conversación, lo que simplifica el despliegue en placas Allwinner A733 con 4 o 12 GB de RAM.
- Clasificación de bajo consumo en placas embebidas (XIAO ESP32-S3 Sense, RV1103 en ThoxKey): el modelo se ejecuta con Ollama 0.40.17 probado y un pico de RAM medido de 1.723 MB en ThoxAir y 4.604 MB en el resto de niveles.

## Benchmarks y rendimiento

Evaluación estándar de THOX ejecutada el 2026-12-03 sobre el modelo Ollama publicado, 150 ítems por conjunto, thinking activado, semilla por ítem y prompt de sistema plano. La model card no ofrece columna de modelo base (no se declara base medido).

| Test | Base | ThoxDecide-Air |
|---|---|---|
| GSM8K accuracy | no medido | 30,7 % |
| MATH L1–4 accuracy | no medido | 36,0 % |
| ARC-Challenge accuracy | no medido | 54,0 % |
| Tool calls: llamada nativa | no medido | 65,8 % |
| Tool calls: coincidencia exacta | no medido | 34,2 % |
| No llamada cuando no aplica herramienta | no medido | 100,0 % |
| GSM8K tokens de respuesta (mediana) | no medido | 40 |
| MATH tokens de respuesta (mediana) | no medido | 81 |
| ARC tokens de respuesta (mediana) | no medido | 18 |

La model card advierte que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates.

## Requisitos de hardware

- VRAM/RAM estimada: 1.723 MB de pico medido en ThoxAir (4 GB, contexto 8.192) y 4.604 MB en ThoxMini, ThoxClip y ThoxKey (12 GB, contexto 32.768), con Q8_0.
- Tamaño del artefacto: GGUF Q8_0 de 639 MB (639.447.008 bytes).
- GPU recomendadas: no disponible; el diseño apunta a CPU y placas embebidas (Allwinner A733, XIAO ESP32-S3 Sense, RV1103 en ThoxKey).
- Cabe en GPU de consumo: no hay datos específicos de GPU; por tamaño (0,75B parámetros, 639 MB en Q8_0) es viable en cualquier GPU de consumo moderna, aunque la model card no lo documenta.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxdecide-air`, probado en Ollama 0.40.17), llama.cpp detrás del servidor ThoxMind con la capa de lectura `systemone_shim.py`; el repo incluye safetensors además del GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-Air | 0,75B | 8.192 / 32.768 | Decisión y routing tipado, GGUF en borde | Apache-2.0 | Hugging Face (repo con GGUF y safetensors) |
| Qwen3-0.6B (base) | 0,6B | no disponible en la información | Generación de texto general | no disponible en la información | Hugging Face |
| ThoxDecide-3B | ~3B (según la model card) | no disponible | Variante mayor de la misma familia | no disponible en la información | Referenciado en la model card |

La información proporcionada no incluye resultados de benchmarks de los modelos comparables, por lo que no es posible comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Baseline no promocionado: la model card indica que cinco barreras pre-registradas no se alcanzaron, todas en la familia de calibración/discriminación; el modelo no debe tratarse como un artefacto promocionado.
- Calibración y discriminación limitadas: la coincidencia exacta en tool calling es del 34,2 %, lo que implica un margen de error alto en la selección de herramienta.
- Rendimiento moderado en razonamiento: GSM8K 30,7 % y MATH L1–4 36,0 %, insuficientes para tareas matemáticas exigentes.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Contexto limitado a 8.192 tokens en ThoxAir y 32.768 en el resto de niveles.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de decisión mitiga parte del riesgo al no generar texto, pero el modo chat no está evaluado en ese aspecto.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0, que permite uso comercial; sin embargo, la model card indica que el repo permanece privado hasta una decisión explícita del fundador, lo que condiciona la disponibilidad real.
- La evaluación se realizó en un único PC con conjuntos pequeños, por lo que los números tienen incertidumbre de ±4 a ±7 puntos.
- Requiere la capa de lectura `systemone_shim.py` para el modo decisión, ya que el GGUF no incluye metadatos específicos de decisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-Air
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/Thox-ai/thoxmind-decision-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante mayor de la familia: https://huggingface.co/Thox-ai/ThoxDecide-3B
