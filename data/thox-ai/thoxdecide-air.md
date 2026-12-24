# Thox-ai/ThoxDecide-Air

## Resumen

ThoxDecide-Air (publicado tambien como ThoxDecide-0.6B) es un ajuste fino de Qwen/Qwen3-0.6B desarrollado por Thox-ai dentro de la familia ThoxMind. Su proposito no es generar texto libre, sino actuar como un modelo de decision: recibe una lista de opciones tipadas y devuelve una puntuacion de probabilidad por opcion sin emitir tokens generativos. Se presenta como un modelo de "system one" orientado a enrutado y seleccion rapida en dispositivos de borde.

El modelo deriva de un transformer denso de 0,6 mil millones de parametros con la ventana de contexto de la familia Qwen3, y se distribuye en cuantizaciones GGUF (Q4_K_M, Q8_0, BF16) y en safetensors, con soporte directo en Ollama y llama.cpp. Su relevancia actual radica en el nicho: modelos muy pequenos que sustituyen generacion por clasificacion probabilistica de opciones, reduciendo de forma drastica la longitud de respuesta (mediana de 40 tokens en GSM8K frente a 703 del modelo base) a costa de precision en tareas de razonamiento.

El entrenamiento se realizo sobre el dataset Thox-ai/thoxmind-decision-sft, y la evaluacion publicada por el autor muestra un intercambio claro: el modelo pierde precision en matematicas (GSM8K pasa del 73,3 % al 30,7 %) pero mantiene un 100 % de acierto al abstenerse de llamar a herramientas cuando ninguna encaja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (ajuste fino de Qwen/Qwen3-0.6B) |
| Parametros totales | No disponible de forma verificada; el modelo base es Qwen3-0.6B (0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en ThoxAir; 32.768 tokens en ThoxMini, ThoxClip y ThoxKey |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); safetensors en BF16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

ThoxDecide-0.6B es un ajuste fino supervisado (SFT) sobre Qwen/Qwen3-0.6B, un transformer denso de la familia Qwen3. El entrenamiento utiliza el dataset Thox-ai/thoxmind-decision-sft y esta orientado a una tarea concreta: puntuar opciones tipadas con probabilidades por opcion en lugar de generar texto. No se documenta en la informacion disponible el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion principal es funcional mas que arquitectonica: el modelo sustituye el bucle autoregresivo por una cabeza de decision sobre opciones predefinidas, lo que reduce la mediana de tokens de respuesta a 40 en GSM8K, 81 en MATH y 18 en ARC-Challenge. Los desarrolladores indican que el modelo base fue pensado para despliegue en hardware de borde, incluyendo placas Allwinner A733 y modulos XIAO ESP32-S3 Sense, con consumos de RAM medidos de 1.723 MB (contexto 8K) y 4.604 MB (contexto 32K) en Q8_0.

## Capacidades

- Decision entre opciones tipadas con probabilidades por opcion, sin generacion de tokens.
- Razonamiento basico y matematicas elementales (GSM8K 30,7 %, MATH niveles 1-4 36,0 %).
- Conocimiento general y preguntas de opcion multiple (ARC-Challenge 54,0 %).
- Llamada a herramientas: 65,8 % de llamadas nativas y 34,2 % de coincidencia exacta en 146 prompts retenidos.
- Abstencion fiable: 100 % de acierto al no emitir llamada cuando ninguna herramienta encaja (100 preguntas de control).
- Modo de razonamiento con etiquetas think, activado durante la evaluacion publicada.
- Enrutado y clasificacion en pipelines de agentes ("system one").
- Soporte conversacional y compatibilidad con endpoints.
- Solo ingles.

## Casos de uso

- Enrutado de consultas en agentes: el modelo recibe la consulta del usuario y una lista cerrada de herramientas o intenciones, y devuelve la probabilidad de cada una. Es adecuado porque evita generar texto intermedio y reduce la latencia frente a un modelo generativo.
- Seleccion de herramienta en pipelines de function calling: con un 65,8 % de llamadas nativas y un 100 % de abstencion cuando no hay herramienta valida, sirve como primera etapa de filtrado antes de invocar un modelo mayor.
- Clasificacion de intenciones en atencion al cliente: las opciones tipadas permiten mapear cada consulta a un flujo predefinido, y la ventana de 32K en ThoxMini/ThoxClip admite historiales largos.
- Control de calidad y revision de respuestas: puntuar entre "aceptar", "revisar" o "rechazar" en un pipeline de CI/CD, aprovechando que no consume tokens generativos.
- Despliegue en dispositivos de borde con recursos limitados: el archivo Q8_0 ocupa 639 MB y cabe en ThoxAir (4 GB de RAM, 1.723 MB pico) y en sistemas con 8 GB sin GPU dedicada.
- Filtrado previo en sistemas RAG: decidir entre recuperar, responder directamente o pedir aclaracion, con coste muy bajo frente a un LLM generativo.
- Moderacion y triaje de tickets: asignar una categoria cerrada a cada entrada sin generar explicaciones, lo que simplifica el postprocesado.

## Benchmarks y rendimiento

Evaluacion estandar de THOX, ejecutada el 2026-12-03 sobre el modelo publicado en Ollama (ollama 0.40.17), 150 elementos por conjunto, thinking activado, semilla por elemento y prompt de sistema plano.

| Prueba | Base (Qwen/Qwen3-0.6B) | ThoxDecide-0.6B |
|---|---|---|
| GSM8K accuracy | 73,3 % | 30,7 % |
| MATH niveles 1-4 | 66,7 % | 36,0 % |
| ARC-Challenge | 64,0 % | 54,0 % |
| Tool calls: llamada nativa | 95,2 % | 65,8 % |
| Tool calls: coincidencia exacta | 34,2 % | 34,2 % |
| Sin llamada cuando no hay herramienta | 100,0 % | 100,0 % |
| GSM8K, mediana de tokens de respuesta | 703 | 40 |
| MATH, mediana de tokens de respuesta | 1.528 | 81 |
| ARC, mediana de tokens de respuesta | 482 | 18 |

Tamanos de fichero declarados: Q8_0 639 MB, BF16 1,20 GB, Q4_K_M 397 MB. Comparadores del modelo base: BF16 1,51 GB, Q8_0 805 MB, Q4_K_M 484 MB. El autor advierte que con 150 elementos la incertidumbre es de ±4 puntos (±7 con 50 elementos), por lo que diferencias pequenas deben considerarse empates.

## Requisitos de hardware

- VRAM/RAM estimada en Q4_K_M: 397 MB de pesos mas overhead; en Q8_0: 639 MB de pesos.
- RAM pico medida por el autor en Q8_0: 1.723 MB con contexto de 8.192 tokens y 4.604 MB con contexto de 32.768 tokens.
- Cabe en GPU de consumo (RTX 3090, RTX 4090) y en iGPU o CPU sin problemas; tambien en placas ARM como Allwinner A733 con 4 GB de RAM.
- Despliegue soportado: Ollama (`ollama run Thox-ai/thoxdecide-0.6b`), llama.cpp, formato GGUF; pesos safetensors disponibles para otros runtimes.
- Compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles de forma explicita; la reduccion de tokens de respuesta respecto al modelo base (40 frente a 703 en GSM8K) implica una disminucion notable del tiempo por consulta en los modos evaluados.
- Hardware de referencia del autor: ThoxAir (Allwinner A733 + XIAO ESP32-S3 Sense, 4 GB), ThoxMini (Allwinner A733, 12 GB), ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB), ThoxKey (host PC de 8 GB, el propio dispositivo lleva RV1103 con 64 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-0.6B | Base 0,6B (ajuste fino) | 8K-32K | 30,7 % | Apache 2.0 | HF, Ollama, GGUF |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en la informacion | 73,3 % | No disponible en la informacion | HF |
| Modelos generativos de 0,5-1B para llamada a herramientas | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

El comparador directo es su propio modelo base: ThoxDecide-0.6B sacrifica precision en razonamiento a cambio de respuestas mucho mas cortas y de un comportamiento de decision estructurado. No hay en la informacion proporcionada datos de otros fine-tunes de 0,6B orientados a enrutado, por lo que la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- El modelo no es un generador general: su funcion es puntuar opciones; esperar texto libre o explicaciones detalladas produce resultados fuera de su diseno.
- Caida de precision importante frente al base en matematicas: GSM8K baja del 73,3 % al 30,7 % y MATH del 66,7 % al 36,0 %.
- La coincidencia exacta en llamadas a herramientas se mantiene en el 34,2 %, igual que el base, aunque la tasa de llamada nativa cae al 65,8 %.
- Solo soporta ingles; el resto de idiomas, incluido el castellano, no estan cubiertos segun la model card.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-0.6B hereda los del modelo base.
- Riesgo de alucinacion: no aplica en la misma medida que en modelos generativos, pero la puntuacion de probabilidad puede ser erronea o estar mal calibrada en dominios no vistos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se declaran restricciones adicionales en la informacion disponible.
- Aviso del autor sobre el repo: la model card indica que el texto que lo describe como privado o interno corresponde a un estado anterior y ya no aplica; el repositorio es publico desde el 2026-12-23.
- Los resultados se midieron con thinking activado y prompt de sistema plano; el comportamiento puede variar con otros ajustes o con el prompt de persona propio del autor.
- Los tamanos de conjunto (150 elementos) implican margenes de error de ±4 puntos, por lo que comparaciones ajustadas no son concluyentes.

## Enlaces

- [Hugging Face: Thox-ai/ThoxDecide-Air](https://huggingface.co/Thox-ai/ThoxDecide-Air)
- [Repositorio relacionado: ThoxDecide-0.6B](https://huggingface.co/Thox-ai/ThoxDecide-0.6B)
- [Dataset de entrenamiento: Thox-ai/thoxmind-decision-sft](https://huggingface.co/datasets/Thox-ai/thoxmind-decision-sft)
- [Modelo base: Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
- Animaciones y graficos de la model card: assets/thoxdecide-0.6b-badges.png, assets/thoxdecide-0.6b-stack.png, assets/devices.png, assets/thoxdecide-0.6b-accuracy.png, assets/thoxdecide-0.6b-tools.png, assets/thoxdecide-0.6b-tokens.png (servidos desde https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/)
