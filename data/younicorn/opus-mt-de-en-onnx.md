# Younicorn/opus-mt-de-en-ONNX

## Resumen

`Younicorn/opus-mt-de-en-ONNX` es una colección de grafos ONNX cuantizados del modelo de traducción alemán-inglés `Helsinki-NLP/opus-mt-de-en`, publicado por el usuario Younicorn el 27 de diciembre de 2026. El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer seq2seq encoder-decoder) entrenada específicamente para traducción automática neuronal entre alemán (`de`) e inglés (`en`).

La aportación de este repositorio no es un modelo nuevo, sino un empaquetado en múltiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) con pesos externos en ficheros `*.onnx_data`, pensado para cargarse directamente desde cualquier runtime de ONNX Runtime en Python, C++, C#, transformers.js o en navegador vía WebGPU y WASM. El autor documenta fidelidad respecto al grafo float32 de referencia, tamaño en disco, velocidad y consumo de memoria medidos en una RTX 4070 Ti y un Intel i7-8700K.

Es relevante ahora porque permite desplegar traducción `de`→`en` en entornos muy restringidos (CPU, NPU, WebNN, navegador) con grafos de entre 106 MB y 209 MB, manteniendo una fidelidad de 0,976 a 1,000 frente al modelo float32. El repositorio ocupa 2,6 GB en total por incluir todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, seq2seq para traducción) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4sf16 (4,5 bits de media, cómputo fp16), mxfp4 (float de 4 bits en bloques de 32) |
| Idiomas soportados | alemán (`de`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-de-en` es un transformer seq2seq de la familia Marian, desarrollado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. Está especializado en traducción directa alemán→inglés y se sirve mediante la librería `transformers` con el pipeline `translation`.

Este repositorio no aporta información sobre el entrenamiento del modelo original: no se detallan el número de tokens, la composición del corpus OPUS utilizado, ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se describe ninguna innovación algorítmica propia del autor del repositorio. La innovación técnica está en el empaquetado: grafos ONNX exportados en siete precisiones, con pesos externos adyacentes y variantes descartadas cuando perdían calidad o no aportaban ganancia. Se excluyen los grafos float32, que se usan solo como referencia de fidelidad.

## Capacidades

- Traducción automática neuronal de alemán a inglés, tarea principal del pipeline `translation`.
- Ejecución en múltiples backends: CPU, GPU (CUDA), TensorRT, NPU, WebNN, WASM y WebGPU (este último requiere `onnxruntime-web` 1.30 o superior importando `onnxruntime-web/webgpu`).
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js.
- Precisión adaptable al hardware: fp16 para GPU/CPU/navegador, int8 y q8 para CPU/NPU/WASM, fp8 y mxfp4 para TensorRT o GPUs con soporte FP4.
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión o audio).

## Casos de uso

- Traducción de documentación técnica en pipelines de CI: los grafos `q8` (106 MB) o `int8` (162 MB) se pueden ejecutar en CPU dentro de un contenedor ligero para traducir ficheros Markdown o comentarios en alemán antes de publicar.
- Traducción en el navegador sin backend: con `fp16` (209 MB) y WebGPU o WASM, una aplicación web puede traducir contenido alemán a inglés en cliente, útil para foros o herramientas de accesibilidad.
- Atención al cliente multilingüe en tiempo real: el modelo `int8` procesa unos 40,5 runs/s en CPU (i7-8700K), suficiente para traducir mensajes entrantes en alemán a inglés antes de pasarlos a un sistema de clasificación.
- Procesamiento por lotes de correos o tickets en alemán: la variante `q8` con 320 MB de memoria permite ejecutar la traducción en servidores modestos o en edge.
- Traducción en dispositivos con NPU: `int16` (163 MB, fidelidad 1,000) y `int8` (fidelidad 0,976) están orientados a NPU y WebNN, por ejemplo en portátiles con acelerador integrado.
- Servicios de traducción autoalojados con requisitos estrictos de licencia y huella: al ser Apache 2.0 y ONNX puro, se puede integrar en productos comerciales sin dependencias de frameworks pesados.
- Pruebas de calidad de traducción en investigación: las distintas precisiones permiten medir el impacto de la cuantización sobre la salida del modelo Marian sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, BLEU ni otros en la model card). El autor sí publica métricas propias de fidelidad, tamaño, velocidad y memoria para cada precisión, medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Fidelidad (coseno vs float32) | Velocidad | Memoria | Plataformas |
|---|---|---|---|---|---|
| fp16 | 209 MB | 1,000 | 37,0 runs/s (GPU) | 1.209 MB | GPU, CPU, WebGPU, WASM |
| fp8 | 161 MB | 0,997 | no disponible | no disponible | TensorRT, CUDA |
| int16 | 163 MB | 1,000 | no disponible | no disponible | NPU, CPU, WebNN, WASM |
| int8 | 162 MB | 0,976 | 40,5 runs/s (CPU) | 672 MB | NPU, TensorRT, CPU, WebNN, WASM |
| q8 | 106 MB | 0,989 | 18,2 runs/s | 320 MB | CPU, WASM |
| yd-q4sf16 | 161 MB | 0,984 | 39,6 runs/s (GPU) | 973 MB | GPU, CPU, WASM |
| mxfp4 | 145 MB | 0,980 | no disponible | no disponible | TensorRT, CPU |

Notas del autor: las celdas vacías corresponden a precisiones no medidas en sus propias condiciones. En `mxfp4`, ONNX Runtime 1.29 no dispone de kernel para cómputo con float de 4 bits en la máquina de pruebas, por lo que la fidelidad se midió decodificando los pesos a float16; no se reporta velocidad ni memoria. En WebGPU, el import simple `onnxruntime-web` mantiene el proveedor antiguo y algunos grafos `fp16` producen salidas erróneas; hay que usar `onnxruntime-web/webgpu` 1.30 o superior.

## Requisitos de hardware

- VRAM estimada en inferencia: de 320 MB (`q8` en CPU/WASM) a 1.209 MB (`fp16` en GPU), según la precisión y el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB), holgada para cualquier variante; `fp8` requiere TensorRT o CUDA, y `mxfp4` está pensado para GPUs con cómputo FP4.
- Cabe en GPU de consumo: sí, todas las precisiones caben incluso en GPUs de 8 GB o menos; también en CPU, NPU y navegador.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; `onnxruntime-web` 1.30 o superior para WebGPU; WASM para entornos sin acelerador; TensorRT para `fp8` y `mxfp4`.
- Latencia y throughput medidos: 37,0 runs/s en GPU con `fp16`, 39,6 runs/s en GPU con `yd-q4sf16`, 40,5 runs/s en CPU con `int8` y 18,2 runs/s con `q8`. Una "run" es una llamada de cada componente sobre entradas registradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-de-en-ONNX` (este) | no disponible | no disponible | fidelidad 0,976–1,000 vs float32; 18–40 runs/s en el equipo de pruebas | Apache 2.0 | HF, repo de 2,6 GB; 35 descargas, 0 likes |
| `Helsinki-NLP/opus-mt-de-en` (base) | no disponible | no disponible | referencia float32; no se publican métricas en esta ficha | Apache 2.0 | HF |
| Otras variantes Marian `de-en` de Helsinki-NLP (tutor, etc.) | no disponible | no disponible | no disponible | Apache 2.0 | HF |
| Alternativas NMT modernas (p. ej. NLLB-200) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de los modelos comparables no están incluidos en la información proporcionada, por lo que las comparaciones con alternativas distintas al base de Helsinki-NLP no se pueden concretar.

## Limitaciones y advertencias

- Solo cubre el par de idiomas alemán→inglés; no es un modelo multilingüe general.
- No se han publicado benchmarks de calidad de traducción; la única métrica disponible es la fidelidad numérica respecto al grafo float32, que no garantiza calidad lingüística.
- `mxfp4` no dispone de velocidad ni memoria medidas, y su fidelidad se evaluó decodificando a float16, no con cómputo real FP4.
- En WebGPU, el uso del import antiguo de `onnxruntime-web` puede dar resultados incorrectos con `fp16`; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 no se publican, de modo que no se puede reproducir la referencia de fidelidad desde el propio repositorio.
- El repositorio ocupa 2,6 GB por incluir todas las precisiones; descargar solo los ficheros necesarios evita consumir espacio innecesario.
- Riesgo de alucinación o de traducciones incorrectas propio de cualquier modelo de traducción neuronal; no se analizan sesgos en la model card.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales documentadas para uso comercial.
- El modelo tiene muy poca tracción en Hugging Face (35 descargas, 0 likes), por lo que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-de-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
