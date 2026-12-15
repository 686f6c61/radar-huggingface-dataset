# Younicorn/opus-mt_tiny_fra-eng-ONNX

## Resumen

`Younicorn/opus-mt_tiny_fra-eng-ONNX` es una conversión a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt_tiny_fra-eng`, un modelo Marian de la familia OPUS-MT desarrollado por el grupo de investigación de la Universidad de Helsinki. El modelo original traduce de francés a inglés y esta versión lo empaqueta en múltiples precisiones (fp32, fp16, int16, int8, mxfp4, q4, q8) dentro de un mismo repositorio, con pesos externos en ficheros `*.onnx_data`.

La relevancia de esta ficha radica en que permite ejecutar traducción neuronal de francés a inglés en entornos muy limitados: el grafo cuantizado en q8 ocupa 34 MB y el fp16 68 MB, lo que habilita despliegue en CPU, WASM, WebGPU, NPU o TensorRT sin necesidad de GPU dedicada. El autor publica métricas de fidelidad (similitud coseno frente al grafo fp32 de referencia), velocidad y memoria medidas sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

El modelo base es un transformer encoder-decoder Marian de tamaño "tiny", licenciado bajo Apache 2.0, lo que facilita su integración en productos comerciales. El repositorio ocupa 1,6 GB en total, aunque cada precisión individual es mucho más pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8), mxfp4 (4-bit float, bloques de 32), q4 (4-bit weights, compute fp32), q8 (int8 dinamico) |
| Idiomas soportados | frances a ingles (par de traduccion del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt_tiny_fra-eng` pertenece a la familia OPUS-MT, basada en la arquitectura Marian (transformer encoder-decoder con atención estándar). La variante "tiny" reduce el número de capas y dimensiones respecto a las variantes estándar de OPUS-MT, lo que explica el reducido tamaño de los grafos (34 MB en q8, 68 MB en fp16). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicó RLHF o DPO.

La aportación de esta versión concreta es la conversión a ONNX con múltiples precisiones y la publicación de métricas de fidelidad frente al grafo fp32 de referencia. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Las métricas de fidelidad (similitud coseno con las salidas del fp32 sobre entradas reales) son: fp16 1.000, int16 1.000, int8 0.984, mxfp4 0.946, q4 0.951 y q8 0.995. El grafo fp32 se publica como referencia.

## Capacidades

- Traducción automática de francés a inglés.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, TensorRT y NPU.
- Selección de precisión según el entorno: fp16/fp32 para GPU y WebGPU; int8/q8 para CPU y WASM; mxfp4 para TensorRT y CPU; int16 para NPU y WebNN.
- Inferencia de bajo consumo: el grafo q8 ocupa 34 MB y el proceso completo 54 MB en carga ligera.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; se trata de un modelo de traducción especializado.

## Casos de uso

- Traducción de contenido web en el navegador: el grafo fp16 (68 MB) o q8 (34 MB) puede cargarse en WebGPU o WASM con transformers.js, permitiendo traducir texto francés a inglés en cliente sin enviar datos a un servidor.
- Traducción en dispositivos de borde (edge): la variante int16 (128 MB) o int8 (128 MB) está pensada para NPU y WebNN, adecuada para dispositivos con aceleradores de bajo consumo.
- Servicio de traducción en CPU de bajo coste: con q8 (54 MB de memoria de proceso y 121 runs/s medidos) se puede desplegar en un servidor sin GPU para volúmenes moderados de traducción de francés a inglés.
- Integración en pipelines de datos multilingües: al ser un grafo ONNX con pesos externos, se puede invocar desde Python con ONNX Runtime en procesos batch de normalización de corpus franceses a inglés.
- Aplicaciones de escritorio multiplataforma: la disponibilidad de grafos ONNX permite integrar la traducción en aplicaciones C++ o C# sin dependencias de frameworks de deep learning pesados.
- Prototipado de sistemas de traducción en tiempo real: la variante fp16 alcanza 81,6 runs/s en una RTX 4070 Ti, suficiente para traducción interactiva de mensajes o subtítulos en escenarios de baja latencia.
- Evaluación comparativa de cuantizaciones: el repositorio publica fidelidad y velocidad de cada precisión, lo que permite elegir el compromiso calidad/recursos en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traducción (BLEU, chrF, etc.) en la información disponible. El autor sí publica métricas de fidelidad frente al grafo fp32, velocidad y memoria:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | 1.000 | 81,6 runs/s (GPU) | 329 MB |
| fp32 | 135 MB | GPU, CPU, WebGPU, WASM | referencia | 78,3 runs/s (GPU) | 393 MB |
| int16 | 128 MB | NPU, CPU, WebNN, WASM | 1.000 | no medido | no medido |
| int8 | 128 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.984 | 79,2 runs/s | 136 MB |
| mxfp4 | 43 MB | TensorRT, CPU | 0.946 | no medido | no medido |
| q4 | 76 MB | CPU, WASM | 0.951 | 73,7 runs/s | 94 MB |
| q8 | 34 MB | CPU, WASM | 0.995 | 121,0 runs/s | 54 MB |

Mediciones realizadas por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Un "run" corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria refleja el proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica VRAM específica; la memoria de proceso medida en carga ligera es de 54 MB (q8), 94 MB (q4), 136 MB (int8), 329 MB (fp16) y 393 MB (fp32).
- GPU recomendadas: el autor midió sobre RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU, pero el tamaño reducido permite ejecutar en cualquier GPU consumer con soporte CUDA o WebGPU.
- Cabe en GPU consumer: sí, con amplio margen; el grafo fp32 (135 MB) y el fp16 (68 MB) caben en cualquier GPU con 1 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT y NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 81,6 runs/s en fp16 (GPU), 78,3 runs/s en fp32 (GPU), 79,2 runs/s en int8, 73,7 runs/s en q4 y 121,0 runs/s en q8. No se midieron int16 ni mxfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_fra-eng-ONNX | no disponible (variante tiny de OPUS-MT) | no disponible | fidelidad 0.946-1.000 vs fp32; 73,7-121 runs/s | Apache 2.0 | Hugging Face, ONNX |
| Helsinki-NLP/opus-mt_tiny_fra-eng | no disponible (variante tiny) | no disponible | no disponible | Apache 2.0 | Hugging Face (formato original) |
| Otras variantes OPUS-MT fra-eng (p. ej. opus-mt-fr-en) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a otras variantes de la familia OPUS-MT; no se dispone de datos de benchmarks de traducción para comparar con alternativas como NLLB o M2M-100.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traducción francés a inglés; no es un modelo generativo de propósito general.
- No se han publicado métricas de calidad de traducción (BLEU, chrF) en la información disponible; la fidelidad publicada mide únicamente la proximidad al grafo fp32, no la calidad lingüística.
- La cuantización mxfp4 (fidelidad 0.946) y q4 (0.951) introducen una degradación medible frente al fp32; para producción con requisitos de calidad conviene usar fp16, int16, int8 o q8.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque al ser un modelo de traducción neuronal puede producir traducciones incorrectas en dominios especializados o textos ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Helsinki-NLP/opus-mt_tiny_fra-eng`.
- El repositorio ocupa 1,6 GB en total; descargar todas las precisiones puede ser innecesario si solo se necesita una.
- No se dispone de información sobre la longitud máxima de secuencia soportada ni sobre el comportamiento con textos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_fra-eng-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_fra-eng
