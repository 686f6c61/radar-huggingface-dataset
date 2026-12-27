# Younicorn/Qwen3-ForcedAligner-0.6B-ONNX

## Resumen

Qwen3-ForcedAligner-0.6B-ONNX es la conversión a formato ONNX del modelo Qwen3-ForcedAligner-0.6B-hf, un modelo de alineamiento forzado (forced alignment) de audio y texto publicado por Qwen. El repositorio, mantenido por el usuario Younicorn, reúne en un único paquete los grafos ONNX de todas las precisiones disponibles (fp16, int16, int8, q8, q4f16, q4 y una cuantización dinámica propia denominada yd-q4sf16), con pesos externos en archivos `.onnx_data`.

El modelo base resuelve un problema concreto: dado un audio y su transcripción, devuelve las marcas temporales (timestamps) a nivel de token o palabra. Es una tarea de token-classification sobre habla, útil para subtitulado, doblaje, anotación de corpus y sincronización de audio en producción. Con 0,6B parámetros, el modelo es lo bastante pequeño para ejecutarse en CPU, GPU de consumo o navegador mediante ONNX Runtime Web.

La relevancia de esta conversión radica en la portabilidad: los grafos funcionan en cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js), con soporte de WebGPU y WASM desde onnxruntime-web 1.30. El autor documenta métricas de fidelidad, tamaño, velocidad y memoria medidas sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo Qwen3 de 0,6B (arquitectura transformer, detalles de capas no disponibles en la información proporcionada); exportado como grafos ONNX con pesos externos |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8 estático), q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con cómputo fp16), q4f16 (pesos 4-bit, cómputo fp16), q4 (pesos 4-bit, cómputo fp32) |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`onnx/{componente}_{precision}.onnx` y `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-ForcedAligner-0.6B-hf, un modelo de la familia Qwen3 orientado al alineamiento forzado de audio y texto. La información disponible no detalla la arquitectura interna del modelo (número de capas, cabezas de atención, dimensión oculta) ni los datos de entrenamiento utilizados por Qwen. Lo que sí se conoce es su función: recibe audio y texto y produce un etiquetado a nivel de token con las marcas temporales correspondientes, tal como indica su pipeline `token-classification` y la etiqueta `qwen3_asr`.

La conversión realizada por Younicorn no modifica el modelo: genera grafos ONNX por componente y precisión a partir de unos grafos de referencia en float32 (que no se publican). Las variantes que perdían calidad o no aportaban ventaja fueron descartadas. La cuantización `yd-q4sf16` es una propuesta propia del autor ("Youni Dynamic") que promedia 4,5 bits con cómputo en fp16; una salvedad: no incluye `embed_tokens`, por lo que hay que tomar ese tensor de la variante `fp16`. En la tabla del autor, todas las precisiones publicadas alcanzan una fidelidad de 0,999 respecto al grafo float32, salvo `fp16` e `int16`, que llegan a 1,000.

## Capacidades

- Alineamiento forzado de audio y transcripción con marcas temporales a nivel de token o palabra.
- Tokens clasificación (token classification) sobre secuencias de habla.
- Reconocimiento de entradas en 11 idiomas: chino, inglés, cantonés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español.
- Ejecución multiplataforma en ONNX Runtime: Python, C++, C#, WebGPU y WASM (para el navegador, onnxruntime-web 1.30 o superior).
- Despliegue en GPU (CUDA), CPU, NPU, TensorRT y WebNN según la precisión elegida.
- Selección de precisión según el compromiso calidad/tamaño/velocidad, desde fp16 (fidelidad máxima) hasta yd-q4sf16 (4,5 bits, mínima huella).
- No se documentan capacidades de generación libre, tool calling, agentes ni razonamiento multi-paso, coherentes con su tarea de token classification.

## Casos de uso

- Subtitulado automático a partir de transcripciones existentes: el modelo recibe audio y texto y devuelve marcas temporales por palabra, lo que permite construir archivos de subtítulos sincronizados sin un modelo de reconocimiento adicional.
- Anotación de corpus de habla para investigación: permite alinear transcripciones manuales con audio en 11 idiomas, facilitando la creación de datasets de fonética, prosodia u otros estudios.
- Sincronización de doblaje y locución: al obtener los tiempos exactos de cada palabra se pueden ajustar grabaciones o guiones al audio original.
- Segmentación temporal en pipelines de edición de vídeo: integrar el modelo en una herramienta que corte o etiquete clips según los tiempos de palabra producidos.
- Despliegue en navegador: la variante `q4f16` o `q8` puede ejecutarse vía onnxruntime-web en aplicaciones web de transcripción o sincronización, sin enviar audio a un servidor.
- Procesamiento por lotes en CPU: la variante `q8` (920 MB, unos 0,55 runs/s en CPU) o `q4` permiten alinear audio en servidores sin GPU a coste moderado.
- Control de calidad de transcripciones: al detectar palabras cuyas marcas temporales caen fuera de rango o solapadas se pueden señalar errores de transcripción automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí documenta métricas de la conversión ONNX medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La "fidelidad" es la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico); "tamaño" es lo que carga un programa; "memoria" es lo que ocupa el proceso con una carga ligera; "velocidad" se mide como llamadas por segundo de todos los componentes sobre entradas grabadas.

| Precisión | Tamaño | Ejecuta en | Fidelidad al float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.837 MB | GPU, CPU, WebGPU, WASM | 1.000 | 26,7 runs/s (GPU) | 2.367 MB |
| int16 | 1.405 MB | NPU, CPU, WebNN, WASM | 1.000 | no medida | no medida |
| int8 | 1.405 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,999 | 1,5 runs/s (CPU) | 1.472 MB |
| q8 | 920 MB | CPU, WASM | 0,999 | 0,55 runs/s (CPU) | 995 MB |
| yd-q4sf16 | 895 MB | GPU, CPU, WebGPU, WASM | 0,999 | 24,1 runs/s (GPU) | 1.757 MB |
| q4f16 | 1.185 MB | GPU, CPU, WebGPU, WASM | 0,999 | 24,7 runs/s (GPU) | 1.715 MB |
| q4 | 2.099 MB | CPU, WASM | 0,999 | 1,3 runs/s (CPU) | 2.115 MB |

Nota del autor: una celda vacía significa que esa precisión no se midió en sus propias condiciones. Los grafos float32 de referencia no se publican.

## Requisitos de hardware

- VRAM/memoria para inferencia: entre 995 MB (`q8`) y 2.367 MB (`fp16`) de memoria total de proceso según la tabla del autor. Para GPU, `yd-q4sf16` ocupa 1.757 MB y `q4f16` 1.715 MB; `fp16` 2.367 MB.
- GPU recomendadas: la medición de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. No se ofrecen mediciones en A100, H100 ni 4090.
- ¿Cabe en GPU de consumo? Sí: el tamaño de los grafos (de ~0,9 GB a ~2,1 GB) es muy inferior a los 12 GB medidos, por lo que cabría en GPUs de consumo de 8 GB en adelante; no están documentadas pruebas en GPUs más pequeñas.
- Opciones de despliegue: ONNX Runtime con ejecución en CPU, GPU (CUDA), NPU, TensorRT y WebNN; en navegador, WebGPU y WASM con onnxruntime-web 1.30 o superior (importando `onnxruntime-web/webgpu`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en GPU, entre 24 y 27 runs/s según la precisión (`fp16` 26,7; `q4f16` 24,7; `yd-q4sf16` 24,1). En CPU, de 0,55 runs/s (`q8`) a 1,5 runs/s (`int8`). No hay datos de latencia absoluta.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible. La única comparación documentada es interna, entre las precisiones ONNX del propio modelo (véase la tabla de benchmarks sobre calidad, tamaño, velocidad y memoria):

| Alternativa | Datos disponibles | Comparación con este modelo |
|---|---|---|
| Qwen/Qwen3-ForcedAligner-0.6B-hf (base) | Licencia apache-2.0; mismo modelo en formato Hugging Face (safetensors), no ONNX | Es el modelo original del que derivan estos grafos; el ONNX añade portabilidad y cuantización, sin cambiar arquitectura ni parámetros |
| Otras variantes ONNX de Qwen3-ForcedAligner | No disponible | No se ha encontrado información en la documentación consultada |
| Modelos de alineamiento forzado de tamaño similar (otros autores) | No disponible | No se han proporcionado datos para comparar parámetros, contexto, rendimiento ni licencia |

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos específicos en la información disponible; al ser una conversión del modelo de Qwen, hereda los posibles sesgos del modelo base.
- Riesgo de alucinación: la salida es un etiquetado temporal cerrado, por lo que el riesgo de contenido inventado es limitado; sin embargo, pueden aparecer marcas temporales incorrectas o poco fiables ante audio ruidoso, con solapamiento de voz o con transcripciones muy inexactas.
- Contexto e idiomas: no se detalla la longitud de contexto; aunque se listan 11 idiomas, no se especifica si todos tienen el mismo rendimiento ni si existen idiomas no soportados.
- Licencia: apache-2.0, la misma del modelo base; no se indican restricciones adicionales de uso comercial en la información disponible.
- Caveats de producción:
  - `yd-q4sf16` no contiene `embed_tokens`; hay que tomar ese tensor del grafo `fp16`.
  - El repositorio ocupa 14,2 GB en total; desplegar en producción exige seleccionar solo los archivos de la precisión necesaria.
  - En navegador, el import genérico `onnxruntime-web` mantiene un proveedor WebGPU antiguo: las capas de 8 bits de `yd-q4sf16` no cargan y algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior) para WebGPU.
  - Las cifras de memoria son de carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
  - El modelo es una conversión no oficial publicada por el usuario Younicorn (153 descargas, 2 likes en el momento de la consulta), no por el equipo de Qwen.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/Qwen3-ForcedAligner-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
