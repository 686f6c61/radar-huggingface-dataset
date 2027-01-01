# Younicorn/distil-large-v3.5-ONNX

## Resumen
`Younicorn/distil-large-v3.5-ONNX` es una conversion a formato ONNX de los grafos de `distil-whisper/distil-large-v3.5`, un modelo de reconocimiento automatico del habla (ASR) derivado de la familia Whisper de OpenAI y destilado por el equipo de Distil-Whisper. El repositorio empaqueta en un unico lugar varias precisiones de inferencia (`fp16`, `int16` y `q4f16`) con pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin reconvertir el modelo.

El paquete resuelve el problema de desplegar ASR de alta calidad en entornos muy distintos: GPU con CUDA, CPU, NPU, WebGPU y WASM. La precision `q4f16` ocupa 534 MB y alcanza 44,7 veces el tiempo real en una RTX 4070 Ti, mientras que `fp16` sube a 1.513 MB con 42,3 veces tiempo real. El repositorio completo suma 9,3 GB y esta publicado bajo licencia MIT.

Es relevante ahora porque la transcripcion en el navegador y en dispositivos de borde se ha vuelto una necesidad comun (subtitulado, dictado, accesibilidad) y este paquete ofrece grafos ya optimizados y medidos, con WER de referencia sobre fleurs-en.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (Destilado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 s; no confirmado en la info) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16 (4-bit pesos con computo fp16) |
| Idiomas soportados | en (segun model card y tags) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo base es `distil-whisper/distil-large-v3.5`, una version destilada de Whisper large-v3.5 con arquitectura encoder-decoder de atencion completa. La destilacion reduce el numero de capas del decoder respecto al original para acelerar la inferencia manteniendo la calidad de transcripcion. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La contribucion de este repositorio no es el entrenamiento sino la exportacion a ONNX de cada componente con varias precisiones: `onnx/{componente}_{precision}.onnx` acompanado de `*.onnx_data`. El grafo `int16` usa activaciones int16 y pesos int8 (A16W8) orientado a NPU, CPU, WebNN y WASM; `q4f16` usa pesos de 4 bits con computo fp16; `fp16` usa pesos y computo fp16. Los grafos float32 son la referencia y no se publican. Las variantes que perdian calidad o no aportaban nada fueron eliminadas.

## Capacidades
- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Seleccion de precision segun hardware: GPU/CPU/WebGPU (`fp16`, `q4f16`), NPU/WebNN (`int16`).
- Inferencia acelerada en GPU CUDA con hasta 44,7x tiempo real (`q4f16`).
- No se documentan capacidades de traduccion, tool calling, vision ni agentes en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso
- Subtitulado en el navegador: cargando `q4f16` con `onnxruntime-web/webgpu` (1.30 o posterior) se transcribe audio en tiempo real en cliente con 534 MB de pesos, sin enviar audio a servidores.
- Dictado y accesibilidad en escritorio: distribucion de la app con el grafo `fp16` (1.513 MB) sobre GPU CUDA o `int16` (901 MB) sobre CPU/WASM para transcripcion local.
- Servicio de transcripcion en backend Python: uso de ONNX Runtime con CUDA para procesar lotes de audio a 42-45x tiempo real, adecuado para pipelines de post-produccion.
- Transcripcion en dispositivo de borde con NPU: uso de `int16` (A16W8) en hardware con acelerador neural que soporta WebNN, reduciendo consumo energetico.
- Integracion en aplicaciones .NET/C#: carga directa de los grafos ONNX con pesos externos para sistemas de actas y notas de reuniones en ingles.
- Pipelines de investigacion y evaluacion ASR: comparativa de precisiones con fidelidad coseno medida frente a float32 (0.999 en `fp16` e `int16`, 0.994 en `q4f16`).
- Procesado de audio offline en CPU/WASM: uso del grafo `int16` en entornos sin GPU donde se prioriza portabilidad.

## Benchmarks y rendimiento
Datos publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB con CUDA y un Intel i7-8700K, con ONNX Runtime 1.29):

| Precision | Tamano | Plataformas | WER (fleurs-en) | Fidelidad a float32 (coseno) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.513 MB | GPU, CPU, WebGPU, WASM | 7,51 % | 0,999 | 42,3x tiempo real (GPU) | 2.735 MB |
| int16 | 901 MB | NPU, CPU, WebNN, WASM | no medido | 0,999 | no medido | no medido |
| q4f16 | 534 MB | GPU, CPU, WebGPU, WASM | 5,89 % | 0,994 | 44,7x tiempo real (GPU) | 1.635 MB |

La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM: `q4f16` carga en 534 MB de pesos y unos 1.635 MB de proceso en carga ligera; `fp16` en 1.513 MB de pesos y 2.735 MB de proceso; `int16` en 901 MB de pesos.
- GPU medidas: NVIDIA RTX 4070 Ti (12 GB) con CUDA a 42-45x tiempo real; cabe en practicamente cualquier GPU consumer con al menos 2-3 GB libres.
- CPU: Intel i7-8700K usado en las pruebas, admite las tres precisiones via ONNX Runtime; `int16` orientado tambien a NPU y WebNN.
- Navegador: WebGPU requiere onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]`; con el import antiguo algunos grafos `fp16` dan salidas incorrectas. WASM funciona desde ambos imports.
- Despliegue: ONNX Runtime (Python, C++, C#, Web), transformers.js, onnxruntime-web.
- Latencia/throughput: medido como factor de tiempo real en GPU (42,3x y 44,7x); no se publican cifras en CPU ni para `int16`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/distil-large-v3.5-ONNX (este) | no disponible | no disponible | WER 5,89 % (q4f16) / 7,51 % (fp16) en fleurs-en | MIT | ONNX |
| distil-whisper/distil-large-v3.5 (base) | no disponible | no disponible | no disponible en la info | MIT | safetensors (no confirmado) |
| Whisper large-v3.5 | no disponible | no disponible | no disponible en la info | MIT (familia Whisper) | multiples |
| Whisper large-v3 | no disponible | no disponible | no disponible en la info | MIT (familia Whisper) | multiples |

La comparativa disponible se limita al modelo base declarado en los metadatos; no hay cifras de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles (`en`); no se garantiza transcripcion en otros idiomas.
- No se han publicado datos de sesgos, alucinacion ni comportamiento en audio ruidoso para este paquete.
- Los grafos float32 (referencia) no se publican, por lo que no es posible reproducir localmente la fidelidad base.
- El uso de `fp16` en WebGPU con versiones antiguas de onnxruntime-web (anteriores a 1.30) puede producir salidas incorrectas.
- La fila `int16` no tiene medidas de velocidad, memoria ni WER publicadas en su condicion propia.
- La memoria indicada es en carga ligera; en produccion con lotes grandes o el pool por defecto habra que dimensionar mas recursos.
- La ventana de contexto/audio de Whisper (habitualmente 30 s por segmento) no se confirma en la model card; verificar antes de procesar audios largos.
- Licencia MIT: permite uso comercial y modificacion, siempre que se conserve el aviso de copyright y la licencia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-large-v3.5-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3.5
- Documentacion de ONNX Runtime WebGPU (referenciada implicitamente): no disponible en los enlaces proporcionados
