# usyless/embeddinggemma-2-mt6993-npu

## Resumen

EmbeddingGemma 2 — MediaTek MT6993 NPU es una compilación no oficial, precompilada, del modelo `google/embeddinggemma-2` para la NPU del SoC MediaTek MT6993 (Dimensity 9500), orientada a ejecución 100 % on-device en Android. El artefacto lo publica el usuario `usyless` bajo licencia Apache 2.0 y se distribuye en la librería `litert-lm`, con un repositorio de 1,6 GB.

El modelo resuelve el problema de ejecutar extracción de características (embeddings) multimodal —texto y visión— sobre la NPU de un móvil, evitando el coste de CPU y GPU. Según la model card, la precisión es muy cercana a la del original con mejoras significativas de velocidad frente a CPU o GPU. La torre de audio se ha omitido en esta compilación.

La relevancia actual es doble: por un lado, demuestra el flujo de conversión de un modelo de la familia Gemma a LiteRT-LM y Neuropilot SDK para NPU MediaTek; por otro, fija límites de contexto reducidos (1024 tokens de texto y 140 de visión) que condicionan su uso en producción. No es un modelo nuevo entrenado, sino un cuantizado y empaquetado para un runtime y un SoC concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/embeddinggemma-2; empaquetado para LiteRT-LM) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Texto: 1024 max / Vision: 140 max |
| Tipos de cuantizacion | FP16 (torre de texto en NPU y torre de vision en NPU) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (compilado para NPU MediaTek MT6993); tamano del repo: 1,6 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base `google/embeddinggemma-2` ni su proceso de entrenamiento: número de tokens, composición del dataset, RLHF/DPO o innovaciones técnicas no están disponibles. Lo que sí se detalla es el proceso de compilación: se ha usado un notebook de Google Colab publicado por el autor en el repositorio `usyless/usysnap` (`scripts/colab/embeddinggemma2_mt6993_npu.ipynb`), con el que se parchea la pipeline de visión para que sea segura en FP16.

La compilación se realizó con LiteRT-LM v2.5.0 y Neuropilot SDK v9.0.3 sobre el SoC MediaTek MT6993. El resultado son dos torres cuantizadas en FP16 y ejecutadas en la NPU: la torre de texto (contexto máximo de 1024 tokens) y la torre de visión (contexto máximo de 140 tokens). La torre de audio quedó excluida del artefacto subido. La verificación del binario se realizó en un Oppo Find X9 Pro con ColorOS 17, con SHA-256 `f3c2136b6518ecaee5d1e7ec66bca56f6d130b6ffbbcc78b47b1ef14287b73df`.

## Capacidades

- Extracción de características (embeddings) de texto y de imágenes, no generación de texto ni de código.
- Procesamiento multimodal de texto e imagen; la modalidad de audio no está incluida en esta compilación.
- Ejecución acelerada en la NPU del MediaTek MT6993, con menos consumo y latencia que CPU o GPU según la model card.
- Integración nativa con el runtime LiteRT-LM y con la aplicación `usysnap`, que el autor usa para cargar el modelo.
- Compatibilidad restringida a Android sobre ColorOS 17, validada en Oppo Find X9 Pro.
- No se documenta soporte de tool calling, función calling, agentes, razonamiento multi-paso ni modo de thinking.
- No se documenta cobertura de idiomas; al ser un modelo de embeddings, la cobertura multilingüe dependería del modelo base y no se facilita dato al respecto.

## Casos de uso

- Búsqueda semántica local en Android: generar embeddings de notas o documentos y recuperar por similitud dentro de la aplicación, con contexto de 1024 tokens por fragmento. La ventaja es mantener los datos en el dispositivo y aprovechar la NPU.
- Clasificación de textos cortos en producción: correos, tickets, etiquetas o feedback de usuario mediante similitud con prototipos, sin llamada a servidor.
- Deduplicación y clustering de documentos o historiales en apps de notas: las distancias entre embeddings permiten agrupar sin salir del teléfono.
- Recuperación de información visual (RAG de imagen): indexar miniaturas o capturas con la torre de visión, con contexto máximo de 140 tokens por imagen, paritan búsquedas locales por similitud.
- Asistente de galería: búsqueda en fotos del usuario mediante descripciones en lenguaje natural, combinando embeddings de imagen y de texto.
- Filtrado de contenido en dispositivos de bajo consumo: preclasificación de mensajes por similariad con ejemplos etiquetados, ejecutada en la NPU para no interrumpir el uso del móvil.
- Firma y verificación de embeddings reproducibles: el SHA-256 público permite validar integridad del artefacto en despliegues industriales de aplicaciones Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica cualitativamente que la precisión es "muy similar al original" y que las mejoras de velocidad frente a CPU o GPU son significativas, pero no se aportan métricas cuantitativas.

## Requisitos de hardware

- VRAM equivalente: no aplica, se ejecuta en la NPU del MediaTek MT6993; el repositorio de pesos ocupa 1,6 GB.
- GPU recomendadas: no aplica; el artefacto está compilado para la NPU del SoC MT6993 (Dimensity 9500). No hay builds para A100, H100 ni RTX 4090.
- En GPU de consumo: no ejecutable en este formato; habría que recurrir al modelo base `google/embeddinggemma-2` en su formato original.
- Despliegue: LiteRT-LM v2.5.0 sobre Neuropilot SDK v9.0.3, lanzado desde la aplicación `usysnap`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Dispositivo validado: Oppo Find X9 Pro con ColorOS 17.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distribucion |
|---|---|---|---|---|
| usyless/embeddinggemma-2-mt6993-npu | No disponible | Texto: 1024; Vision: 140 | apache-2.0 | Solo NPU MediaTek MT6993 (LiteRT-LM) |
| google/embeddinggemma-2 (base) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Pesos del modelo base; ejecutable en CPU/GPU |
| Modelos de embeddings con soporte NPU Android | No disponible | No disponible | No disponible | No disponible |

Los datos del modelo base y de alternativas comparables no se proporcionan en la información disponible; no se pueden ofrecer cifras fiables de parámetros, contexto ni licencia más allá de lo indicado.

## Limitaciones y advertencias

- Sesgos: no evaluados ni documentados; al derivar de un modelo base, los sesgos de éste y del dataset de entrenamiento son trasladables.
- Alucinación: aunque la tarea es de embeddings (sin generación libre), los vectores pueden no distinguir matices semánticos finos; no se han publicado estudios de calidad de recuperación.
- Contexto muy limitado: 1024 tokens de texto y 140 de visión implican truncar o fragmentar documentos e imágenes, con pérdida de información.
- Idioma: no hay datos de idiomas soportados; no se puede garantizar rendimiento multilingüe.
- Licencia: Apache 2.0 en este artefacto, pero es necesario verificar la licencia y condiciones del modelo base `google/embeddinggemma-2` antes de uso comercial.
- Compatibilidad estricta: solo para la NPU del MediaTek MT6993 con LiteRT-LM v2.5.0 y Neuropilot SDK v9.0.3; no funciona en otras GPU, CPU de escritorio ni SoC.
- Modalidades reducidas: la torre de audio se ha eliminado; no se deben esperar capacidades de audio.
- Creado hace pocos días (29-30 de diciembre de 2026) y con 10 descargas: el modelo carece de rodaje comunitario; conviene validar la integridad con el SHA-256 y probar antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/usyless/embeddinggemma-2-mt6993-npu
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio de compilación: https://github.com/usyless/usysnap
- Notebook de compilación: https://github.com/usyless/usysnap/blob/main/scripts/colab/embeddinggemma2_mt6993_npu.ipynb
