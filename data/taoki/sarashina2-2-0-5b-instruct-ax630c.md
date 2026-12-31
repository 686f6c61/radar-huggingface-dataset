# taoki/sarashina2.2-0.5b-instruct-ax630c

## Resumen
taoki/sarashina2.2-0.5b-instruct-ax630c es un port no oficial del modelo de lenguaje japonés Sarashina2.2-0.5B-Instruct (SB Intuitions) para el NPU AX630C de Axera, convertido con Pulsar2 7.0 Lite a formato `axmodel`. El repositorio no contiene los pesos originales en safetensors, sino artefactos ya compilados para aceleración NPU (`models/llama_p128_l*_together.axmodel` y `llama_post.axmodel`, con pesos S8, estados ocultos BF16, prefill 128 y caché KV 256), junto con la tokenización SentencePiece, embeddings BF16 y scripts de inferencia en Python. El objetivo es ejecutar un modelo de 0,5B parámetros completamente offline en hardware de borde como el M5Stack LLM Module (AX630C).

La relevancia es de nicho: permite desplegar un asistente conversacional japonés pequeño y sin conexión sobre un SoC con NPU dedicado, con conversación multi-turno limitada (hasta 4 intercambios) y generación controlada para ahorrar cómputo. Al ser un port de inferencia sobre un modelo base ya entrenado, no aporta mejoras de calidad lingüística respecto al original; su valor está en la portabilidad y el rendimiento en hardware Axera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas (inferidas en NPU) con capa de salida; tokenización, búsqueda de embeddings y selección de siguiente token en CPU |
| Parametros totales | 0,5B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el port usa prefill 128 y caché KV 256 (256 tokens de caché) y mantiene hasta 4 intercambios en la conversación |
| Tipos de cuantizacion | Pesos S8 para el NPU, embeddings y estados ocultos BF16 (formato `axmodel` compilado) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT (modelo y diccionario, Copyright 2025 SB Intuitions); código de inferencia Apache-2.0 |
| Formato de pesos | `axmodel` (AX620E target, Pulsar2 7.0 Lite), `embed.bin` (BF16), `tokenizer.model` (SentencePiece) |

## Arquitectura y entrenamiento
El modelo subyacente es Sarashina2.2-0.5B-Instruct v0.1 de SB Intuitions, un transformer denso de aproximadamente 0,5B parámetros con 24 capas. Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; esa información correspondería a la model card del modelo base y no está incluida en la información proporcionada.

La innovación del repositorio es de despliegue, no de arquitectura: la conversión a AX620E mediante Pulsar2 7.0 Lite divide el modelo en grafos `axmodel` ejecutados en NPU2 (núcleo completo), mientras que las operaciones no aceleradas (tokenización, embedding lookup por referencia y muestreo del siguiente token) se ejecutan en CPU con Python 3.10, NumPy 2.1.3, SentencePiece 0.2.0 y pyaxengine 2.6.3sp. El script de conversación utiliza Top-K 1 por defecto (con una regeneración a Top-K 10 si detecta respuestas repetidas), detiene la generación en torno a la primera frase y 25 tokens, y recorta el historial antiguo cuando la entrada excede la ventana.

## Capacidades
- Generación de texto en japonés con estilo conversacional instruction-tuned.
- Razonamiento básico conversacional de contexto corto (ventana efectiva limitada por la caché KV de 256 tokens).
- Tokenización SentencePiece integrada.
- Soporte de conversación multi-turno con historial de hasta 4 intercambios y comando `/reset` para limpiar memoria.
- Ejecución completamente offline una vez preparado el dispositivo.
- Inferencia acelerada por NPU AX630C con métricas `first_ms` (tiempo al primer token) y `elapsed_ms` (tiempo de generación).
- Integración con el asistente しかくちゃん (sikaku-chan) mediante `SARASHINA_DIR` o `SARASHINA_REPO`.
- No dispone de tool calling, capacidades de visión, audio, agentes ni modo de razonamiento explícito.

## Casos de uso
- Asistente conversacional embebido en el M5Stack LLM Module: el modelo responde preguntas en japonés de forma local con NPU, usando la caché KV de 256 tokens y el historial de 4 turnos para conversaciones cortas sin nube.
- Preguntas y respuestas básicas en dispositivos educativos japoneses: por su tamaño (0,5B) y la generación limitada a una frase y 25 tokens, encaja en un dispositivo de aprendizaje de lenguas con respuestas breves a demanda.
- Integración en el proyecto sikaku-chan: el repositorio permite apuntar `SARASHINA_DIR` o `SARASHINA_REPO` para que el asistente use este modelo en NPU, aprovechando su flujo de preparación y checksums.
- Demostraciones de portabilidad a NPU Axera: los scripts `tools/convert.sh` y Pulsar2 7.0 Lite permiten recompilar pesos desde el modelo base en una estación Linux y validar el port completo.
- Prototipos offline en entornos sin conectividad: la inferencia tras `adb push` a `/opt/sarashina-05/` funciona sin red, útil para entornos aislados con hardware AArch64.
- Evaluación de la cadena de herramientas AX630C: el flujo (prepare.py con SHA-256, pyaxengine en versión fijada, ejecución con `run.sh`) sirve como punto de partida para integrar otros modelos pequeños en el NPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- NPU AX630C (SoC Axera con target AX620E) como acelerador principal; entorno validado con M5Stack LLM Module (Ubuntu 22.04, edición 2025-11-21) y Windows 11 con WSL2.
- Firmware con `libax_engine.so` y `libax_sys.so` compatibles, AxEngine 2.6.3sp, Python 3.10, NumPy 2.1.3 y AArch64 Linux.
- Tamaño del repositorio: 1,0 GB (hay que clonar con Git LFS para descargar los pesos).
- VRAM en GPU: no aplica; no se documenta ejecución en GPU ni en CUDA. El port está orientado a NPU AX630C y CPU.
- Opciones de despliegue: `run.sh` sobre el dispositivo AX630C con pyaxengine (`pulsar2` solo es necesario para reconvertir los pesos). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el script expone `first_ms` y `elapsed_ms` por salida para medirlos in situ.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taoki/sarashina2.2-0.5b-instruct-ax630c | 0,5B | no disponible (caché KV 256 tokens) | `axmodel` para NPU AX630C | MIT (modelo) / Apache-2.0 (código) | Hugging Face, 0 descargas, 0 likes en la fecha indicada |
| sbintuitions/sarashina2.2-0.5b-instruct-v0.1 | 0,5B | no disponible | Pesos originales del modelo base, ejecutables en CPU/GPU estándar | MIT | Hugging Face (modelo base oficial) |
| Modelos japonés de ~0,5B con licencia permisiva | ~0,5B | no disponible | Safetensors/GGUF | variable | no disponible |

## Limitaciones y advertencias
- Es un port no oficial: no cuenta con el respaldo de SB Intuitions y la model card no incluye métricas de calidad ni resultados de evaluación.
- Solo soporta japonés; las respuestas en otros idiomas no están garantizadas.
- La ventana efectiva está restringida por la caché KV de 256 tokens: entradas largas recortan el historial antiguo.
- La generación se limita a una frase y unos 25 tokens en el modo conversacional, con Top-K 1 y una regeneración a Top-K 10 si hay repetidos, lo que reduce la diversidad y puede truncar respuestas complejas.
- Riesgo de alucinación propio de un modelo de 0,5B sin datos de evaluación publicados.
- Licencia MIT para pesos y diccionario (Copyright 2025 SB Intuitions); el código de inferencia es Apache-2.0. Verificar atribución en redistribuciones.
- El despliegue requiere firmware compatible con AxEngine 2.6.3sp, pyaxengine en la revisión fijada `3554448a01a6990a28951f43683c3bedc877f124` y AArch64 Linux; no es ejecutable en equipos x86 estándar ni en GPU sin trabajo adicional.
- Para reconvertir los pesos se necesita Pulsar2 7.0 Lite y actualizar `checksums.json` y la verificación del lado cliente si se reemplazan archivos.
- Repositorio con 0 descargas y 0 likes a la fecha de creación: soporte comunitario y mantenimiento no verificables.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/taoki/sarashina2.2-0.5b-instruct-ax630c
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b-instruct-v0.1
- Revisión del modelo base usada en la conversión: https://huggingface.co/sbintuitions/sarashina2.2-0.5b-instruct-v0.1/tree/e4b9aacc3f644893d0179847946ef6c58d868f29
- pyaxengine: https://github.com/AXERA-TECH/pyaxengine
- Licencia del modelo: https://huggingface.co/taoki/sarashina2.2-0.5b-instruct-ax630c/blob/main/LICENSE
- Licencia del código de inferencia: https://huggingface.co/taoki/sarashina2.2-0.5b-instruct-ax630c/blob/main/src/LICENSE
