# Xylolabs/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es una reedición en formato GGUF del modelo MiniCPM5-1B desarrollado por OpenBMB, publicada por el usuario Xylolabs. Se trata de un modelo de lenguaje conversacional de aproximadamente 1.080 millones de parámetros (1,08B), pensado para ejecutarse en hardware modesto, incluido hardware de consumo, con una ventana de contexto de 32.768 tokens. El repositorio no contiene los pesos originales en safetensors, sino una colección de cuantizaciones GGUF listas para usar con llama.cpp.

La relevancia de esta ficha radica en que Xylolabs no se limita a convertir el modelo: aplica un esquema de cuantización propio denominado MIX, con variantes que van desde BF16 (2,17 GB) hasta IQ3_XS (533 MB), y publica una evaluación de precisión frente a BF16 basada en divergencia KL y top-1 por split (Wiki, Chat y Held). Esto permite elegir el nivel de compresión con datos objetivos en lugar de a ciegas.

El modelo base pertenece a la familia MiniCPM5 de OpenBMB, orientada a modelos pequeños y eficientes. La licencia del artefacto es Apache 2.0. No se dispone de información sobre composición del dataset de entrenamiento ni sobre resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-1B, transformer; detalles no especificados en la información) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K, según los comandos y la tabla de hardware del autor) |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q4_K_M, MIX-IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo por cuantización) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base MiniCPM5-1B en la documentación proporcionada. Por el nombre y la familia (OpenBMB), se trata de un transformer decoder-only de aproximadamente 1,08B parámetros, pero no se confirman en la información disponible detalles como número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Lo que sí documenta el repositorio es el proceso de cuantización: Xylolabs genera las variantes MIX y evalúa su fidelidad respecto a BF16 usando divergencia KL y precisión top-1 sobre tres splits de texto (Wiki, Chat y Held), con una puerta de calidad que exige retención del 100% de los ítems correctos en BF16 para cuantizaciones de 4,5 bits por peso o superiores, y retención del 80% (3 bits o más) o 60% (por debajo de 3 bits) en el resto.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el pipeline asociado indican uso orientado a diálogo multi-turno.
- Razonamiento y respuesta a instrucciones: capacidades propias de un modelo de la familia MiniCPM5, si bien no se detallan en la información disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con APIs compatibles con el formato de Hugging Face.
- Ejecución local eficiente: los archivos GGUF permiten inferencia en CPU y GPU con llama.cpp.
- Contexto largo: ventana de 32K tokens, adecuada para conversaciones y documentos extensos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en hardware de consumo: con la cuantización MIX-Q4_K_M (688 MB) o IQ4_XS (642 MB), el modelo cabe en cualquier GPU con 4 GB o más de VRAM e incluso puede ejecutarse en CPU, permitiendo un chatbot privado sin conexión.
- Procesamiento de documentos largos en el borde: los 32K tokens de contexto permiten resumir contratos, informes o hilos de correo en equipos con recursos limitados, usando BF16 si hay 24 GB de VRAM o una cuantización de 4 bits si no.
- Prototipado rápido de aplicaciones de IA: al ser un único archivo GGUF y requerir llama.cpp b12847 o superior, se puede integrar en scripts de prueba y demos sin infraestructura de servidores GPU.
- Despliegue en dispositivos con memoria restringida: las variantes Q3_K_S (548 MB) e IQ3_XS (533 MB) están pensadas explícitamente para entornos con poca memoria, como Raspberry Pi o mini-PC, a costa de una mayor divergencia respecto a BF16.
- Clasificación y extracción de información: tareas de etiquetado, resumen y extracción de entidades sobre textos de hasta 32K tokens en pipelines por lotes ejecutados en CPU.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 por archivo, lo que permite a un equipo medir el impacto real de cada nivel de compresión antes de elegir uno para producción.
- Base para fine-tuning ligero: al ser Apache 2.0 y tener pesos en GGUF, puede servir como punto de partida para adaptaciones con LoRA en entornos con recursos limitados (aunque el fine-tuning requiere los pesos originales en safetensors).

## Benchmarks y rendimiento

El repositorio no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano (bytes) | KL media | Wiki top-1 | Chat top-1 | Held top-1 | Bits por peso |
|---|---|---|---|---|---|---|
| BF16 | 2.166.553.216 | 0,0000 | 100,000% | 100,000% | 100,000% | 16,04 |
| Q8_0 | 1.153.530.496 | 0,0018 | 96,971% | 97,598% | 96,936% | 8,54 |
| MIX-Q6_K | 891.802.432 | 0,0099 | 93,196% | 94,277% | 93,725% | 6,60 |
| MIX-Q4_K_M | 688.061.248 | 0,0743 | 82,902% | 86,225% | 83,235% | 5,09 |
| MIX-IQ4_NL | 666.133.312 | 0,0911 | 82,118% | 84,142% | 82,414% | 4,93 |
| MIX-IQ4_XS | 642.242.368 | 0,1151 | 79,775% | 83,064% | 79,877% | 4,75 |
| MIX-Q3_K_M | 582.894.400 | 0,1620 | 76,706% | 79,828% | 76,103% | 4,32 |
| MIX-Q3_K_S | 548.073.280 | 0,2695 | 70,431% | 75,515% | 69,865% | 4,06 |
| MIX-IQ3_XS | 533.401.408 | 0,2858 | 70,108% | 74,363% | 69,363% | 3,95 |

No se han publicado resultados de benchmarks de capacidad (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 2,2 GB de pesos más la caché KV para 32K de contexto; Q8_0 unos 1,2 GB; MIX-Q4_K_M unos 0,7 GB; IQ3_XS unos 0,55 GB.
- GPU recomendadas según el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), H100 (80 GB), RTX PRO 6000 (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB), todas con BF16 y contexto de 32K. También lista DGX Spark (128 GB) y Mac Studio M5 Max/Ultra (128-512 GB).
- Cabe en GPU de consumo: sí. Cualquier GPU con 4 GB o más puede ejecutar las cuantizaciones de 4 bits; las de 3 bits caben incluso en 3 GB.
- Opciones de despliegue: llama.cpp (versión b12847 o superior, según el autor), con `llama-cli` y presumiblemente `llama-server`; el formato GGUF es compatible con Ollama y otros frontends basados en llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-GGUF (este) | 1,08B | 32K | Apache 2.0 | GGUF | Cuantizaciones MIX con métricas KL publicadas |
| MiniCPM5-15B-A2.5B-GGUF | 15B (2,5B activos) | no disponible | Apache 2.0 (presumible, no confirmado) | GGUF | Misma familia, mayor capacidad, MoE, también de Xylolabs |
| Otros modelos de ~1B en GGUF | ~1B | variable | variable | GGUF | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento de capacidad con alternativas concretas como Qwen o Llama de tamaño similar; los datos de la información solo permiten comparar dentro de la propia familia MiniCPM5.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo pequeño, es esperable una menor robustez que modelos mayores, pero no se documenta.
- Riesgo de alucinación: no cuantificado en la información; en modelos de ~1B el riesgo suele ser elevado en tareas de conocimiento factual.
- Limitaciones de contexto: la ventana es de 32K, pero la caché KV a esa longitud consume memoria adicional no cuantificada en el repositorio.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar un buen rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse los archivos LICENSE y NOTICE del repositorio para conocer las condiciones exactas y posibles avisos del modelo base.
- Caveat de producción: las cuantizaciones por debajo de 4,5 bits por peso están marcadas por el propio autor como "para uso con memoria limitada" y pierden entre un 20% y un 30% de precisión top-1 respecto a BF16 en el split Held, lo que desaconseja su uso en tareas sensibles.
- Dependencia de versión: requiere llama.cpp b12847 o superior; versiones anteriores pueden no cargar correctamente los archivos MIX.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de la variante mayor: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Benchmarks completos del autor: BENCHMARKS.md (en el propio repositorio)
- CSV de precisión por tamaño: accuracy-by-size.csv (en el propio repositorio)
- Papers referenciados en los tags: arXiv:2506.07900, arXiv:2602.09003, arXiv:2512.16649, arXiv:2604.13016
