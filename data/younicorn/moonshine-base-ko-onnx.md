# Younicorn/moonshine-base-ko-ONNX

## Resumen

moonshine-base-ko-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-base-ko, que a su vez deriva de la familia Moonshine de Useful Sensors. El repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: empaqueta los grafos del modelo base en multiples precisiones (fp16, int16, q4, q4f16, q8f16 y varias variantes propietarias "Youni Dynamic") para que cualquier programa con ONNX Runtime pueda cargarlos directamente en Python, C++, C#, transformers.js o entornos web.

La relevancia de esta publicacion es practica: ofrece un abanico de cuantizaciones que van desde 285 MB en fp16 hasta 85 MB en yd-q4sf16, con fidelidad declarada respecto al grafo float32 de referencia medida por similitud coseno. Esto permite desplegar ASR en GPU de consumo, CPU, NPU y WebGPU con un solo repositorio y sin depender de frameworks especificos.

El modelo es de tipo encoder-decoder para transcripcion de audio a texto, orientado al idioma coreano (sufijo `-ko`), con un tamano de repositorio de 1,6 GB que incluye todos los grafos y sus pesos externos. La informacion disponible no detalla el numero de parametros ni la longitud de contexto de audio, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder-decoder para ASR (familia Moonshine), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | coreano (sufijo `-ko` del modelo base); no se detalla lista adicional |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-base-ko) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base UsefulSensors/moonshine-base-ko pertenece a la familia Moonshine, disenada para transcripcion de voz con una arquitectura encoder-decoder compacta orientada a eficiencia en inferencia. Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o ajuste por preferencias; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio es el proceso de exportacion y cuantizacion a ONNX. Cada componente del modelo se publica como un grafo independiente con el patron `onnx/{componente}_{precision}.onnx`, acompanado de sus pesos externos. Las variantes "Youni Dynamic" aplican cuantizacion de precision mixta con medias de 4,5 a 9,0 bits y calculo en float16, y el autor declara haber eliminado las variantes que perdian calidad en lugar de listarlas. El grafo float32 se usa como referencia de fidelidad pero no se publica.

## Capacidades

- Transcripcion de audio a texto en coreano mediante un modelo encoder-decoder de ASR.
- Ejecucion en multiples backends a traves de ONNX Runtime: Python, C++, C#, transformers.js y entornos web.
- Despliegue en GPU, CPU, NPU y WebGPU segun la precision elegida.
- Precision mixta configurable: desde fp16 de alta fidelidad hasta variantes de ~4,5 bits para entornos con memoria limitada.
- Fidelidad verificable: el autor reporta similitud coseno de cada precision respecto al grafo float32 sobre entradas reales.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en coreano: el modelo convierte audio en texto y, al estar en ONNX, puede integrarse en una aplicacion de escritorio con ONNX Runtime en C# o Python sin dependencias de frameworks de deep learning pesados.
- Subtitulado en tiempo real en navegador: las variantes q4f16 (161 MB) y yd-q4mf16 (91 MB) estan pensadas para WebGPU y wasm, lo que permite ejecutar la transcripcion en el cliente sin enviar audio a un servidor.
- Procesamiento por lotes en servidores sin GPU: las variantes q4 (258 MB) y las Youni Dynamic con soporte CPU permiten transcribir archivos de audio en maquinas solo con CPU usando ONNX Runtime.
- Despliegue en dispositivos edge o NPU: la variante int16 (115 MB, A16W8) esta orientada a NPU, adecuada para integrar transcripcion en hardware embebido o movil con acelerador dedicado.
- Pipelines de accesibilidad: integrar la transcripcion en herramientas de subtitulado o lectura de voz para usuarios con discapacidad auditiva, eligiendo la precision segun el presupuesto de memoria del dispositivo.
- Prototipado rapido de productos de voz: al publicarse todas las precisiones en un unico repositorio, un equipo puede comparar latencia y calidad entre variantes sin reexportar el modelo, y elegir la que mejor encaje en su infraestructura.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (WER sobre datasets de referencia, MMLU, etc.). Solo incluye una tabla de fidelidad de cada precision respecto al grafo float32, medida por similitud coseno sobre entradas reales, con el hardware de medida indicado (una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo CPU):

| Precision | Tamano | Fidelidad a float32 |
|---|---|---|
| fp16 | 285 MB | 1.000 |
| int16 | 115 MB | 1.000 |
| q4 | 258 MB | 0.919 |
| q4f16 | 161 MB | 0.954 |
| q8f16 | 223 MB | 1.000 |
| yd-q4mf16 | 91 MB | 0.981 |
| yd-q4sf16 | 85 MB | 0.979 |
| yd-q4xf16 | 98 MB | 0.984 |
| yd-q8mf16 | 145 MB | 1.000 |
| yd-q8xf16 | 154 MB | 1.000 |

No se han publicado resultados de benchmarks de calidad ASR (WER) ni de velocidad o VRAM en la informacion disponible; la model card deja esas columnas vacias.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los tamanos de grafo van de 85 MB (yd-q4sf16) a 285 MB (fp16), mas los pesos externos, por lo que el consumo real de memoria es bajo para cualquier GPU moderna.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti de 12 GB; las variantes fp16, q4f16, q8f16 y Youni Dynamic con calculo float16 estan pensadas para GPU y WebGPU.
- Cabe en GPU de consumo: si, todas las precisiones caben holgadamente en GPU de consumo; las variantes CPU (q4) y las Youni Dynamic con soporte CPU y wasm estan disenadas para entornos sin GPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y wasm; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; la model card deja las columnas de velocidad y VRAM vacias.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (WER, latencia) del modelo base ni de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo base pertenece a la familia Moonshine de Useful Sensors, orientada a ASR eficiente, y este repositorio se distingue por su empaquetado multi-precision en ONNX. Cualquier comparacion con Whisper u otros sistemas ASR requeriria datos de benchmarks que no se han publicado aqui.

## Limitaciones y advertencias

- El modelo esta especializado en coreano; no se documenta soporte multilingue adicional.
- No hay datos publicados de WER ni de calidad de transcripcion sobre datasets de referencia, solo fidelidad respecto al grafo float32.
- Las variantes de cuantizacion agresiva (q4 con fidelidad 0.919, yd-q4sf16 con 0.979) pueden degradar la calidad de transcripcion en audio dificil; conviene validar con datos propios antes de produccion.
- La licencia es "other" (base-model-licence heredada del modelo base); es imprescindible revisar los terminos de UsefulSensors/moonshine-base-ko antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- No se publica el grafo float32 de referencia, solo las precisiones derivadas, lo que limita la reproducibilidad exacta de las mediciones de fidelidad.
- El modelo no ofrece tool calling, agentes ni razonamiento multi-paso; es exclusivamente un sistema ASR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ko-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ko
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ko
