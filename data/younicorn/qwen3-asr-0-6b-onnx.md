# Younicorn/Qwen3-ASR-0.6B-ONNX

## Resumen

Younicorn/Qwen3-ASR-0.6B-ONNX es la exportación a formato ONNX de Qwen3-ASR-0.6B, un modelo de reconocimiento automático del habla (ASR) de 0,6 mil millones de parámetros derivado de Qwen/Qwen3-ASR-0.6B-hf. El repositorio empaqueta en un único espacio varias precisiones cuantizadas del mismo grafo (`fp16`, `q8f16`, `int16` e `int8`), con los pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin conversión adicional.

La relevancia práctica de esta variante no está en cambios de arquitectura ni de entrenamiento respecto al modelo base, sino en la portabilidad: permite ejecutar transcripción de voz en GPU, CPU, NPU, navegador (WebGPU/WASM con onnxruntime-web 1.30 o superior) y WebNN con un rango de tamaños de entre 824 MB y 1.877 MB por programa cargado. El autor publica además métricas propias de fidelidad frente al grafo float32, velocidad y memoria medidas sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

El modelo cubre 29 idiomas, entre ellos castellano, inglés, chino, cantonés, árabe, alemán, francés, portugués, japonés, coreano, hindi y vietnamita, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 8,7 GB en total y registra 91 descargas y 0 "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático del habla de la familia Qwen3-ASR, exportado a grafos ONNX por componentes (`onnx/{component}_{precision}.onnx`); no se detalla en la información disponible el tipo concreto de backbone (transformer u otro) del modelo base |
| Parametros totales | 0,6 B (0.6B) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `fp16` (pesos y cómputo float16, 1.877 MB), `q8f16` (pesos 8 bits y cómputo float16, 1.312 MB), `int16` (activaciones int16 y pesos int8, A16W8, 824 MB), `int8` estático (W8A8, 825 MB) |
| Idiomas soportados | 29: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Esta ficha describe una conversión de formato, no un entrenamiento nuevo. El autor parte de los grafos en float32 de Qwen/Qwen3-ASR-0.6B-hf como referencia y genera a partir de ellos las cuatro precisiones publicadas, eliminando las variantes que perdían calidad o no aportaban ventaja. Los grafos se organizan por componentes con la nomenclatura `onnx/{component}_{precision}.onnx`, de manera que cada ejecución carga el componente correspondiente en la precisión elegida.

Las precisiones disponibles difieren en el esquema de cuantización: `fp16` usa pesos y cómputo en float16; `q8f16` cuantiza los pesos a 8 bits manteniendo el cómputo en float16; `int16` trabaja con activaciones int16 y pesos int8 (A16W8), orientado a NPU, CPU, WebNN y WASM; e `int8` aplica cuantización estática W8A8, orientada a NPU, TensorRT, CPU, WebNN y WASM. Las precisiones `int16` e `int8` no incluyen `decoder_model_merged`, por lo que en esos casos debe tomarse el de `fp16`. El autor no documenta en la información disponible datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, ya que corresponderían al modelo base Qwen/Qwen3-ASR-0.6B-hf.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 29 idiomas, incluidos castellano e inglés.
- Ejecución multiplataforma: grafos compatibles con programas basados en ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU (importando `onnxruntime-web/webgpu` 1.30 o superior y creando la sesión con `executionProviders: ["webgpu"]`) y mediante WASM, que funciona desde cualquiera de las dos importaciones de `onnxruntime-web`.
- Ejecución en CPU, GPU con CUDA, NPU y WebNN según la precisión seleccionada (consulte la tabla del autor: `fp16` y `q8f16` en GPU/CPU/WebGPU/WASM; `int16` en NPU/CPU/WebNN/WASM; `int8` en NPU/TensorRT/CPU/WebNN/WASM).
- Cuantización seleccionable por componente, con la opción de usar la variante de `fp16` como decoder combinado (`decoder_model_merged`) junto a las variantes `int16`/`int8`.
- No se documentan otras capacidades (razonamiento, código, visión, tool calling, agentes o modo de pensamiento) en la información disponible para esta ficha.

## Casos de uso

- Transcripción en navegador sin backend: una aplicación web puede cargar los grafos `fp16` o `q8f16` con onnxruntime-web 1.30+ y ejecutar el reconocimiento con el proveedor WebGPU, evitando enviar el audio a un servidor y reduciendo los requisitos de infraestructura.
- Subtitulación local en escritorio: un cliente de escritorio en Python, C++ o C# con ONNX Runtime puede usar el grafo `q8f16` (1.312 MB) si dispone de GPU CUDA o el `int8` (825 MB) si funciona solo con CPU, generando transcripciones con consumo de memoria medido en 2.153 MB y 881 MB respectivamente en las pruebas del autor.
- Asistentes de voz embebidos y en dispositivos con NPU: la variante `int16` (824 MB, A16W8) está pensada para NPU, CPU, WebNN y WASM, lo que la hace apta para portátiles modernos y dispositivos con acelerador de NPU.
- Despliegue en servidores con TensorRT: la variante `int8` estática (W8A8) está orientada a TensorRT, adecuada para pipelines de transcripción de alta densidad donde prime el coste por audio procesado frente a la máxima fidelidad.
- Procesamiento por lotes en entornos sin GPU: con `int8` el autor midió 5,0 ejecuciones por segundo sobre un Intel i7-8700K, de modo que una máquina de CPU caba realizar transcripciones off-line (entrevistas, archivos de audio, actas) sin servidor acelerado por GPU.
- Integración en aplicaciones multiplataforma existentes: al ser grafos ONNX estándar, cualquier código ya basado en ONNX Runtime puede añadir esta funcionalidad sin reescribir el pipeline ni añadir dependencias específicas de PyTorch.
- Transcripción multilingüe en aplicaciones educativas o de accesibilidad: la cobertura de 29 idiomas, entre ellos castellano, permite la misma infraestructura de reconocimiento para contenidos en varios idiomas y para subtitulado de audio en tiempo real o diferido.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, WER en conjuntos de test, etc.). En su lugar proporciona mediciones de fidelidad frente al grafo float32 (similitud coseno), velocidad y memoria, obtenidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecución (`run`) corresponde a una llamada de todos los componentes como entrada de audio grabada; la memoria indica el consumo del proceso en carga ligera.

| Precisión | Tamaño | Ejecuta en | Fidelidad (sim. coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 1.877 MB | GPU, CPU, WebGPU, WASM | 0,999 | 18,7 runs/s (GPU) | 2.551 MB |
| `q8f16` | 1.312 MB | GPU, CPU, WebGPU, WASM | 0,999 | 18,8 runs/s (GPU) | 2.153 MB |
| `int16` | 824 MB | NPU, CPU, WebNN, WASM | 0,999 | No medido en sus condiciones | No medido en sus condiciones |
| `int8` | 825 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,977 | 5,0 runs/s (CPU) | 881 MB |

Notas del autor: los huecos en velocidad y memoria indican valores no medidos en las condiciones propias de esa precisión; el tamaño corresponde a lo que carga un programa (un decoder combinado o su pareja dividida, no ambos); la fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

## Requisitos de hardware

- VRAM estimada: no se publica VRAM, pero sí el consumo de memoria del proceso en carga ligera: 2.551 MB con `fp16`, 2.153 MB con `q8f16` y 881 MB con `int8` en CPU. Con lotes mayores o con el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: no se especifican modelos concretos más allá de la RTX 4070 Ti (12 GB) usada en las mediciones; las variantes `fp16` y `q8f16` requieren proveedor CUDA para ejecutarse en GPU según la tabla del autor.
- Compatibilidad con GPU de consumidor: sí; las mediciones se realizaron en una RTX 4070 Ti, que es una GPU de gama alta de consumidor, con un consumo de memoria de proceso inferior a 2,6 GB en las variantes probadas en GPU.
- CPU: las cuatro precisiones pueden ejecutarse en CPU según la tabla; con `int8` se midieron 5,0 ejecuciones por segundo en un Intel i7-8700K.
- Aceleradores adicionales: `int16` para NPU y WebNN; `int8` para NPU, TensorRT y WebNN; WebGPU disponible en navegador con onnxruntime-web 1.30 o superior (importando `onnxruntime-web/webgpu`).
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#, transformers.js, TensorRT (variante `int8`), WebGPU y WASM (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 18,7 runs/s (GPU, `fp16`), 18,8 runs/s (GPU, `q8f16`) y 5,0 runs/s (CPU, `int8`) según las mediciones del autor; no se facilita la duración del audio usado en cada ejecución.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos alternativos de la misma categoría (ASR de 0,6B o equivalentes) con los que comparar parámetros, contexto, rendimiento y licencia; por tanto, esta comparativa no está disponible.

## Limitaciones y advertencias

- `q8f16` y `int16` no incluyen `decoder_model_merged`; en esos casos debe emplearse el de `fp16`, lo que afecta al conjunto de ficheros a cargar.
- La variante `int8` presenta una fidelidad de 0,977 frente al grafo float32, inferior a la de las demás (0,999); en aplicaciones sensibles a errores de transcripción conviene evaluar la pérdida con audio real antes de usarla en producción.
- En navegador, la importación estándar `onnxruntime-web` mantiene el proveedor WebGPU antiguo, en el que las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` 1.30 o superior.
- Las memorias publicadas corresponden a carga ligera y pueden aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- La velocidad y la memoria no están medidas en las condiciones propias de `int16` ni la velocidad de `fp16`/`q8f16` en CPU, por lo que no hay datos para dimensionar esos escenarios.
- Los grafos float32 de referencia no están publicados, lo que dificulta reproducir las mediciones de fidelidad del autor.
- No se documentan sesgos, tasas de alucinación ni comportamiento específico por idioma; la cobertura se limita a los 29 idiomas listados y no hay información sobre acentos, ruido o dominios concretos.
- El repositorio ocupa 8,7 GB en total frente a un modelo de 0,6B, por la acumulación de todas las precisiones; quien solo necesite una variante deberá descargar únicamente los ficheros correspondientes.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes a dicha licencia, pero no se aportan avisos específicos del autor más allá de indicar que se trata de la licencia del modelo base.
- Existen solo 91 descargas y 0 "likes", y el modelo no cuenta con resultados de benchmarks estándar publicados, por lo que el rendimiento real en tareas de reconocimiento del habla no está validado externamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/Qwen3-ASR-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
