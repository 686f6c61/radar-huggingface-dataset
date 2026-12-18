# olaverse/PurpleMIST-Flash-1.0

## Resumen

PurpleMIST-Flash-1.0 es un modelo de decisión de tipo "System One" desarrollado por olaverse. No genera texto: recibe un estado no estructurado (un mensaje, ticket, registro o transcripción) junto con una o varias preguntas tipadas sobre ese estado y devuelve, en una sola pasada hacia delante, una distribución de probabilidad calibrada para cada respuesta. Está construido sobre el backbone de texto de Qwen/Qwen3.5-9B-Base, con el tower de visión y la cabeza de lenguaje eliminados, y se especializa en inglés y ocho lenguas africanas (yoruba, hausa, igbo, pidgin nigeriano, suajili, amárico, somalí y zulú).

Su relevancia radica en que sustituye la generación autoregresiva por una cabeza de puntero que puntúa cada opción de forma independiente, lo que permite un número arbitrario de opciones no fijadas de antemano y probabilidades calibradas por tipo de pregunta. Según la model card, iguala en precisión a DeepSeek-V4-Pro (un modelo de 1,6 billones de parámetros, unas 200 veces mayor) en el benchmark African Typed Decisions, con distribuciones aproximadamente 5 veces más cercanas a la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-9B-Base: 32 capas (24 de atención lineal Gated DeltaNet y 8 de atención completa), hidden size 4096; cabeza de puntero de 8,4 M de parámetros |
| Parametros totales | Aproximadamente 7,9 B (backbone) más 8,4 M (cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens por pasada; `Decider` usa 2.048 por defecto |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | en, yo, ha, ig, pcm, sw, am, so, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 15,9 GB); adaptador LoRA sin fusionar en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Qwen/Qwen3.5-9B-Base, al que se le retiran el tower de visión y la cabeza de lenguaje. El backbone tiene 32 capas, de las cuales 24 son de atención lineal Gated DeltaNet y 8 de atención completa, con un tamaño oculto de 4096 y unos 7,9 B de parámetros. Sobre ese backbone se añade una cabeza de puntero: el logit de cada opción es un producto escalar escalado entre proyecciones (de 4096 a 1024) de la posición de respuesta y de la línea propia de la opción. La cabeza tiene 8,4 M de parámetros.

El ajuste fino se realizó con LoRA de rango 32 en todas las capas lineales, fusionado posteriormente en los pesos; el adaptador sin fusionar se distribuye en `adapter/`. Los datos de entrenamiento provienen de los conjuntos `olaverse/african-typed-decisions` y `LocalLLaMA/typed-decisions`. Cada tipo de pregunta dispone de su propia temperatura, ajustada sobre estados retenidos de todas las fuentes de entrenamiento, lo que produce una calibración explícita (ECE de 0,049 en lenguas africanas y 0,056 en inglés). Todas las preguntas sobre un mismo estado comparten una única secuencia, de modo que se resuelven en una sola pasada.

## Capacidades

- Clasificación probabilística tipada con tres tipos de pregunta: `choice` (opciones con nombre y descripción), `noul` (enunciado sí/no) y `score` (niveles ordenados, devuelve nivel esperado y distribución).
- Puntuación de un número arbitrario de opciones, sin necesidad de fijarlas de antemano, ya que cada opción se puntúa desde su propio texto.
- Distribuciones calibradas con temperatura por tipo de pregunta.
- Procesamiento de estados no estructurados: mensajes, tickets, registros y transcripciones.
- Soporte multilingüe en inglés y ocho lenguas africanas.
- Contexto de hasta 65.536 tokens por pasada, con división automática en varias pasadas cuando las preguntas no caben junto al estado.
- No genera texto: es un modelo de decisión, no un modelo conversacional.

## Casos de uso

- Enrutado de tickets de soporte: con preguntas de tipo `choice` sobre el equipo responsable (facturación, entrega, técnico), el modelo devuelve la probabilidad de cada equipo en una sola pasada, lo que permite umbrales de confianza y escalado automático.
- Detección de fraude en mensajes: con preguntas `noul` del tipo "el cliente pide devolución de dinero" o "el mensaje es un fraude", se obtiene una probabilidad calibrada aprovechable como señal en un sistema antifraude.
- Atención al cliente en lenguas africanas: al cubrir yoruba, hausa, igbo, pidgin nigeriano, suajili, amárico, somalí y zulú, permite clasificar solicitudes de usuarios de mercados como Nigeria, Kenia o Etiopía sin traducir previamente al inglés.
- Priorización de colas: con preguntas `score` sobre urgencia (de "puede esperar" a "inmediato"), se obtiene un nivel esperado y su distribución para ordenar trabajo en un back office.
- Análisis de transcripciones largas: con hasta 65.536 tokens por pasada, puede evaluar reuniones o llamadas extensas y responder varias preguntas tipadas sobre el mismo estado sin truncar.
- Verificación de facturas y documentos: preguntas `noul` y `choice` sobre registros permiten comprobar correspondencias (por ejemplo, factura frente a pedido) con una probabilidad explícita.
- Evaluación de modelos como juez probabilístico: al devolver distribuciones calibradas en lugar de texto libre, sirve para comparar respuestas o decisiones con métricas como Brier o KL.

## Benchmarks y rendimiento

| Benchmark | Metrica | PurpleMIST-Flash-1.0 | DeepSeek-V4-Pro (1,6 T) |
|---|---|---|---|
| African Typed Decisions (8 lenguas) | Accuracy | 0,668 | 0,669 |
| African Typed Decisions (8 lenguas) | KL | 0,214 | 1,125 |
| African Typed Decisions (8 lenguas) | Brier | 0,115 | 0,199 |
| LocalLLaMA/typed-decisions (zero-shot, inglés) | Accuracy | 0,720 | no disponible |
| LocalLLaMA/typed-decisions (zero-shot, inglés) | KL | 0,189 | no disponible |
| LocalLLaMA/typed-decisions (zero-shot, inglés) | Brier | 0,098 | no disponible |

Otros datos de la model card: la precisión cae 0,053 al pasar del inglés original a las ocho lenguas africanas, frente a una caída de 0,171 en OpenDecider-small. El ECE es de 0,049 en lenguas africanas y 0,056 en inglés. En LocalLLaMA/typed-decisions, sin entrenamiento en el split `train`, ocupa el cuarto puesto en precisión y el segundo en KL y Brier entre los modelos zero-shot listados allí.

## Requisitos de hardware

- Pesos en bf16 de 15,9 GB; la model card indica que una GPU de 24 GB es suficiente.
- GPU recomendadas: cualquier GPU con 24 GB o más de VRAM (por ejemplo, RTX 4090, A100, H100). No se especifican requisitos para GPUs de consumo con menos memoria.
- Opciones de despliegue: la librería `transformers` (>= 5.19) con el módulo `purplemist.py` y la clase `Decider`; opcionalmente `flash-linear-attention` y `causal-conv1d` para kernels rápidos de las capas de atención lineal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleMIST-Flash-1.0 | ~7,9 B | 65.536 tokens | Accuracy 0,668 en African Typed Decisions; KL 0,214; Brier 0,115 | Apache 2.0 | Hugging Face |
| PurpleMIST-Mini-1.0 | 1,9 B | no disponible | No disponible; orientado a cargas en inglés | no disponible | Hugging Face |
| DeepSeek-V4-Pro | 1,6 T | no disponible | Accuracy 0,669; KL 1,125; Brier 0,199 en African Typed Decisions | no disponible | no disponible |
| OpenDecider-small | no disponible | no disponible | Caída de 0,171 al pasar del inglés a lenguas africanas | no disponible | no disponible |

## Limitaciones y advertencias

- No genera texto: solo puntúa opciones y devuelve distribuciones; no sirve para tareas generativas.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La cobertura lingüística se limita a inglés y ocho lenguas africanas; no hay datos sobre otras lenguas.
- La calibración depende de las temperaturas ajustadas por tipo de pregunta sobre los datos de entrenamiento; puede degradarse fuera de esa distribución.
- El valor por defecto de `Decider` es de 2.048 tokens; para entradas largas hay que pasar `max_len=65536` explícitamente.
- Licencia Apache 2.0, sin restricciones comerciales conocidas, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B-Base.
- No se han publicado resultados de benchmarks fuera de los conjuntos citados (African Typed Decisions y LocalLLaMA/typed-decisions); no hay datos de MMLU, HumanEval ni GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Hermano menor: https://huggingface.co/olaverse/PurpleMIST-Mini-1.0
- Dataset African Typed Decisions: https://huggingface.co/datasets/olaverse/african-typed-decisions
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Vídeo de demostración en inglés: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0/resolve/main/assets/purplemist_english_game.mp4
- Vídeo de demostración en lenguas africanas: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0/resolve/main/assets/purplemist_african.mp4
