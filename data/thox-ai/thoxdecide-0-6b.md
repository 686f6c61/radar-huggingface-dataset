# Thox-ai/ThoxDecide-0.6B

## Resumen

ThoxDecide-0.6B es un ajuste fino de Qwen/Qwen3-0.6B desarrollado por Thox-ai (THOX.ai) como modelo de decisión y enrutamiento para dispositivos de borde. A diferencia de un modelo generativo convencional, responde preguntas tipadas del contrato ThoxMind (`noul`, `choice`, `score`) devolviendo probabilidades por opción, confianza y entropía en un único paso hacia delante, con cero tokens generados en cada ruta de decisión. Está pensado para ejecutarse en hardware modesto (ThoxAir con 4 GB de RAM, Allwinner A733) mediante llama.cpp y Ollama.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B y se sirve con una única instancia GGUF que cubre tanto decisiones como chat en el nivel Air. La versión publicada es un "baseline documentado, no promocionado": según la model card, cinco de los umbrales preregistrados del programa no se alcanzaron, todos en la familia de calibración/discriminación, y se publican sin ocultarlos.

Es relevante ahora porque ocupa un nicho concreto: enrutamiento y triaje de baja latencia en el propio dispositivo, sin generación de tokens y con un contrato HTTP congelado (`POST /v1/thoxmind`). No compite en razonamiento general: de hecho, el ajuste degrada deliberablemente la precisión de razonamiento del modelo base para ganar velocidad y determinismo en tareas de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B), ajuste fino para decisión tipada |
| Parametros totales | 0.6B (según denominación del modelo; alcance del recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 en ThoxAir; 32.768 en ThoxMini, ThoxClip y ThoxKey |
| Tipos de cuantizacion | Q8_0 (GGUF); otros tipos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-0.6B y se ajusta mediante SFT sobre el dataset privado `Thox-ai/thoxmind-decision-sft` (train v2), compuesto por 6.552 filas: 5.892 de decisión (2.909 de tipo `choice`, 2.157 de tipo `noul`, 826 de tipo `score`) distribuidas entre familias de triaje, batería de enrutamiento, catálogo de rutas, guardarraíles, extracción, colocación, escalado y límites de score, más 660 filas de preservación de chat. Los datos son sintéticos y de autoría propia de THOX.

La innovación técnica principal no está en la arquitectura sino en el modo de lectura: al ser un modelo de arquitectura estándar sin metadatos GGUF específicos de decisión, la lectura de decisiones se realiza mediante una capa de lectura compatible con system-one (`systemone_shim.py`) que renderiza cada pregunta con el formato `prompt.py` de la familia base y lee las log-probabilidades de los tokens de opción. Así se obtiene probabilidad por opción, confianza y entropía sin generar tokens. Según la model card, hubo dos intentos de entrenamiento; el artefacto publicado corresponde al intento 1, y el intento 2 (destilación) se conserva como alternativo documentado.

## Capacidades

- Decisión tipada en formato ThoxMind: `noul` (sí/no), `choice` (selección entre opciones) y `score` (puntuación), con probabilidad por opción, confianza y entropía en un solo paso hacia delante.
- Cero tokens generados en las rutas de decisión (`tokens_generated = 0`), lo que reduce latencia y coste frente a un modelo generativo.
- Enrutamiento, triaje, escalado y colocación de peticiones en el propio dispositivo.
- Llamada a herramientas (tool calling): 65,8% de llamada nativa y 34,2% de coincidencia exacta en el conjunto de evaluación de 146 prompts retenidos.
- Abstención ante herramientas no aplicables: 100% de no-llamada cuando ninguna herramienta encaja (100 preguntas de evaluación).
- Preservación de chat: 660 filas de entrenamiento específicas para mantener capacidad conversacional en la misma instancia.
- Capacidades multilingües: solo inglés.
- Sin visión, audio ni modo de razonamiento extendido (el pensamiento se mantiene activado en la evaluación, pero las respuestas son muy cortas).

## Casos de uso

- Enrutamiento de peticiones en el borde: decidir a qué servicio, modelo o cola enviar cada consulta de usuario, usando el tipo `choice` con probabilidades por opción y umbral de confianza para escalar al backend cuando la entropía es alta.
- Triaje de soporte en dispositivo: clasificar tickets o mensajes entrantes por categoría y urgencia con el tipo `choice`, sin enviar datos a la nube, gracias a su ejecución local en ThoxAir (4 GB de RAM) con 8.192 tokens de contexto.
- Guardarraíles y filtrado previo: aplicar preguntas `noul` para bloquear o permitir acciones (por ejemplo, si una petición entra en política) antes de invocar un modelo mayor, con 100% de abstención cuando ninguna herramienta aplica.
- Selección de herramientas en agentes ligeros: elegir entre un catálogo de funciones con el tipo `choice` y devolver la herramienta y argumentos, adecuado para pipelines donde la latencia importa más que la coincidencia exacta (34,2% exacto, 65,8% de llamada nativa).
- Puntuación y priorización: usar el tipo `score` para ordenar colas de trabajo, candidatos o rutas por probabilidad, con confianza y entropía como señal de calidad.
- Chat local de una sola instancia: al servir decisiones y chat con el mismo GGUF en el nivel Air, se evita levantar un segundo proceso en hardware con 4 GB de RAM.
- Extracción y colocación de entidades: las familias de extracción y placement del dataset de entrenamiento permiten usar el modelo para asignar entradas a destinos predefinidos en flujos de automatización.

## Benchmarks y rendimiento

Evaluación estándar THOX, ejecutada el 2026-12-03 sobre el modelo publicado en Ollama 0.40.17, 150 ítems por conjunto, pensamiento activado, semilla por ítem y prompt de sistema plano.

| Test | Base (Qwen3-0.6B) | ThoxDecide-0.6B |
|---|---|---|
| Precisión GSM8K | 73,3% | 30,7% |
| Precisión MATH L1–4 | 66,7% | 36,0% |
| Precisión ARC-Challenge | 64,0% | 54,0% |
| Tool calls: llamada nativa realizada | 95,2% | 65,8% |
| Tool calls: coincidencia exacta | 34,2% | 34,2% |
| Sin llamada cuando ninguna herramienta encaja | 100,0% | 100,0% |
| Tokens de respuesta mediana en GSM8K | 703 | 40 |
| Tokens de respuesta mediana en MATH | 1.528 | 81 |
| Tokens de respuesta mediana en ARC | 482 | 18 |

El propio autor advierte que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que cifras cercanas deben tratarse como empates. Cinco umbrales preregistrados no se alcanzaron, todos en calibración/discriminación.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q8_0 ocupa 639 MB; el pico de RAM medido es de 1.723 MB en ThoxAir (contexto 8.192) y 4.604 MB en ThoxMini, ThoxClip y ThoxKey (contexto 32.768).
- GPU recomendadas: no se especifican; el diseño es para CPU de borde (Allwinner A733) y host PC. Cabe en cualquier GPU consumer con al menos 2 GB de memoria libre, aunque no es el objetivo.
- Cabe en GPU consumer: sí, en cualquier modelo con 2 GB o más (RTX 3050, RTX 4060, etc.), y en placas de borde con 4 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxdecide-0.6b`), llama.cpp y GGUF; el contrato se expone mediante el servidor ThoxMind (`POST /v1/thoxmind`).
- Latencia y throughput: no disponibles de forma explícita; la ventaja declarada es cero tokens generados en las rutas de decisión, lo que elimina el coste de decodificación autoregresiva en esas rutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-0.6B | 0.6B | 8.192 / 32.768 | Decisión tipada, 0 tokens generados | Apache-2.0 | Hugging Face, Ollama |
| Qwen/Qwen3-0.6B (base) | 0.6B | No disponible | Generación general | Apache-2.0 | Hugging Face |
| Thox-ai/ThoxDecide-3B | 3B | No disponible | Decisión tipada, variante mayor | No disponible | Hugging Face |

Frente a su base, ThoxDecide-0.6B pierde precisión de razonamiento (GSM8K 73,3% → 30,7%; MATH 66,7% → 36,0%) pero reduce drásticamente los tokens de respuesta (703 → 40 en GSM8K) y ofrece lectura de probabilidades por opción. No se dispone de datos de benchmarks de ThoxDecide-3B en la información proporcionada.

## Limitaciones y advertencias

- Degradación deliberada del razonamiento: GSM8K cae de 73,3% a 30,7% y MATH de 66,7% a 36,0% respecto al base; no es adecuado para matemáticas o razonamiento general.
- Coincidencia exacta en tool calling limitada al 34,2%, igual que el base; la llamada nativa baja del 95,2% al 65,8%.
- Cinco umbrales de calibración/discriminación no alcanzados según el autor; el modelo se publica como baseline documentado, no promocionado.
- Solo inglés; sin soporte multilingüe declarado.
- Riesgo de alucinación en las rutas de chat y en la selección de herramientas; la abstención es fiable (100%) solo cuando ninguna herramienta encaja.
- La lectura de decisiones depende de la capa `systemone_shim.py` y del formato `prompt.py` de la familia base; no hay metadatos GGUF específicos, lo que ata el despliegue al servidor ThoxMind.
- El dataset de entrenamiento es privado, lo que limita la auditoría externa de sesgos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar el estado de publicación (el repo se describe como privado hasta decisión del fundador) y las condiciones del contrato ThoxMind.
- Evaluaciones con conjuntos pequeños (±4 a ±7 puntos) y una sola ejecución; no tratar diferencias estrechas como significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/Thox-ai/thoxmind-decision-sft
- Variante mayor: https://huggingface.co/Thox-ai/ThoxDecide-3B
- Ejecución en Ollama: `ollama run Thox-ai/thoxdecide-0.6b`
