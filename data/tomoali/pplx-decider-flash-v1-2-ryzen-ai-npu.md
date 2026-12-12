# Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu

## Resumen

pplx-decider-flash-v1.2-ryzen-ai-npu es una conversión no oficial del modelo de decisión de 4B de Perplexity (perplexity-ai/pplx-decider-flash-v1.2) para ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI bajo Windows x64. El modelo original responde preguntas de elección, sí/no y puntuación sobre texto e imágenes; esta conversión lo empaqueta en formato ONNX INT4 con grafos compilados específicamente para la NPU, de modo que pueda ejecutarse localmente sin GPU dedicada. La publicación corre a cargo de Tomoali y se distribuye con licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, expone un modelo de decisión multimodal de 4B parámetros; por otro, demuestra un patrón de despliegue en NPU de consumo (Ryzen AI Software 1.9.0) que hasta ahora era poco común en el ecosistema open source. El repositorio ocupa 2,7 GB y separa el backbone de lenguaje (2,05 GB, INT4) del codificador de visión (0,61 GB), con un manifiesto que incluye hashes SHA256 de 23 ficheros de runtime.

Conviene subrayar que no se trata de un modelo de chat generalista: está especializado en tareas de decisión acotadas (elección múltiple, clasificación binaria y scoring) y su uso previsto es la integración en flujos automatizados sobre hardware AMD con NPU, no la generación abierta de texto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa y capas Gated DeltaNet; codificador de visión separado (export derivado de Qwen3.5 de AMD) |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 4.096 tokens por secuencia |
| Tipos de cuantizacion | INT4 (k_quant con 128 pesos por bloque) para el backbone de lenguaje; encoder de visión compilado para 1.024, 4.096 y 8.192 parches |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con LICENSE-AMD para modificaciones de AMD y NOTICE de atribución) |
| Formato de pesos | ONNX / ONNX Runtime para NPU (grafos prefill y cache de transacciones NPU); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parámetros orientado a decisión multimodal. En esta conversión, el backbone de lenguaje se divide entre CPU y NPU: las ocho capas de atención completa se ejecutan en CPU con atención bidireccional, mientras que la NPU asume las proyecciones, los MLP y las operaciones Gated DeltaNet. El codificador de visión reutiliza el grafo del export de Qwen3.5 4B de AMD (amd/Qwen3.5_4B_rai_1.9.0_npu) sustituyendo los pesos por los 297 tensores de visión del checkpoint Decider. El límite de área de imagen por defecto es de 1.638.400 píxeles.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La conversión incluye dos grafos de prefill que comparten un único conjunto de pesos y una cache de transacciones NPU para reducir la sobrecarga de ejecución. La fusión parcial de operadores está marcada como experimental y deshabilitada por defecto, ya que cambiar la longitud de secuencia alteraba las salidas incluso con ejecución síncrona.

## Capacidades

- Respuesta a preguntas de elección múltiple sobre texto e imágenes.
- Clasificación binaria (sí/no) sobre entradas textuales y visuales.
- Puntuación (scoring) de opciones o candidatos, útil para ranking y filtrado.
- Procesamiento multimodal: acepta capturas de pantalla e imágenes hasta el límite de área configurado.
- Ejecución local en NPU XDNA 2 con el runtime de Ryzen AI Software 1.9.0.
- Interfaz HTTP y ejemplos en Python proporcionados por el repositorio del runtime.
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode ni audio.

## Casos de uso

- Clasificación automática de capturas de pantalla: el modelo puede determinar si una imagen cumple una condición (por ejemplo, "¿muestra un error?") con un tiempo mediano de 4,59 s por captura en un Ryzen AI 7 PRO 350, adecuado para auditorías por lotes.
- Verificación de UI en QA: dado un conjunto de capturas de una aplicación, responder preguntas de sí/no sobre elementos presentes, integrable en pipelines de pruebas sin GPU dedicada.
- Triaje de tickets con imagen adjunta: decidir entre categorías predefinidas mediante preguntas de elección, aprovechando la ventana de 4.096 tokens para el texto de acompañamiento.
- Scoring de candidatos en ranking ligero: puntuar respuestas o fragmentos frente a un criterio, útil en sistemas de selección de contenido de bajo coste.
- Asistencia en accesibilidad: describir decisiones sobre capturas para herramientas que necesitan juicios binarios rápidos (por ejemplo, "¿el texto es legible?").
- Despliegue en portátiles empresariales con Ryzen AI: inferencia local sin conexión ni GPU, con consumo contenido al ejecutarse sobre NPU.
- Moderación preliminar de imágenes: filtro de primera pasada con preguntas de sí/no antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Preguntas puntuadas correctas | 1.058 de 1.105 | 100 capturas de pantalla, 1.200 preguntas totales |
| Tiempo mediano por captura (atención CPU por defecto) | 4,59 s | Ryzen AI 7 PRO 350, 32 GB RAM |
| Tiempo mediano por captura (atención CPU tileada) | 4,91 s | Mismas condiciones |
| Consistencia entre implementaciones de atención CPU | Logits idénticos en las 1.200 preguntas | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 (Ryzen AI) con driver compatible y Ryzen AI Software 1.9.0 instalado.
- Sistema operativo Windows x64; el runtime se distribuye como ZIP para PowerShell.
- Memoria del sistema: 32 GB RAM en la configuración medida (Ryzen AI 7 PRO 350).
- Espacio en disco: 2,66 GB para la conversión más 9,10 GB del checkpoint original que descarga el script de setup.
- No requiere GPU dedicada; las ocho capas de atención completa se ejecutan en CPU.
- Despliegue mediante el runtime propio del repositorio (serve.ps1) con API HTTP y ejemplos en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: aproximadamente 0,22 capturas por segundo en el hardware medido, con latencia mediana de 4,59 s por captura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.2-ryzen-ai-npu | 4B | 4.096 | ONNX INT4, NPU XDNA 2 | Apache 2.0 | Conversión no oficial, especializada en decisión multimodal |
| perplexity-ai/pplx-decider-flash-v1.2 (base) | 4B | no disponible | Checkpoint original (9,10 GB) | Apache 2.0 | Modelo de referencia sin cuantizar |
| amd/Qwen3.5_4B_rai_1.9.0_npu | 4B | no disponible | ONNX para NPU Ryzen AI | no disponible | Export oficial de AMD del que se reutiliza el grafo de visión |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor no está afiliado a Perplexity ni a AMD; los resultados pueden diferir del modelo base.
- La fusión parcial de operadores es experimental y puede producir salidas inconsistentes al cambiar la longitud de secuencia; debe mantenerse deshabilitada en producción.
- Ventana de contexto limitada a 4.096 tokens por secuencia, insuficiente para documentos largos.
- El límite de área de imagen (1.638.400 píxeles por defecto) restringe el tamaño de las capturas procesadas.
- No se documentan idiomas soportados ni sesgos conocidos; se recomienda evaluar antes de desplegar en dominios sensibles.
- Riesgo de alucinación inherente a modelos de lenguaje, especialmente en preguntas de scoring abiertas.
- Dependencia estricta de Windows x64, Ryzen AI Software 1.9.0 y driver NPU concreto; no hay soporte para Linux ni para GPU en esta conversión.
- El setup descarga el checkpoint original de 9,10 GB, lo que añade requisitos de red y almacenamiento.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse NOTICE y LICENSE-AMD con las atribuciones correspondientes.

## Enlaces

- [Hugging Face: Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu](https://huggingface.co/Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu)
- [Modelo base: perplexity-ai/pplx-decider-flash-v1.2](https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2)
- [Repositorio GitHub del runtime](https://github.com/tomhda/pplx-decider-flash-v1.2-ryzen-ai-npu)
- [Release Windows x64 (runtime v0.1.1)](https://github.com/tomhda/pplx-decider-flash-v1.2-ryzen-ai-npu/releases/latest)
- [Export de referencia de AMD: Qwen3.5_4B_rai_1.9.0_npu](https://huggingface.co/amd/Qwen3.5_4B_rai_1.9.0_npu)
- [Licencia Apache 2.0 del repositorio](https://huggingface.co/Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/main/LICENSE)
- [NOTICE de atribución](https://huggingface.co/Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/main/NOTICE)
- [LICENSE-AMD](https://huggingface.co/Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/main/LICENSE-AMD)
