# trace-000/bitgc-lm-1b

## Resumen

bitgc-lm-1b es un modelo de lenguaje en coreano de 1.092.923.440 parámetros (aproximadamente 1,09B) desarrollado por el usuario trace-000 como parte de una tesis de graduación sobre modelos de lenguaje con pesos ternarios (1,58 bits). Emplea una arquitectura híbrida poco convencional que combina capas de atención con capas de convolución con compuerta (gated convolution), y cuantiza todos los pesos lineales a valores ternarios {−γ, 0, +γ} con activaciones de 8 bits (BitLinear, esquema BitNet b1.58).

El modelo está especializado en coreano y se distribuye como un ajuste fino conversacional e instructivo sobre un modelo base preentrenado con apenas 2,375B de tokens (unos 2,2 tokens por parámetro), un presupuesto de entrenamiento muy reducido. Su interés no radica en el rendimiento competitivo en benchmarks, sino en servir como plataforma de estudio de la cuantización ternaria a escala 1B y del comportamiento de arquitecturas híbridas convolución-atención. Incluye una innovación destacable: una "compuerta de capa de recuerdo" que bloquea la salida de la capa 11 en la posición del primer token de respuesta.

La relevancia actual reside en que demuestra que un modelo ternario de 1B puede ejecutarse en CPU con fp32 (4,4 GB de pesos) o mediante un motor entero sin multiplicaciones (411 MB, ~7 ms/token con 16 hilos), lo que lo convierte en una referencia práctica para investigar inferencia de bajo coste en hardware convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 24 capas, de las cuales 6 son de atención (capas 3, 7, 11, 15, 19, 23) y 18 son de convolución con compuerta (kernel 9); FFN con ReLU², pesos ternarios BitLinear y escalares de residuo |
| Parametros totales | 1.092.923.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Pesos ternarios 1,58 bits {−γ, 0, +γ} con activaciones de 8 bits (BitLinear); además, motor entero ternario × int8 sin multiplicaciones |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch); motor entero en NPZ (411 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 24 bloques donde solo 6 capas emplean atención y las 18 restantes usan convolución con compuerta de kernel 9. Todas las capas lineales del bloque son BitLinear con pesos ternarios {−γ, 0, +γ} y activaciones de 8 bits, siguiendo el esquema BitNet b1.58. El FFN utiliza activación ReLU² y el modelo incorpora escalares de residuo. Una característica técnica distintiva es la compuerta de capa de recuerdo: durante el preentrenamiento se identificó automáticamente la capa 11 como capa de recuerdo y se bloquea su salida en la posición del primer token de respuesta (`<|bot|>`); esta compuerta queda registrada en `config.json` (campo `recall`) y el código la aplica automáticamente al cargar el modelo.

El entrenamiento se realizó en cuatro fases. El preentrenamiento (E1d) usó 2,375B de tokens mezclando textos de AI Hub y Wikipedia en coreano, con 289.418 pasos, batch 16×512, learning rate 1,5e-4 con decaimiento coseno, bf16 y aproximadamente 33 horas en una A100. Después se aplicaron tres fases de SFT: diálogo (0,5 épocas, lr 3e-5, replay 4/8 del corpus de preentrenamiento), lectura de textos (1 época, preguntas con documento de Wikipedia adjunto) e instrucciones (1 época, preguntas de formato generadas automáticamente). Todas las fases de SFT se entrenaron con la compuerta de la capa 11 activa. El tokenizador es SentencePiece BPE de 16.384 tokens, entrenado con los datos de AI Hub.

## Capacidades

- Generación de texto en coreano con contexto de 512 tokens.
- Conversación multi-turno mediante la interfaz `chat.py` incluida en el repositorio.
- Seguimiento de instrucciones en formato, con una tasa de acierto del 75,0% en la evaluación interna de 126 preguntas con reglas de decodificación.
- Lectura de documentos: responde preguntas cuyo texto fuente se adjunta en el prompt (SFT de lectura de textos de Wikipedia).
- Razonamiento básico y respuesta a preguntas de conocimiento general, con rendimiento limitado (ver limitaciones).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), visión ni audio.
- Ejecución en CPU mediante fp32 o mediante motor entero ternario × int8 sin multiplicaciones (~7 ms/token con 16 hilos).

## Casos de uso

- Investigación sobre cuantización ternaria: el modelo sirve como banco de pruebas reproducible para estudiar de dónde proviene el coste de la cuantización a escala 1B, comparando su diseño híbrido con el diseño anterior E1c (convolución dilatada, sin escalares de residuo ni compuerta) bajo el mismo presupuesto de datos.
- Inferencia en CPU de bajo coste: con el motor entero (411 MB, ~7 ms/token en 16 hilos) puede desplegarse en servidores sin GPU o en equipos de escritorio para tareas de generación de texto en coreano con requisitos de latencia moderados.
- Chatbot experimental en coreano: el ajuste conversacional permite gestionar diálogos multi-turno dentro de la ventana de 512 tokens, adecuado para prototipos y demostraciones académicas más que para producción.
- Preguntas sobre documentos cortos: la fase de SFT de lectura de textos permite adjuntar un fragmento de Wikipedia o un texto breve y pedir respuestas extraídas de él, útil en pipelines de evaluación de comprensión lectora.
- Educación e investigación académica: al ser un modelo pequeño con licencia MIT y código abierto, es adecuado para trabajos de fin de grado, prácticas de cuantización y experimentos de arquitecturas híbridas convolución-atención.
- Estudio de mecanismos de compuerta en capas intermedias: la compuerta de la capa 11 permite analizar experimentalmente el papel de las capas de recuerdo en modelos ternarios, comparando con la compuerta activada y desactivada (`--compare-gate`).

## Benchmarks y rendimiento

Evaluación interna del autor (no son benchmarks externos):

| Metrica | Este modelo | E1c (diseño anterior) |
|---|---|---|
| Perplejidad de validación (preentrenamiento) | 9,02 | 9,25 |
| Seguimiento de instrucciones, 126 preguntas con reglas de decodificación (media de 3 semillas) | 75,0 | 55,7 |
| Mismas preguntas sin reglas de decodificación, semilla 0: compuerta activada → desactivada | 64 → 22 | 52 |

KoBEST zero-shot (medido sobre el modelo base preentrenado, no sobre este ajuste conversacional; `skt/kobest_v1`, test, 4.561 preguntas, plantilla `kobest` de lm-evaluation-harness, argmax por log-likelihood, dentro de 512 tokens):

| Tarea | Preguntas | acc | macro F1 | Azar |
|---|---|---|---|---|
| BoolQ | 1.404 | 49,1 | 41,8 | 50 |
| COPA | 1.000 | 57,3 | 57,2 | 50 |
| HellaSwag | 500 | 33,0 (acc_norm 41,4) | 32,7 | 25 |
| SentiNeg | 397 | 51,9 | 50,5 | 50 |
| WiC | 1.260 | 48,8 | 32,8 | 50 |
| Media acc | | 48,0 | | 45 |

El propio autor advierte que estos resultados están cerca del azar para este tamaño y presupuesto de entrenamiento, y que otros modelos comparables de 1B (incluidos transformers estándar en coma flotante) obtienen 47-49 en las mismas condiciones, sin diferencias distinguibles.

## Requisitos de hardware

- VRAM para inferencia: no se proporcionan cifras de VRAM. Los pesos en fp32 ocupan 4,4 GB y pueden ejecutarse en CPU; el motor entero ocupa 411 MB.
- GPU recomendadas: no disponible. El preentrenamiento se realizó en una A100 durante ~33 horas, pero no se documentan requisitos de inferencia en GPU.
- Cabe en GPU de consumo: no se documenta; por tamaño de pesos (4,4 GB en fp32) sería compatible con GPUs de 8 GB o más, aunque no está verificado en la información disponible.
- Opciones de despliegue: script `chat.py` del repositorio (CPU fp32 o motor entero); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~7 ms/token en CPU con el motor entero y 16 hilos; no se documentan cifras para fp32 ni para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bitgc-lm-1b | 1,09B | 512 | KoBEST media acc 48,0 (modelo base); 75,0 en evaluación interna de instrucciones | MIT | Hugging Face y GitHub |
| E1c (diseño anterior del mismo autor) | ~1B | no disponible | KoBEST no disponible; 55,7 en evaluación interna de instrucciones; ppl val 9,25 | no disponible | no disponible |
| Otros modelos de 1B comparables (sin especificar) | ~1B | no disponible | 47-49 en KoBEST según el autor | no disponible | no disponible |

No se dispone de comparativas con modelos ternarios de referencia como BitNet b1.58 en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no está destinado a competir como LLM de propósito general y que no fue ajustado para leaderboards.
- Conocimiento factual débil: el propio autor señala que el conocimiento de hechos, el contexto largo y la conversación libre son puntos flojos y que el modelo puede inventar contenido incorrecto.
- Contexto muy limitado: solo 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Monolingüe: solo coreano; no se documenta capacidad en otros idiomas.
- Rendimiento cercano al azar en KoBEST (media acc 48,0 frente a 45 de azar), lo que limita su uso en tareas de comprensión o clasificación.
- Presupuesto de entrenamiento muy reducido (2,375B tokens, ~2,2 tokens por parámetro), lo que explica en parte sus limitaciones.
- La compuerta de la capa 11 es crítica para el seguimiento de instrucciones: sin ella, la puntuación cae de 64 a 22 en la evaluación interna sin reglas de decodificación; cualquier reimplementación debe respetar el campo `recall` de `config.json`.
- Licencia MIT: permite uso comercial, pero el modelo no está validado para producción.
- El autor rechaza explícitamente evaluaciones de terceros y envíos a leaderboards; no hay garantía de soporte ni mantenimiento.
- Los datos de entrenamiento provienen de AI Hub y Wikipedia en coreano; pueden existir sesgos propios de esas fuentes, no analizados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/trace-000/bitgc-lm-1b
- Repositorio de código: https://github.com/Trace-0/bitgc-lm
- Modelo base preentrenado: https://huggingface.co/trace-000/bitgc-lm-1b-base
- AI Hub (fuente de datos de entrenamiento): https://www.aihub.or.kr
- Wikipedia en coreano (fuente de datos, CC BY-SA 4.0): https://ko.wikipedia.org
