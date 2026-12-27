# Younicorn/parakeet-tdt-0.6b-v3-ONNX

## Resumen

Parakeet-tdt-0.6b-v3-ONNX es una version en formato ONNX de NVIDIA parakeet-tdt-0.6b-v3, un modelo de reconocimiento automatico de voz (ASR) basado en arquitectura FastConformer con decodificador Transducer (TDT). Lo publica el usuario de Hugging Face Younicorn, que no es el autor original del modelo sino que ha convertido y cuantizado el checkpoint de NVIDIA para su ejecucion multiplataforma.

El repositorio empaqueta todas las precisiones en un mismo conjunto de grafos: fp16, q8f16, int16, int8, q4f16 y q4, con pesos externos en ficheros `.onnx_data` adyacentes. Esta conversion permite cargar el modelo desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) y, de forma destacable, ejecutarlo en navegador mediante onnxruntime-web con proveedores WebGPU o WASM.

Su relevancia actual reside en que ofrece una ruta ligera y portable para transcripcion de voz en produccion: la variante q4f16 ocupa 488 MB y la q8f16 755 MB, frente a los 1,255 MB de fp16, con una fidelidad frente a float32 de 0,964 y 0,999 respectivamente. El modelo declara soporte para 25 idiomas europeos, cubriendo en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru y uk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT sobre encoder FastConformer (Conformer) |
| Parametros totales | aproximadamente 0,6 mil millones (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, int16 (A16W8), int8 (W8A8), q4f16, q4 |
| Idiomas soportados | en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`onnx/{component}_{precision}.onnx` y `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo original NVIDIA parakeet-tdt-0.6b-v3 emplea una arquitectura FastConformer (familia Conformer, encoder de tipo Transformer con convoluciones) acoplada a un decodificador TDT (Token-and-Duration Transducer). En este repositorio los grafos se distribuyen como `onnx/{component}_{precision}.onnx`, de modo que cada componente del conjunto se carga por separado y referencia sus pesos externos adyacentes.

No se han publicado en la informacion disponible detalles sobre el corpus de entrenamiento del modelo original, el numero de tokens de audio procesados, la composicion del dataset ni si hubo fases de ajuste con RLHF o DPO, algo por otra parte poco habitual en un sistema ASR como este. La innovacion relevante del repositorio no esta en el entrenamiento sino en la conversion: se generan grafos cuantizados en multiples precisiones y se descartan las variantes que perdian calidad o no aportaban mejora, segun indica el autor.

## Capacidades

- Reconocimiento automatico de voz (transcripcion de audio a texto) mediante cabecera de tipo Transducer TDT.
- Soporte multilingue declarado para 25 idiomas europeos, incluidos espanol, ingles, frances, aleman, italiano, portugues, neerlandes, polaco, rumano, griego, ruso, ucraniano y varios idiomas nordicos y balticos.
- Ejecucion multiplataforma mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en navegador con onnxruntime-web 1.30 o posterior, usando proveedores WebGPU y WASM.
- Eleccion de precision en tiempo de despliegue para equilibrar tamano, velocidad y fidelidad (fp16, q8f16, int16, int8, q4f16 o q4).
- Compatibilidad con aceleradores especializados: NPU, TensorRT, WebNN en las precisiones int8 e int16.
- No se declara tool calling, razonamiento multi-paso, vision ni otras modalidades distintas del audio; el pipeline es `automatic-speech-recognition`.

## Casos de uso

- Transcripcion de reuniones y llamadas en aplicaciones de escritorio: con la variante q8f16 (755 MB) se obtiene una fidelidad de 0,999 frente a float32 y se ejecuta en GPU y CPU, viable en un portatil como servicio local que convierte audio a texto sin enviar datos a la nube.
- Subtitulacion y transcripcion web sin servidor: cargando q4f16 (488 MB) en el navegador con onnxruntime-web y proveedor WebGPU, se puede transcribir audio directamente en el cliente, reduciendo latencia de red y coste de infraestructura.
- Procesado por lotes de audios archivados en CPU: la variante int8 (895 MB) o q4 (657 MB) con ONNX Runtime en CPU (2,8 y 2,2 runs/s medidos con un i7-8700K) sirve para tareas offline no interactivas, como indexar grabaciones historicas o generar transcripciones masivas.
- Atencion al cliente multilingue con deteccion por idioma: el modelo cubre 25 idiomas europeos, por lo que puede usarse como primera etapa ASR en un pipeline de analitica de llamadas para usuarios de distintos paises.
- Despliegue en dispositivos con NPU: las precisiones int8 e int16 estan orientadas a NPU, TensorRT y WebNN, permitiendo integrar la transcripcion en hardware movil o edge sin GPU dedicada.
- Integracion en asistentes por voz locales: al ejecutarse via ONNX Runtime en C++ o C#, puede embeberse en aplicaciones de escritorio o moviles que capturan microfono y generan texto para un asistente, manteniendo privacidad y funcionamiento sin conexion.
- Aplicaciones de accesibilidad: generacion de texto en tiempo real para personas con dificultades auditivas, empleando q4f16 sobre GPU de consumo con 3,5 runs/s segun las mediciones del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER de referencia) en la informacion disponible. El autor del repositorio si publica mediciones de fidelidad, tamano, velocidad y memoria relativas al grafo float32 de referencia, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad frente a float32 | Velocidad | Memoria del proceso |
|---|---|---|---|---|---|
| fp16 | 1.255 MB | GPU, CPU, WebGPU, WASM | 1,000 | 3,4 runs/s (GPU) | 1.681 MB |
| q8f16 | 755 MB | GPU, CPU, WASM | 0,999 | 3,4 runs/s (GPU) | 1.203 MB |
| int16 | 895 MB | NPU, CPU, WebNN, WASM | 0,998 | no medida | no medida |
| int8 | 895 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,975 | 2,8 runs/s (CPU) | 932 MB |
| q4f16 | 488 MB | GPU, CPU, WebGPU, WASM | 0,964 | 3,5 runs/s (GPU) | 949 MB |
| q4 | 657 MB | CPU, WASM | 0,950 | 2,2 runs/s (CPU) | 691 MB |

Nota del autor: la fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales; la memoria refleja el proceso en carga ligera y puede aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; una ejecucion ("run") equivale a una llamada a todos los componentes con entradas grabadas.

## Requisitos de hardware

- VRAM estimada para inferencia: con q4f16 aproximadamente 950 MB de memoria de proceso; con fp16 aproximadamente 1,7 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el autor valida sobre NVIDIA RTX 4070 Ti (12 GB) con proveedor CUDA. Por el tamano, deben funcionar tambien GPUs de gama media como RTX 3060/4060, asi como cualquier GPU compatible con CUDA, WebGPU o TensorRT.
- GPU de consumo: si cabe, tanto en tarjetas de gama media y baja (dentro de la RAM/VRAM disponible) como en iGPU via WebGPU.
- Ejecucion en CPU: validada con Intel i7-8700K, con 2,8 runs/s en int8 y 2,2 runs/s en q4.
- Aceleradores especificos: NPU y TensorRT para las variantes int8 e int16; WebNN para int8 e int16; WASM en casi todas las precisiones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o posterior para navegador con `executionProviders: ["webgpu"]`, y transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR en ONNX.
- Latencia y throughput: 3,4 a 3,5 runs/s en GPU para fp16, q8f16 y q4f16; 2,8 runs/s en CPU para int8; 2,2 runs/s en CPU para q4.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/parakeet-tdt-0.6b-v3-ONNX | ~0,6 B | 25 europeos | ONNX + pesos externos | cc-by-4.0 | Multiples precisiones, portable a navegador y edge |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | PyTorch (NeMo) | cc-by-4.0 | Modelo base original; requiere NeMo para ejecucion |
| Modelos Whisper de tamano similar | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | varios | no disponible en la informacion proporcionada | Alternativa frecuente en ASR, pero sin datos comparativos en esta ficha |

No se dispone de resultados de WER comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a datos de formato, licencia e idiomas.

## Limitaciones y advertencias

- No es un modelo original: es una conversion cuantizada realizada por un tercero (Younicorn) del checkpoint de NVIDIA. Cualquier discrepancia de calidad frente al original depende de la conversion y no esta respaldada por evaluaciones de WER publicadas aqui.
- La cuantizacion reduce fidelidad: q4f16 baja a 0,964 y q4 a 0,950 de similitud coseno frente a float32; en aplicaciones sensibles a errores de transcripcion conviene usar q8f16 o fp16.
- En navegador es obligatorio onnxruntime-web 1.30 o posterior y el import `onnxruntime-web/webgpu` para el proveedor WebGPU; el import generico mantiene un proveedor mas antiguo y puede producir salidas incorrectas con algunos grafos fp16.
- Los grafos float32 de referencia no se publican; solo estan disponibles las precisiones listadas.
- Riesgo de alucinacion o transcripciones incorrectas propio de un sistema ASR sobre audio ruidoso o con acentos no representados en el entrenamiento original.
- Idiomas soportados limitados a los 25 europeos listados; no se declaran otros.
- Licencia cc-by-4.0: permite uso comercial con atribucion a NVIDIA (y, en su caso, al autor de la conversion), pero exige cumplir las condiciones de atribucion y no impone restricciones adicionales conocidas.
- Algunas precisiones (int16, int8) no tienen mediciones de velocidad ni memoria en las condiciones de su propio despliegue; no hay latencia garantizada para hardware distinto al validado (RTX 4070 Ti, i7-8700K).
- No se ha publicado informacion sobre sesgos del modelo, composicion del dataset de entrenamiento ni comportamiento en audio de baja calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/parakeet-tdt-0.6b-v3-ONNX
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
