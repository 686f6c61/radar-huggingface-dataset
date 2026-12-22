# statecs/gemma-4-E2B-it-litert-lm

## Resumen

`statecs/gemma-4-E2B-it-litert-lm` es un espejo no oficial del archivo `gemma-4-E2B-it.litertlm`, una conversión al formato LiteRT-LM del modelo `google/gemma-4-E2B-it` de Google. El repositorio no introduce modificaciones: reproduce byte a byte el artefacto publicado por `litert-community` en un commit concreto, con el objetivo de disponer de una URL fija y estable frente a posibles retiradas o cambios del repositorio original.

El modelo subyacente es un Gemma 4 en variante E2B (orientada a despliegue en dispositivo, con aproximadamente 2.000 millones de parámetros efectivos), ajustado para instrucciones (`-it`) y empaquetado en LiteRT-LM, el runtime de Google para ejecución local de modelos de lenguaje en Android, ChromeOS, Linux y otros entornos con recursos limitados. Su relevancia radica en que permite ejecutar un LLM de calidad razonable en hardware de consumo sin GPU dedicada, algo crítico para aplicaciones on-device con requisitos de privacidad y latencia.

El repositorio tiene un tamaño de 2,6 GB, licencia Apache 2.0 y apenas 7 descargas en el momento de la consulta, lo que refleja su carácter de espejo de disponibilidad más que de distribución principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); detalles internos no disponibles |
| Parametros totales | No disponible (la denominación E2B sugiere ~2.000 millones efectivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto `.litertlm` está cuantizado, pero no se especifica el esquema) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el proceso de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del espejo no aporta estos datos y se limita a declarar que el archivo es una copia sin modificar del publicado por `litert-community`.

Lo único verificable es que el modelo base es `google/gemma-4-E2B-it`, una variante instruction-tuned de la familia Gemma 4 de Google, y que ha sido convertido al formato LiteRT-LM para su ejecución con el runtime homónimo. LiteRT-LM es la evolución de TensorFlow Lite para modelos generativos, con soporte para aceleración por GPU, NPU y CPU en dispositivos móviles y de escritorio. Cualquier innovación técnica concreta (mecanismos de atención, decodificación especulativa, etc.) queda fuera de la información disponible.

## Capacidades

- Generación de texto en modo instrucciones (variante `-it`).
- Razonamiento y respuesta a preguntas de propósito general, presumiblemente heredadas del modelo base Gemma 4.
- Ejecución local on-device mediante el runtime LiteRT-LM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- **Asistentes on-device en Android**: el formato LiteRT-LM está diseñado para integrarse en aplicaciones móviles mediante el runtime de Google, permitiendo un asistente conversacional que no envía datos a la nube. El tamaño de 2,6 GB del artefacto encaja en el almacenamiento de un smartphone moderno.
- **Procesamiento de texto sin conexión en portátiles**: al no requerir GPU dedicada, el modelo puede ejecutarse en CPU en equipos con 4-8 GB de RAM, útil para aplicaciones de escritura asistida, resumen o clasificación en entornos sin conectividad.
- **Prototipado de aplicaciones de privacidad**: desarrolladores que necesitan demostrar que el procesamiento de texto sensible (notas médicas, documentos personales) nunca sale del dispositivo pueden usar este espejo como dependencia estable en sus pipelines.
- **Integración en ChromeOS y dispositivos edge**: LiteRT-LM soporta múltiples plataformas de Google; el modelo puede desplegarse en Chromebooks o dispositivos IoT con NPU para tareas de generación de texto acotadas.
- **Evaluación comparativa de runtimes**: investigadores que comparan el rendimiento de LiteRT-LM frente a llama.cpp u Ollama en el mismo modelo pueden usar este artefacto como referencia reproducible con URL fija.
- **Reproducibilidad de experimentos**: al fijar el commit exacto del archivo original, el espejo garantiza que un experimento publicado pueda reproducirse aunque el repositorio upstream cambie o desaparezca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el artefacto ocupa 2,6 GB en disco; se estima un consumo de RAM en el rango de 3-4 GB para inferencia, aunque no se especifica oficialmente.
- **GPU recomendadas**: no disponible. LiteRT-LM puede aprovechar GPU móviles (Adreno, Mali) y NPUs, pero no hay lista oficial en la información proporcionada.
- **Compatibilidad con GPU de consumo**: no confirmada. El formato está orientado a dispositivos móviles y edge, no a GPUs de escritorio como RTX 4090.
- **Opciones de despliegue**: runtime LiteRT-LM (Android, Linux, ChromeOS). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| statecs/gemma-4-E2B-it-litert-lm | ~2B efectivos (E2B) | no disponible | Apache 2.0 | LiteRT-LM | Espejo no oficial |
| google/gemma-4-E2B-it | ~2B efectivos (E2B) | no disponible | Apache 2.0 (según este repo) | safetensors (presumible) | Repositorio oficial de Google |
| litert-community/gemma-4-E2B-it-litert-lm | ~2B efectivos (E2B) | no disponible | Apache 2.0 | LiteRT-LM | Repositorio upstream del espejo |

La comparativa se limita a las tres variantes del mismo modelo, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoría (por ejemplo, otros modelos on-device de ~2B). Cualquier comparación con modelos como Gemma 2 2B, Phi-3 mini o Qwen2.5 1.5B requeriría datos que no están en la información proporcionada.

## Limitaciones y advertencias

- **Espejo no oficial**: el repositorio no está mantenido por Google ni por `litert-community`; su continuidad depende del autor (`statecs`), con solo 7 descargas y sin garantías de soporte.
- **Sin model card técnica**: no hay información sobre sesgos, idiomas, contexto máximo ni comportamiento en producción; el desarrollador debe consultar el repositorio original de Google para esos datos.
- **Formato propietario del runtime**: `.litertlm` solo es utilizable con LiteRT-LM; no es portable a llama.cpp, vLLM u otros motores sin conversión adicional.
- **Riesgo de alucinación**: inherente a modelos de ~2B parámetros; no se han publicado evaluaciones que cuantifiquen este riesgo.
- **Licencia**: Apache 2.0 según la model card, pero conviene verificar los términos del modelo base `google/gemma-4-E2B-it`, ya que las licencias de la familia Gemma suelen incluir cláusulas de uso aceptable adicionales.
- **Cuantización no especificada**: se desconoce el esquema exacto (int8, int4, mixed), lo que dificulta estimar pérdida de calidad frente al modelo original.
- **Sin datos de contexto**: no se puede garantizar el soporte de conversaciones largas ni de ventanas superiores a las típicas de modelos pequeños.

## Enlaces

- Repositorio del espejo: https://huggingface.co/statecs/gemma-4-E2B-it-litert-lm
- Repositorio upstream LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Modelo base oficial: https://huggingface.co/google/gemma-4-E2B-it
- Commit referenciado del archivo original: `0cf3bf1bda4b23e529296ca85ea8ba97807e027c`
