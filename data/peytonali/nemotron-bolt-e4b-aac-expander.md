# peytonali/nemotron-bolt-e4b-aac-expander

## Resumen

Nemotron Bolt E4B AAC expander es un ajuste fino de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 creado por el usuario peytonali para la competición White Circle Halo (track ft-nemotron). Su función es convertir las iniciales que una persona escribe en un dispositivo de comunicación aumentativa y alternativa (AAC) en cinco frases completas ordenadas por probabilidad, usando el contexto de la conversación previa. Por ejemplo, la entrada "h w y d" se convierte en "How was your day?".

El modelo resuelve un problema muy concreto de accesibilidad: las personas que escriben con interruptores, mirada o un solo dedo tardan varios minutos en completar una frase letra a letra. Al predecir la frase completa a partir de las iniciales, se reducen drásticamente las pulsaciones necesarias. El modelo se entrenó con dos etapas de post-entrenamiento (GRPO offline y SFT) sobre LoRA r32, fusionadas posteriormente, y se distribuye en safetensors con una versión GGUF de 4 bits para llama.cpp.

Su relevancia actual radica en que demuestra que un modelo de 4B de parámetros puede superar a modelos frontera en una tarea de accesibilidad muy específica, con una mejora medida de ahorro de pulsaciones del 38,4 % frente al modelo base, y con resultados validados en un estudio con 12 usuarios reales de AAC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de NVIDIA Nemotron 3.5 Bolt E4B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no inferir del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (GGUF para llama.cpp); BF16 en el modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors; GGUF (4 bits) en repo separado |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 y se post-entrena en dos etapas mediante LoRA de rango 32, entrenado en una única H100 y fusionado después:

1. **GRPO offline (18 rondas)**: el modelo muestrea 8 respuestas por turno de diálogo de SODA y una recompensa programática puntúa la frase correcta y su ranking, la superposición de palabras, la coherencia con las iniciales y el formato de cinco líneas.
2. **SFT sobre respuestas gold-first**: la frase verdadera primero y cuatro alternativas coherentes escritas por DeepSeek V4.1 Flash, sobre turnos de SODA, turnos de entrenamiento de AACConversations y 1.000 conversaciones AAC nuevas generadas por el profesor. 18.169 filas, 2 épocas.

El prompt de sistema y el turno de usuario se construyen de forma fija (definidos en `aac/task.py`): el sistema instruye al modelo para devolver exactamente cinco líneas numeradas con una palabra por elemento tecleado, y el usuario incluye el contexto de conversación y la secuencia de iniciales o palabras completas. El modo thinking debe desactivarse (`enable_thinking: False` en vLLM). Las puntuaciones reportadas combinan una respuesta greedy con 16 respuestas muestreadas a temperatura 1,0, ordenando las candidatas que encajan con lo tecleado mediante votos 1/rank.

## Capacidades

- Expansión de abreviaturas AAC: convierte iniciales o palabras sueltas en cinco frases completas ordenadas por probabilidad.
- Generación de texto conversacional en inglés.
- Razonamiento matemático (GSM8K: 94,3 % en 300 problemas).
- Formato de salida estricto: cinco líneas numeradas de "1." a "5.".
- No dispone de tool calling, function calling ni capacidades de agente multi-paso documentadas.
- No dispone de visión, audio ni modo thinking (se recomienda desactivado).
- Multilingüe: no; solo inglés.

## Casos de uso

- **Comunicación asistida con AAC**: una persona con movilidad reducida teclea solo las iniciales de su frase y el modelo devuelve cinco candidatas; se elige la correcta o se añade la palabra más larga para refinar. El estudio con 12 usuarios mostró un 40 % menos de acciones de entrada.
- **Integración en software de CAA**: el modelo se puede desplegar en un servidor vLLM con la API compatible de OpenAI y consumirse desde la app del dispositivo AAC con `chat_template_kwargs: {"enable_thinking": False}`.
- **Autocompletado de mensajes cortos y frecuentes**: los usuarios del estudio lo usaron principalmente para frases breves y repetitivas, donde el ahorro de pulsaciones es mayor.
- **Evaluación de accesibilidad en investigación**: el modelo y sus datasets (train y eval) permiten reproducir y comparar sistemas de expansión de iniciales frente a modelos frontera.
- **Despliegue en portátil con GPU integrada**: con la versión GGUF de 4 bits y 5 respuestas por paso se obtienen unos 11,5 s por paso en una Core Ultra 7 155H, suficiente para uso personal en un portátil.
- **Generación de alternativas para teclados predictivos**: las cinco candidatas ordenadas pueden alimentar un teclado predictivo o un sistema de sugerencias en aplicaciones de mensajería.

## Benchmarks y rendimiento

Evaluación en turnos de test de SODA y AACConversations (3 semillas × 1.000 de 3.067 ítems, vLLM, misma decodificación para ambos modelos). "Found" significa que la frase está en el top 5 a partir de las iniciales o de las iniciales más la palabra más larga.

| Metrica | Base | Este modelo |
|---|---|---|
| Found, todos | 12,4 % | 69,3 % |
| Found, turnos de usuario AAC | 24,7 % | 74,7 % |
| Found, SODA 3-12 palabras | 14,2 % | 78,8 % |
| Found, SODA 13-25 palabras | 0,2 % | 53,4 % |
| Top-1 desde iniciales | 3,2 % | 37,2 % |
| Ahorro de pulsaciones | -24,8 % | +38,4 % |
| Found, greedy (una respuesta) | 7,8 % | 54,2 % |
| GSM8K, 300 problemas | 92,0 % | 94,3 % |

Comparación con modelos frontera vía Nebius Token Factory (una respuesta cada uno, emparejados en los mismos ítems, IC bootstrap al 95 %):

| Modelo | Found | Top-1 |
|---|---|---|
| Este modelo | 68,0 % | 37,8 % |
| Kimi K3.1 Pro (con thinking) | 58,4 % | 25,1 % |
| GLM-5.4 | 36,4 % | No disponible |
| DeepSeek V4.1 Flash | 32,6 % | No disponible |

Diferencia frente a Kimi K3.1 Pro: +9,6 puntos (IC +3,4 a +15,8). En ítems sin ningún tramo de 8 palabras compartido con el texto de entrenamiento, el modelo encuentra el 68,7 %. El rendimiento crece con el número de respuestas muestreadas fusionadas: 0 respuestas 54,0 %, 2: 58,6 %, 4: 62,2 %, 8: 65,8 %, 16: 69,3 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada (el recuento de parámetros no está confirmado; no inferir del tamaño del repo de 15,9 GB).
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia se documenta funcionamiento en GPU integrada de portátil (Core Ultra 7 155H) con GGUF de 4 bits.
- Cabe en GPU de consumo: sí, al menos con la cuantización GGUF de 4 bits en GPU integrada; no hay datos específicos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: vLLM (servidor compatible con OpenAI, con `enable_thinking: False`), llama.cpp (GGUF de 4 bits).
- Latencia y throughput: con el ajuste completo (17 respuestas por paso) en GPU integrada Core Ultra 7 155H a 4 bits, unos 24 s por paso; con 5 respuestas, 11,5 s; con una, unos 5 s. En el estudio con usuarios, unos 13 s por mensaje frente a 18 s sin el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Found) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Bolt E4B AAC expander | No disponible | No disponible | 69,3 % (top-5, fusionado) | OpenMDW 1.1 | Hugging Face (safetensors y GGUF) |
| NVIDIA Nemotron 3.5 Bolt E4B (base) | No disponible | No disponible | 12,4 % | No disponible | Hugging Face |
| Kimi K3.1 Pro (con thinking) | No disponible | No disponible | 58,4 % | No disponible | Nebius Token Factory |
| GLM-5.4 | No disponible | No disponible | 36,4 % | No disponible | Nebius Token Factory |
| DeepSeek V4.1 Flash | No disponible | No disponible | 32,6 % | No disponible | Nebius Token Factory |

## Limitaciones y advertencias

- Solo inglés; los turnos AAC de entrenamiento y evaluación son enunciados escritos por modelos (AACConversations o el generador del proyecto), no por usuarios reales.
- El estudio con usuarios es pequeño: 12 personas, tres mensajes por condición, una sola sesión.
- Parte de la puntuación en frases largas se debe a frases de SODA aprendidas: 72,1 % en ítems largos con un tramo de 8 palabras compartido con el entrenamiento frente a 47,3 % en el resto.
- En turnos de usuario AAC empata con Kimi K3.1 Pro en lugar de superarlo.
- El ajuste completo escribe 17 respuestas por paso; en GPU integrada de portátil a 4 bits tarda unos 24 s por paso.
- Las alternativas del SFT provienen de un único modelo profesor y heredan sus hábitos.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; el repositorio la etiqueta como "other".
- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peytonali/nemotron-bolt-e4b-aac-expander
- Versión GGUF de 4 bits: https://huggingface.co/peytonali/nemotron-bolt-e4b-aac-expander-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/peytonali/aac-expander-train
- Dataset de evaluación: https://huggingface.co/datasets/peytonali/aac-expander-eval
- Repositorio Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset AACConversations: https://huggingface.co/datasets/willwade/AACConversations
