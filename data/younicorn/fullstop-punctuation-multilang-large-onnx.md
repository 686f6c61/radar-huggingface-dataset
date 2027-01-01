# Younicorn/fullstop-punctuation-multilang-large-ONNX

## Resumen

`Younicorn/fullstop-punctuation-multilang-large-ONNX` es una conversión a ONNX del modelo `oliverguhr/fullstop-punctuation-multilang-large`, un modelo de clasificación de tokens basado en XLM-RoBERTa large especializado en restaurar y predecir puntuación (puntos, comas, signos de interrogación y exclamación) en texto sin puntuar. Lo publica el usuario Younicorn el 12 de diciembre de 2026 y el repositorio ocupa 7,1 GB.

El valor diferencial no está en el modelo base, sino en el empaquetado: ofrece todos los grafos ONNX en un único repositorio bajo la ruta `onnx/{component}_{precision}.onnx`, con pesos externos en ficheros `*.onnx_data`, en siete precisiones distintas que van desde `fp16` (1.118 MB) hasta `yd-q4sf16` (351 MB), pasando por `fp8`, `int16`, `q8`, `q4f16` y `mxfp4`. Esto permite ejecutar el modelo con cualquier runtime de ONNX (Python, C++, C#, transformers.js) y desplegarlo tanto en servidor con CUDA/TensorRT como en navegador vía WebGPU o WASM.

Resulta relevante ahora porque cubre un cuello de botella habitual en pipelines de ASR (reconocimiento automático del habla) y de transcripción: el texto intermedio no lleva puntuación. Tener una versión cuantizada y portable, con calidad prácticamente idéntica al float32 (fidelidad coseno de 0,992 a 1,000 según precisión), facilita integrar la repuntuación en el propio cliente o en el navegador sin depender de un servicio GPU central.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder), clasificación de tokens |
| Parametros totales | No disponible de forma explícita; el modelo base es XLM-RoBERTa large |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 dinámico, yd-q4sf16 (4,5 bits de media), q4f16, mxfp4 |
| Idiomas soportados | en, de, fr, it y multilingüe según la model card |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens derivado de XLM-RoBERTa large: un encoder transformer preentrenado de forma multilingüe que se ajustó para etiquetar cada token de una secuencia con la puntuación que le corresponde (o ninguna). El repositorio no documenta los datos de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO; esos detalles pertenecen al modelo original de oliverguhr y no se reproducen en esta conversión.

La innovación técnica de esta versión es el proceso de conversión y cuantización a ONNX. Se publican siete precisiones, cada una pensada para un backend distinto: `fp16` y `fp8` para GPU (CUDA/TensorRT/WebGPU), `int16` para NPU, CPU, WebNN y WASM, `q8` dinámico para CPU y WASM, `yd-q4sf16` («Youni Dynamic», 4,5 bits de media con cómputo en float16) para GPU, CPU, WebGPU y WASM, `q4f16` con pesos de 4 bits y cómputo float16, y `mxfp4` con pesos en float4 agrupados en bloques de 32 con una escala compartida (formato OCP Microscaling). Las variantes que perdieron calidad o no aportaban ganancias se eliminaron. Los grafos float32 de referencia no se publican.

## Capacidades

- Predicción de puntuación en texto sin puntuar: inserción de puntos, comas y signos de interrogación y exclamación mediante clasificación de tokens.
- Repuntuación de transcripciones generadas por sistemas ASR.
- Procesamiento multilingüe (inglés, alemán, francés, italiano y otros idiomas cubiertos por XLM-RoBERTa).
- Ejecución en múltiples entornos: Python (ONNX Runtime), C++, C#, navegador (WebGPU/WASM con onnxruntime-web 1.30 o superior).
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.
- No incluye模态 de visión ni audio.

## Casos de uso

- Repuntuación de transcripciones de ASR: tras un sistema tipo Whisper o Kaldi que emite texto sin puntuación, el modelo añade puntos y comas token a token. Su tamaño reducido (351-684 MB en cuantizaciones 4 bits) permite ejecutarlo en la misma máquina o incluso en el navegador, evitando un segundo servicio GPU.
- Edición y limpieza de corpus: normalización de textos extraídos de fuentes sin formato (subtítulos, chats, OCR) antes de indexarlos o entrenar otros modelos.
- Procesado en cliente con WebGPU: la variante `fp16` y `yd-q4sf16` funcionan con onnxruntime-web 1.30+, lo que permite repuntuar dictado en una aplicación web sin enviar el texto a un servidor.
- Sistemas de dictado y voz a texto en tiempo real: la velocidad medida en GPU (892,4 textos/s con `fp16`, 870 textos/s con `yd-q4sf16`) es compatible con flujos de streaming donde la latencia de repuntuación debe ser mínima.
- Pipelines de subtitulado automático: inserción de puntuación y segmentación de frases antes de generar ficheros SRT/VTT.
- Despliegue en dispositivos sin GPU: la variante `q8` ocupa 329 MB de memoria en CPU y ofrece 9,8 textos/s con fidelidad 0,998, suficiente para procesado por lotes en servidores modestos o en edge.
- Integración en librerías .NET o C++: al ser ONNX, cualquier aplicación de escritorio puede enlazar el grafo sin depender del ecosistema Python.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en un Intel i7-8700K con una NVIDIA RTX 4070 Ti (12 GB) y ONNX Runtime 1.29. La fidelidad es la similitud coseno respecto al grafo float32 en entradas reales (1 = idéntico).

| Precision | Tamano | Ejecuta en | Calidad (punct_f1 fleurs-en / fleurs-fr) | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 1.118 MB | GPU, CPU, WebGPU, WASM | 67,43 % / 64,87 % | 1,000 | 892,4 textos/s (GPU) | 1.273 MB |
| `fp8` | 561 MB | TensorRT, CUDA | 67,43 % / 64,87 % | 0,999 | 1123,9 textos/s | 991 MB |
| `int16` | 1.332 MB | NPU, CPU, WebNN, WASM | 67,43 % / 64,87 % | 1,000 | no disponible | no disponible |
| `q8` | 561 MB | CPU, WASM | 67,26 % / 64,87 % | 0,998 | 9,8 textos/s | 329 MB |
| `yd-q4sf16` | 351 MB | GPU, CPU, WebGPU, WASM | 67,43 % / 64,87 % | 0,998 | 870,0 textos/s (GPU) | 555 MB |
| `q4f16` | 684 MB | GPU, CPU, WebGPU, WASM | 67,88 % / 64,87 % | 0,995 | 877,9 textos/s (GPU) | 873 MB |
| `mxfp4` | 675 MB | TensorRT, CPU | 66,43 % / 64,87 % | 0,992 | no disponible | no disponible |

Notas sobre la tabla: la velocidad y memoria de `fp8` son la ganancia medida frente a `fp16` en TensorRT aplicada a la fila de `fp16`. Para `mxfp4`, ONNX Runtime 1.29 no dispone de kernel que compute float4 en la máquina de pruebas, por lo que la calidad se midió decodificando esos mismos pesos a float16; no se reporta velocidad ni memoria. Los valores vacíos en la model card no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: entre 555 MB (`yd-q4sf16`) y 1.273 MB (`fp16`) en carga ligera; la memoria real depende del tamaño de lote y del pool de memoria de ONNX Runtime.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia de medida; cualquier GPU CUDA sirve para `fp16` y `fp8`. `fp8` en modo W8A8 (E4M3) requiere TensorRT o GPU con soporte FP8. `mxfp4` está pensado para GPU que computen FP4.
- Cabe en GPU de consumo: sí; la carga ligera más baja es de 555 MB con `yd-q4sf16` y 873 MB con `q4f16`.
- CPU y WASM: `q8` (329 MB de memoria, 9,8 textos/s), `int16` y las variantes 4-bit vía WASM.
- Navegador: WebGPU mediante `onnxruntime-web` 1.30 o superior (`import 'onnxruntime-web/webgpu'` y `executionProviders: ["webgpu"]`). El import antiguo de `onnxruntime-web` no carga `yd-q4sf16` y produce salidas incorrectas con algunos grafos `fp16`. WASM funciona con ambos imports.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js/`onnxruntime-web`; TensorRT para la ruta `fp8`/`mxfp4`.
- Throughput medido: 870 a 1.124 textos/s en GPU según precisión; 9,8 textos/s en CPU con `q8`. La latencia por texto no se reporta por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Younicorn/fullstop-punctuation-multilang-large-ONNX | XLM-RoBERTa large (no detallado) | no disponible | punct_f1 67,43 / 64,87 (fleurs en/fr) | MIT | ONNX en 7 precisiones, incluye rutas WebGPU/WASM |
| oliverguhr/fullstop-punctuation-multilang-large | XLM-RoBERTa large (no detallado) | no disponible | modelo base de referencia | MIT | PyTorch/transformers |
| Modelos de puntuación en español o multilingües de tamaño base (por ejemplo, variantes basadas en XLM-RoBERTa base) | tamaño base | no disponible | no disponible | diversas | habitual en PyTorch; conversiones ONNX dispersas |

Los datos de los modelos alternativos no figuran en la información proporcionada; solo consta el modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- Estado de la cuantización: las variantes `mxfp4` y `yd-q4sf16` degradan ligeramente la similitud coseno respecto a float32 (0,992 y 0,998) y `mxfp4` no tiene aún kernel 4-bit en ONNX Runtime 1.29; en producción con esa precisión hay que validar en el hardware objetivo antes de confiar en las métricas.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir la línea base de calidad.
- La model card no documenta sesgos, datos de entrenamiento ni posibles riesgos de alucinación; al ser un clasificador de tokens, el riesgo se manifiesta como puntuación mal colocada en dominios fuera de distribución, no como texto inventado.
- Cobertura de idiomas: la model card cita en, de, fr, it y «multilingual», pero el campo `language` de la metadata de Hugging Face figura como «no disponible»; la evaluación solo reporta inglés y francés.
- Licencia MIT: permite uso comercial y redistribución, pero se recomienda conservar la atribución al modelo base `oliverguhr/fullstop-punctuation-multilang-large`.
- Requisitos de versión: WebGPU en navegador exige `onnxruntime-web` 1.30 o superior; versiones anteriores dan resultados incorrectos en algunos grafos `fp16`.
- Los pesos externos se distribuyen junto al grafo (`*.onnx_data`); hay que descargar ambos ficheros. El repositorio ocupa 7,1 GB en total, aunque el proceso de inferencia carga solo la precisión elegida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/fullstop-punctuation-multilang-large-ONNX
- Modelo base: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Especificación OCP Microscaling (MXFP4): https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
