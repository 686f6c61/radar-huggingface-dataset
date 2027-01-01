# Younicorn/punctuation_fullstop_truecase_romance-ONNX

## Resumen

Este repositorio contiene versiones en formato ONNX del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_romance`, una tarea de etiquetado de tokens (`token-classification`) orientada a restaurar puntuación, puntos finales y mayúsculas en texto de lenguas romances. Lo publica el usuario Younicorn el 12 de diciembre de 2026 y actualiza el 31 de diciembre de 2026, con una licencia Apache 2.0 heredada del modelo base.

El valor del repositorio está en ofrecer el mismo modelo en hasta seis precisiones numéricas distintas (fp32, fp16, fp8, int16, q8 y mxfp4) dentro de un solo paquete de 0,6 GB, de modo que cualquier runtime de ONNX Runtime puede cargarlas directamente, incluidos escenarios de navegador con WebGPU y WASM. Esto lo hace útil para pipelines que necesitan limpiar texto sin formato (transcripciones ASR, subtítulos, OCR o texto de chat) con una única descarga y elegir precisión según el hardware disponible.

Su relevancia práctica radica en la combinación de cobertura para seis idiomas (español, catalán, francés, portugués, italiano y rumano), bajo coste de inferencia (hasta 3.350 textos por segundo en GPU según el autor) y despliegue portable sin dependencias de Python ni de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ONNX de un modelo de etiquetado de tokens; arquitectura del modelo base no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8 (int8 dinamico), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | es, ca, fr, pt, it, ro |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (familia de transformers, tamano, capas o mecanismo de atencion). La model card solo indica que es un modelo de `token-classification` entrenado para puntuacion, deteccion de puntos finales y capitalizacion (`truecase`) en lenguas romances, y que el repositorio empaqueta grafos ONNX generados a partir de ese modelo original.

El punto tecnico destacable es el empaquetado multprecision: cada componente se ofrece en seis variantes con distinto nivel de cuantizacion (fp32 de referencia hasta mxfp4 de 4 bits en bloques de 32 con escala compartida, OCP Microscaling) y dos formatos de decodificador (fusionado o par dividido). El autor elimino las variantes que perdian calidad o no aportaban ganancia. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Restauracion de puntuacion y puntos finales sobre texto sin formato en es, ca, fr, pt, it y ro.
- Deteccion y correccion de mayusculas (`truecase`), incluyendo inicio de frase y nombres propios.
- Etiquetado de tokens (`token-classification`) apto para pipelines de preprocesado o postprocesado de texto.
- Ejecucion multi-runtime via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte en navegador con `onnxruntime-web` 1.30 o posterior para WebGPU y WASM.
- Eleccion de precision segun el hardware: fp8 para TensorRT/CUDA, int16 para NPU/WebNN, q8 para CPU/WASM, mxfp4 para GPUs con computo FP4.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Postprocesado de transcripciones ASR: el modelo inserta puntuacion y mayusculas en salida sin formatear de sistemas de reconocimiento de voz en las seis lenguas cubiertas, dejando el texto listo para lectura o para alimentar un modelo de lenguaje.
- Subtitulado y cierre de captions: al detectar finales de frase y capitalizar inicios, ayuda a segmentar y formatear subtitulos automaticos antes de publicarlos.
- Limpieza de texto extraido por OCR: convierte bloques de texto plano sin puntuacion en texto legible, útil en digitalizacion de documentos historicos o formularios escaneados.
- Normalizacion de datos antes de entrenar o evaluar modelos: restaura puntuacion consistente en corpus de chat, foros o reseñas para mejorar la calidad del dataset.
- Despliegue en navegador con WebGPU: integracion en una aplicacion web de edicion o mensajeria para corregir puntuacion en local, sin enviar texto a servidores, aprovechando los grafos WebGPU incluidos.
- Servicio de alto rendimiento en CPU/WASM: con `q8` (128,9 textos/s en i7-8700K) se puede ofrecer un endpoint ligero de formateo de texto dentro de un contenedor sin GPU.
- Pipelines de bajo consumo en NPU: la variante `int16` esta pensada para aceleradores NPU y WebNN, útil en dispositivos donde no hay GPU dedicada.

## Benchmarks y rendimiento

Datos de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se mide con `punct_f1` (%) sobre FLUERS-fr; la fidelidad es la similitud coseno frente al grafo fp32.

| Precision | Tamano | Calidad (punct_f1) | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 144 MB | 81,18 | referencia | 2.396,8 textos/s (GPU) | 371 MB |
| fp16 | 72 MB | 81,18 | 1,000 | 3.112,7 textos/s (GPU) | 291 MB |
| fp8 | 36 MB | 81,49 | 0,997 | 3.350,4 textos/s | 232 MB |
| int16 | 87 MB | 81,20 | 0,997 | no disponible | no disponible |
| q8 | 36 MB | 81,65 | 0,994 | 128,9 textos/s (CPU) | 89 MB |
| mxfp4 | 44 MB | 83,34 | 0,990 | no disponible | no disponible |

Nota del autor: la calidad de `mxfp4` se midio con los pesos decodificados a float16 porque ONNX Runtime 1.29 no tiene kernel de FP4 en la maquina de pruebas; la velocidad y memoria de `fp8` corresponden a la ganancia sobre `fp16` en TensorRT.

## Requisitos de hardware

- VRAM/ memoria de proceso: entre 89 MB (`q8`) y 371 MB (`fp32`) en carga ligera, segun la tabla del autor; el consumo aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: el autor valido en NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA, `mxfp4` esta pensado para GPUs con computo FP4.
- CPU: `q8` corre en CPU/WASM (128,9 textos/s en i7-8700K) y `mxfp4` y `fp16` tambien se listan como ejecutables en CPU.
- Consumo en placa grafica de consumo: si, cabe con holgura en cualquier GPU moderna; incluso en CPU se mantiene por debajo de los 100 MB en `q8`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (WebGPU y WASM, version 1.30 o superior para el proveedor WebGPU), TensorRT (para `fp8`).
- Latencia y throughput: 2.396,8 a 3.350,4 textos/s en GPU (fp32 a fp8) y 128,9 textos/s en CPU con `q8`; el resto de precisiones no tienen medicion publicada.
- Carga en navegador: usar `onnxruntime-web/webgpu` con `executionProviders: ["webgpu"]`; el import `onnxruntime-web` clasico contiene el proveedor WebGPU antiguo y puede oscurecer resultados con `fp16`.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en el material proporcionado.

| Modelo | Parametros | Contexto | Calidad (punct_f1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ONNX) | no disponible | no disponible | 81,18–83,34 (FLUERS-fr) | Apache 2.0 | ONNX en seis precisiones |
| 1-800-BAD-CODE/punctuation_fullstop_truecase_romance (original) | no disponible | no disponible | no disponible | Apache 2.0 | Pesos originales |
| Otros modelos de puntuacion romance | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura limitada a seis lenguas romances (es, ca, fr, pt, it, ro); el rendimiento fuera de esas lenguas no esta documentado.
- No se han publicado detalles sobre datos de entrenamiento, sesgos o evaluacion de alucinacion; tratandose de una tarea de etiquetado de tokens, el riesgo de errores de puntuacion en dominios atipicos (jerga, codigo, cifras) es plausible pero no medido.
- `mxfp4` requiere una GPU con computo FP4 o una decodificacion previa a float16; no hay velocidad publicada.
- `fp8` solo es aplicable en TensorRT o CUDA; en otros entornos hay que pasar a `fp16`, `q8` o `int16`.
- En navegador, `onnxruntime-web` anterior a 1.30 da resultados incorrectos con algunos grafos `fp16`; requiere `onnxruntime-web/webgpu` >= 1.30 para usar el proveedor WebGPU adecuado.
- Los consumos de memoria y velocidad se midieron en carga ligera; lotes grandes o pools de memoria por defecto elevan el uso.
- Licencia Apache 2.0: uso comercial permitido; conservar avisos y atribucion correspondientes.
- El repo pesa 0,6 GB pero solo se carga una precision por programa (decodificador fusionado o el par dividido, no ambos); tenerlo en cuenta al dimensionar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_romance-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_romance
