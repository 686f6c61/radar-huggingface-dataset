# viperdevAI/Viperfish-Twilight-4B-16bit

## Resumen
Viperfish Twilight 4B (16-bit) es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario viperdevAI, especializado en generación de código Swift y SwiftUI para pantallas e interfaces de usuario. El modelo está empaquetado en formato MLX en precisión de 16 bits y se distribuye bajo licencia Apache-2.0, con el objetivo de ejecutarse localmente en ordenadores personales (principalmente Mac Apple Silicon, dado el formato MLX). El autor lo presenta como un especialista "pequeño" que trabaja mejor una pantalla cada vez, y lo entrena sobre respuestas de SwiftUI generadas por Qwen 4 35B, verificadas ejecutando cada aplicación.

El problema que resuelve es la generación fiable de código SwiftUI de una sola pantalla desde un modelo pequeño que cabe en equipos de consumo. Su relevancia se basa en que el ajuste mejora notablemente respecto al modelo base: según la propia model card, pasa de 6 de 40 pantallas funcionales en el modelo sin entrenar a 23 de 40 tras el finetune, en un test propio del autor. Se trata de un modelo muy reciente (publicado el 29 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, por lo que no existe validación independiente de comunidad.

Dado que el autor indica explícitamente que el tamaño de pesos no debe inferirse del recuento de parámetros no verificado, los datos de tamaño (8.4 GB de repositorio en 16 bits) se presentan tal cual los facilita la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3.5-4B; arquitectura detallada no disponible en la información proporcionada) |
| Parametros totales | 4B (según el nombre del modelo y el modelo base; no disponible el desglose exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16-bit (esta versión); también existen versiones publicadas en MLX 4-bit y 8-bit, y GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX con safetensors (repo de 8.4 GB) |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen/Qwen3.5-4B y se entrenó mediante QLoRA en un único Mac mini, con un conjunto de 5.663 "lecciones". Estas lecciones consisten en respuestas de SwiftUI escritas por Qwen 4 35B, cada una de las cuales fue verificada ejecutando la aplicación y usándola. El objetivo es especializar un modelo de 4B en la generación de código Swift/SwiftUI de pantallas individuales, con especial énfasis en que el código resultante sea funcional y compilable.

La innovación técnica destacable es el método de curación del dataset de entrenamiento: en lugar de datos sintéticos sin verificar, el autor ejecuta cada aplicación generada por el modelo profesor (Qwen 4 35B) y comprueba su funcionamiento, produciendo lecciones de mayor calidad. El ajuste se realiza con QLoRA, lo que minimiza los requisitos de memoria durante el entrenamiento y permite completarlo en un Mac mini. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO.

## Capacidades
- Generación de texto y código, con especialización en Swift y SwiftUI.
- Generación de código de aplicaciones SwiftUI de una sola pantalla, verificadas mediante ejecución real.
- Conversaciones multi-turno (pipeline text-generation con tag conversational).
- Formato MLX nativo para ejecución local en Apple Silicon mediante mlx-lm.
- No se documentan capacidades de tool calling/function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Soporte multilingüe limitado al inglés (en), según los metadatos.
- El autor declara que el modelo no está pensado para construir aplicaciones completas a partir de un único prompt ni para otros lenguajes de programación.

## Casos de uso
- Generación de código SwiftUI para una pantalla concreta: el modelo está entrenado específicamente para construir una pantalla cada vez, lo que encaja con desarrollo incremental de interfaces.
- Aplicaciones macOS e iOS locales con MLX: al ejecutarse mediante mlx-lm en equipos Apple Silicon, permite asistencia de código sin conexión externa.
- Prototipado rápido de interfaces: generar vistas SwiftUI a partir de descripciones y compilarlas manualmente para validación.
- Herramientas de productividad personal para desarrolladores Swift: un asistente local que propone código de interfaz sin enviar datos a la nube.
- Generación asistida de componentes de UI como formularios, listas o pantallas de detalle, comprobando siempre el resultado en el compilador.
- Experimentos de investigación en fine-tuning con QLoRA: el repositorio de 16 bits se indica explícitamente como material "para entrenamiento y experimentos posteriores", siendo base para nuevos finetunes.
- Integración en pipelines locales de Apple Silicon con mlx-lm, donde el equilibrio entre tamaño (4B) y especialización permite iterar rápido en un portátil.

## Benchmarks y rendimiento
El autor reporta una evaluación propia de 40 pantallas que deben ser construidas, abiertas y usadas por un programa. Los resultados se obtuvieron una sola vez, con el modelo original antes del empaquetado. La tabla del autor es la siguiente:

| Modelo | Pantallas que funcionan |
|---|---|
| Qwen3.5-4B (sin entrenar) | 6 de 40 |
| Viperfish Sunlight 1.5B | 5 de 40 |
| **Viperfish Twilight 4B** | **23 de 40** |
| Qwen 4 35B (profesor) | 34 de 40 |

Por dificultad: 12 de 14 fáciles, 9 de 16 medias y 2 de 10 difíciles.

Nota del autor: es un test pequeño y propio ("unos pocos más o menos pueden ser suerte"), por lo que estos números deben tomarse como orientativos y no como benchmarks estandarizados (no hay MMLU, HumanEval, GSM8K ni similares reportados). No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware
- Inferencia en 16 bits: el repositorio ocupa 8.4 GB; el autor indica que esta versión es para entrenamiento y experimentos, no para ejecución diaria en Macs de 8 GB.
- Versiones alternativas: MLX 4-bit "para Macs con 8 GB" y MLX 8-bit "recomendado si tu Mac tiene 16 GB o más". GGUF para Ollama, llama.cpp y LM Studio.
- Las GPU recomendadas no están especificadas en la información proporcionada; el formateo MLX apunta a Apple Silicon.
- Capacidad en GPUs de consumo: no confirmada explícitamente; la model card menciona Macs con 8 GB para la versión 4-bit, lo que sugiere que la versión 16-bit de 8.4 GB no cabe cómodamente en equipos de 8 GB.
- Opciones de despliegue: mlx-lm (nativo), Ollama, llama.cpp y LM Studio mediante la versión GGUF.
- Latencia y throughput: no disponibles.
- Comando de ejecución documentado: `pip install mlx-lm` y `mlx_lm.chat --model viperdevAI/Viperfish-Twilight-4B-16bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Especializacion | Test propio (40 pantallas) | Licencia | Notas |
|---|---|---|---|---|---|
| Viperfish Twilight 4B (16-bit) | 4B | Swift/SwiftUI | 23 de 40 | Apache-2.0 | Finetune QLoRA sobre Qwen3.5-4B, formato MLX |
| Qwen3.5-4B (base) | 4B | General (texto/código) | 6 de 40 | Ver licencia de Qwen | Modelo base sin especializar en SwiftUI |
| Viperfish Sunlight 1.5B | 1.5B | Swift/SwiftUI | 5 de 40 | No disponible | Versión más pequeña del mismo autor |
| Qwen 4 35B (profesor) | 35B | General | 34 de 40 | No disponible | Modelo profesor usado para generar las lecciones |

No se dispone de benchmarks estandarizados (MMLU, HumanEval, etc.) para comparar con modelos de la misma categoría (4B, especializados en Swift/SwiftUI); los únicos datos son el test propio del autor.

## Limitaciones y advertencias
- El modelo comete errores: el autor recomienda compilar y probar siempre el código generado. Las versiones 4-bit "pueden fallar un poco más".
- No está pensado para generar aplicaciones completas desde un único prompt ni para lenguajes de programación distintos de Swift/SwiftUI.
- Las pantallas difíciles a menudo no funcionan al primer intento (2 de 10 en el test del autor).
- Sesgos conocidos: no disponibles; al estar entrenado sobre respuestas de un modelo profesor (Qwen 4 35B), puede heredar sesgos de este y errores sistemáticos de sus salidas.
- Riesgo de alucinación: no se documenta, pero al ser un modelo pequeño de 4B y entrenado en un dominio estrecho, la generación fuera de dominio es poco fiable.
- Idiomas: solo inglés admitido en metadatos; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con los requisitos de atribución que establezca la licencia; el autor atribuye todo el crédito del modelo base al equipo de Qwen.
- El modelo tiene cero descargas y cero likes y se publicó el 29 de diciembre de 2026: no hay validación independiente de la comunidad.
- Los resultados de benchmark provienen de un test propio de 40 pantallas ejecutado una sola vez, por lo que la precisión de las cifras es limitada.
- El formato MLX limita la ejecución a entornos Apple Silicon; fuera de Apple se requiere usar la versión GGUF con otras herramientas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-16bit
- Versión MLX 4-bit: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B
- Versión MLX 8-bit: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-8bit
- Versión GGUF: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-GGUF
- Versión hermana 1.5B: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
