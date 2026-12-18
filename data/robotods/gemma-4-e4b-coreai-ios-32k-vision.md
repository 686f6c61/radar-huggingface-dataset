# RobotoDS/gemma-4-E4B-coreai-ios-32k-vision

## Resumen

Gemma 4 E4B Vision — Core AI es una exportación del modelo multimodal `google/gemma-4-E4B-it` de Google, realizada por el usuario RobotoDS mediante la herramienta `apple/coreai-models`. El resultado es un bundle estático `.aimodel` pensado para ejecutarse en el Apple Neural Engine (ANE) a través de las APIs `CoreAILanguageModel` y `CoreAIVisionLanguageModel` junto con el framework `FoundationModels`, con soporte mínimo de iOS/iPadOS 27.2+ o macOS 27.2+.

El bundle conserva la naturaleza de modelo de lenguaje y visión (VLM) del original, amplía la ventana de contexto hasta 32 768 tokens con una escalera de longitudes `[1024, 8192, 32768]`, e incluye un codificador visual con resolución en buckets de `[384, 768, 1152]` píxeles. Se distribuye con cuantización mixta de 4 bits palettizada más embeddings por capa en 8 bits, ocupando aproximadamente 5,3 GB en disco (5,7 GB de repositorio).

Su relevancia radica en que permite ejecutar un VLM de la familia Gemma 4 de forma totalmente local en dispositivos Apple con Neural Engine, sin depender de la nube, con soporte nativo de tool calling, razonamiento y generación guiada mediante XGrammar. Requiere al menos 12 GB de RAM, con picos superiores a 6 GB durante la especialización inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (bundle estático `.aimodel`, `kind: vlm`, derivado de `google/gemma-4-E4B-it`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 32 768 tokens (escalera: 1024, 8192, 32768) |
| Tipos de cuantizacion | 4 bits palettizada mixta (`4bit_palettized`) + embeddings por capa en 8 bits (`_ple.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI `.aimodel` (bundle estático, `metadata_version: 0.2`) + safetensors auxiliares |
| Codificador visual | `vision.aimodel`, buckets multi-resolución 384, 768, 1152 px |
| Tamano en disco | ~5,3 GB (repositorio: 5,7 GB) |
| Hardware minimo | iOS/iPadOS 27.2+ o macOS 27.2+, 12 GB+ RAM |
| Libreria | `coreai-models` |
| Modelo base | `google/gemma-4-E4B-it` |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base `google/gemma-4-E4B-it` (tipo de transformer, número de capas, dimensiones, número de parámetros ni composición del dataset de entrenamiento). Lo que sí se documenta es el proceso de exportación: se ha utilizado `apple/coreai-models` con el script `models/gemma4/export.py`, con las opciones `--max-context-length 32768`, `--include-vision` y `--emit-hidden-states`.

El bundle resultante es de forma estática y está optimizado para ejecución en el Apple Neural Engine. La compresión combina cuantización de 4 bits palettizada con embeddings por capa en 8 bits, una técnica que reduce el peso en memoria manteniendo la calidad de representación. La opción `--emit-hidden-states` deja el modelo preparado para decodificación especulativa (`emits_hidden_states: true`), lo que permite acelerar la generación emparejándolo con un modelo borrador. El codificador visual se exporta como un modelo separado (`vision.aimodel`) con una escalera de resoluciones que cubre 384, 768 y 1152 píxeles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto en modo conversacional mediante `CoreAILanguageModel`.
- Comprensión de imágenes mediante `CoreAIVisionLanguageModel`, con soporte multi-resolución (384, 768 y 1152 px).
- Razonamiento (modo reasoning) según la model card del bundle.
- Tool calling nativo (function calling) integrado en el runtime de `FoundationModels`.
- Generación guiada mediante XGrammar y el mecanismo `@Generable` de Swift.
- Tokenizador embebido en el bundle, sin dependencias externas de tokenización.
- Preparado para decodificación especulativa gracias a la emisión de estados ocultos.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistentes conversacionales locales en iOS/iPadOS: el modelo puede gestionar sesiones multi-turno con hasta 32 768 tokens de contexto, suficiente para conversaciones largas o documentos extensos, sin enviar datos a la nube.
- Análisis de imágenes en el dispositivo: mediante `CoreAIVisionLanguageModel` se pueden describir, clasificar o extraer información de imágenes con resoluciones de hasta 1152 px, útil en apps de accesibilidad, catalogación de fotos o lectura de documentos.
- Automatización de flujos con tool calling: el soporte nativo de function calling permite que la app invoque APIs locales (calendario, contactos, archivos) desde el propio modelo, integrándose con `FoundationModels`.
- Generación estructurada con `@Generable` y XGrammar: útil para extraer datos en JSON o tipos Swift tipados a partir de texto libre o imágenes, por ejemplo para formularios o extracción de entidades.
- Razonamiento multi-paso en el dispositivo: el modo reasoning permite tareas de planificación o resolución de problemas sin conexión, aprovechando la ventana de 32K tokens.
- Procesamiento de documentos largos: con 32 768 tokens de contexto se pueden resumir o responder preguntas sobre informes, contratos o artículos extensos directamente en el dispositivo.
- Prototipado de apps de IA generativa en Apple: al estar empaquetado como bundle `.aimodel` y usar las APIs oficiales de Apple, sirve como base para experimentar con VLMs locales en el ecosistema Apple.
- Escenarios con requisitos de privacidad: al ejecutarse íntegramente en el ANE, es adecuado para aplicaciones sanitarias, legales o corporativas donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card incluye un smoke benchmark medido en un Apple M4 Max con `llm-runner`:

| Metrica | Valor |
|---|---|
| Especializacion de primera carga (unica, cacheada en `AIModelCache`) | 114,8 s |
| Prefill de prompt | 114,5 tok/s |
| Generacion | 27,4 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- RAM mínima: 12 GB+ en el dispositivo (iOS/iPadOS 27.2+ o macOS 27.2+). Durante la primera carga y especialización se superan los 6 GB de pico; en dispositivos de 8 GB se recomienda el modelo alternativo `RobotoDS/gemma-4-E2B-qat-coreai-ios-16k`.
- GPU/NPU recomendadas: Apple Neural Engine (ANE) de chips Apple Silicon; el benchmark se midió en un Apple M4 Max.
- No cabe en GPUs consumer NVIDIA (RTX 4090, etc.): el formato `.aimodel` es específico de Core AI y del ANE.
- Opciones de despliegue: `CoreAILanguageModel` y `CoreAIVisionLanguageModel` con `FoundationModels` en Swift; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 114,5 tok/s de prefill y 27,4 tok/s de generación en M4 Max; la especialización inicial de 114,8 s es única y queda cacheada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B Vision — Core AI (este) | No disponible (base E4B) | 32 768 | `.aimodel` / ANE iOS-macOS | Apache 2.0 | Incluye visión, tool calling, reasoning, decodificación especulativa |
| `google/gemma-4-E4B-it` | No disponible | No disponible | Pesos originales (no documentado aquí) | Apache 2.0 | Modelo base del que deriva esta exportación |
| `RobotoDS/gemma-4-E2B-qat-coreai-ios-16k` | No disponible (base E2B) | 16 000 aprox. (según nombre) | `.aimodel` / ANE | No disponible | Alternativa para dispositivos de 8 GB de RAM |

No se dispone de más datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Requiere iOS/iPadOS 27.2+ o macOS 27.2+ y al menos 12 GB de RAM; no es ejecutable en dispositivos de 8 GB ni en plataformas no Apple.
- La primera carga implica una especialización de ~114,8 s que consume más de 6 GB de pico; hay que planificarla en la experiencia de usuario.
- El formato `.aimodel` es propietario de Core AI y no es portable a otros runtimes (vLLM, llama.cpp, etc.).
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación del modelo base.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- La licencia Apache 2.0 cubre los pesos derivados, pero la herramienta de exportación `apple/coreai-models` tiene licencia BSD-3-Clause; conviene revisar ambas para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del bundle.
- No se documenta el pipeline de inferencia ni métricas de calidad (perplejidad, benchmarks) del bundle cuantizado frente al modelo original.

## Enlaces

- [Hugging Face: RobotoDS/gemma-4-E4B-coreai-ios-32k-vision](https://huggingface.co/RobotoDS/gemma-4-E4B-coreai-ios-32k-vision)
- [Modelo base: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Alternativa para 8 GB: RobotoDS/gemma-4-E2B-qat-coreai-ios-16k](https://huggingface.co/RobotoDS/gemma-4-E2B-qat-coreai-ios-16k)
- [Toolchain de exportación: apple/coreai-models](https://github.com/apple/coreai-models)
