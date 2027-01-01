# Younicorn/opus-mt-en-ar-ONNX

## Resumen

`Younicorn/opus-mt-en-ar-ONNX` es una exportación a formato ONNX del modelo de traducción neuronal `Helsinki-NLP/opus-mt-en-ar`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de inglés a árabe y está disponible en múltiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un mismo repositorio, lo que permite desplegarlo desde GPU de servidor hasta navegadores con WebGPU o WASM.

La relevancia de esta ficha radica en que unifica todas las variantes cuantizadas en un solo repositorio con grafos ONNX y pesos externos, algo poco habitual en modelos Marian. Esto simplifica la integración en aplicaciones Python, C++, C# o transformers.js sin necesidad de compilar el modelo original. El modelo base es un transformer encoder-decoder Marian de tamaño pequeño (no se especifican parámetros totales en la información proporcionada), con licencia Apache 2.0 y soporte nativo para inglés y árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8), q8 (dynamic), yd-q4sf16 (4,5 bits dinámico), mxfp4 (4-bit floats, bloques de 32) |
| Idiomas soportados | inglés (en) y árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), un fichero por componente y precisión con el patrón `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal. La exportación a ONNX mantiene la estructura original pero separa cada componente (encoder, decoder y decoder fusionado) en grafos independientes por precisión, con los pesos almacenados en ficheros `.onnx_data` externos. El grafo float32 de referencia no se publica; las demás precisiones se derivan de él y se validan comparando la similitud coseno de sus salidas frente a float32 sobre entradas reales.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset (aunque el proyecto OPUS se basa en corpus paralelos multilingües), ni sobre el uso de técnicas de alineación como RLHF o DPO. La cuantización `yd-q4sf16` (Youni Dynamic) es una innovación propia del autor que promedia 4,5 bits por peso con cómputo en float16; `mxfp4` sigue el estándar OCP Microscaling con bloques de 32 pesos y una escala compartida.

## Capacidades

- Traducción automática de inglés a árabe (pipeline `translation`).
- Ejecución en Python, C++, C#, transformers.js, WebGPU y WASM mediante ONNX Runtime.
- Soporte de cuantización dinámica (q8), estática (int8) y de precisión mixta (int16, fp8, mxfp4).
- Compatibilidad con aceleradores hardware: CUDA, TensorRT, NPU, CPU, WebNN y WASM.
- En navegador, WebGPU requiere onnxruntime-web 1.30 o posterior; la importación `onnxruntime-web/webgpu` usa el proveedor WebGPU actualizado.
- No se documentan capacidades de tool calling, agentes, visión u otras modalidades.

## Casos de uso

- Traducción de documentación técnica en tiempo real: el grafo `fp16` o `yd-q4sf16` permite traducir inglés a árabe en GPU con un throughput de aproximadamente 41 y 39 ejecuciones por segundo respectivamente, adecuado para interfaces de traducción bajo demanda.
- Aplicaciones web sin servidor: las variantes `fp16` y WASM de `q8` o `int8` se ejecutan directamente en el navegador con onnxruntime-web 1.30+, evitando latencia de red y problemas de privacidad en la traducción de mensajes o formularios.
- Traducción en dispositivos móviles o edge con NPU: la variante `int16` (A16W8) está diseñada para NPU y WebNN, con un tamaño de 170 MB, adecuada para asistentes de traducción offline.
- Pipelines de procesamiento por lotes en servidor: la variante `int8` (W8A8) alcanza 44,2 ejecuciones por segundo en CPU (Intel i7-8700K) con 713 MB de memoria, lo que permite procesar corpus enteros en servidores sin GPU.
- Despliegue en entornos TensorRT: `fp8` (W8A8, 168 MB) y `mxfp4` (154 MB) están pensados para GPUs que computan FP8 o FP4 en TensorRT, con similitud coseno de 0,998 y 0,982 respectivamente frente a float32.
- Traducción integrada en aplicaciones .NET o C++ de escritorio: ONNX Runtime permite cargar los grafos sin convertir a PyTorch, simplificando la distribución en clientes de escritorio con CUDA o CPU.
- Experimentación con cuantización dinámica: la variante `q8` (110 MB, 17,7 ejecuciones por segundo, 339 MB de memoria) es útil para validar configuraciones ligeras antes de desplegar `int8` o `fp16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, BLEU, chrF u otros).

Los únicos datos de rendimiento son las métricas de la model card medida sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Dispositivos | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 219 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,1 runs/s (GPU) | 1.255 MB |
| fp8 | 168 MB | TensorRT, CUDA | 0,998 | no medido | no medido |
| int16 | 170 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 169 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,978 | 44,2 runs/s (CPU) | 713 MB |
| q8 | 110 MB | CPU, WASM | 0,991 | 17,7 runs/s | 339 MB |
| yd-q4sf16 | 174 MB | GPU, CPU, WASM | 0,985 | 39,3 runs/s (GPU) | 1.109 MB |
| mxfp4 | 154 MB | TensorRT, CPU | 0,982 | no medido | no medido |

Una ejecución corresponde a una llamada de todos los componentes sobre entradas registradas.

## Requisitos de hardware

- VRAM estimada: entre 339 MB (`q8` en CPU/WASM) y 1.255 MB (`fp16` en GPU) en carga ligera según las mediciones del autor; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU con CUDA compatible (probado en RTX 4070 Ti); para `fp8` y `mxfp4` se requiere TensorRT y soporte de FP8/FP4 en la GPU (no se especifican modelos concretos).
- Consumer GPU: cabe holgadamente en cualquier GPU de gama media con al menos 2 GB de VRAM disponible, incluidas GTX 1060 o superiores; no se requieren GPUs de datacenter.
- CPU: funciona en CPU con `int8`, `int16`, `q8` y `yd-q4sf16`; probado en Intel i7-8700K con 44,2 runs/s para `int8`.
- Navegador: WebGPU con onnxruntime-web 1.30+; WASM también compatible con la importación `onnxruntime-web`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JS), onnxruntime-web, TensorRT, WebNN y WASM.
- Latencia y throughput: 41,1 runs/s en GPU con fp16, 44,2 runs/s en CPU con int8, 39,3 runs/s en GPU con yd-q4sf16 y 17,7 runs/s en CPU con q8 (bajo condiciones de prueba del autor).
- `mxfp4` no tiene velocidad ni memoria medidas porque ONNX Runtime 1.29 no dispone de kernel para cómputo FP4 en la máquina de pruebas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-ar-ONNX | Marian | no disponible | en, ar | Apache 2.0 | ONNX multi-precisión | Hugging Face |
| Helsinki-NLP/opus-mt-en-ar | Marian | no disponible | en, ar | Apache 2.0 | PyTorch/safetensors no especificado | Hugging Face |
| Modelos OPUS-MT en otros pares lingüísticos | Marian | no disponible | varios | Apache 2.0 | PyTorch, algunos ONNX | Hugging Face |

## Limitaciones y advertencias

- Solo traduce de inglés a árabe; no cubre la dirección inversa ni otros idiomas.
- No se han publicado métricas de calidad de traducción (BLEU, chrF) en la documentación, por lo que la calidad real frente al modelo original no está cuantificada.
- La fidelidad coseno de `int8` (0,978), `yd-q4sf16` (0,985) y `mxfp4` (0,982) indica pequeñas desviaciones respecto a float32 que pueden acumularse en textos largos o dominios especializados.
- `mxfp4` no ha sido validado en velocidad real con cómputo FP4; la calidad se midió decodificando los pesos a float16, comportamiento distinto del que ocurrirá en GPUs con kernel FP4.
- En navegador, la importación `onnxruntime-web` estándar usa un proveedor WebGPU antiguo que produce salidas incorrectas con algunos grafos `fp16`; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior.
- Las mediciones de velocidad y memoria se hicieron con ONNX Runtime 1.29 sobre RTX 4070 Ti e i7-8700K; otros hardware y versiones pueden variar significativamente.
- El número de descargas (30) y likes (0) es muy bajo, lo que limita la validación comunitaria del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de Helsinki-NLP puede tener condiciones adicionales no detalladas en la información proporcionada; revisar la model card original antes de producción.
- No se documenta la longitud máxima de secuencia de entrada ni el comportamiento con textos superioriores a la ventana del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-ar-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ar
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
