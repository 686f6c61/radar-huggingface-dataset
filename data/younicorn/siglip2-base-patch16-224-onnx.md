# Younicorn/siglip2-base-patch16-224-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo de visión y lenguaje google/siglip2-base-patch16-224, publicado por el usuario Younicorn. SigLIP 2 es un modelo de contraste imagen-texto de tipo ViT con patch de 16x16 y resolución de entrada de 224x224, entrenado para tareas de clasificación zero-shot, recuperación imagen-texto y alineamiento multimodal. Este repositorio no contiene pesos nuevos: empaqueta el modelo base en siete precisiones distintas (fp16, q8f16, fp8, int16, yd-q4mf16, q4f16 y q4) dentro de una estructura `onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`.

La relevancia práctica del repositorio está en la portabilidad y el coste de despliegue: permite cargar el mismo modelo en ONNX Runtime desde Python, C++, C#, transformers.js o el navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior), con tamaños que van desde 256 MB (yd-q4mf16, 4,85 bits de media) hasta 975 MB (int16). El autor publica además métricas de fidelidad respecto al grafo fp32 de referencia, velocidad y memoria medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con encoder de texto, tipo SigLIP 2 (contraste imagen-texto) |
| Parametros totales | no disponible (modelo base google/siglip2-base-patch16-224; la nomenclatura "base" remite a la variante base de SigLIP 2) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de imagen de entrada 224x224 con patch de 16x16; sin contexto de texto declarado) |
| Tipos de cuantizacion | fp16, q8f16 (W8A16), fp8 (W8A8 E4M3), int16 (A16W8), yd-q4mf16 (Youni Dynamic, 4,85 bits de media), q4f16 (W4A16), q4 (W4A32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base, google/siglip2-base-patch16-224, es un modelo de alineamiento imagen-texto de la familia SigLIP 2: un encoder visual basado en Vision Transformer con patches de 16x16 sobre imágenes de 224x224, acoplado a un encoder de texto, entrenado con una función de pérdida de tipo sigmoide sobre pares imagen-texto. Se utiliza en tareas de clasificación zero-shot de imágenes y de recuperación multimodal.

Este repositorio únicamente reexporta y cuantiza el modelo base a formato ONNX. No aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La innovación técnica del repositorio es la ingeniería de cuantización: mantiene todas las precisiones en un mismo árbol de ficheros, conserva pesos externos junto a cada grafo `.onnx` y documenta la fidelidad de cada variante frente al grafo float32 de referencia (que no se publica). Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Clasificación zero-shot de imágenes: etiquetado de imágenes con categorías arbitrarias definidas en texto en tiempo de inferencia.
- Recuperación imagen-texto y búsqueda semántica entre modalidades.
- Verificación de alineamiento entre una imagen y una descripción textual (puntuación de similitud).
- Inferencia multiplataforma: Python, C++, C#, transformers.js y navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior).
- Ejecución en GPU, CPU y aceleradores tipo NPU (variante int16 para NPU, CPU, WebNN y WASM).
- No dispone de generación de texto, tool calling, agentes ni capacidades de pensamiento extendido: es un modelo de visión y contraste, no un modelo generativo de lenguaje.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes de usuarios en categorías definidas por el operador (por ejemplo, "captura de pantalla", "fotografía de producto", "documento escaneado") sin entrenamiento adicional, usando la variante q8f16 (587 MB, fidelidad 1.000 frente a fp32) en un servicio de backend con ONNX Runtime.
- Búsqueda semántica de imágenes en un catálogo: indexar embeddings de imagen y recuperar por consulta textual; la variante fp16 (751 MB) ofrece fidelidad 1.000 y 76,0 ejecuciones por segundo en RTX 4070 Ti, adecuada para indexación por lotes.
- Clasificación de documentos y tickets en una aplicación móvil o de escritorio sin conectividad: la variante yd-q4mf16 (256 MB, fidelidad 0.980) cabe en GPU de consumo y se ejecuta en WebGPU o WASM con onnxruntime-web 1.30 o superior.
- Preprocesado de pipelines de visión en el navegador: filtrado y etiquetado de imágenes antes de subirlas al servidor, usando fp16 o q8f16 en WebGPU; WASM funciona desde cualquier import de onnxruntime-web.
- Despliegue en dispositivos con NPU: la variante int16 (975 MB, fidelidad 0.999, A16W8) está destinada a NPU, CPU, WebNN y WASM, lo que permite ejecutar la inferencia en hardware de bajo consumo.
- Comparación de calidad y coste en entornos de producción: el repositorio permite elegir la precisión según el compromiso fidelidad/velocidad/memoria; por ejemplo, fp8 (379 MB, fidelidad 0.964) en TensorRT o CUDA según las mediciones del autor.
- Experimentación en investigación: usar el grafo ONNX como referencia para estudiar el efecto de la cuantización sobre fidelidad (desde 1.000 en fp16 y q8f16 hasta 0.929 en q4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet zero-shot, etc.) en la información disponible. El autor publica métricas propias de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 751 MB | GPU, CPU, WebGPU, WASM | 1.000 | 76,0 ejec./s (GPU) | 1.093 MB |
| q8f16 | 587 MB | GPU, CPU, WebGPU, WASM | 1.000 | 61,9 ejec./s (GPU) | 869 MB |
| fp8 | 379 MB | TensorRT, CUDA | 0.964 | 79,5 ejec./s | 871 MB |
| int16 | 975 MB | NPU, CPU, WebNN, WASM | 0.999 | no disponible | no disponible |
| yd-q4mf16 | 256 MB | GPU, CPU, WebGPU, WASM | 0.980 | 64,6 ejec./s (GPU) | 487 MB |
| q4f16 | 500 MB | GPU, CPU, WebGPU, WASM | 0.964 | 70,1 ejec./s (GPU) | 709 MB |
| q4 | 896 MB | CPU, WASM | 0.929 | 7,3 ejec./s | 884 MB |

Notas metodológicas del autor: una ejecución corresponde a una llamada de todos los componentes sobre entradas grabadas; la memoria se mide con carga ligera; la velocidad y memoria de fp8 son la ganancia sobre fp16 en TensorRT aplicada a la fila fp16; los huecos vacíos no fueron medidos en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM/memoria estimada: entre 487 MB en yd-q4mf16 y 1.093 MB en fp16 según las mediciones del autor con carga ligera (proceso completo, no solo pesos); un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU compatibles: CUDA (fp16, q8f16, yd-q4mf16, q4f16), TensorRT/CUDA para fp8 (E4M3, W8A8). Las variantes fp16, q8f16, yd-q4mf16, q4f16 y q4 funcionan también en CPU.
- Cabe en GPU de consumo: sí, todas las variantes caben en una RTX 4070 Ti de 12 GB (validada por el autor); con 487-709 MB de memoria, también caben en GPUs de 4 GB o menos.
- Aceleradores especializados: int16 está orientada a NPU, CPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web con WebGPU y WASM (versión 1.30 o superior), transformers.js, TensorRT (fp8).
- Latencia y throughput: 7,3 ejec./s en CPU con q4; entre 61,9 y 79,5 ejec./s en RTX 4070 Ti con las variantes de GPU; int16 sin medición publicada.
- Almacenamiento: 6,1 GB en el repositorio completo, aunque cada despliegue solo carga una precisión.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. Como referencia estructural, el propio modelo base google/siglip2-base-patch16-224 (formato PyTorch/transformers, mismo licencia Apache 2.0) es la alternativa directa; la diferencia es el formato y la cuantización. Los modelos comparables de otros autores no han sido evaluados con las métricas de fidelidad y velocidad del autor, por lo que no se ofrece tabla comparativa.

## Limitaciones y advertencias

- Alucinación: al ser un modelo de contraste imagen-texto, no genera texto; los errores se manifiestan como puntuaciones de similitud fiables pero incorrectas semánticamente en dominios fuera de distribución.
- Sesgos: no se documentan en la información disponible; hereda los sesgos del dataset de entrenamiento de google/siglip2-base-patch16-224, no detallado en el repositorio.
- Idiomas: no se especifican los idiomas soportados por el encoder de texto.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales declaradas, pero el autor advierte que es la licencia del modelo base y no añade garantías.
- Precisión: la cuantización reduce la fidelidad; q4 cae a 0.929 y 7,3 ejec./s en CPU, y fp8 requiere TensorRT o CUDA (no disponible en WebGPU/WASM). Verificar la calidad en el dominio concreto antes de producción.
- Navegador: el import `onnxruntime-web` (sin sufijo) usa un proveedor WebGPU antiguo donde las capas de 8 bits (q8f16, yd-q4mf16) no cargan y algunos grafos fp16 producen salidas incorrectas; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior para WebGPU. WASM funciona con ambos imports.
- El grafo float32 de referencia no se publica, por lo que no se puede reproducir la medición de fidelidad desde el repositorio.
- Los pesos externos `*.onnx_data` deben permanecer junto a cada `.onnx`; empaquetarlos por separado rompe la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/siglip2-base-patch16-224-ONNX
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
