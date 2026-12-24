# tetiai/euphon-backchannel-r-coreml

## Resumen

Euphon Backchannel-R Core ML es la conversión a Core ML del modelo Euphon Backchannel-R 1.0 de tetiai, un clasificador de texto que lee el contenido acumulado de una conversación y predice una de 14 posibles reacciones de escucha (backchannel) adecuadas al contexto. Resuelve un problema específico de los agentes de voz: decidir qué interjección o respuesta de escucha emitir mientras el usuario habla, gestionando el turno de palabra de forma natural.

El modelo se apoya en mmBERT-small (MIT) como arquitectura base y se distribuye en dos paquetes optimizados para Apple silicio: uno en int8 de 60 MB (requiere iOS 17 o macOS 14, con un 96,9 % de coincidencia respecto al modelo float original) y otro en int4 de 37 MB (requiere iOS 18 o macOS 15, con un 90,8 % de coincidencia). Admite 98 idiomas y sus pesos ocupados son ligeros, lo que permite ejecutarlo en el dispositivo con una latencia de aproximadamente 30 ms por texto en Apple silicio.

Es relevante porque permite dotar a agentes de voz en iOS y macOS de una capacidad de escucha reactiva sin depender de la nube y sin coste de latencia de red, algo crítico para la naturalidad de las conversaciones habladas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador basado en mmBERT-small convertido a Core ML |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 640 tokens (entrada `tokens`: 1 × n, con n de 1 a 640) |
| Tipos de cuantizacion | int8 (60 MB) e int4 (37 MB) |
| Idiomas soportados | 98 idiomas (multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`) |

## Arquitectura y entrenamiento

El modelo original Euphon Backchannel-R se construye sobre mmBERT-small, una arquitectura transformer de codificador pequeño. El modelo de base es tetiai/euphon-backchannel-r, y esta conversión a Core ML emplea cuantización de 8 y 4 bits, señalada en los metadatos como `base_model_relation: quantized`. La entrada de Core ML es una secuencia de tokens (`tokens`, de tipo Int32, de longitud 1 a 640) y la salida es un vector de 14 logits correspondientes a las 14 reacciones posibles.

No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El modelo card remite al modelo original para los resultados, limitaciones y datos de entrenamiento. El proceso de conversión y verificación se documenta con el script `verify.py`, que permite reproducir la prueba con `python verify.py . reference.json` en macOS sobre los 65 textos públicos de prueba de `reference.json`.

## Capacidades

- Clasificación de texto en 14 categorías de reacción de escucha (backchannel).
- Lectura de contexto conversacional acumulado (mediante las funciones `start`, `push` y `react` del paquete Python).
- Soporte multilingüe en 98 idiomas.
- Aplicación de una regla de decisión específica ("careful") al calcular la reacción a partir de los logits, sumando el `bias` de `config.json`.
- Ejecución en el dispositivo en iOS 17+ y macOS 14+ (int8) o iOS 18+ / macOS 15+ (int4).
- Integración en Swift mediante el `.mlpackage` añadido a un proyecto de Xcode.
- Uso en Python en macOS mediante el paquete `euphon_backchannel_coreml`.

## Casos de uso

- **Agentes de voz conversacionales:** el modelo decide en unos 30 ms qué reacción de escucha emitir mientras el usuario habla, gestionando el turno de palabra de forma natural en conversaciones habladas multi-turno.
- **Aplicaciones de bienestar o soporte emocional en iOS/macOS:** ante frases del usuario como "mi padre está en el hospital", el modelo selecciona una reacción de empatía, lo que permite respuestas de escucha adecuadas al contexto emocional.
- **Asistentes de voz locales sin nube:** al ejecutarse íntegramente en el dispositivo con 37-60 MB de pesos, permite integrar reacciones de escucha en dispositivos Apple sin conexión y sin enviar audio o texto a servidores externos.
- **Atención al cliente automatizada multilingüe:** gracias al soporte de 98 idiomas, puede gestionar reacciones de escucha en conversaciones multilingües con contexto conversacional acumulado hasta 640 tokens.
- **Aplicaciones de práctica de idiomas:** el modelo ofrece reacciones de escucha apropiadas en 98 idiomas, aportando naturalidad al feedback conversacional durante sesiones de práctica.
- **Prototipado rápido en Xcode:** la conversión a Core ML permite integrar el clasificador en una app de macOS o iOS añadiendo el `.mlpackage` a Xcode, con una entrada de tokens y una salida de logits, sin infraestructura de servidor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia del paquete int8 con el modelo float original | 96,9 % |
| Coincidencia del paquete int4 con el modelo float original | 90,8 % |
| Latencia por texto en Apple silicio (macOS 15, Core ML) | ~30 ms |
| Textos de prueba | 65 textos públicos de `reference.json` |

Un 96,9 % de coincidencia significa que en aproximadamente 31 de los 65 textos de prueba el paquete int8 produce la misma reacción que el modelo float original; con int4 la coincidencia baja a 90,8 %. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** no aplica al tratarse de modelos Core ML pensados para ejecución en memoria unificada de Apple silicio; los paquetes pesan 60 MB (int8) y 37 MB (int4).
- **GPU recomendadas:** chips Apple silicio (mediciones realizadas en macOS 15 sobre Apple silicio); no se especifican modelos concretos de GPU para plataformas no Apple.
- **Encaje en GPU de consumo:** no disponible en la información proporcionada; el destino declarado son dispositivos Apple iOS 17+/macOS 14+ y iOS 18+/macOS 15+.
- **Opciones de despliegue:** Core ML (paquetes `.mlpackage`), integración en Xcode para Swift, y paquete Python `euphon_backchannel_coreml` en macOS; se requiere `coremltools` y `euphon-backchannel-r` para el uso en Python.
- **Latencia y throughput:** aproximadamente 30 ms por texto en Apple silicio; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphon Backchannel-R Core ML (este) | No disponible | 640 tokens | int8, int4 | Apache 2.0 | Core ML |
| Euphon Backchannel-R (original) | No disponible | 640 tokens | float original | Apache 2.0 | Modelo base |
| mmBERT-small | No disponible | No disponible | No disponible | MIT | No disponible |

No se dispone en la información proporcionada de modelos comparables especificados para la tarea de clasificación de reacciones de escucha (backchannel). La comparativa se limita al modelo base y a su versión original.

## Limitaciones y advertencias

- El modelo no genera texto ni responde conversacionalmente: solo clasifica el texto acumulado en una de 14 reacciones de escucha.
- La coincidencia con el modelo float no es total: 96,9 % en int8 y 90,8 % en int4; ambos paquetes pueden diferir de la reacción original.
- La entrada está limitada a 640 tokens; las conversaciones más largas deben truncarse o gestionarse externamente.
- La latencia de 30 ms y las pruebas de verificación se han medido en Apple silicio con macOS 15; el rendimiento en otros dispositivos no está documentado.
- Los resultados, limitaciones y datos de entrenamiento del modelo original no se reproducen en esta model card y deben consultarse en la model card de tetiai/euphon-backchannel-r.
- El uso está sujeto a la licencia Apache 2.0; el modelo base mmBERT-small es MIT, y se deben respetar las condiciones de `THIRD_PARTY_NOTICES.md`.
- La regla de decisión sobre los logits (suma del `bias` de `config.json` y la regla "careful") debe implementarse de forma coherente en tiempo de ejecución para reproducir el comportamiento esperado.

## Enlaces

- Hugging Face: https://huggingface.co/tetiai/euphon-backchannel-r-coreml
- Modelo base original: https://huggingface.co/tetiai/euphon-backchannel-r
