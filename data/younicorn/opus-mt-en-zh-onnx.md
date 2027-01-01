# Younicorn/opus-mt-en-zh-ONNX

## Resumen

`opus-mt-en-zh-ONNX` es una conversión a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-zh`, publicada por el usuario Younicorn. Resuelve la traducción de inglés a chino (y del par en/zh según los metadatos de idioma) con un modelo de la familia Marian, y su aporte principal es empaquetar el grafo ONNX en múltiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un mismo repositorio, con pesos externos en ficheros `.onnx_data`.

El objetivo es desplegar traducción de baja latencia en entornos muy diversos: GPU CUDA/TensorRT, CPU, NPU, WebNN y navegador con WebGPU o WASM, incluidos C++, C#, Python y transformers.js. La disponibilidad de precisiones cuantizadas de entre 113 MB y 223 MB por grafo lo hace apto para edge y navegador, donde un modelo de traducción de tamaño convencional no cabría con holgura.

El repositorio ocupa 2,8 GB porque contiene todas las variantes; un programa carga una sola (un decodificador fusionado o su par dividido, no ambos). Licencia Apache 2.0, heredada del modelo base de Helsinki-NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (modelo de traducción de Helsinki-NLP), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8 E4M3), int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4sf16 (4,5 bits medios, cómputo fp16), mxfp4 (4 bits, bloques de 32); float32 como referencia no publicada |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), multitud de variantes por componente y precisión |
| Tarea | translation (pipeline: translation) |
| Librería | onnx (ONNX Runtime 1.29 medido; onnxruntime-web 1.30 o superior para WebGPU/WASM) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-zh` pertenece a la familia Opus-MT de Helsinki-NLP, basada en Marian: un transformer encoder-decoder orientada a traducción automática neuronal. Esta ficha corresponde exclusivamente al artefacto convertido a ONNX; no se ha publicado información sobre datos de entrenamiento, número de tokens, composición del corpus ni procesos de RLHF/DPO del original en el material disponible.

La aportación técnica relevante es la conversión a ONNX y la cuantización sistemática del grafo. El autor documenta fidelidad de cada precisión medida como semejanza coseno frente al grafo float32 sobre entradas reales: fp16 e int16 alcanzan 1,000; fp8 0,996; q8 0,988; int8 0,972; mxfp4 0,969; yd-q4sf16 0,962. Se eliminaron las variantes que degradaban la calidad o no aportaban nada, y los grafos float32 no se publican.

Para MXFP4 (OCP Microscaling, bloques de 32 con escala compartida) no había kernel de cómputo FP4 en la máquina de pruebas, por lo que su fidelidad se midió decodificando los pesos a fp16; el formato está pensado para GPU con soporte nativo de FP4.

## Capacidades

- Traducción automática entre inglés y chino según el par de idiomas del modelo base.
- Ejecución por lotes (batch) en ONNX Runtime, con opción de decodificador fusionado o par codificador/decodificador.
- Integración directa en cualquier programa con ONNX Runtime: Python, C++, C#, ONNX Runtime Web.
- Ejecución en navegador con WebGPU (requiere `onnxruntime-web/webgpu` 1.30 o superior) y WASM.
- Ejecución en CPU y en NPU según la precisión elegida (int8 e int16 apuntan a NPU/WebNN; q8 a CPU/WASM).
- El pipeline declarado es `translation`; no se documentan tool calling, agentes, visión ni capacidades multimodales.

## Casos de uso

- Traducción en navegador sin servidor: con las variantes fp16 o q8 y `onnxruntime-web` 1.30+, el modelo carga directamente en WebGPU o WASM y traduce textos en cliente, evitando enviar el contenido a un backend.
- Traducción en aplicaciones de escritorio C# o C++: el formato ONNX se integra en un único proceso con ONNX Runtime sin infraestructura de servición adicional.
- Procesamiento por lotes de contenidos en CPU: la variante int8 ofrece 173 MB y fidelidad 0,972 con 38,9 ejecuciones por segundo en un i7-8700K; la q8 reduce a 113 MB y 350 MB de memoria a costa de bajar a 17,7 ejecuciones por segundo, adecuada para servidores sin GPU.
- Filtrado o localización de textos en tiempo cuasi real en GPU: la variante fp16 se midió a 40,3 ejecuciones por segundo en una RTX 4070 Ti con 1.479 MB de proceso, suficiente para traducir en streaming.
- Despliegue en dispositivos edge con NPU o aceleración WebNN: las variantes int16 (A16W8) e int8 (W8A8) están orientadas a NPU y WebNN con fidelidades de 1,000 y 0,972.
- Despliegue con TensorRT en datacenter: las variantes fp8 (174 MB) y mxfp4 (159 MB) están destinadas a GPU con soporte FP4/FP8, para maximizar densidad en parques de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí aporta métricas de conversión de precisión frente a float32:

| Precisión | Tamano | Fidelidad (coseno a float32) | Velocidad | Memoria | Plataformas |
|---|---|---|---|---|---|
| fp16 | 223 MB | 1,000 | 40,3 ej/s (GPU) | 1.479 MB | GPU, CPU, WebGPU, WASM |
| fp8 | 174 MB | 0,996 | no disponible | no disponible | TensorRT, CUDA |
| int16 | 173 MB | 1,000 | no disponible | no disponible | NPU, CPU, WebNN, WASM |
| int8 | 173 MB | 0,972 | 38,9 ej/s (CPU) | 728 MB | NPU, TensorRT, CPU, WebNN, WASM |
| q8 | 113 MB | 0,988 | 17,7 ej/s (CPU) | 350 MB | CPU, WASM |
| yd-q4sf16 | 189 MB | 0,962 | 38,8 ej/s (GPU) | 1.101 MB | GPU, CPU, WASM |
| mxfp4 | 159 MB | 0,969 | no disponible | no disponible | TensorRT, CPU |

Las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecución ("run") equivale a una llamada de cada componente sobre las mismas entradas grabadas.

## Requisitos de hardware

- VRAM y memoria: entre 350 MB (q8) y 1.479 MB (fp16) de memoria de proceso a carga ligera; con lotes grandes o el pool por defecto de ONNX Runtime, el consumo sube.
- GPU recomendadas: el autor midió en una RTX 4070 Ti; las variantes fp8 y mxfp4 van orientadas a TensorRT/CUDA y a GPU con cómputo FP4 nativo.
- Cabe en cualquier GPU consumer actual, incluida integrada, porque el grafo más grande es de 223 MB; en CPU cabe en cualquier máquina.
- Despliegue: ONNX Runtime 1.29 en Python/C++/C#, ONNX Runtime Web 1.30 o superior para WebGPU/WASM, TensorRT para fp8 y mxfp4.
- Latencia y throughput: hasta 40,3 ej/s en GPU (fp16) y 38,9 ej/s en CPU (int8) según la medición del autor.

## Comparativa con modelos similares

| Modelo | Idiomas | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-zh-ONNX | en, zh | no disponible | apache-2.0 | ONNX (múltiples precisiones) | disponible |
| Helsinki-NLP/opus-mt-en-zh | en, zh | no disponible | apache-2.0 | PyTorch (pesos originales) | disponible |
| Otros modelos Marian/Opus-MT en ONNX | no disponible | no disponible | no disponible | ONNX | no disponible |

La comparativa directa más pertinente es con el modelo base original de PyTorch, del que este repositorio es una conversión cuantizada; no se dispone de datos de rendimiento del modelo original en el material proporcionado.

## Limitaciones y advertencias

- Traducción limitada al par en/zh; no está entrenado ni documentado para otros idiomas.
- La fidelidad mdida frente a float32 baja hasta 0,962 en yd-q4sf16 y 0,972 en int8; en dominios sensibles conviene preferir fp16, int16 o int8.
- mxfp4 requiere GPU con soporte FP4 para obtener rendimiento; en ONNX Runtime 1.29 no existía kernel y no se midieron velocidad ni memoria.
- Con `onnxruntime-web` sin el subpaquete `/webgpu`, algunos grafos fp16 producen salidas incorrectas; hay que importar `onnxruntime-web/webgpu` (1.30 o superior) y crear la sesión con `executionProviders: ["webgpu"]`.
- Los grafos float32 no se publican; la fidelidad solo se puede comparar frente a los valores declarados por el autor.
- El repositorio pesa 2,8 GB por contener todas las precisiones; conviene descargar solo el componente y precisión necesarios en memoria.
- El modelo base es de traducción genérica de Orpus-MT; puede presentar sesgos del corpus original y no substituye revisión humana en contenido legal o médico.
- Licencia Apache 2.0 con atribución; no hay restricciones comerciales declaradas, pero procede revisar las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-zh-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- ONNX Runtime Web (WebGPU): https://github.com/microsoft/onnxruntime
