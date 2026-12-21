# tetiai/euphon-backchannel-r-coreml

## Resumen

Euphon Backchannel-R para Core ML es la conversión a Core ML de Euphon Backchannel-R 1.0, un clasificador de texto multilingüe desarrollado por tetiai que predice la reacción de escucha (backchannel) adecuada ante lo que el usuario ha dicho hasta ese momento en una conversación. El modelo devuelve una de 14 reacciones posibles y cubre 98 idiomas, con una ventana de entrada de hasta 640 tokens.

El modelo está pensado para agentes de voz y sistemas de gestión de turnos (turn-taking): permite que un asistente conversacional decida cuándo y cómo emitir una respuesta breve de escucha ("ya veo", "entiendo", "vaya") sin interrumpir el flujo del hablante. Su relevancia radica en que se distribuye como paquetes Core ML cuantizados (int8 e int4) ejecutables en iOS 17+ y macOS 14+, con latencias de aproximadamente 30 ms por texto en Apple silicon, lo que lo hace apto para inferencia en dispositivo.

La ficha se centra en la variante Core ML; los resultados, limitaciones y datos de entrenamiento completos están documentados en la model card del modelo base tetiai/euphon-backchannel-r.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto derivado de mmBERT-small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 640 tokens de entrada (entrada `tokens` 1 × n, n de 1 a 640) |
| Tipos de cuantizacion | int8 (60 MB) e int4 (37 MB) |
| Idiomas soportados | 98 idiomas (etiqueta multilingual) |
| Licencia | Apache 2.0 (modelo base mmBERT-small con licencia MIT) |
| Formato de pesos | Core ML (.mlpackage) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de mmBERT-small (licencia MIT) y que la variante Core ML es una conversión cuantizada del modelo original Euphon Backchannel-R 1.0. La tarea es de clasificación de texto: recibe la secuencia de tokens del diálogo acumulado y produce logits sobre 14 clases de reacción, a los que se suma el sesgo (`bias`) de `config.json` antes de aplicar la regla de selección descrita en la model card del modelo base.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; esa información se remite a la model card del modelo original. La innovación técnica destacable de esta variante es la conversión a Core ML con dos niveles de cuantización: el paquete int8 conserva el 96.9% de coincidencia de reacción respecto al modelo original en float, y el int4 conserva el 90.8%.

## Capacidades

- Clasificación de texto multilingüe en 98 idiomas para predecir una de 14 reacciones de escucha (backchannel).
- Gestión de turnos conversacionales: el modelo lee lo dicho hasta el momento y devuelve la reacción adecuada.
- Interfaz incremental en Python (`start`, `push`, `react`) para acumular contexto de conversación antes de clasificar.
- Inferencia en dispositivo en iOS 17+ y macOS 14+ mediante Core ML.
- Regla de selección "careful" documentada en la model card del modelo base para elegir la reacción final a partir de los logits.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Agentes de voz en iOS y macOS: el modelo se integra en la app para decidir la reacción de escucha del asistente mientras el usuario habla, con latencias de unos 30 ms por texto en Apple silicon.
- Sistemas de turn-taking en asistentes conversacionales: permite emitir backchannels breves sin interrumpir al hablante, mejorando la naturalidad percibida del diálogo.
- Atención al cliente automatizada multilingüe: al cubrir 98 idiomas, el mismo clasificador puede gestionar reacciones de escucha en conversaciones con usuarios de distintos idiomas sin modelos separados.
- Aplicaciones de accesibilidad: asistentes que acompañan a personas con dificultades de comunicación y necesitan señales de escucha inmediatas y en dispositivo.
- Prototipado rápido en Python sobre macOS: el paquete `euphon_backchannel_coreml` permite cargar el reactor y probar el flujo `start`/`push`/`react` sin infraestructura de servidor.
- Despliegue offline en dispositivos Apple: los paquetes int8 (60 MB) e int4 (37 MB) permiten ejecutar la clasificación sin conexión y sin GPU dedicada.
- Validación reproducible: el script `verify.py` con `reference.json` (65 textos de test públicos) permite comprobar en un Mac la coincidencia de reacciones frente al modelo original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia de reacción (int8 vs. float original) | 96.9% |
| Coincidencia de reacción (int4 vs. float original) | 90.8% |
| Latencia por texto (Core ML, macOS 15, Apple silicon) | ~30 ms |
| Conjunto de evaluación | 65 textos de test públicos de `reference.json` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta en dispositivo con Core ML. Tamaño en disco de 60 MB (int8) o 37 MB (int4).
- GPU recomendadas: Apple silicon (mediciones realizadas en macOS 15 sobre Apple silicon); no se documentan requisitos para GPU NVIDIA.
- Compatibilidad de sistema: int8 requiere iOS 17 / macOS 14; int4 requiere iOS 18 / macOS 15.
- Cabe en dispositivos consumer Apple (iPhone, iPad, Mac con Apple silicon) por su tamaño reducido.
- Opciones de despliegue: Core ML en Xcode (`.mlpackage`), paquete Python `euphon_backchannel_coreml` en macOS (con `coremltools` y `euphon-backchannel-r`).
- Latencia y throughput: aproximadamente 30 ms por texto en Apple silicon según la medición del autor; no se documenta throughput agregado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación de backchannel en la documentación proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Euphon Backchannel-R Core ML (int8/int4) | no disponible | 640 tokens | Apache 2.0 | Core ML |
| Euphon Backchannel-R 1.0 (original, float) | no disponible | no disponible | Apache 2.0 | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La variante int4 pierde aproximadamente un 9.2% de coincidencia de reacción frente al modelo original; el autor recomienda el paquete int8.
- La evaluación de la conversión se basa en 65 textos de test públicos, una muestra reducida.
- El modelo base mmBERT-small tiene licencia MIT y el modelo derivado Apache 2.0; deben respetarse las condiciones de ambas, incluida la inclusión de `THIRD_PARTY_NOTICES.md`.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas por idioma más allá de la cobertura declarada de 98 idiomas.
- La entrada está limitada a 640 tokens; conversaciones más largas deben truncarse o resumirse antes de clasificar.
- La selección final de la reacción requiere aplicar el sesgo de `config.json` y la regla "careful" descrita en la model card del modelo base; omitirla puede alterar el resultado.
- El despliegue está restringido al ecosistema Apple (Core ML); no se documentan formatos alternativos como GGUF, ONNX o safetensors para esta variante.
- La fecha de creación del repositorio es 2026-12-20 y el modelo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face (variante Core ML): https://huggingface.co/tetiai/euphon-backchannel-r-coreml
- Modelo base: https://huggingface.co/tetiai/euphon-backchannel-r
- Sección de reacciones del modelo base: https://huggingface.co/tetiai/euphon-backchannel-r#reactions
- Repositorio del autor: https://huggingface.co/tetiai
