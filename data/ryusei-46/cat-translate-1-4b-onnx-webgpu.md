# ryusei-46/CAT-Translate-1.4b-ONNX-WebGPU

## Resumen

CAT-Translate 1.4B es un modelo de traducción bidireccional japonés-inglés desarrollado por CyberAgent AI Lab, construido sobre una arquitectura transformer de tipo Llama con 1.400 millones de parámetros. Esta ficha concreta, publicada por el usuario ryusei-46, no es un modelo nuevo sino una copia sin modificar del export ONNX en cuantización int4 (con activaciones fp16) preparado por rafazafar para su uso con transformers.js sobre WebGPU, es decir, para ejecutar la traducción directamente en el navegador.

El repositorio se mantiene como fuente de descarga fijada (pinned) para una herramienta web de doblaje de vídeo que necesita garantizar la integridad del binario entre despliegues. Los pesos, tokenizador y configuración son idénticos byte a byte al commit `261cb0fa98839410ce7941040e6eb09303555aa3` del repositorio original; solo se ha reescrito el README.

Su relevancia práctica radica en que demuestra un caso real de traducción automática de calidad en el cliente, sin backend, con un modelo de 1.4B cuantizado a int4 que ocupa aproximadamente 1 GB en disco. Está pensado exclusivamente para el par de idiomas ja-en y en-ja, con licencia MIT, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), exportado a ONNX |
| Parametros totales | 1.4 mil millones (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | int4 con activaciones fp16 (archivo `model_q4f16.onnx`) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT (Copyright (c) 2026 CyberAgent AI Lab) |
| Formato de pesos | ONNX (`model_q4f16.onnx` + `model_q4f16.onnx_data`), tokenizador en JSON para transformers.js |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama con 1.4B parámetros, especializado en traducción ja-en y en-ja. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El export ONNX conserva la arquitectura original y solo modifica el formato y la precisión de los pesos.

La conversión a ONNX fue realizada con el model builder de onnxruntime-genai, generando una cuantización int4 con activaciones fp16 y un layout compatible con transformers.js. El resultado incluye una tabla de embeddings fp16 de 367 MB en un único búfer, lo que impone requisitos específicos en el adaptador WebGPU (soporte de `shader-f16` y límites de tamaño de búfer superiores a 367.001.600 bytes). El tokenizador mantiene el vocabulario original, pero transformers.js ignora la opción `byte_fallback`, por lo que el llamador debe convertir manualmente los caracteres fuera del vocabulario a tokens de byte UTF-8 (`<0xXX>`) para evitar artefactos en la salida.

## Capacidades

- Traducción bidireccional japonés-inglés e inglés-japonés.
- Generación de texto condicionada por chat template con roles `<|user|>` y `<|assistant|>`.
- Ejecución íntegra en el navegador mediante transformers.js y WebGPU, sin backend.
- Inferencia con pesos cuantizados int4, apta para entornos con memoria limitada.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado estrictamente al par ja-en; no se garantiza calidad en otros idiomas.

## Casos de uso

- Doblaje de vídeo en el navegador: la herramienta Media Tools utiliza este export para traducir subtítulos o guiones entre japonés e inglés en el cliente, evitando enviar contenido audiovisual a servidores externos.
- Traducción de documentación técnica ja-en: el modelo puede procesar párrafos y frases técnicas con un prompt de instrucción fijo, integrándose en un editor web o extensión de navegador.
- Asistentes de lectura bilingües: traducción bajo demanda de artículos o páginas web en tiempo real, aprovechando la ejecución local y la ausencia de latencia de red.
- Herramientas de accesibilidad: subtitulado automático en directo para contenido japonés o inglés, con el modelo ejecutándose en el dispositivo del usuario.
- Prototipado rápido de productos de traducción: al estar en formato ONNX y con licencia MIT, sirve para validar flujos de traducción en demos y hackathons sin coste de infraestructura.
- Procesamiento por lotes en el cliente: traducción de colecciones de textos cortos (correos, mensajes, notas) dentro de una aplicación de escritorio empaquetada con WebGPU o un runtime ONNX nativo.
- Fijación de dependencias en producción: uso del repositorio como fuente inmutable y verificable (hashes sha256 incluidos) para pipelines que requieren reproducibilidad de binarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README del repositorio de conversión original (rafazafar/CAT-Translate-1.4b-onnx-q4f16) menciona mediciones propias, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para los pesos int4, más el búfer de embeddings fp16 de 367 MB y memoria adicional para el contexto y las activaciones; en la práctica, se recomienda disponer de al menos 2-3 GB de memoria gráfica disponible.
- GPU de escritorio recomendadas: cualquier GPU con soporte WebGPU y `shader-f16`, como NVIDIA RTX 20xx o superior, AMD RDNA2 o superior, o Apple Silicon (M1 en adelante).
- GPU de centro de datos: A100, H100 o L4 si se ejecuta mediante ONNX Runtime nativo en lugar de WebGPU.
- Compatibilidad con GPU de consumo: sí, en tarjetas integradas y dedicadas modernas con WebGPU; el límite principal es el tamaño máximo de búfer del adaptador (debe superar 367.001.600 bytes).
- Opciones de despliegue: transformers.js con WebGPU en el navegador, ONNX Runtime (genai) en nativo, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CAT-Translate 1.4B (este export) | 1.4B | no disponible | ja, en | MIT | ONNX int4/fp16 |
| cyberagent/CAT-Translate-1.4b (original) | 1.4B | no disponible | ja, en | MIT | safetensors |
| rafazafar/CAT-Translate-1.4b-onnx-q4f16 (origen del export) | 1.4B | no disponible | ja, en | MIT | ONNX int4/fp16 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con otras alternativas de traducción ja-en en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una copia sin modificar de otro export; cualquier corrección o mejora debe buscarse en el repositorio de origen o en el modelo base de CyberAgent.
- transformers.js ignora `byte_fallback`: es obligatorio convertir manualmente los caracteres fuera del vocabulario a tokens `<0xXX>` para evitar traducciones con símbolos espurios o contenido añadido.
- El adaptador WebGPU debe soportar `shader-f16` y tamaños de búfer superiores a 367.001.600 bytes; de lo contrario, la carga fallará.
- El formato de entrada debe respetar el chat template (`<|user|>` + instrucción + texto + `</s>` + `<|assistant|>`); un formato incorrecto degrada la calidad de la traducción.
- Solo cubre el par ja-en; no se garantiza un comportamiento aceptable en otros idiomas.
- Riesgo de alucinación y de omisión de contenido en textos largos o con jerga muy específica, habitual en modelos de traducción de este tamaño.
- Aunque la licencia es MIT, se recomienda conservar el archivo `LICENSE` y la atribución a CyberAgent AI Lab en redistribuciones.
- No se documentan sesgos específicos, pero al ser un modelo entrenado para un par de idiomas concreto puede reflejar sesgos presentes en sus datos de entrenamiento, no detallados en la información disponible.

## Enlaces

- Repositorio de este export: https://huggingface.co/ryusei-46/CAT-Translate-1.4b-ONNX-WebGPU
- Modelo base: https://huggingface.co/cyberagent/CAT-Translate-1.4b
- Export ONNX original: https://huggingface.co/rafazafar/CAT-Translate-1.4b-onnx-q4f16
- transformers.js: https://github.com/huggingface/transformers.js
- Herramienta de doblaje de vídeo que utiliza este repositorio: https://media.tools.ryusei.io/video/dubbing
