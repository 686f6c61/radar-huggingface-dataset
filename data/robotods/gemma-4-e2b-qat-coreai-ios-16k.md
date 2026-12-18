# RobotoDS/gemma-4-E2B-qat-coreai-ios-16k

## Resumen

Gemma 4 E2B QAT Core AI es una exportación del modelo `google/gemma-4-E2B-it-qat-mobile-transformers` de Google, realizada por RobotoDS mediante la herramienta `apple/coreai-models`, para su ejecución en el Apple Neural Engine (ANE) a través de `CoreAILanguageModel` y el framework `FoundationModels` en iOS, iPadOS y macOS 27.2 o superiores. El modelo está diseñado para inferencia completamente en dispositivo (on-device), sin necesidad de conexión a servidores externos, lo que lo hace relevante para aplicaciones móviles que requieren privacidad, baja latencia y funcionamiento offline.

Se trata de un modelo de la familia Gemma 4 en su variante "E2B" (probablemente "Efficient 2B"), cuantizado mediante Quantization-Aware Training (QAT) y empaquetado en el formato estático `.aimodel` de Core AI. El bundle ocupa aproximadamente 2,4 GB en disco, soporta una ventana de contexto de 16.384 tokens con escalera configurable `[1024, 8192, 16384]` y requiere un mínimo de 8 GB de RAM en el dispositivo. Su licencia es Apache 2.0, heredada del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere ~2B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (escalera: 1024, 8192, 16384) |
| Tipos de cuantizacion | QAT nativo + cuantizacion estatica de activaciones INT8 + embeddings por capa a 8 bits (`_ple.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle Core AI `.aimodel` estatico (`metadata_version: 0.2`, `kind: llm`) |
| Tamano en disco | ~2,4 GB (repo: 2,5 GB) |
| Hardware minimo | iOS/iPadOS/macOS 27.2+, 8 GB+ RAM |
| Libreria | coreai-models |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `google/gemma-4-E2B-it-qat-mobile-transformers`, un transformer de la familia Gemma 4 en su variante E2B, entrenado por Google con Quantization-Aware Training (QAT) específicamente para despliegue móvil. No se dispone de información detallada en la documentación proporcionada sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, aunque la variante "-it" indica que se trata de un modelo ajustado para instrucciones.

La innovación técnica principal de esta exportación reside en el pipeline de conversión: se ha utilizado `apple/coreai-models` (`models/gemma4/export.py`) para transformar los pesos QAT originales en un bundle `.aimodel` de forma estática, optimizado para el Apple Neural Engine. El bundle combina los pesos QAT nativos con cuantización estática de activaciones a INT8 y embeddings por capa a 8 bits (`_ple.safetensors`), e incluye el tokenizador embebido y una especialización de primera carga que se cachea en `AIModelCache` (78,4 segundos medidos en un M4 Max).

## Capacidades

- Generación de texto en dispositivo con ventana de contexto de hasta 16.384 tokens.
- Razonamiento y modo de pensamiento (reasoning) integrado en la variante instruct.
- Llamada nativa a herramientas (tool calling / function calling).
- Generación guiada mediante XGrammar con anotaciones `@Generable` del framework FoundationModels.
- Tokenizador embebido en el propio bundle, sin dependencias externas.
- Ejecución acelerada en Apple Neural Engine (ANE) mediante Core AI.
- Integración directa con `LanguageModelSession` de FoundationModels en Swift.
- Capacidades multilingües: no disponible en la documentación proporcionada.

## Casos de uso

- Asistentes conversacionales en apps iOS/iPadOS: el modelo puede gestionar sesiones multi-turno con hasta 16.384 tokens de contexto gestionados por `LanguageModelSession`, funcionando completamente offline y sin enviar datos del usuario a servidores externos, lo que resulta adecuado para aplicaciones de salud, finanzas personales o productividad con requisitos de privacidad.
- Generación de texto guiada por esquema en apps nativas: mediante XGrammar y `@Generable`, el modelo puede producir respuestas estructuradas conformes a tipos Swift, útil para extracción de datos de formularios, clasificación de entradas o rellenado de campos en interfaces de usuario.
- Agentes locales con tool calling: al soportar llamada a herramientas nativa, puede orquestar acciones dentro de la app (crear recordatorios, consultar datos locales, ejecutar cálculos) sin salir del dispositivo, integrándose con el framework FoundationModels.
- Resumen y reescritura de documentos en el dispositivo: con 16K tokens de contexto, puede procesar correos largos, notas o artículos completos para generar resúmenes o reescrituras sin conexión, aprovechando la velocidad de generación de ~41,5 tok/s medida en M4 Max.
- Autocompletado y asistencia de escritura en apps de productividad: la baja latencia del ANE y la generación guiada permiten sugerencias en tiempo real dentro de editores de texto o clientes de correo en iPhone 15/16 Pro y iPads de 8 GB.
- Clasificación y enrutado de intenciones en apps móviles: el modelo puede analizar la entrada del usuario y decidir qué acción local ejecutar o qué herramienta invocar, sirviendo como capa de comprensión en asistentes de voz o chatbots integrados.
- Procesamiento de lenguaje natural en dispositivos sin conectividad: aplicaciones de campo, viajes o entornos con conectividad intermitente pueden beneficiarse de un modelo de 2,4 GB que cabe en el almacenamiento del dispositivo y funciona íntegramente en local.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Max con `llm-runner` (benchmark de humo, no comparativo):

| Metrica | Valor |
|---|---|
| Especializacion de primera carga (cacheada en AIModelCache) | 78,4 s |
| Prefill de prompt | 38,6 tok/s |
| Generacion | 41,5 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- RAM mínima: 8 GB en el dispositivo (el bundle ocupa ~2,4 GB en disco).
- Dispositivos compatibles: iPhone 15/16 Pro y iPads con 8 GB o más de RAM; macOS 27.2+ en Mac.
- Sistema operativo mínimo: iOS / iPadOS 27.2+ o macOS 27.2+.
- Aceleración: Apple Neural Engine (ANE) mediante Core AI; no requiere GPU dedicada.
- Despliegue: framework `FoundationModels` con `CoreAILanguageModel` en Swift; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.aimodel` es específico de Core AI.
- Latencia y throughput: ~41,5 tok/s de generación y ~38,6 tok/s de prefill en M4 Max; la primera carga requiere una especialización única de ~78,4 s que se cachea en `AIModelCache`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base `google/gemma-4-E2B-it-qat-mobile-transformers` sería el equivalente directo en formato Transformers, pero no se han proporcionado datos de parámetros, contexto ni rendimiento de ese modelo para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo está restringido a plataformas Apple con iOS/iPadOS/macOS 27.2+ y Apple Neural Engine; no puede ejecutarse en Android, Linux ni Windows.
- El formato `.aimodel` es propietario de Core AI y no es portable a otros runtimes de inferencia (vLLM, llama.cpp, Ollama, TGI).
- La primera carga requiere una especialización de ~78,4 s que debe cachearse; sin caché, la latencia inicial es elevada.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación en la documentación proporcionada.
- La cuantización INT8 de activaciones y los embeddings a 8 bits pueden degradar ligeramente la calidad respecto al modelo base en tareas sensibles a precisión numérica.
- Aunque la licencia es Apache 2.0, el modelo base es de Google y la herramienta de exportación es BSD-3-Clause; conviene revisar las condiciones de atribución de ambos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de su comportamiento en producción.
- La nomenclatura "E2B" sugiere un tamaño de ~2B parámetros, pero este dato no está confirmado en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/RobotoDS/gemma-4-E2B-qat-coreai-ios-16k
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Herramienta de exportacion: https://github.com/apple/coreai-models
