# Younicorn/moonshine-tiny-ja-ONNX

## Resumen

`moonshine-tiny-ja-ONNX` es la exportación a ONNX del modelo de reconocimiento automático de voz (ASR) `UsefulSensors/moonshine-tiny-ja`, una variante en japonés de la familia Moonshine. Lo publica el usuario Younicorn y su propósito es ofrecer los grafos ONNX del modelo en varias precisiones (fp32, fp16, int16 y q8) dentro de un único repositorio, de modo que cualquier programa compatible con ONNX Runtime pueda cargarlos directamente en Python, C++, C#, transformers.js o el navegador.

El valor principal del repositorio es la portabilidad y la cuantización: incluye desde la referencia en float32 (109 MB) hasta una versión q8 de 37 MB con cuantización dinámica int8, pasando por fp16 (55 MB) e int16 (62 MB, con activaciones int16 y pesos int8). El modelo está orientado a transcripción de voz en japonés y su tamaño reducido permite ejecutarlo en CPU, GPU, WebGPU, WASM y WebNN.

Al estar basado en `moonshine-tiny-ja`, hereda la licencia del modelo original (`other`, con nombre `base-model-licence`), por lo que su uso comercial queda sujeto a las condiciones de dicho modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático de voz (familia Moonshine), exportado como grafos ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8), q8 (int8 dinámico) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | `other` — `base-model-licence`, heredada de `UsefulSensors/moonshine-tiny-ja` |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo, más allá de identificarlo como parte de la familia Moonshine y de su condición de modelo ASR. Tampoco se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Esta información debería consultarse en la model card del modelo base `UsefulSensors/moonshine-tiny-ja`.

La innovación técnica destacable de esta publicación es la exportación multi-precisión a ONNX con pesos externos. El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, y que se publica también el grafo float32 como referencia. Las precisiones se evalúan mediante similitud coseno frente a las salidas del grafo float32 en entradas reales: fp16 obtiene 0,999, int16 obtiene 0,999 y q8 obtiene 0,850.

## Capacidades

- Reconocimiento automático de voz (ASR) en japonés.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de aceleración por GPU (CUDA), CPU, NPU, WebGPU, WebNN y WASM según la precisión elegida.
- Ejecución en navegador con `onnxruntime-web` 1.30 o superior para WebGPU y WASM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de voz en japonés en aplicaciones de escritorio: los grafos ONNX se cargan directamente desde Python, C++ o C# con ONNX Runtime, sin necesidad de convertir el modelo.
- Subtitulado y transcripción en el navegador: la variante fp16 (55 MB) o q8 (37 MB) puede ejecutarse con WebGPU o WASM mediante `onnxruntime-web` 1.30+, lo que permite transcripción local sin enviar audio a un servidor.
- Procesamiento en dispositivos con recursos limitados: la versión q8 (37 MB, 72 MB de memoria en carga ligera) es adecuada para entornos con poca memoria, aunque con una fidelidad de 0,850 frente a float32.
- Integración en pipelines de datos en servidor: la variante fp32 en GPU alcanza 47,9 ejecuciones por segundo en una RTX 4070 Ti, lo que permite procesar lotes de audio en tareas de transcripción masiva.
- Despliegue en NPU o WebNN: la precisión int16 (62 MB, A16W8) está pensada para NPU, CPU, WebNN y WASM, útil en dispositivos con aceleradores de bajo consumo.
- Prototipado y evaluación de ASR en japonés: al incluir todas las precisiones en un mismo repositorio, permite comparar calidad, velocidad y memoria sin cambiar de fuente de pesos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecución corresponde a una llamada de todos los componentes sobre entradas grabadas.

| Precisión | Tamaño | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 47,9 ejecuciones/s (GPU) | 437 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 0,999 | 43,0 ejecuciones/s (GPU) | 377 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| q8 | 37 MB | CPU, WASM | 0,850 | 7,3 ejecuciones/s | 72 MB |

No se han publicado resultados de benchmarks de precisión ASR (como WER) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 72 MB (q8 en carga ligera) y 437 MB (fp32) según la precisión; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con las cifras de memoria indicadas (72–437 MB), cualquier GPU moderna con soporte CUDA o WebGPU es suficiente.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador, `onnxruntime-web` 1.30 o superior con `executionProviders: ["webgpu"]` para WebGPU o WASM.
- Latencia y throughput: 47,9 ejecuciones/s en fp32 y 43,0 en fp16 sobre GPU; 7,3 ejecuciones/s en q8 sobre CPU (i7-8700K). No hay datos de latencia por audio individual.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación natural sería con el modelo base `UsefulSensors/moonshine-tiny-ja` (pesos originales, no ONNX) y con otras variantes de la familia Moonshine, pero no se incluyen sus especificaciones ni resultados en esta ficha.

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- La cuantización q8 reduce la fidelidad a 0,850 frente a float32, por lo que puede degradar la calidad de la transcripción en comparación con fp32 o fp16.
- En WebGPU, la importación simple de `onnxruntime-web` usa un proveedor WebGPU antiguo que puede producir salidas incorrectas con algunos grafos fp16; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior).
- La licencia es `other` (`base-model-licence`) heredada del modelo base; las condiciones para uso comercial deben verificarse en la licencia de `UsefulSensors/moonshine-tiny-ja`.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo.
- Las métricas de memoria corresponden a carga ligera; en producción con lotes mayores el consumo será superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ja-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
