# theoracleguy/pocket-tts-onnx-v2

## Resumen

Pocket TTS ONNX v2 es una exportación a ONNX Runtime de los modelos de síntesis de voz (text-to-speech) de Kyutai, empaquetados en siete bundles independientes por idioma: neerlandés, francés, inglés, español, portugués, alemán e italiano. Cada bundle contiene un transformer FlowLM de 6 capas cuantizado dinámicamente a int8, un módulo de flujo de un paso en float32, un decodificador Mimi que produce audio a 24 kHz y un tokenizador SentencePiece propio del idioma. El repositorio ocupa 1,2 GB en total y cada bundle pesa 173 MB.

El modelo resuelve la síntesis de voz local y ligera para herramientas de agentes de código y aplicaciones de escritorio en Linux y Windows, sin necesidad de GPU de gran tamaño ni de servicios en la nube. Su relevancia radica en que ofrece una alternativa abierta (CC-BY-4.0) y portable (ONNX) a los TTS propietarios, con siete idiomas europeos y snapshots de voz precalculados como KV-cache.

La arquitectura subyacente es un modelo de lenguaje de flujo (FlowLM) de tipo transformer con 6 capas, acoplado a un decodificador de audio Mimi de Kyutai. No se dispone de datos sobre el número exacto de parámetros totales ni de la longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer FlowLM de 6 capas + decodificador Mimi (audio 24 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (quantize_dynamic sobre MatMul) para flow_lm_main; float32 para flow_lm_flow y mimi_decoder |
| Idiomas soportados | neerlandes, frances, ingles, espanol, portugues, aleman, italiano |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (onnxruntime), safetensors para snapshots de voz, SentencePiece para tokenizador |
| Tamano por bundle | 173 MB (7 bundles, 1,2 GB total) |
| Frecuencia de muestreo de salida | 24 kHz |
| Modelo base | kyutai/pocket-tts (revision a7056f50...) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de dos etapas: un transformer FlowLM de 6 capas que procesa los tokens de texto (tokenizados con SentencePiece) y genera latentes, seguido de un decodificador Mimi que convierte esos latentes en audio a 24 kHz. La exportación separa el transformer en dos grafos ONNX: `flow_lm_main_int8.onnx` (pesos cuantizados a int8 mediante `quantize_dynamic` de ONNX Runtime sobre operaciones MatMul) y `flow_lm_flow.onnx` (un paso de flujo en float32). El decodificador Mimi se exporta también en float32.

Los pesos proceden de `kyutai/pocket-tts-without-voice-cloning` en la revisión `a7056f505a4a8ca72d8b5fb1440071d6f1a35739`, verificados por sha256. La exportación se realizó con el exportador `lomotron/pocket-tts-onnx-export` (MIT) usando torch 2.9.1, onnx 1.23.2, onnxscript 0.7.2 y onnxruntime 1.31.0. Como validación, el exportador reprodujo byte a byte el bundle `english_2026-04` de KevinAHM/pocket-tts-onnx. El exportador incluye una versión antigua de `pocket-tts` que usa GELU exacto en lugar de la aproximación tanh de Kyutai 3.1.0, con una diferencia de aproximadamente 1e-3 en la salida del transformer.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas europeos: neerlandés, francés, inglés, español, portugués, alemán e italiano.
- Generación de audio a 24 kHz mediante decodificador Mimi.
- Soporte de voces precalculadas: cada bundle incluye 8 snapshots de voz como KV-cache en safetensors, además de las voces propias de Kyutai (no incluidas en este repo).
- Integración con herramientas de agentes de código: el bundle actúa como herramienta de voz para agentes en Linux y Windows.
- Ejecución en ONNX Runtime, lo que permite despliegue portable sin dependencia de PyTorch en inferencia.
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso ni otras capacidades más allá de TTS.

## Casos de uso

- Herramientas de agentes de código con salida de voz: el bundle se integra como una herramienta de síntesis de voz que los agentes invocan para leer respuestas en Linux y Windows, aprovechando el formato ONNX y el tamaño reducido de 173 MB por idioma.
- Asistentes de escritorio locales multilingües: al incluir siete bundles independientes con tokenizadores propios, una aplicación puede seleccionar el bundle del idioma del usuario y sintetizar voz sin conexión a la nube.
- Lectura de texto en aplicaciones de accesibilidad: el modelo convierte texto a audio a 24 kHz con cuantización int8, lo que reduce el consumo de memoria y permite ejecutarse en equipos sin GPU dedicada.
- Generación de locuciones para contenido educativo o documentación: los snapshots de voz permiten mantener timbres consistentes entre sesiones, útiles para narración de tutoriales o cursos.
- Integración en pipelines de CI/CD para pruebas de audio: al ser ONNX, el modelo puede ejecutarse en entornos de integración continua para validar síntesis de voz en distintos idiomas sin depender de servicios externos.
- Prototipado de interfaces conversacionales: los desarrolladores pueden evaluar calidad de voz y latencia en siete idiomas antes de comprometerse con un proveedor comercial, gracias a la licencia CC-BY-4.0.
- Síntesis de voz en dispositivos con recursos limitados: el tamaño de 173 MB por bundle y la cuantización int8 lo hacen adecuado para equipos de escritorio y portátiles con CPU moderna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el bundle de 173 MB con transformer int8 sugiere un consumo de memoria bajo, apto para CPU.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información; el diseño ONNX con cuantización int8 apunta a ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (librería `onnxruntime`), con el script `pocket_tts_onnx.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| theoracleguy/pocket-tts-onnx-v2 | no disponible (6 capas FlowLM) | no disponible | 7 (nl, fr, en, es, pt, de, it) | CC-BY-4.0 | ONNX |
| KevinAHM/pocket-tts-onnx | no disponible | no disponible | sin neerlandes, sin frances 6 capas, sin ingles 2026-10; es/pt/de/it de abril 2026 | no disponible | ONNX |
| kyutai/pocket-tts-without-voice-cloning | no disponible | no disponible | segun bundles de Kyutai | no disponible | safetensors |

La ventaja de este repositorio frente a KevinAHM/pocket-tts-onnx es la inclusión del neerlandés, el francés de 6 capas, el inglés 2026-10 y los modelos de español, portugués, alemán e italiano publicados por Kyutai desde octubre de 2026. Frente a los pesos originales de Kyutai, aporta el formato ONNX cuantizado y snapshots de voz adicionales.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa en TTS, pero no se han publicado evaluaciones de fidelidad de pronunciación ni de naturalidad.
- Limitaciones de contexto o idioma: el modelo cubre siete idiomas europeos; no se mencionan otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir con la atribución a Kyutai y al autor de la exportación.
- Caveats para producción: la cuantización int8 puede introducir degradación de calidad frente a los pesos originales en float32; el exportador usa GELU exacto en lugar de la aproximación tanh de Kyutai 3.1.0, con diferencia de ~1e-3 en la salida del transformer. Las voces de Kyutai no están incluidas y deben obtenerse del repositorio original. No se han publicado benchmarks de calidad ni de latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theoracleguy/pocket-tts-onnx-v2
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Exportador: https://github.com/lomotron/pocket-tts-onnx-export
- Referencia de layout: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Voces adicionales: https://huggingface.co/lineofflight/pocket-tts-kokoro-voices
