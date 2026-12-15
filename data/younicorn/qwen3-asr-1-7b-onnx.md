# Younicorn/Qwen3-ASR-1.7B-ONNX

## Resumen

Qwen3-ASR-1.7B-ONNX es una exportación a formato ONNX del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-1.7B-hf, publicada por el usuario Younicorn. El repositorio agrupa en un único espacio los grafos ONNX de todos los componentes del modelo en varias precisiones (fp16, q4f16, q8f16 y yd-q8mf16), con los pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base tiene 1.700 millones de parámetros y está orientado a transcripción de voz, pero la ficha se centra en la distribución ONNX cuantizada, que reduce el tamaño de 4.700 MB (fp16) a 2.215 MB (q4f16) manteniendo una fidelidad de 0,904 respecto al grafo float32 de referencia. Es relevante porque permite desplegar ASR de calidad en GPU de consumo, CPU, WebGPU y WASM sin depender de PyTorch, con velocidades medidas de entre 17,3 y 18,6 ejecuciones por segundo en una RTX 4070 Ti.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. El repositorio ocupa 18,7 GB en total porque contiene todas las precisiones y componentes, aunque cada despliegue solo carga la variante que necesita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR; grafo ONNX exportado) |
| Parametros totales | 1,7 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16, q8f16, yd-q8mf16 (Youni Dynamic, 8,4 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx (ONNX Runtime 1.29 medido) |
| Tamano del repo | 18,7 GB (todas las precisiones y componentes) |
| Modelo base | Qwen/Qwen3-ASR-1.7B-hf |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3-ASR-1.7B-hf ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la estructura de la exportación ONNX: el repositorio contiene grafos por componente con el patrón `onnx/{component}_{precision}.onnx`, acompañados de sus pesos externos `*.onnx_data`. Existe un decodificador fusionado o su par dividido, y cada programa carga solo uno de ellos, no ambos.

Las precisiones publicadas son: `fp16` (pesos y cómputo float16), `q4f16` (pesos de 4 bits con cómputo float16), `q8f16` (pesos de 8 bits con cómputo float16) y `yd-q8mf16` (Youni Dynamic, 8,4 bits de media con cómputo float16). Las variantes que perdían calidad o no aportaban nada fueron eliminadas. Los grafos float32 de referencia no se publican. Una particularidad importante: `yd-q8mf16` no incluye `embed_tokens`, por lo que hay que tomar el de `fp16`.

## Capacidades

- Reconocimiento automático de voz (ASR) mediante el modelo base Qwen3-ASR-1.7B.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js.
- Aceleración por GPU con CUDA, CPU, WebGPU y WASM según la precisión elegida.
- Cuantización agresiva (q4f16) con fidelidad de 0,904 respecto al float32, y opciones de alta fidelidad (q8f16 con 0,998 y yd-q8mf16 con 0,999).
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento en la información disponible.

## Casos de uso

- Transcripción de audio en aplicaciones de escritorio: cargando `q4f16` (2.215 MB) en ONNX Runtime con CUDA, se obtienen 18,6 ejecuciones por segundo en una RTX 4070 Ti, suficiente para transcripción casi en tiempo real en un cliente nativo sin PyTorch.
- Servicio de transcripción en navegador: la variante `q4f16` es compatible con WebGPU y WASM, lo que permite ejecutar ASR en el cliente sin enviar audio a un servidor, reduciendo latencia y costes de infraestructura.
- Despliegue en CPU de bajo coste: `q4f16` y `q8f16` funcionan en CPU (medido en un Intel i7-8700K), adecuado para entornos sin GPU donde el throughput no es crítico.
- Integración en aplicaciones C# o C++: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime en aplicaciones de escritorio o embebidas sin dependencias de Python.
- Pipeline de transcripción por lotes con alta fidelidad: usando `q8f16` (fidelidad 0,998) o `yd-q8mf16` (0,999) se minimiza la pérdida de calidad respecto al float32 para archivado o subtitulado donde la precisión prima sobre el tamaño.
- Prototipado rápido con transformers.js: la compatibilidad con WASM y WebGPU permite integrar el modelo en aplicaciones web sin infraestructura de servidor, útil para demos y validación de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible. La model card sí incluye métricas de fidelidad y rendimiento de la exportación ONNX, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 4.700 MB | GPU, CPU | 1,000 | 17,3 runs/s (GPU) | 5.179 MB |
| q4f16 | 2.215 MB | GPU, CPU, WebGPU, WASM | 0,904 | 18,6 runs/s (GPU) | 2.895 MB |
| q8f16 | 3.079 MB | GPU, CPU, WASM | 0,998 | 17,9 runs/s (GPU) | 3.719 MB |
| yd-q8mf16 | 2.534 MB | GPU, CPU, WASM | 0,999 | 17,8 runs/s (GPU) | 3.803 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). La memoria es la que ocupa el proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Una ejecución ("run") corresponde a una llamada de todos los componentes sobre entradas grabadas. Las celdas vacías de velocidad o memoria no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: entre 2.895 MB (q4f16) y 5.179 MB (fp16) de memoria de proceso en carga ligera; el repo completo ocupa 18,7 GB en disco, pero solo se carga una precisión.
- GPU recomendadas: los datos se midieron en una RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos 6 GB de VRAM debería acomodar fp16 en carga ligera, y q4f16 cabe en GPUs de 4 GB o menos.
- GPU de consumo: sí, cabe en tarjetas consumer como la RTX 4070 Ti usada en las mediciones; q4f16 también es compatible con WebGPU.
- CPU: todas las precisiones funcionan en CPU (medido en Intel i7-8700K); q4f16 y q8f16 están indicadas para CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con CUDA para GPU, WebGPU y WASM para navegador.
- Latencia y throughput: 17,3 a 18,6 ejecuciones por segundo en GPU (RTX 4070 Ti) según la precisión; no se publican cifras de latencia en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada. La comparación natural sería con el modelo base sin cuantizar Qwen/Qwen3-ASR-1.7B-hf (en formato PyTorch), pero no se han incluido métricas de este en la información disponible.

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/Qwen3-ASR-1.7B-ONNX | 1,7B | ONNX (fp16, q4f16, q8f16, yd-q8mf16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B-hf | 1,7B | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La variante `yd-q8mf16` no incluye `embed_tokens`; es obligatorio tomar el de `fp16`, lo que complica el despliegue y aumenta el espacio en disco.
- `q4f16` pierde un 9,6% de fidelidad respecto a float32 (0,904); para aplicaciones sensibles a la precisión de transcripción conviene usar q8f16 o yd-q8mf16.
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- No hay datos de benchmarks de calidad ASR (WER) publicados en la información disponible.
- El repositorio pesa 18,7 GB al contener todas las precisiones; en producción conviene descargar solo los ficheros de la variante elegida.
- No se publican los grafos float32 de referencia, por lo que no es posible reproducir la medición de fidelidad desde el propio repositorio.
- El modelo tiene solo 37 descargas y 0 likes; es una exportación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-ASR-1.7B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
