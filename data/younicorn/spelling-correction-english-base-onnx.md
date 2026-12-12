# Younicorn/spelling-correction-english-base-ONNX

## Resumen

`Younicorn/spelling-correction-english-base-ONNX` es una redistribución en formato ONNX del modelo `oliverguhr/spelling-correction-english-base`, un modelo seq2seq de tipo BART orientado a la corrección ortográfica y gramatical de texto en inglés. El autor de esta conversión es el usuario Younicorn, que publica en un único repositorio los grafos ONNX del modelo original en cinco precisiones distintas (fp16, fp8, int16, mxfp4 y q8), junto con los pesos externos correspondientes. El objetivo es facilitar el despliegue del modelo fuera del ecosistema PyTorch, mediante ONNX Runtime en Python, C++, C# o transformers.js.

El modelo base es un BART encoder-decoder de tamano base, entrenado por Oliver Guhr para la tarea de corrección de texto: recibe una frase con errores ortográficos o gramaticales y devuelve la versión corregida. No es un modelo generativo de propósito general ni un asistente conversacional, sino un corrector especializado, y esta conversión ONNX mantiene esa misma función.

La relevancia de esta ficha radica en que ofrece una vía práctica de desplegar un corrector ortografico en producción con requisitos de hardware modestos: la variante q8 ocupa 482 MB y corre en CPU, mientras que la fp16 requiere unos 6,8 GB de VRAM en GPU y alcanza 101,2 items/s en una RTX 4070 Ti. El repositorio ocupa 3,0 GB en total y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (4-bit floats, bloques de 32), q8 (int8 dinamico) |
| Idiomas soportados | ingles (el modelo base esta orientado a correccion en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `oliverguhr/spelling-correction-english-base`, un BART de tamano base con arquitectura transformer encoder-decoder. La tarea es de secuencia a secuencia: el encoder procesa la frase con errores y el decoder genera la corrección token a token. Esta conversión no modifica la arquitectura, solo exporta los grafos a ONNX y aplica distintas estrategias de cuantizacion.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card de esta conversión solo documenta el proceso de exportación y las métricas de fidelidad y calidad de cada precisión. Las variantes que perdieron calidad respecto al grafo float32 de referencia fueron descartadas y no se publican; los grafos float32 originales no están incluidos en el repositorio.

## Capacidades

- Corrección ortográfica de texto en inglés: detecta y corrige errores de escritura palabra a palabra.
- Corrección gramatical: ajusta concordancia, tiempos verbales y estructura de la frase.
- Reescritura de frases completas manteniendo el significado original.
- Inferencia en múltiples entornos gracias al formato ONNX: Python, C++, C#, WebGPU y transformers.js.
- Ejecución en CPU (q8) o GPU (fp16, fp8, mxfp4) según la precisión elegida.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe: no disponible; el modelo base está orientado al inglés.

## Casos de uso

- Corrección de textos en editores y procesadores de texto: el modelo puede integrarse como servicio ONNX Runtime en el backend de un editor para corregir ortografía y gramática en tiempo real, con la variante q8 en CPU para evitar dependencia de GPU.
- Preprocesado de datos en pipelines de NLP: limpiar y normalizar textos de entrada (reseñas, formularios, correos) antes de pasarlos a otros modelos, reduciendo ruido ortográfico.
- Moderación de contenido y calidad de datos: detectar y corregir automáticamente errores en grandes volúmenes de texto generado por usuarios antes de almacenarlo o analizarlo.
- Herramientas de accesibilidad: corregir texto dictado por voz o escrito con teclados predictivos, mejorando la legibilidad de las transcripciones.
- Enriquecimiento de datasets de entrenamiento: pasar corpus con errores por el corrector para generar pares (texto con errores, texto corregido) que sirvan para entrenar otros modelos.
- Despliegue en dispositivos sin GPU: la variante q8 (482 MB) permite ejecutar el corrector en servidores CPU o entornos con recursos limitados, con ONNX Runtime como única dependencia.
- Integración en aplicaciones web mediante transformers.js: la variante fp16 puede ejecutarse en el navegador con WebGPU, ofreciendo corrección local sin enviar el texto a un servidor.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a la calidad de la tarea de corrección gramatical (dataset jfleg-en, métrica chrF, mayor es mejor) y a la fidelidad respecto al grafo float32 (similitud coseno, 1 = idéntico), medidas en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29.

| Precision | Tamano | Entorno | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 960 MB | GPU, WebGPU | chrF 89,04 % (jfleg-en) | 101,2 items/s | 6.775 MB |
| fp8 | 354 MB | CUDA, TensorRT | fidelidad a float32 0,998 | no disponible | no disponible |
| int16 | 703 MB | NPU | fidelidad a float32 1,000 | no disponible | no disponible |
| mxfp4 | 488 MB | TensorRT (GPU FP4), compiladores | chrF 89,04 % (jfleg-en) | no disponible | no disponible |
| q8 | 482 MB | CPU | chrF 89,04 % (jfleg-en) | no disponible | no disponible |

No se han publicado resultados de benchmarks del modelo base frente a otros correctores en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6.775 MB para fp16 (medido en RTX 4070 Ti); fp8, int16 y mxfp4 no tienen cifra de VRAM publicada, pero por tamano de pesos deberian ser inferiores a fp16; q8 esta pensado para CPU.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) para fp16 con 101,2 items/s; para fp8 y mxfp4 se requiere hardware con soporte FP8 o FP4 (TensorRT); para int16, NPU.
- Cabe en GPU de consumo: sí, fp16 ocupa unos 6,8 GB de VRAM, por lo que entra en tarjetas de 8 GB o más; q8 funciona en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js con WebGPU, TensorRT para fp8 y mxfp4.
- Latencia y throughput: 101,2 items/s en fp16 sobre RTX 4070 Ti; el resto de precisiones no tienen cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/spelling-correction-english-base-ONNX (este) | no disponible | no disponible | chrF 89,04 % en jfleg-en (fp16, mxfp4, q8) | MIT | ONNX en HF |
| oliverguhr/spelling-correction-english-base | no disponible | no disponible | no disponible | MIT | PyTorch en HF |
| Corrector ortografico basado en reglas (p. ej. LanguageTool) | no aplica | no aplica | no disponible | varía | software local o servicio |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en corrección de texto en inglés; no es un modelo generativo de propósito general ni un asistente.
- No hay información sobre sesgos del modelo base; al tratarse de un corrector, puede normalizar variantes dialectales o de estilo hacia una forma estándar.
- Riesgo de alucinación: al ser un seq2seq, puede reescribir frases más allá de la corrección puntual y alterar el significado original en casos ambiguos.
- Longitud de contexto no documentada; frases muy largas pueden truncarse o degradar la calidad.
- Idiomas: solo inglés; no se ha verificado soporte para otros idiomas.
- Licencia MIT, que permite uso comercial, pero se hereda del modelo base y conviene revisar las condiciones del autor original.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente las métricas de fidelidad sin el original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Las cifras de velocidad y VRAM solo están medidas para fp16; el resto de precisiones carecen de datos de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/spelling-correction-english-base-ONNX
- Modelo base: https://huggingface.co/oliverguhr/spelling-correction-english-base
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
