# Younicorn/opus-mt_tiny_eng-fra-ONNX

## Resumen

`Younicorn/opus-mt_tiny_eng-fra-ONNX` es la conversión a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt_tiny_eng-fra`, desarrollado originalmente por el grupo de investigación Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo realiza traducción neuronal inglés-francés y se distribuye en un único repositorio con múltiples precisiones (fp32, fp16, int16, int8, mxfp4, q4 y q8), cada una con sus propios grafos y pesos externos (`*.onnx_data`).

La relevancia de esta ficha radica en su enfoque de despliegue: al estar en ONNX, cualquier runtime compatible (ONNX Runtime en Python, C++, C#, transformers.js) puede cargar los grafos directamente, lo que facilita la inferencia en GPU, CPU, WebGPU, WASM, NPU y TensorRT sin depender de PyTorch. El autor publica métricas de fidelidad frente al grafo fp32 de referencia, así como velocidad y memoria medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

El modelo base es un MarianMT "tiny" orientado a traducción inglés-francés, con licencia Apache 2.0. El repositorio ocupa 1,6 GB e incluye todas las precisiones en un solo paquete.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32, fp16, int16 (A16W8), int8 (W8A8), mxfp4, q4 (4-bit), q8 (int8 dinámico) |
| Idiomas soportados | inglés y francés (dirección eng-fra) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt_tiny_eng-fra` pertenece a la familia MarianMT, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal. La variante "tiny" reduce el número de capas y dimensiones respecto a los modelos Marian estándar, lo que explica los tamaños de grafo tan reducidos (entre 34 MB y 135 MB según precisión). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset OPUS utilizado ni si hubo etapas de fine-tuning con RLHF o DPO.

La contribución técnica de esta ficha no está en el entrenamiento sino en la exportación y cuantización. El autor genera grafos ONNX en siete precisiones y mide la fidelidad de cada una como similitud coseno frente a las salidas del grafo fp32 sobre entradas reales. Los resultados muestran que fp16, int16 e int8 mantienen fidelidades de 1.000, 1.000 y 0.988 respectivamente, mientras que mxfp4, q4 y q8 bajan a 0.964, 0.968 y 0.997. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. El grafo fp32 de referencia también se publica.

## Capacidades

- Traducción automática neuronal de inglés a francés.
- Inferencia en múltiples backends ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en GPU (CUDA), CPU, WebGPU, WASM, NPU, WebNN y TensorRT según la precisión elegida.
- Cuantización selectiva por precisión: fp16 para GPU/WebGPU, int8 para NPU/TensorRT, q8 y q4 para CPU/WASM.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada al par inglés-francés.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el grafo fp16 (68 MB) o int8 (128 MB) puede integrarse en un servicio de traducción de READMEs y comentarios de código inglés-francés con latencias de decenas de milisegundos por llamada.
- Traducción en el navegador con WebGPU o WASM: la precisión q8 (34 MB, 55 MB de memoria) permite traducir texto en cliente sin enviar datos a un servidor, útil para aplicaciones web con requisitos de privacidad.
- Traducción en dispositivos de borde con NPU: la variante int8 (W8A8) está pensada para NPU y WebNN, adecuada para asistentes locales en hardware de bajo consumo.
- Servicio de traducción de bajo coste en CPU: con q8 el autor mide 107,7 runs/s en un i7-8700K, lo que permite atender cargas moderadas sin GPU dedicada.
- Traducción por lotes en servidores con TensorRT: la variante int8 o mxfp4 puede desplegarse en TensorRT para maximizar throughput en entornos de producción con GPU NVIDIA.
- Integración en aplicaciones .NET o C++: al ser ONNX, puede cargarse desde C# o C++ sin dependencias de Python, útil en sistemas empresariales o aplicaciones de escritorio.
- Prototipado de pipelines de traducción en investigación: el grafo fp32 de referencia permite comparar fidelidad de cuantizaciones en experimentos reproducibles.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad, velocidad y memoria medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo fp32 sobre entradas reales (1 = idéntico). La velocidad se mide como "runs/s" (una ejecución de todos los componentes sobre entradas grabadas). Los campos vacíos no fueron medidos en las condiciones de esa precisión.

| Precisión | Tamaño | Ejecuta en | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | 1.000 | 82,0 runs/s (GPU) | 329 MB |
| fp32 | 135 MB | GPU, CPU, WebGPU, WASM | referencia | 79,8 runs/s (GPU) | 393 MB |
| int16 | 128 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 128 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.988 | 70,0 runs/s | 136 MB |
| mxfp4 | 43 MB | TensorRT, CPU | 0.964 | no disponible | no disponible |
| q4 | 76 MB | CPU, WASM | 0.968 | 65,8 runs/s | 94 MB |
| q8 | 34 MB | CPU, WASM | 0.997 | 107,7 runs/s | 55 MB |

No se han publicado resultados de benchmarks de calidad de traducción (BLEU, COMET, MMLU, etc.) en la información disponible. Los datos anteriores miden fidelidad respecto al grafo fp32 del propio modelo, no calidad absoluta de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 55 MB y 393 MB de memoria de proceso según precisión (q8: 55 MB; q4: 94 MB; int8: 136 MB; fp16: 329 MB; fp32: 393 MB), medidos con carga ligera.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; por el tamaño del modelo, cualquier GPU consumer con soporte CUDA es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~400 MB de VRAM libre; también en CPU, WebGPU, WASM, NPU y TensorRT.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (variantes int8 y mxfp4), WebGPU y WASM (variantes fp16, fp32, int16, int8, q4, q8), WebNN (int16, int8), NPU (int16, int8).
- Latencia y throughput estimados: 82,0 runs/s en GPU (fp16), 79,8 runs/s en GPU (fp32), 70,0 runs/s (int8), 65,8 runs/s (q4), 107,7 runs/s (q8) en CPU i7-8700K. Un "run" es una llamada de todos los componentes sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_eng-fra-ONNX | no disponible | no disponible | Apache 2.0 | ONNX (7 precisiones) | Hugging Face, 60 descargas |
| Helsinki-NLP/opus-mt_tiny_eng-fra | no disponible | no disponible | Apache 2.0 | PyTorch/safetensors | Hugging Face (modelo base) |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | Apache 2.0 | PyTorch/safetensors | Hugging Face (variante Marian estándar) |

La comparativa se limita al ecosistema OPUS/Marian porque no se dispone de datos de otros modelos de traducción inglés-francés en la información proporcionada. La diferencia clave de esta ficha frente al modelo base es la disponibilidad de grafos ONNX en múltiples precisiones y las métricas de fidelidad y rendimiento publicadas.

## Limitaciones y advertencias

- Solo traduce inglés a francés; no soporta otras direcciones ni pares de idiomas.
- No hay datos publicados sobre sesgos del modelo base ni sobre calidad de traducción (BLEU/COMET) en la información disponible.
- Riesgo de alucinación y errores de traducción inherente a un modelo Marian "tiny" de tamaño reducido; no apto para traducción jurídica o médica sin revisión humana.
- La longitud de contexto no está documentada; Marian suele limitar las secuencias de entrada, pero no se especifica el valor.
- Las métricas de fidelidad miden similitud respecto al grafo fp32, no calidad absoluta; una fidelidad de 0.964 (mxfp4) o 0.968 (q4) implica divergencias respecto a la referencia.
- Las variantes int16 y mxfp4 no tienen velocidad ni memoria medidas en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Helsinki-NLP.
- El repositorio ocupa 1,6 GB porque incluye todas las precisiones; en producción conviene descargar solo la precisión necesaria.
- El modelo fue creado y actualizado en diciembre de 2026 según los metadatos; verificar compatibilidad con la versión de ONNX Runtime utilizada (el autor midió con 1.29).

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_eng-fra-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_eng-fra
- Variante Marian estándar en-fr: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
