# reyrodrigues/LightOnOCR-3-1B-ONNX

## Resumen

LightOnOCR-3-1B-ONNX es una exportación a formato ONNX cuantizada a 4 bits del modelo LightOnOCR-3-1B de LightOn, realizada por el usuario reyrodrigues. Se trata de un modelo multimodal de tipo image-text-to-text especializado en reconocimiento óptico de caracteres (OCR), con soporte específico para escritura manuscrita, diseñado para ejecutarse en CPU en entornos offline dentro del proyecto CiteSeal.

El modelo combina un codificador visual de arquitectura Pixtral de 24 capas con un modelo de lenguaje Qwen3 de 28 capas, unidos mediante un fusionador espacial de parches y un proyector multimodal. La exportación emplea cuantización de 4 bits con los operadores `MatMulNBits` y `GatherBlockQuantized` (block_size=32), lo que reduce el repositorio a 0,8 GB y permite inferencia local sin GPU.

Su relevancia radica en ofrecer una alternativa ligera y de código abierto (licencia Apache 2.0) para pipelines de digitalización documental y OCR en producción sobre hardware modesto, sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal: codificador visual Pixtral-24L + LM Qwen3-28L con KV cache |
| Parámetros totales | 1B (según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MatMulNBits + GatherBlockQuantized, block_size=32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros `_data` externos) |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal compuesto por tres componentes exportados por separado: un codificador visual `vision_encoder_q4.onnx` basado en Pixtral de 24 capas con fusión espacial de parches y proyector multimodal; una tabla de embeddings de tokens `embed_tokens_q4.onnx` correspondiente a Qwen3 con cuantización `GatherBlockQuantized`; y un decodificador `decoder_model_merged_q4.onnx` basado en Qwen3 de 28 capas con prefill y decode fusionados y caché KV.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es la cuantización a 4 bits con operadores específicos de ONNX Runtime para habilitar inferencia en CPU sin GPU.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Reconocimiento de escritura manuscrita (tag `handwriting`).
- Procesamiento image-text-to-text: recibe imagen y genera texto.
- Ejecución offline en CPU mediante ONNX Runtime.
- Inferencia cuantizada a 4 bits con menor huella de memoria.
- Soporte conversacional (tag `conversational`).
- No se documenta soporte explícito de tool calling, agentes, visión general, audio ni modo thinking en la información disponible.

## Casos de uso

- Digitalización de archivos manuscritos: el modelo puede transcribir notas, formularios y documentos escaneados con escritura a mano gracias a su especialización en OCR manuscrito, ejecutándose localmente sin enviar datos sensibles a la nube.
- Procesamiento documental en entornos air-gapped: al ser una exportación ONNX para CPU, puede desplegarse en servidores sin GPU ni conexión a internet, útil en administraciones públicas o entornos con requisitos de privacidad estrictos.
- Integración en pipelines de extracción de datos: el modelo puede alimentar flujos de extracción de texto para indexación, búsqueda o análisis posterior en sistemas documentales.
- Aplicaciones de escritorio o embebidas: el tamaño reducido (0,8 GB) y la inferencia en CPU permiten integrarlo en aplicaciones de escritorio o dispositivos con recursos limitados.
- Verificación y citación de documentos: el proyecto CiteSeal, para el que se creó esta exportación, sugiere su uso en flujos de verificación de fuentes y citas documentales.
- Prototipado y evaluación de OCR: investigadores pueden evaluar un modelo OCR de código abierto cuantizado sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al ser una exportación ONNX cuantizada a 4 bits de un modelo de 1B, el repositorio ocupa 0,8 GB; la inferencia puede ejecutarse en CPU con huella de memoria moderada (no se especifica la RAM mínima exacta).
- GPU recomendadas: no aplica de forma principal, ya que está optimizado para CPU; podría ejecutarse en GPU con ONNX Runtime si se dispone de proveedor compatible, pero no se documenta.
- Cabe en GPU consumer: no disponible (el objetivo declarado es inferencia en CPU).
- Opciones de despliegue: ONNX Runtime (librería declarada `onnxruntime`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LightOnOCR-3-1B-ONNX | 1B | no disponible | Apache 2.0 | ONNX (4-bit) | Exportación cuantizada para CPU |
| lightonai/LightOnOCR-3-1B | 1B | no disponible | Apache 2.0 | safetensors (modelo base) | Modelo original sin cuantizar |
| Otros modelos OCR open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo generativo de texto, existe riesgo de transcripciones incorrectas en documentos de baja calidad.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; no se especifica la longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los términos del modelo original.
- Caveats para producción: la cuantización a 4 bits puede degradar la precisión respecto al modelo base; no se han publicado métricas que cuantifiquen esta pérdida. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria. La exportación está orientada específicamente a CiteSeal y a inferencia en CPU, sin documentación de despliegue en servidores GPU.

## Enlaces

- Hugging Face: https://huggingface.co/reyrodrigues/LightOnOCR-3-1B-ONNX
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Proyecto CiteSeal: https://github.com/reyrodrigues/CiteSeal
