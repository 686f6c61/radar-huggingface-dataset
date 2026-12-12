# Younicorn/moonshine-tiny-uk-ONNX

## Resumen

Moonshine-tiny-uk-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico de voz (ASR) UsefulSensors/moonshine-tiny-uk, que a su vez deriva de la familia Moonshine de Useful Sensors. El repositorio lo publica el usuario Younicorn y su aportacion principal no es un modelo nuevo, sino un conjunto de grafos ONNX precompilados en once precisiones distintas (desde fp16 hasta cuantizaciones dinamicas propias de 4 y 8 bits) que cualquier runtime compatible con ONNX Runtime puede cargar directamente.

El modelo resuelve transcripcion de voz a texto en ucraniano (la variante "uk" del nombre base), con un tamano muy reducido orientado a inferencia en el borde: telefonos, navegadores mediante WebGPU o wasm, y NPUs. La relevancia actual esta en la portabilidad: al publicar cada componente como grafo ONNX con pesos externos, el modelo se puede desplegar en Python, C++, C# o transformers.js sin depender del ecosistema PyTorch.

La informacion disponible no detalla la arquitectura interna ni el numero de parametros del modelo original; lo que si se documenta con rigor es el catalogo de precisiones, sus tamanos, donde se ejecutan y la fidelidad de cada una respecto al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine de Useful Sensors; grafos ONNX por componente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | ucraniano (derivado del modelo base moonshine-tiny-uk) |
| Licencia | other (licencia del modelo base UsefulSensors/moonshine-tiny-uk) |
| Formato de pesos | ONNX con pesos externos (*.onnx_data); un grafo por componente y precision |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el volumen de datos de entrenamiento ni el proceso de alineacion del modelo base. Lo que documenta este repositorio es el proceso de conversion: se parte de grafos float32 de referencia (no publicados) y a partir de ellos se generan las distintas precisiones, cada una como un grafo ONNX independiente por componente, con los pesos almacenados en ficheros externos `.onnx_data` junto al grafo.

La innovacion tecnica del repositorio es la familia de cuantizaciones "Youni Dynamic" (prefijos `yd-`), que asignan un numero medio de bits variable por tensor (entre 4,5 y 9,0 bits medios) manteniendo el computo en float16. El autor reporta la fidelidad de cada variante como similitud coseno de sus salidas frente a las del grafo float32 sobre entradas reales, y elimina del catalogo las variantes que perdian calidad. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU.

## Capacidades

- Reconocimiento automatico de voz (ASR) en ucraniano: transcripcion de audio a texto.
- Ejecucion portable mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Despliegue en GPU (CUDA, WebGPU), CPU, wasm y NPU segun la precision elegida.
- Variantes de muy bajo peso (desde 72 MB en int16 y 74 MB en yd-q4sf16) aptas para entornos con memoria limitada.
- No consta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo especializado en una unica tarea.

## Casos de uso

- Subtitulado en tiempo real en ucraniano: con grafos de 74-98 MB ejecutables en WebGPU o wasm, se puede integrar la transcripcion directamente en el navegador sin enviar audio a un servidor, lo que reduce latencia y preserva la privacidad.
- Transcripcion en dispositivos moviles o embebidos: las variantes q4 (166 MB) y yd-q4sf16 (74 MB) caben en memoria de telefonos y placas de bajo consumo, permitiendo dictado offline.
- Accesibilidad en aplicaciones de escritorio: integracion via C++ o C# con ONNX Runtime para generar subtitulos en reuniones o videollamadas sin dependencia de servicios en la nube.
- Procesado por lotes de archivos de audio en servidores CPU: la precision q8 (97 MB, int8 dinamico) permite transcribir grandes volumenes de grabaciones en maquinas sin GPU.
- Investigacion en ASR de bajo recurso: el catalogo de precisiones con fidelidad medida frente a float32 sirve para estudiar el impacto de la cuantizacion en la tasa de error de palabras (WER) de un modelo pequeno de ucraniano.
- Prototipado rapido multiplataforma: al publicar todos los grafos en un unico repositorio, un equipo puede comparar precisiones y backends (CUDA, WebGPU, wasm, NPU) sin reconvertir el modelo.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de la tarea (WER) en la informacion disponible; solo reporta la fidelidad de cada precision respecto al grafo float32 (similitud coseno, 1 = identico) y el tamano de cada variante. No se han publicado resultados de benchmarks en la informacion disponible.

| Precision | Tamano | Ejecucion | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 189 MB | GPU, WebGPU | 1.000 |
| int16 | 72 MB | NPU | 1.000 |
| q4 | 166 MB | CPU | 0.953 |
| q4f16 | 98 MB | GPU, WebGPU | 0.973 |
| q8 | 97 MB | CPU | 0.867 |
| q8f16 | 130 MB | GPU, wasm | 1.000 |
| yd-q4mf16 | 78 MB | GPU, CPU, wasm | 0.983 |
| yd-q4sf16 | 74 MB | GPU, CPU, wasm | 0.978 |
| yd-q4xf16 | 82 MB | GPU, CPU, wasm | 0.987 |
| yd-q8mf16 | 112 MB | GPU, CPU, wasm | 1.000 |
| yd-q8xf16 | 117 MB | GPU, CPU, wasm | 1.000 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de orden de magnitud, el mayor grafo es de 189 MB (fp16) y el menor de 72 MB (int16); el repositorio completo ocupa 1,2 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA o WebGPU; el autor midio en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29.
- Cabe en GPU de consumo: si, con amplio margen; incluso las variantes fp16 y q4f16 son aptas para GPUs de gama baja y para WebGPU en el navegador.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; backends CUDA, WebGPU, wasm y NPU segun la precision.
- Latencia y throughput: no disponibles; el autor no publica cifras de velocidad en esta model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparacion cuantitativa fiable con alternativas. La comparacion se limita a lo documentado en el repositorio.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-uk-ONNX | no disponible | no disponible | ONNX (11 precisiones) | other (base) | Distribucion ONNX del modelo base |
| UsefulSensors/moonshine-tiny-uk | no disponible | no disponible | no disponible | other | Modelo base del que deriva |
| Otras alternativas ASR para ucraniano | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo especializado en ASR de ucraniano; no es un modelo de proposito general ni soporta otras tareas.
- La precision q8 presenta una fidelidad de solo 0.867 frente a float32, la mas baja del catalogo; para produccion conviene evaluar WER real antes de adoptarla.
- No se publican cifras de WER ni de velocidad, por lo que el rendimiento en la tarea debe validarse con un conjunto de evaluacion propio.
- La licencia es "other" y remite a la del modelo base UsefulSensors/moonshine-tiny-uk; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Los grafos float32 de referencia no se publican, de modo que no es posible reproducir la medicion de fidelidad a partir del repositorio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; en ASR se traducen tipicamente en sustituciones o invenciones de palabras en audio ruidoso o con acentos no vistos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-uk-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
