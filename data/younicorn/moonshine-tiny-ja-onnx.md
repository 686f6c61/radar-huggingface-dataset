# Younicorn/moonshine-tiny-ja-ONNX

## Resumen
Younicorn/moonshine-tiny-ja-ONNX es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automatico del habla UsefulSensors/moonshine-tiny-ja, orientado a transcripcion de audio en japones. Lo publica el usuario Younicorn como espacio de distribucion que agrupa en un unico repositorio todas las precisiones generadas: fp32, fp16, int16 (A16W8) y q8 (int8 dinamico), con los pesos externos en archivos `*.onnx_data` junto a cada grafo.

El problema que resuelve es el despliegue: en lugar de convertir el modelo original para cada runtime, ofrece grafos listos para cargar directamente con ONNX Runtime en Python, C++, C# o transformers.js, incluido navegador mediante WebGPU y WASM. Es relevante ahora porque reduce el modelo a 38 MB en q8 (desde 109 MB en fp32) manteniendo una fidelidad de 0,998 respecto al grafo float32, con 11,4 ejecuciones por segundo en CPU y 156 MB de memoria, lo que habilita ASR en japones en portatil, movil y navegador.

La arquitectura de los grafos subyacente corresponde al modelo Moonshine tiny de Moonshine AI, pero la model card no desglosa parametros ni longitud de contexto; el repositorio ocupa 0,6 GB en total.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine (modelo de reconocimiento automatico del habla); detalle de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8 / A16W8), q8 (int8 dinamico) |
| Idiomas soportados | japones (ja) |
| Licencia | other (licencia del modelo base UsefulSensors/moonshine-tiny-ja) |
| Formato de pesos | ONNX con pesos externos `*.onnx_data`; grafos nombrados `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento
Los grafos ONNX exportan el modelo UsefulSensors/moonshine-tiny-ja, un modelo de ASR de la familia Moonshine-tiny, dividido en componentes (codificador, decodificador y, en su caso, decodificador dividido) que se cargan como sesiones de ONNX Runtime. Cada precision se publica como variante independiente del mismo grafo: fp32 como referencia, fp16 con pesos y computo en float16, int16 como cuantizacion A16W8 (activaciones int16, pesos int8) y q8 como cuantizacion dinamica de pesos y activaciones a int8.

No se dispone de informacion sobre los datos de entrenamiento del modelo base: numero de horas o tokens, composicion del dataset, ni si se aplico RLHF, DPO o ajuste fino adicional. Tampoco se detalla si el modelo emplea decodificacion especulativa, atencion lineal u otras optimizaciones concretas.

La innovacion destacable de este repositorio es la cuantizacion verificada por fidelidad: el autor midio la similitud coseno de las salidas de cada grafo respecto al float32 sobre entradas reales, con resultados de 0,999 (fp16), 0,999 (int16) y 0,998 (q8). Las variantes que perdian calidad o no aportaban ventaja fueron eliminadas y no se publican.

## Capacidades
- Reconocimiento automatico del habla (transcripcion de audio a texto) en japones.
- Ejecucion multiplataforma mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Inferencia en navegador: WebGPU desde onnxruntime-web 1.30 o posterior importando `onnxruntime-web/webgpu`, y WASM desde cualquiera de las dos importaciones.
- Ejecucion en GPU con CUDA, en CPU y en NPU (int16) segun precision.
- Cuantizacion int8 dinamica (q8) para entornos sin aceleracion dedicada.
- Soporte de tool calling, agentes, vision, audio generativo o modo de razonamiento: no disponible (el modelo es exclusivamente ASR).

## Casos de uso
- Transcripcion de notas de voz en aplicaciones moviles o de escritorio con q8: los 38 MB y los 156 MB de memoria encajan en dispositivos modestos, y la fidelidad de 0,998 respecto a float32 evita degradacion perceptible.
- ASR en navegador sin backend: usando WebGPU con fp16 (55 MB) o WASM con q8, se transcribe audio del cliente directamente en el navegador sin enviar la grabacion a un servidor.
- Procesamiento por lotes de archivos de audio en CPU: 11,4 ejecuciones por segundo en un Intel i7-8700K con q8 permite transcribir horas de audio en un servidor sin GPU.
- Integracion en aplicaciones .NET o C#: el paquete ONNX se carga con ONNX Runtime nativo sin dependencias de Python, lo que simplifica el despliegue en aplicaciones empresariales.
- Transcripcion en tiempo real de reuniones y subtitulado en japones sobre GPU: con 43,0 (fp16) o 47,9 (fp32) ejecuciones por segundo en una RTX 4070 Ti, el margen frente a la tasa de frames de audio es amplio para flujos en directo.
- Sistemas embebidos o con NPU: la variante int16 (62 MB, A16W8) esta pensada para NPU y WebNN, lo que facilita el despliegue en dispositivos sin CUDA.
- Prototipos de investigacion en ASR japones: el repositorio mantiene el grafo fp32 de referencia junto a las variantes cuantizadas, lo que permite comparar fidelidad y rendimiento con el mismo pipeline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica mediciones de fidelidad, velocidad y memoria del propio paquete, obtenidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la velocidad de fp32 y fp16 corresponde a GPU CUDA y la de q8 a CPU:

| Precision | Tamano | Plataformas | Fidelidad a fp32 (coseno) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 47,9 ejecuciones/s (GPU) | 437 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 0,999 | 43,0 ejecuciones/s (GPU) | 377 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| q8 | 38 MB | CPU, WASM | 0,998 | 11,4 ejecuciones/s (CPU) | 156 MB |

Una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria medida es la del proceso con carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas.

## Requisitos de hardware
- VRAM y memoria: 437 MB de proceso con fp32 (109 MB de pesos), 377 MB con fp16 (55 MB), 156 MB con q8 (38 MB); int16 no tiene memoria medida.
- GPU recomendadas: una RTX 4070 Ti (12 GB) se usa como referencia de las mediciones en GPU; grafos fp32 y fp16 admiten CUDA, y ambos caben en GPUs de consumo con bastante margen.
- Caben en GPUs de consumo y en CPU: q8 esta pensado para CPU y WASM (11,4 ejecuciones/s en i7-8700K) y no requiere GPU; int16 apunta a NPU y WebNN.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y Web (con onnxruntime-web 1.30 o posterior). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el paquete se distribuye como grafos ONNX.
- Latencia y throughput: 47,9 ejecuciones/s (fp32, GPU), 43,0 (fp16, GPU) y 11,4 (q8, CPU), medidos como llamadas completas de todos los componentes sobre entradas grabadas.
- Requisito de version en navegador: el proveedor WebGPU debe crearse con `executionProviders: ["webgpu"]` importando `onnxruntime-web/webgpu` (1.30 o posterior); con la importacion `onnxruntime-web` antigua, algunos grafos fp16 producen salidas incorrectas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-ja-ONNX (q8 38 MB) | no disponible | no disponible | 0,998 de fidelidad a fp32; 11,4 ejecuciones/s en CPU | other (licencia del base model) | Hugging Face, ONNX |
| UsefulSensors/moonshine-tiny-ja | no disponible | no disponible | no disponible (referencia del base model) | licencia del base model | Hugging Face |
| moonshine-ai/moonshine-tiny-ja | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos adicionales del modelo base ni de modelos rivales de ASR japones en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta especializado en japones; no se declaran otros idiomas soportados y el ingles u otras lenguas no estan cubiertos segun la metadata.
- No se han publicado evaluaciones de calidad ASR (WER/CER) en esta ficha; la fidelidad coseno de 0,998 mide la cercania al grafo float32, no la precision de la transcripcion.
- La licencia es "other", heredada de UsefulSensors/moonshine-tiny-ja; hay que consultar los terminos del modelo base antes de cualquier uso comercial.
- El repositorio ocupa 0,6 GB por incluir todas las precisiones y sus pesos externos; en produccion conviene descargar solo el grafo y los `*.onnx_data` de la precision elegida.
- La medicion de memoria se realizo con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- En navegador, con versiones antiguas de onnxruntime-web (importacion `onnxruntime-web` sin /webgpu) algunos grafos fp16 generan salidas erroneas; es obligatorio onnxruntime-web 1.30 o superior para WebGPU.
- No hay datos de robustez frente a ruido, acentos o audio de baja calidad, ni de sesgos del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ja-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
- Modelo origen: https://huggingface.co/moonshine-ai/moonshine-tiny-ja
- Enlace de licencia: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
