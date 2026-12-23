# projord/kokoro-82m-panoram-f16

## Resumen

`projord/kokoro-82m-panoram-f16` es un reempaquetado en precisión media (float16) del modelo de síntesis de voz Kokoro-82M v1.0 de hexgrad, preparado por Projord para su uso dentro de Panoram, el motor de voz propio de la compañía (implementado en Rust, en `src/neural/kokoro.rs` del repositorio PROJORD-LLC/panoram). No es un modelo nuevo ni un fine-tune: los pesos son los originales de Kokoro-82M con la normalización de pesos (weight norm) plegada en los propios tensores, almacenados a 16 bits y reempaquetados en el formato safetensors.

El paquete incluye además los recursos auxiliares necesarios para la inferencia completa: cuatro voces (af_heart, am_fenrir, bf_isabella y bm_fable), los diccionarios de pronunciación `us_gold.json` y `gb_gold.json` de misaki 0.9.4, un etiquetador morfológico de spaCy (`en_core_web_sm` 3.8.0) y dos binarios propios (`guess_us.bin`, `guess_gb.bin`) para la pronunciación de palabras desconocidas, entrenados por Projord sobre los diccionarios de misaki.

Su relevancia es acotada pero clara: sirve como referencia reproducible de cómo empaquetar Kokoro-82M para un motor de TTS ligero en producción, con licencia Apache 2.0 y un tamaño de repositorio de 0,2 GB. El modelo base, Kokoro-82M, es un modelo TTS de 82 millones de parámetros conocido por ofrecer calidad competitiva con un coste computacional muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz (TTS) basado en Kokoro-82M v1.0; arquitectura interna no detallada en la información disponible |
| Parametros totales | 82 millones (según el nombre del modelo base, Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | float16 (pesos a 16 bits; el motor Panoram computa en 32 bits) |
| Idiomas soportados | inglés (voces en inglés estadounidense y británico: af_heart, am_fenrir, bf_isabella, bm_fable) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`kokoro.safetensors`, `voices.safetensors`) más JSON y binarios auxiliares |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de Kokoro-82M más allá de su naturaleza de modelo TTS de 82 millones de parámetros. Este repositorio tampoco aporta datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card de `hexgrad/Kokoro-82M`.

Las modificaciones introducidas por Projord respecto al original son puramente de empaquetado e inferencia: plegado de la normalización de pesos en los tensores, almacenamiento a media precisión (float16), reducción a cuatro voces y reempaquetado en safetensors. Los pesos no se han modificado en lo esencial. Adicionalmente, Projord aporta dos binarios de pronunciación para palabras desconocidas (`guess_us.bin`, `guess_gb.bin`), entrenados sobre los diccionarios de misaki, que complementan el etiquetador de spaCy y los diccionarios de pronunciación para el pipeline de conversión texto-a-fonemas.

## Capacidades

- Síntesis de voz (texto a audio) en inglés, con cuatro voces: dos femeninas (af_heart, bf_isabella) y dos masculinas (am_fenrir, bm_fable), cubriendo acento estadounidense y británico.
- Conversión de texto a fonemas mediante diccionarios de pronunciación (misaki 0.9.4) y etiquetado morfológico con spaCy `en_core_web_sm`.
- Pronunciación de palabras fuera de diccionario mediante los binarios `guess_us.bin` y `guess_gb.bin`.
- Inferencia en precisión mixta: pesos en float16, cómputo en float32 en el motor Panoram.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es exclusivamente un modelo TTS.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Narración de voz para la aplicación Panoram: el paquete está diseñado específicamente para que el motor Rust de Panoram descargue y ejecute las voces de Pano sin pasos de conversión adicionales, al estar los pesos ya plegados y en safetensors.
- Asistentes de voz en local con requisitos de recursos mínimos: con 82 millones de parámetros y pesos en float16, el modelo puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace adecuado para dispositivos con poca VRAM.
- Lectura de contenido en inglés (artículos, correos, notificaciones) en aplicaciones de escritorio o móviles, usando las cuatro voces incluidas para alternar entre acentos US y GB y entre voces masculinas y femeninas.
- Generación de audio para prototipos y demos: el tamaño del repositorio (0,2 GB) permite clonar el paquete completo en entornos de desarrollo sin infraestructura pesada.
- Integración en pipelines de Rust: al estar pensado para el motor `src/neural/kokoro.rs` de Panoram, sirve como referencia para integrar Kokoro en otros motores nativos que consuman safetensors.
- Evaluación comparativa de motores TTS: al ser un reempaquetado fiel del original con precisión reducida, permite medir el impacto de float16 frente a float32 en calidad de audio y latencia dentro de un mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 82 millones de parámetros en float16, los pesos ocupan aproximadamente 164 MB, más los recursos auxiliares (voces, diccionarios, etiquetador), dentro de un repositorio de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo no requiere A100 ni H100. Cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM libre; también es viable en CPU.
- Opciones de despliegue: el motor previsto es Panoram (`src/neural/kokoro.rs`, Rust). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuados para un modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| projord/kokoro-82m-panoram-f16 | 82 M | no disponible (TTS) | sin benchmarks publicados en la ficha | Apache 2.0 | Hugging Face, repo de 0,2 GB |
| hexgrad/Kokoro-82M | 82 M | no disponible (TTS) | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible con la información disponible es frente al modelo base `hexgrad/Kokoro-82M`: mismos pesos esenciales, misma licencia, pero con normalización de pesos plegada, precisión float16, solo cuatro voces y empaquetado en safetensors orientado al motor Panoram. No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües en este paquete.
- Incluye únicamente cuatro voces, frente a la selección más amplia del modelo base; si se necesitan otras voces hay que recurrir a `hexgrad/Kokoro-82M`.
- El almacenamiento en float16 puede introducir diferencias mínimas de calidad de audio frente a los pesos originales en float32; el motor Panoram computa en 32 bits, pero los pesos de partida están a 16 bits.
- El paquete está acoplado al motor Panoram: los binarios `guess_us.bin` y `guess_gb.bin` son propietarios de Projord y su formato no está documentado para otros motores.
- La licencia Apache 2.0 permite uso comercial, pero el etiquetador de spaCy `en_core_web_sm` se distribuye bajo MIT y los diccionarios de misaki bajo Apache 2.0; conviene conservar las atribuciones correspondientes.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero sí puede producir pronunciaciones incorrectas en palabras desconocidas o nombres propios, dependiendo de los binarios de pronunciación.
- No se documentan métricas de calidad (MOS, WER) ni latencias en esta ficha; cualquier decisión de producción debería basarse en una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/projord/kokoro-82m-panoram-f16
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio del motor Panoram: https://github.com/PROJORD-LLC/panoram
- Misaki (diccionarios de pronunciación, hexgrad): no disponible como enlace en la información proporcionada
- spaCy `en_core_web_sm` (ExplosionAI): no disponible como enlace en la información proporcionada
