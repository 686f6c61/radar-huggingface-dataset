# root-sys-n/Mima-3-Photon-15m

## Resumen

Mima 3 Photon 15M es un modelo de lenguaje encoder-decoder de muy pequeno tamano (15,06 millones de parametros, con 4M de parametros en el encoder y 18M en el decoder) disenado especificamente para turco. Lo desarrolla el autor root-sys-n bajo licencia Apache 2.0 y se distribuye en Hugging Face junto con dos checkpoints: una base preentrenada con 1.000 millones de tokens en turco y una version chat afinada con dos epocas de SFT sobre datos limpios. Es el primer miembro de escala pequena de la familia Mima 3.

La arquitectura es hibrida y poco convencional: un encoder BiGRU combinado con un modulo de "afecto subcortical" de 8 canales, un encoder Bi-Transformer de 2 capas, y un decoder de 18 capas con convoluciones cortas (k=4) y FiLM con inicializacion a cero. El objetivo declarado es ofrecer un modelo turco nativo extremadamente ligero, apto para entornos con recursos muy limitados, donde modelos de miles de millones de parametros no son viables.

Su relevancia es acotada: no compite en capacidad general con modelos grandes, sino que explora una via de eficiencia extrema y de diseno arquitectonico alternativo para una sola lengua. Los resultados de benchmarks zero-shot son modestos (MicroBench v2 del 46% en la version chat, XCOPA-TR del 55,6%), lo que lo situa como una pieza experimental o docente mas que como un modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder hibrida: BiGRU + modulo de afecto subcortical (8 canales) + Bi-Transformer encoder (2 capas) + decoder de 18 capas ShortConv (k=4) y FiLM con zero-init |
| Parametros totales | 15,06 millones (4M encoder + 18M decoder segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en .pt) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt); tokenizer en formato tokenizers (tokenizer.json) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder BiGRU con una senal de "afecto subcortical" de 8 canales que se pasa al decoder (parametro `hormone` en el codigo de ejemplo), seguida de un encoder Bi-Transformer de 2 capas. El decoder tiene 18 capas con convoluciones cortas de kernel 4 y modulacion FiLM con inicializacion a cero, un truco habitual para estabilizar el entrenamiento de bloques profundos. Segun la model card, la notacion "4E + 18D" indica 4 millones de parametros en el encoder y 18 millones en el decoder.

El preentrenamiento se realizo desde cero sobre 1.000 millones de tokens de turco (checkpoint base). La version chat se obtuvo con dos epocas de SFT sobre un conjunto descrito como "limpio". No se detalla la composicion del dataset, el uso de RLHF/DPO ni tecnicas de decodificacion especulativa. El repositorio ocupa 0,1 GB e incluye los pesos base y chat, el tokenizer y el codigo de modelado (`modeling_mima3`).

## Capacidades

- Generacion de texto en turco mediante decodificacion autoregresiva sobre un encoder-decoder.
- Conversacion multi-turno basica (version chat afinada con SFT).
- Razonamiento de sentido comun y comprension lectora a nivel muy limitado (resultados zero-shot en XCOPA-TR, Belebele-TR y XNLI-TR).
- Instrucciones simples (categoria TR-Instructions al 37% en MicroBench v2).
- Consistencia y honestidad conversacional relativamente altas para su tamano (TR-Consistency 59%, TR-Honesty 60%).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo turco.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Experimentacion academica con arquitecturas hibridas: el modelo sirve para estudiar el efecto del modulo de afecto subcortical y del decoder con FiLM en tareas de generacion, dado que todo el codigo de modelado es abierto.
- Prototipado de asistentes conversacionales en turco en entornos sin GPU: con 15M de parametros puede ejecutarse en CPU con latencia aceptable para demos y pruebas de concepto.
- Generacion de texto turco en dispositivos de borde: su huella de memoria minima permite integrarlo en aplicaciones moviles o embebidas donde no cabe un modelo mayor.
- Filtrado y clasificacion de texto turco mediante log-likelihood: los benchmarks zero-shot muestran que puede usarse como scorer para seleccion o ranking de respuestas candidatas.
- Educacion y docencia sobre LLM: el tamano y la simplicidad del pipeline (tokenizer, encode, decode manual) lo hacen util para explicar el funcionamiento interno de un encoder-decoder.
- Baseline para investigacion en lenguas de bajos recursos: sirve como referencia de partida para comparar tecnicas de entrenamiento en turco con presupuestos minimos.

## Benchmarks y rendimiento

Resultados zero-shot de log-likelihood publicados en la model card:

| Modelo | MicroBench v1 (2.000) | MicroBench v2 (1.600) | XCOPA-TR (500) | Belebele-TR (900) | XNLI-TR (2.490) |
|---|---|---|---|---|---|
| Mima 3 Photon 15M Base (1B tok) | 31,75% | 22,06% | 50,60% | 24,78% | 33,33% |
| Mima 3 Photon 15M Chat (Clean Ep2) | 30,85% | 46,00% | 55,60% | 25,89% | 33,33% |

Desglose por categoria de MicroBench v2 (Chat Clean Ep2): TR-Conversation 83,5%, TR-Honesty 60,0%, TR-Consistency 59,0%, TR-Instructions 37,0%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (15M de parametros en fp32 ocupan unos 60 MB de pesos); en la practica el cuello de botella es el codigo y el tokenizer, no la memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU sin problema.
- Cabe en cualquier GPU consumer y en muchos dispositivos de borde; no requiere GPU dedicada.
- Opciones de despliegue: el repositorio incluye codigo PyTorch propio (`modeling_mima3`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y al no distribuirse en GGUF ni safetensors, el despliegue estandar requiere adaptar el codigo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de escala y diseno equivalentes (encoder-decoder turco nativo de ~15M de parametros) en la informacion proporcionada. Como referencia cualitativa, los modelos multilingues pequenos habituales (por ejemplo, variantes destiladas de BERT o GPT-2 en turco) tienen ordenes de magnitud mas parametros y no son directamente comparables en arquitectura. Comparativa cuantitativa: no disponible.

## Limitaciones y advertencias

- Capacidad general muy limitada: con 15M de parametros y 1B de tokens de preentrenamiento, el conocimiento factual y el razonamiento son reducidos; los benchmarks zero-shot rondan el 25-55%.
- Riesgo alto de alucinacion en preguntas factuales; no debe usarse como fuente de verdad.
- Solo soporta turco; no hay capacidades multilingues.
- Longitud de contexto no documentada; el ejemplo de uso limita la generacion a 64 tokens, lo que sugiere ventanas cortas.
- Sin soporte documentado de tool calling, agentes ni integracion con frameworks de despliegue estandar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion ni para tareas sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de validacion externa ni de mantenimiento.
- Los pesos se distribuyen como `.pt` de PyTorch, lo que requiere cargar codigo Python del autor (`weights_only=False` en el ejemplo), con el riesgo de seguridad que ello implica; conviene auditar el codigo antes de ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/root-sys-n/Mima-3-Photon-15m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
