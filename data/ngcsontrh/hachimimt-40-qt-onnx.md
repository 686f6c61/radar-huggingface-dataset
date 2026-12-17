# ngcsontrh/HachimiMT-40-QT-ONNX

## Resumen

HachimiMT-40-QT-ONNX es la exportación a formato ONNX del modelo de traducción automática neuronal HachimiMT-40-QT, desarrollado originalmente por ngocdang83 y convertido a ONNX Runtime por el usuario ngcsontrh. Se trata de un modelo seq2seq basado en la arquitectura Marian, especializado en traducción de chino (zh) a vietnamita (vi), pensado para inferencia offline en CPU sin necesidad de GPU ni de dependencias de PyTorch.

El repositorio ofrece dos variantes de precisión: una versión INT8 con cuantización dinámica (unos 286 MB) recomendada para CPU por su menor tamaño y velocidad, y una versión FP32 de referencia (unos 406 MB). Cada variante incluye grafos separados de encoder, decoder y decoder_with_past con caché KV, lo que permite decodificación incremental con ONNX Runtime y la librería Optimum.

Su relevancia práctica radica en que habilita la traducción zh-vi en entornos con recursos limitados (servidores sin GPU, dispositivos embebidos, aplicaciones de escritorio) manteniendo una licencia permisiva CC BY 4.0. El modelo base emplea codificación específica de saltos de línea (etiqueta NL) y post-procesado del texto destino definido en el config.json original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian), encoder-decoder con caché KV |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámica (QUInt8 en MatMul/Gemm, float32 en E/S y KV-cache) y FP32 |
| Idiomas soportados | chino (zh) y vietnamita (vi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 14, text2text-generation-with-past); grafos encoder_model.onnx, decoder_model.onnx y decoder_with_past_model.onnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder clásico para traducción automática neuronal. La exportación a ONNX separa el modelo en tres grafos: `encoder_model.onnx`, `decoder_model.onnx` y `decoder_with_past_model.onnx`, lo que permite reutilizar la caché KV entre pasos de decodificación y acelerar la generación autoregresiva en ONNX Runtime. Los grafos se exportaron con opset 14 y el modo `text2text-generation-with-past`.

La cuantización INT8 es dinámica: las operaciones MatMul y Gemm usan pesos QUInt8 mientras que las entradas, salidas y la caché KV permanecen en float32, lo que reduce el tamaño a unos 286 MB con una degradación de calidad descrita por el autor como mínima. El tokenizador es SentencePiece (archivos `source.spm` y `target.spm`) y el modelo aplica una codificación específica de saltos de línea (etiqueta NL) y un post-procesado del destino (`joint-nl-v1` / `joint-quotes-opener-space-nl-v1`) definidos en el `config.json` y en `hachimi40.py` del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Traducción automática de chino a vietnamita (dirección zh-vi), tarea principal del modelo.
- Generación seq2seq con decodificación por haz (beam search, `num_beams=4` en el ejemplo de uso).
- Inferencia offline en CPU mediante ONNX Runtime, sin requerir PyTorch ni GPU.
- Gestión de saltos de línea mediante la codificación específica NL y post-procesado del texto destino.
- Integración con la API de Optimum (`ORTModelForSeq2SeqLM`) y AutoTokenizer de Transformers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción de contenido web zh-vi en servidores sin GPU: el modelo puede desplegarse con ONNX Runtime en CPU y procesar textos por lotes con beam search, aprovechando la variante INT8 de 286 MB para reducir el consumo de memoria.
- Localización de documentación técnica y manuales: la codificación específica de saltos de línea (etiqueta NL) permite preservar la estructura de párrafos al traducir documentos con formato.
- Aplicaciones de escritorio o móviles con traducción offline: al no depender de PyTorch y caber en menos de 300 MB en INT8, es viable empaquetarlo en clientes locales que traduzcan texto chino a vietnamita sin conexión.
- Procesamiento por lotes en pipelines de datos: la exportación con grafos separados y caché KV facilita integrar el modelo en servicios de traducción masiva con ONNX Runtime y controlar la latencia mediante `max_new_tokens` y `num_beams`.
- Traducción de mensajes de chat o soporte en tiempo real: la decodificación incremental con `decoder_with_past_model.onnx` reduce el coste por token generado, adecuado para respuestas de baja latencia en CPU.
- Evaluación comparativa de cuantización: las variantes INT8 y FP32 permiten medir el impacto de la cuantización dinámica en calidad de traducción y throughput dentro de un mismo entorno de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, la variante INT8 ocupa unos 286 MB de pesos y la FP32 unos 406 MB, más el overhead de activaciones y caché KV (no cuantificada en la información disponible).
- GPU recomendadas: no se especifican; el modelo está orientado a CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) por su tamaño inferior a 0,5 GB en pesos, aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime (CPU) mediante Optimum (`ORTModelForSeq2SeqLM`), con subcarpetas `int8/` o `fp32/`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| HachimiMT-40-QT-ONNX | no disponible | no disponible | zh, vi | CC BY 4.0 | ONNX (INT8/FP32) | Hugging Face |
| HachimiMT-40-QT (base) | no disponible | no disponible | zh, vi | CC BY 4.0 | PyTorch | Hugging Face |
| Otros modelos Marian zh-vi | no disponible | no disponible | zh, vi | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta exportación.

## Limitaciones y advertencias

- Solo cubre la dirección zh-vi; no se documenta traducción inversa (vi-zh) ni otros pares de idiomas.
- El modelo requiere aplicar la codificación específica de saltos de línea (etiqueta NL) y el post-procesado del destino (`joint-nl-v1` / `joint-quotes-opener-space-nl-v1`); omitirlos puede degradar la calidad de la traducción.
- La cuantización INT8 dinámica puede introducir pequeñas diferencias de calidad frente a FP32, aunque el autor la describe como casi idéntica.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni métricas de fidelidad; como todo modelo de traducción neuronal, puede producir traducciones plausibles pero incorrectas en textos ambiguos o de dominio especializado.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria al autor original (ngocdang83) y al exportador (ngcsontrh), indicando los cambios realizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- No se dispone de información sobre longitud máxima de entrada, número de parámetros ni datos de entrenamiento, lo que dificulta estimar su comportamiento en documentos muy largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ngcsontrh/HachimiMT-40-QT-ONNX
- Modelo base: https://huggingface.co/ngocdang83/HachimiMT-40-QT
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
