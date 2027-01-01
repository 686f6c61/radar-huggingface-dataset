# Younicorn/opus-mt-bn-en-ONNX

## Resumen

`opus-mt-bn-en-ONNX` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en` en su variante bengalí-inglés (bn → en), publicada por el usuario Younicorn. El modelo base pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian, y está pensado para traducción neuronal de texto de bengalí a inglés.

La aportación de este repositorio no es un modelo nuevo, sino un paquete de grafos ONNX con múltiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) que permiten ejecutar la traducción en distintos backends: GPU con CUDA/TensorRT, CPU, NPU, WebNN, WASM y WebGPU en navegador. El autor publica métricas de fidelidad respecto al grafo float32 de referencia y cifras de velocidad y memoria medidas en una RTX 4070 Ti y un Intel i7-8700K.

Es relevante para desarrolladores que necesitan desplegar traducción bn→en en entornos con recursos limitados o en el navegador sin depender de PyTorch, eligiendo la precisión adecuada según el hardware disponible. El repositorio ocupa 3,4 GB e incluye todos los grafos y sus pesos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | bn (bengali), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-bn-en` sigue la arquitectura Marian, un transformer encoder-decoder orientado a traducción automática neuronal, entrenado dentro del proyecto OPUS de Helsinki-NLP sobre corpus paralelos multilingües. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación de esta publicación es la exportación a ONNX con cuantizaciones múltiples y la medición de fidelidad frente al grafo float32 de referencia (coseno de similitud sobre entradas reales). Destacan `fp16` e `int16` con fidelidad 1.000, `fp8` e `int8` con 0.997, `q8` con 0.995, `yd-q4sf16` con 0.990 y `mxfp4` con 0.968. Las variantes que perdían calidad o no aportaban ventajas fueron eliminadas. El grafo float32 de referencia no se publica.

## Capacidades

- Traducción automática de texto de bengalí a inglés (pipeline `translation`).
- Ejecución en múltiples backends ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte en navegador mediante WebGPU (requiere `onnxruntime-web` 1.30 o superior con `executionProviders: ["webgpu"]`) y WASM.
- Selección de precisión según hardware: fp16 para GPU/CPU/WebGPU/WASM, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN/WASM, int8 para NPU/TensorRT/CPU/WebNN/WASM, q8 para CPU/WASM, yd-q4sf16 para GPU/CPU/WASM, mxfp4 para TensorRT/CPU y GPUs con cómputo FP4.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción de contenido bengalí a inglés en aplicaciones web: usando la variante `q8` (144 MB, 176 MB de memoria, 41,1 runs/s) puede integrarse en el navegador vía WASM o WebGPU sin servidor backend.
- Procesamiento por lotes en CPU de servidores sin GPU: la variante `int8` (236 MB, 475 MB de memoria, 41,5 runs/s en CPU) ofrece fidelidad 0.997 respecto a float32 con un consumo contenido.
- Despliegue en dispositivos con NPU o aceleradores WebNN: las variantes `int16` e `int8` están diseñadas para estos backends según la tabla del autor.
- Traducción en tiempo real embebida en aplicaciones de escritorio (C++/C#): los grafos ONNX se cargan directamente sin dependencias de PyTorch.
- Servicios de traducción de bajo coste con TensorRT en GPU: las variantes `fp8` y `mxfp4` están orientadas a GPUs con cómputo FP8/FP4, aunque en el caso de `mxfp4` no se han medido velocidad ni memoria.
- Prototipado de pipelines de traducción en entornos de recursos muy limitados: `yd-q4sf16` (121 MB) mantiene fidelidad 0.990 y funciona en GPU, CPU y WASM.
- Investigación sobre cuantización ONNX: el repositorio ofrece una comparativa práctica de fidelidad entre siete esquemas de precisión sobre un mismo modelo de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de BLEU, MMLU, HumanEval ni similares). El autor sí publica métricas de fidelidad y rendimiento de la cuantización:

| Precision | Tamano | Ejecuta en | Fidelidad (a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 285 MB | GPU, CPU, WebGPU, WASM | 1.000 | 41,6 runs/s (GPU) | 1.253 MB |
| fp8 | 235 MB | TensorRT, CUDA | 0.997 | no disponible | no disponible |
| int16 | 236 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 236 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.997 | 41,5 runs/s (CPU) | 475 MB |
| q8 | 144 MB | CPU, WASM | 0.995 | 41,1 runs/s | 176 MB |
| yd-q4sf16 | 121 MB | GPU, CPU, WASM | 0.990 | 40,3 runs/s (GPU) | 1.127 MB |
| mxfp4 | 173 MB | TensorRT, CPU | 0.968 | no disponible | no disponible |

Mediciones realizadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Un "run" corresponde a una llamada de cada componente sobre entradas grabadas.

## Requisitos de hardware

- Memoria estimada para inferencia: entre 176 MB (`q8`) y 1.253 MB (`fp16`), según la tabla del autor; cifras medidas a carga ligera, un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más.
- GPU recomendadas: el autor probó con NVIDIA RTX 4070 Ti; `fp8` requiere TensorRT o CUDA, `mxfp4` está pensado para GPUs con cómputo FP4.
- Compatibilidad con GPU de consumo: sí, con variantes `fp16`, `yd-q4sf16` (GPU), y presumiblemente cualquier GPU NVIDIA con soporte CUDA; no se especifican modelos concretos adicionales.
- CPU: `int8`, `q8`, `int16`, `mxfp4` y `fp16` ejecutan en CPU; el autor midió 41,5 runs/s con `int8` en un i7-8700K.
- Navegador: WebGPU requiere `onnxruntime-web` 1.30 o posterior importando `onnxruntime-web/webgpu`; la importación simple de `onnxruntime-web` usa el proveedor WebGPU antiguo y algunos grafos `fp16` dan salidas incorrectas. WASM funciona desde cualquiera de las dos importaciones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT.
- Latencia y throughput: aproximadamente 40-41,6 runs/s en las precisiones medidas (fp16 en GPU, int8 en CPU, q8 y yd-q4sf16); no se documenta latencia por token ni longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-bn-en-ONNX` (este) | no disponible | no disponible | 7 precisiones ONNX; fidelidad 0.968-1.000 respecto a float32 | apache-2.0 | Hugging Face, ONNX Runtime |
| `Helsinki-NLP/opus-mt-bn-en` (base) | no disponible | no disponible | referencia float32; sin métricas publicadas en la información disponible | apache-2.0 | Hugging Face, PyTorch/Marian |
| Otras variantes OPUS-MT bn-en | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de datos comparativos de calidad de traducción (BLEU, chrF) frente a alternativas como NLLB-200 o modelos multilingües de traducción.

## Limitaciones y advertencias

- El modelo cubre únicamente la dirección bn → en; no se documenta soporte inverso ni multilingüe más allá de los dos idiomas.
- La fidelidad de las cuantizaciones es respecto al grafo float32, no una medida de calidad de traducción; `mxfp4` baja a 0.968 y debe evaluarse en la tarea.
- `mxfp4` no se ha medido en velocidad ni memoria porque ONNX Runtime 1.29 no dispone de kernel para cómputo de floats de 4 bits en la máquina de pruebas; su fidelidad se midió decodificando los pesos a float16.
- Algunos grafos `fp16` dan salidas incorrectas con la importación antigua de WebGPU en `onnxruntime-web`; es necesario importar `onnxruntime-web/webgpu` (1.30+).
- No se proporcionan métricas de calidad de traducción (BLEU, chrF, SacreBLEU) ni evaluación de sesgos o riesgo de alucinación en la información disponible.
- La longitud de contexto y el número de parámetros no están documentados en la información proporcionada; conviene consultar la model card del modelo base para esos datos.
- El tamaño del repositorio (3,4 GB) incluye todos los grafos y pesos externos; descargar el repositorio completo puede ser innecesario si solo se usa una precisión.
- Licencia apache-2.0 heredada del modelo base; verificar atribución y cumplimiento de la licencia de OPUS-MT en producción.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/opus-mt-bn-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-bn-en
