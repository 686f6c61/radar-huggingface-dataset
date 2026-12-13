# Vathivis/whisper-large-v3-turbo-fp16

## Resumen

Whisper Large V3 Turbo FP16 es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper Large V3 Turbo de OpenAI, publicada por el usuario Vathivis, orientada a la ejecución local en la NPU Hexagon de dispositivos Android con SoC Qualcomm Snapdragon 8 Elite. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: pesos originales de OpenAI exportados a ONNX (opset 21) y compilados con Qualcomm AI Runtime (QAIRT) 2.53.0 para el target SM8750-AC, HTP v79.

El paquete distribuye dos binarios de contexto QNN, dos wrappers ONNX EPContext y metadatos de hardware. La aplicación anfitriona debe aportar el tokenizador, el preprocesado de audio, el bucle de decodificación y el runtime de ONNX Runtime con el execution provider QNN. El encoder procesa ventanas de 30 segundos con entrada `[1, 128, 3000]` y el decoder consta de cuatro capas con 20 cabezas por capa, 64 canales por cabeza y 200 posiciones de token, en FP16 salvo los identificadores de token y posición en INT32.

Es relevante porque demuestra el patrón de despliegue de Whisper en NPU móvil con cuantización FP16 y compilación específica por SoC, un paso previo habitual antes de recurrir a cuantizaciones INT8. No obstante, en el momento de la publicación el artefacto solo ha sido compilado y verificado a nivel de host: no hay validación en dispositivo ni resultados de calidad de transcripción publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX opset 21 y compilado a QNN EPContext |
| Parametros totales | no disponible (repo de 1,8 GB en FP16; el modelo base Whisper Large V3 Turbo declara 809 M en su model card original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por inferencia; 200 posiciones de token en el decoder |
| Tipos de cuantizacion | FP16 (tensores del modelo), INT32 para token IDs y position IDs |
| Idiomas soportados | no disponible en esta ficha (el modelo base es multilingue) |
| Licencia | MIT (pesos de OpenAI); componentes Qualcomm BSD-3-Clause y Transformers Apache-2.0 |
| Formato de pesos | ONNX EPContext + binarios de contexto QNN dentro de un ZIP; no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es el encoder-decoder Transformer de Whisper Large V3 Turbo. La conversión, realizada con la receta de Qualcomm AI Hub Models 0.58.0 y Transformers 4.56.2, aplica transformaciones específicas para el backend HTP: separa las cabezas de atención, sustituye capas lineales por convoluciones y traslada las proyecciones de clave y valor de la atención cruzada al encoder. El encoder se convirtió de TorchScript a ONNX opset 21 y se verificaron las 7.827 operaciones y 3.767 inicializadores del grafo resultante.

No hay entrenamiento adicional: se usan los pesos originales de OpenAI sin fine-tuning. La compilación y el enlazado de ambos grafos se realizaron con QAIRT 2.53.0.261127142438. El decoder emplea cuatro capas, 20 cabezas por capa, 64 canales por cabeza y 200 posiciones de token. El hash SHA-256 de los pesos originales es `542566a422ae4f3fd23f1ba11add198fca01bbf82e66e6a2857b3f608b1eb9d1` y el del ZIP es `fcbd58768f7d4cd270ce030b1e19e8ff21ae32aca92888ad0b9011b28be4a733`.

## Capacidades

- Reconocimiento automático del habla multilingüe, heredado de Whisper Large V3 Turbo.
- Transcripción de audio en ventanas de 30 segundos con entrada mel de 128 canales y 3.000 frames.
- Ejecución en NPU Hexagon (HTP v79) mediante el execution provider QNN de ONNX Runtime.
- Inferencia local en dispositivo, sin dependencia de servicios en la nube.
- No incluye tokenizador, preprocesado de audio ni bucle de decodificación: la app anfitriona debe implementarlos.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Transcripción local en Android de alta gama: integración en una app de notas de voz para el Galaxy S25, usando la NPU para reducir consumo y latencia frente a la ejecución en CPU.
- Subtitulado en tiempo casi real de reuniones o clases: el modelo procesa ventanas de 30 segundos y la app encadena segmentos con su propio bucle de decodificación.
- Dictado por voz offline en entornos sin conectividad, como trabajo de campo o desplazamientos, aprovechando que la inferencia ocurre en el dispositivo.
- Preprocesado de audio para pipelines de análisis: transcripción previa a indexación de contenido o generación de resúmenes en aplicaciones de productividad.
- Prototipado de ASR en NPU para equipos que evalúan el rendimiento de Whisper sobre HTP v79 antes de adoptar una cuantización INT8.
- Investigación sobre despliegue de modelos ONNX en móvil: el paquete sirve como referencia reproducible de conversión con Qualcomm AI Hub y QAIRT 2.53.
- Accesibilidad: transcripción de conversaciones para personas con dificultades auditivas en un dispositivo personal, siempre con revisión humana del texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la validación en dispositivo, la calidad de transcripción y el flujo completo de la app están pendientes de pruebas.

## Requisitos de hardware

- SoC: Qualcomm Snapdragon 8 Elite para Galaxy, SM8750-AC, con NPU Hexagon HTP v79 (QNN SoC ID 69).
- Dispositivos candidatos: Samsung Galaxy S25, S25+ y Galaxy S25 Ultra SM-S938B. Ninguno ha superado validación en dispositivo para este ZIP.
- No hay compatibilidad declarada con OnePlus 13 ni Xiaomi 15, que usan otras variantes del Snapdragon 8 Elite.
- Software: Android arm64-v8a, ONNX Runtime con execution provider QNN y QAIRT 2.53.0.
- Almacenamiento: 1.833.754.552 bytes para el ZIP y 1.833.753.976 bytes tras la extracción; conservar ambos requiere 3.667.508.528 bytes.
- VRAM: no aplica; el modelo se ejecuta en NPU móvil, no en GPU de escritorio.
- Opciones de despliegue: exclusivamente el runtime QNN de Qualcomm; no se publican pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vathivis/whisper-large-v3-turbo-fp16 | no disponible (repo 1,8 GB FP16) | 30 s de audio, 200 posiciones de decoder | ONNX EPContext + QNN | MIT | Solo NPU Snapdragon 8 Elite |
| openai/whisper-large-v3-turbo | 809 M (segun model card original) | 30 s de audio | safetensors, PyTorch | MIT | Universal, CPU/GPU |
| Whisper large-v3 | 1.550 M (segun model card original) | 30 s de audio | safetensors, PyTorch | MIT | Universal, CPU/GPU |

La comparativa se limita al modelo base y a la variante large-v3 porque no se dispone de datos de rendimiento de esta conversión ni de otras conversiones QNN comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin validación en dispositivo: la model card indica que solo se ha compilado y verificado el build, la estructura del grafo y los hashes; la ejecución en NPU y la calidad de transcripción están pendientes.
- Dependencia estricta de hardware y software: requiere Snapdragon 8 Elite para Galaxy, HTP v79 y QAIRT 2.53.0; no funciona en otras variantes del SoC ni en versiones distintas del runtime.
- Paquete incompleto por diseño: no incluye tokenizador, preprocesado de audio, bucle de decodificación ni runtime; sin ellos no es utilizable.
- Riesgo de errores de transcripción: la propia model card advierte de que Whisper puede omitir palabras o añadir habla durante silencios; se recomienda revisar el texto importante contra la grabación.
- Sin fallback en CPU incluido: se necesita un modelo separado para ejecución en CPU.
- Idiomas: no se detallan en esta ficha; la cobertura multilingüe depende del modelo base y no está validada en esta conversión.
- Sesgos y alucinaciones: no documentados específicamente para esta conversión; heredables del modelo base de OpenAI.
- Licencia: MIT para los pesos, pero el uso comercial debe respetar además las licencias BSD-3-Clause de Qualcomm y Apache-2.0 de Transformers incluidas en el paquete.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Vathivis/whisper-large-v3-turbo-fp16
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Receta de conversión Qualcomm AI Hub Models 0.58.0: https://github.com/qualcomm/ai-hub-models/tree/v0.58.0
- Transformers 4.56.2: https://github.com/huggingface/transformers/tree/v4.56.2
- Descarga del ZIP FP16: https://huggingface.co/Vathivis/whisper-large-v3-turbo-fp16/resolve/main/npu/qualcomm/sm8750-htp-v79/qairt-2.53/whisper-large-v3-turbo-fp16-qnn-sm8750-htpv79-qairt2.53-v1.zip?download=true
- Metadatos de hardware: https://huggingface.co/Vathivis/whisper-large-v3-turbo-fp16/blob/main/hardware.json
- Licencia MIT: https://huggingface.co/Vathivis/whisper-large-v3-turbo-fp16/blob/main/LICENSE
- Avisos de conversión: https://huggingface.co/Vathivis/whisper-large-v3-turbo-fp16/blob/main/NOTICE
