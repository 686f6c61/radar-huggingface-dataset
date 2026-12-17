# UGREENDEV/RK182X-MLLM-Qwen2.5-Omni-3B

## Resumen

RK182X-MLLM-Qwen2.5-Omni-3B es una conversión a formato RKNN del modelo multimodal Qwen/Qwen2.5-Omni-3B, publicada por UGREENDEV para su ejecución sobre el chip NPU RK1828 (familia RK182X). El modelo original es un MLLM "any-to-any" de 3.000 millones de parámetros desarrollado por Alibaba Qwen, capaz de procesar y generar texto, imagen y audio. Esta versión empaqueta los pesos cuantizados en w4a16 para visión, audio y LLM, con 8 núcleos NPU por submódulo.

La relevancia de esta ficha radica en que no es un modelo nuevo sino un artefacto de despliegue edge: permite ejecutar un MLLM multimodal de 3B en hardware embebido RK1828 con una ventana de contexto de 1.024 tokens y un búfer de audio de 600 mel_frames. El repositorio ocupa 4,3 GB e incluye una única configuración publicada: resolución de visión 392x392, hasta 600 frames, cuantización w4a16 y KVCache en fp16.

El proyecto está orientado a integradores de hardware y desarrolladores de dispositivos con NPU Rockchip, no a inferencia en GPU de servidor. La licencia es "other", heredada del modelo base más los términos del RKNN Toolkit y RKNN Runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLLM any-to-any (base Qwen2.5-Omni-3B, convertido a RKNN) |
| Parámetros totales | 3B (heredados del modelo base Qwen2.5-Omni-3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.024 tokens (LLM) |
| Tipos de cuantización | w4a16 (visión, audio y LLM); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (licencia del modelo base + términos RKNN Toolkit/Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0); tags gguf y rknn |
| Chip objetivo | RK1828 (familia RK182X) |
| Núcleos NPU | 8 (visión), 8 (audio), 8 (LLM) |
| Resolución de visión | 392x392, hasta 600 frames |
| Audio chunk | 600 mel_frames |
| Tamaño del repositorio | 4,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Omni-3B de Alibaba Qwen, un MLLM any-to-any con codificadores de visión y audio acoplados a un LLM de 3B parámetros. La model card de esta conversión no detalla la arquitectura interna ni los datos de entrenamiento del modelo original; solo documenta el proceso de conversión a RKNN y los parámetros de cuantización.

La conversión aplica cuantización w4a16 de forma independiente a los tres submódulos (visión, audio y LLM), mantiene el KVCache en fp16 y fija la ventana de contexto en 1.024 tokens. Se distribuye como una única configuración denominada Qwen2.5-Omni-3B-392x392-600frames-w4a16-8-1024, con runtime RKNN v1.1.0 y verificación de integridad mediante SHA256SUMS.

## Capacidades

- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio (heredado de Qwen2.5-Omni-3B).
- Comprensión de imagen a resolución 392x392 con hasta 600 frames por inferencia.
- Procesamiento de audio en fragmentos de 600 mel_frames.
- Generación de texto conversacional (pipeline_tag: any-to-any, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles en la model card de esta conversión.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo procesa audio en chunks de 600 mel_frames y genera respuesta textual, adecuado para altavoces inteligentes o terminales con NPU RK1828 donde no cabe un MLLM en GPU.
- Análisis de vídeo corto en edge: con hasta 600 frames a 392x392, permite clasificación o descripción de secuencias en cámaras IP o dispositivos de vigilancia que integren RK1828.
- Inspección visual industrial: descripción y QA sobre imágenes de 392x392 en líneas de producción, ejecutando el modelo localmente sin depender de la nube.
- Interfaces conversacionales con imagen: asistentes que reciben una foto del usuario y responden en texto, aprovechando la naturaleza any-to-any del modelo base.
- Prototipado de productos UGREEN/Rockchip: el repositorio incluye checksums SHA-256 y configuración cerrada, pensado para validar el pipeline RKNN antes de integrarlo en firmware.
- Evaluación de cuantización w4a16 en NPU: útil para investigadores que comparan la degradación de calidad de un MLLM 3B al pasar de fp16 a w4a16 sobre RK1828.
- Transcripción y resumen de audio corto: el búfer de 600 mel_frames permite procesar clips breves y devolver texto, en escenarios de notas de voz o dictado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: chip NPU RK1828 (familia RK182X). No está pensado para ejecutarse en GPU convencional.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar versión en dispositivo con `rknn-smi -v`.
- Núcleos NPU: 8 para visión, 8 para audio y 8 para LLM.
- VRAM/consumo: no disponible en la información proporcionada.
- No cabe en GPU consumer (RTX 4090, etc.) en este formato; el artefacto es específico de NPU Rockchip.
- Opciones de despliegue: RKNN Runtime sobre RK1828. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles.
- Tamaño en disco: 4,3 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-MLLM-Qwen2.5-Omni-3B (esta ficha) | 3B | 1.024 tokens | RKNN (w4a16) | other | Hugging Face, chip RK1828 |
| Qwen/Qwen2.5-Omni-3B (original) | 3B | no disponible en esta ficha | safetensors (original) | licencia Qwen | Hugging Face |
| Otros MLLM 3B para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo original Qwen/Qwen2.5-Omni-3B: misma arquitectura y parámetros, pero esta versión impone cuantización w4a16, contexto de 1.024 tokens y dependencia de RK1828. No se dispone de datos de benchmarks para cuantificar la pérdida de calidad frente al original.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.024 tokens): inadecuada para conversaciones largas o documentos extensos.
- Dependencia estricta del chip RK1828 y del RKNN Runtime v1.1.0; no es portable a GPU ni a otros aceleradores.
- Cuantización w4a16 en todos los submódulos: previsible degradación de precisión frente al modelo base en fp16, sin benchmarks publicados que la cuantifiquen.
- Licencia "other": hay que revisar el fichero LICENSE del repositorio y los términos del RKNN Toolkit y RKNN Runtime antes de uso comercial.
- Idiomas soportados no documentados en esta conversión; verificar en la model card de Qwen2.5-Omni-3B.
- Riesgo de alucinación inherente al modelo base; no hay evaluación publicada específica para esta versión cuantizada.
- El repositorio incluye una única configuración; no hay variantes con mayor contexto o distinta resolución.
- Descargas muy bajas (159) y 0 likes en el momento de la consulta: ecosistema reducido y poca validación comunitaria.
- Uso de los ficheros de una configuración debe hacerse de forma conjunta; mezclar ficheros de distintas configuraciones no está soportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-MLLM-Qwen2.5-Omni-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Documentación de configuración (referenciada en la model card): subdirectorio `Qwen2.5-Omni-3B-392x392-600frames-w4a16-8-1024/README.md` dentro del repositorio
- Documentación en chino: subdirectorio `Qwen2.5-Omni-3B-392x392-600frames-w4a16-8-1024/README_CN.md` dentro del repositorio
- Licencia: fichero `LICENSE` en la raíz del repositorio
