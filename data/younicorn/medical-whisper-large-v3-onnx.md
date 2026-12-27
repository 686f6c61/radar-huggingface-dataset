# Younicorn/Medical-Whisper-Large-v3-ONNX

## Resumen

Medical-Whisper-Large-v3-ONNX es una exportación a formato ONNX del modelo de reconocimiento automático de voz Na0s/Medical-Whisper-Large-v3, un Whisper Large-v3 ajustado para transcripción de audio de dominio médico. Lo publica el usuario Younicorn el 12 de diciembre de 2026 y redistribuye el repositorio con todas las precisiones cuantizadas disponibles en una misma ubicación, con grafos separados por componente y precisión (`onnx/{componente}_{precision}.onnx`) acompañados de sus pesos externos `*.onnx_data`.

La relevancia práctica de esta publicación está en el empaquetado: permite cargar directamente el modelo desde cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) y también en navegador mediante onnxruntime-web 1.30 o superior, con proveedores WebGPU y WASM. El repositorio ocupa 16,8 GB e incluye tres precisiones validadas por el autor (fp16, yd-q10f16 y fp8), cada una con sus propias métricas de tamaño, calidad, velocidad y memoria medidas en un RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

El idioma declarado en la model card es inglés; el repositorio acumula 94 descargas y ninguna marca de "me gusta", lo que indica un uso incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador-decodificador de la familia Whisper (Large-v3), exportado a ONNX |
| Parametros totales | no disponible (Whisper Large-v3 tiene del orden de 1.550 millones, dato no indicado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos por pasada) |
| Tipos de cuantizacion | fp16, yd-q10f16 (dinamica de 10 bits, computo fp16), fp8 E4M3 con activaciones (W8A8) |
| Idiomas soportados | en (segun la model card; el autor reporta evaluaciones tambien en frances) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es Na0s/Medical-Whisper-Large-v3, un ajuste de Whisper Large-v3 orientado a transcripcion medica. Whisper emplea una arquitectura de tipo transformer secuencial con un codificador que consume espectrogramas de audio y un decodificador autoregresivo que genera los tokens de texto, con ventanas de 30 segundos de audio por pasada. No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

La aportacion tecnica de esta publicacion concreta es la exportacion y cuantizacion a ONNX, no el entrenamiento. El autor describe la precision `yd-q10f16` como "Youni Dynamic", con una media de 10 bits y computo en float16, y la precision `fp8` como pesos y activaciones FP8 E4M3 en modo W8A8. Las variantes que perdian calidad o no aportaban mejora fueron eliminadas y no se listan; los grafos en float32 son la referencia a partir de la cual se construyen las demas precisiones y no se publican.

## Capacidades

- Transcripcion automatica de voz (ASR) en ingles, con componentes separados para codificador, decodificador y decodificador combinado.
- Evaluada por el autor tambien sobre audio en frances (fleurs-fr y audio largo en frances), aunque la model card declara unicamente ingles como idioma soportado.
- Ejecucion multiplataforma: proveedor CUDA en GPU, CPU en x86, WebGPU y WASM en navegador.
- Compatible con onnxruntime-web 1.30 o superior para WebGPU; el import simple de onnxruntime-web mantiene el proveedor WebGPU antiguo y puede producir salidas incorrectas con algunos grafos fp16.
- Soporte de pesos externos, lo que permite cargar el modelo con un archivo principal y sus `.onnx_data`.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado clinico en consulta: transcripcion de audio de 30 segundos por ventana con el grafo `fp16` en GPU, con un WER de 8,24 % en fleurs-en y 8,33 % con `yd-q10f16`, adecuado para pasar notas de voz de profesionales sanitarios a texto revisable.
- Despliegue en equipo modesto: el grafo `yd-q10f16` ocupa 2.342 MB en memoria de modelo y 3.913 MB de proceso, aproximadamente 13,9 veces tiempo real en GPU, lo que permite ejecutarlo en una GPU de 8-12 GB junto a otras tareas.
- Servicio NAS con CPU: la precision `yd-q10f16` esta indicada por el autor para GPU, CPU y WASM, de modo que se puede servir transcripcion por lotes en un servidor x86 sin GPU dedicada.
- Aplicacion web local con WebGPU: usando onnxruntime-web 1.30 con `executionProviders: ["webgpu"]`, el grafo `fp16` (3.222 MB) o `yd-q10f16` (2.342 MB) puede ejecutarse en el navegador del usuario final sin enviar el audio a un servidor, relevante por privacidad de datos de salud.
- Integracion en aplicaciones .NET o C#: los grafos ONNX se cargan directamente con ONNX Runtime en .NET, lo que facilita incorporar transcripcion medica en software de gestion clinica ya escrito en C#.
- Alto rendimiento en TensorRT: el grafo `fp8` (2.594 MB, 3.240 MB de proceso) reporta 12,5 veces tiempo real y una fidelidad de 0,989 respecto a float32, adecuado para puestos de transcripcion con elevado volumen y GPU NVIDIA.
- Transcripcion en frances de audio largo: el autor reporta un WER de 5,77 % en fleurs-fr y 9,97-10,30 % en audio largo en frances con `fp16` y `yd-q10f16`, lo que permite usarlo en entornos bilingues aunque el idioma declarado sea unicamente ingles.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos con un RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| `fp16` | 3.222 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 8,24 %; fleurs-fr WER 5,77 %; audio largo fr WER 9,97 % | 12,6x tiempo real (GPU) | 4.809 MB |
| `yd-q10f16` | 2.342 MB | GPU, CPU, WASM | fleurs-en WER 8,33 %; fleurs-fr WER 5,77 %; audio largo fr WER 10,30 % | 13,9x tiempo real (GPU) | 3.913 MB |
| `fp8` | 2.594 MB | TensorRT, CUDA | fidelidad a float32 de 0,989 | 12,5x tiempo real | 3.240 MB |

Notas del autor: la memoria corresponde a una carga ligera, por lo que lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas; el tamano es lo que carga un programa (un decodificador combinado o su par dividido, no ambos). La velocidad y memoria de `fp8` son su ganancia frente a `fp16` en TensorRT aplicada a la fila de `fp16`. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto.

## Requisitos de hardware

- Vram y memoria: entre 2,3 y 3,2 GB de pesos segun precision; el proceso completo ronda 3,2 GB con `fp8`, 3,9 GB con `yd-q10f16` y 4,8 GB con `fp16` en carga ligera.
- GPU recomendadas: el autor valida sobre una NVIDIA RTX 4070 Ti de 12 GB. Para `fp8` se requiere TensorRT o CUDA con soporte de FP8; para `fp16` y `yd-q10f16` basta CUDA o CPU.
- GPU de consumo: si, cabe holgadamente en tarjetas de 8 GB o mas, como la propia RTX 4070 Ti o modelos inferiores con 8 GB, siempre que se utilice un lote pequeno.
- CPU: el autor valida `yd-q10f16` en un Intel i7-8700K, por lo que un procesador de seis nucleos de 2017 sirve como minimo de referencia.
- Navegador: WebGPU con onnxruntime-web 1.30 o superior (import `onnxruntime-web/webgpu`); WASM funciona con ambos imports.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; TensorRT y CUDA para `fp8`; WebGPU y WASM en cliente. El autor no documenta vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR en ONNX.
- Latencia y throughput: entre 12,5 y 13,9 veces tiempo real en GPU segun precision, es decir, por debajo de un segundo de proceso por cada 12 segundos de audio, en las condiciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Precisiones disponibles | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Medical-Whisper-Large-v3-ONNX | no disponible (base Whisper Large-v3) | ventanas de 30 s | fp16, yd-q10f16, fp8 | apache-2.0 | WER 8,24 % fleurs-en (`fp16`) |
| Na0s/Medical-Whisper-Large-v3 | no disponible | ventanas de 30 s | pesos del modelo base | apache-2.0 | no disponible en esta ficha |
| Whisper Large-v3 de OpenAI | del orden de 1.550 millones, no verificado aqui | ventanas de 30 s | fp16, int8 en diversas exportaciones | MIT, no verificado aqui | no disponible en esta ficha |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos ASR medicos, de modo que la comparativa se limita a la relacion con su modelo base.

## Limitaciones y advertencias

- El idioma declarado en la model card es unicamente ingles; aunque el autor evalua en frances, el uso en idiomas no ingleses no esta garantizado por la ficha.
- La cuantizacion introduce perdida de calidad respecto a float32: el autor indica una fidelidad de 0,989 en `fp8` y un aumento del WER de 8,24 % a 8,33 % en fleurs-en al pasar de `fp16` a `yd-q10f16`, y de 9,97 % a 10,30 % en audio largo en frances.
- Los grafos en float32 no se publican, por lo que no se puede reproducir la referencia de fidelidad por cuenta propia.
- No se documentan sesgos, tasa de alucinacion ni comportamiento en audio ruidoso o con acentos no ingleses.
- Aviso tecnico del autor: el import simple de `onnxruntime-web` mantiene un proveedor WebGPU antiguo que puede dar salidas incorrectas con algunos grafos `fp16`; hay que usar `onnxruntime-web/webgpu` 1.30 o superior.
- La precision `fp8` solo funciona sobre TensorRT y CUDA; no es portable a CPU ni a WASM.
- La memoria medida puede crecer con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- Licencia apache-2.0, heredada del modelo base; no se indican restricciones adicionales para uso comercial, pero tampoco se documentan las condiciones del ajuste medico original.
- El modelo es un ajuste de dominio medico y no consta validado clinicamente; su salida no debe usarse como diagnostico ni como registro medico sin revision humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/Medical-Whisper-Large-v3-ONNX
- Modelo base: https://huggingface.co/Na0s/Medical-Whisper-Large-v3
- ONNX Runtime (documentacion y librerias): https://onnxruntime.ai/
- onnxruntime-web en npm: https://www.npmjs.com/package/onnxruntime-web
