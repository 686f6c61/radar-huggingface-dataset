# rudrajadaun/HummingSpeech-18M-ONNX

## Resumen

HummingSpeech-18M-ONNX es la exportación cuantizada a ONNX Runtime de HummingSpeech-18M, un motor de síntesis de voz neuronal (text-to-speech) de 18 millones de parámetros desarrollado desde cero por el autor rudrajadaun. El modelo genera audio a 24 kHz con capacidad multi-hablante (más de 64 voces) y está pensado para inferencia en CPU y entornos de borde (edge AI), no en GPU de datacenter.

El repositorio ofrece dos variantes: FP16 (41,94 MB en dos ficheros ONNX) e INT8-Hybrid (23,31 MB), ambas con el mismo grafo dividido en `encoder` y `synth`. La relevancia práctica está en el rendimiento reportado por el autor: 23,5× tiempo real en CPU de 4 hilos con FP16 (RTF 0,0425) y 17,8× con INT8-Hybrid (RTF 0,0563), con una calidad subjetiva medida por UTMOS22 de 4,1109 y 4,0836 respectivamente sobre `test-clean`.

Se distribuye bajo licencia Apache 2.0, con idioma inglés exclusivamente, y está entrenado sobre el corpus `mythicinfinity/libritts_r`. El tamaño del repo (0,1 GB) y la ausencia de dependencias de GPU lo hacen adecuado para prototipado rápido, aplicaciones offline y despliegue en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX dividido en encoder y sintetizador; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 18M (según el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica como texto-a-texto; el modelo es TTS. Longitud máxima de texto de entrada no disponible |
| Tipos de cuantizacion | FP16 e INT8-Hybrid (cuantización híbrida) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos ficheros por variante: `encoder` y `synth`); el modelo base también ofrece `model.safetensors` |

| Variante | Ficheros | Tamano total | RTF (CPU 4 hilos) | Velocidad | UTMOS22 en test-clean |
|---|---|---|---|---|---|
| FP16 ONNX | `onnx/encoder_fp16.onnx` + `onnx/synth_fp16.onnx` | 41,94 MB | 0,0425 | 23,5× RT | 4,1109 |
| INT8-Hybrid ONNX | `onnx/encoder_int8_hybrid.onnx` + `onnx/synth_int8_hybrid.onnx` | 23,31 MB | 0,0563 | 17,8× RT | 4,0836 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se indica si es un transformer, un modelo acústico con vocoder separado, flow matching u otra variante). Lo que sí se documenta es el empaquetado: la inferencia se divide en dos grafos ONNX, `encoder` (que previsiblemente transforma el texto de entrada en representaciones latentes) y `synth` (que sintetiza la forma de onda a 24 kHz), exportados en dos precisiones, FP16 e INT8-Hybrid. El autor describe el modelo base como un motor TTS neuronal multi-hablante entrenado "100% from scratch" (desde cero).

El entrenamiento utiliza el dataset `mythicinfinity/libritts_r`, una redistribución del corpus LibriTTS-R. No se especifican en la ficha el número de tokens, horas de audio, composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO (algo poco habitual en TTS, pero no confirmado). Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal. El rendimiento multi-hablante (64+ voces) sugiere un condicionamiento por identificador de hablante, pero el mecanismo no está descrito.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con audio de salida a 24 kHz.
- Multi-hablante: más de 64 voces disponibles según el autor.
- Inferencia en CPU de forma nativa mediante ONNX Runtime, con variantes FP16 e INT8-Hybrid.
- Ejecución en entornos de borde (edge AI) gracias al tamaño reducido (23–42 MB).
- Rendimiento en tiempo real con margen amplio: 23,5× RT (FP16) y 17,8× RT (INT8-Hybrid) en CPU de 4 hilos.
- No se documentan capacidades de clonación de voz, control de prosodia por etiquetas, emociones, tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente de síntesis.

## Casos de uso

- Lectura de contenido en aplicaciones móviles sin conexión: el modelo cabe en 23 MB con INT8 y corre a 17,8× tiempo real en CPU, por lo que permite leer noticias, artículos o mensajes de forma local sin enviar texto a un servidor y sin depender de conectividad.
- Asistentes de voz en dispositivos de borde: en un Raspberry Pi o en un dispositivo IoT con CPU de 4 hilos, el modelo puede sintetizar respuestas de un asistente a mayor velocidad que el tiempo real, con la variante FP16 o INT8 según el presupuesto de memoria.
- Accesibilidad: generación de voz para lectores de pantalla y aplicaciones de ayuda a personas con discapacidad visual, con 64+ voces para que el usuario elija el timbre preferido y sin coste de inferencia en la nube.
- Integración en pipelines de audio por lotes: procesar guiones o textos largos para generar locuciones de forma masiva en un servidor CPU, donde el RTF de 0,0425 reduce drásticamente el tiempo de generación respecto a modelos TTS más grandes.
- Prototipado de productos de voz: el tamaño de 24–42 MB permite empaquetar el modelo dentro de un contenedor Docker o de una aplicación de escritorio sin GPU, lo que acelera las pruebas de concepto de interfaces conversacionales.
- Sistemas de megafonía o avisos automatizados: generación local de avisos en inglés con varias voces para entornos industriales o de transporte donde no hay acceso cómodo a API externas y la latencia debe ser mínima.
- Evaluación comparativa de calidad TTS en investigación: al publicar UTMOS22 en `test-clean` y dos variantes de cuantización, sirve como referencia ligera para estudiar el impacto de INT8 en calidad subjetiva frente a FP16.

## Benchmarks y rendimiento

| Metrica | FP16 ONNX | INT8-Hybrid ONNX |
|---|---|---|
| UTMOS22 (test-clean) | 4,1109 | 4,0836 |
| RTF en CPU de 4 hilos | 0,0425 | 0,0563 |
| Velocidad relativa | 23,5× tiempo real | 17,8× tiempo real |
| Tamano total de ficheros | 41,94 MB | 23,31 MB |

No se han publicado resultados de benchmarks adicionales (MOS, WER, CER, comparativas frente a otros sistemas TTS) en la información disponible. Las métricas UTMOS22 corresponden al propio autor y no hay verificación independiente documentada.

## Requisitos de hardware

- Memoria: el modelo ocupa 23,31 MB (INT8-Hybrid) o 41,94 MB (FP16) en disco; la VRAM o RAM de trabajo en inferencia no está documentada, pero por el tamaño del modelo es previsible que se mantenga en decenas de megas.
- Inferencia en CPU: es el escenario principal y el único validado por el autor; se reporta 23,5× tiempo real (FP16) y 17,8× tiempo real (INT8-Hybrid) en una CPU de 4 hilos.
- GPU: no se documenta soporte ni pruebas en GPU; ONNX Runtime puede ejecutar los grafos en CUDA o DirectML, pero no hay datos de rendimiento.
- Cabe en cualquier equipo de consumo: el tamaño es inferior al de la mayoría de modelos de reconocimiento de voz, por lo que funciona en portátiles, móviles de gama media y placas como Raspberry Pi.
- Opciones de despliegue: ONNX Runtime (libería principal declarada) en Python, C++, C# o JavaScript; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo TTS de este tipo.
- Latencia y throughput: derivados del RTF reportado, la generación de 10 segundos de audio tardaría aproximadamente 0,42 s con FP16 y 0,56 s con INT8-Hybrid en CPU de 4 hilos. No hay mediciones de latencia de primer audio (time-to-first-audio) ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HummingSpeech-18M-ONNX (este) | 18M | No aplica; entrada de texto sin longitud máxima documentada | UTMOS22 4,11 (FP16) / 4,08 (INT8) en test-clean | Apache 2.0 | Hugging Face (ONNX CPU) |
| HummingSpeech-18M (base) | 18M | Igual que la versión ONNX | Métricas del autor en el repo base (no detalladas aquí) | Apache 2.0 | Hugging Face (safetensors) |
| Otros TTS ligeros (p. ej. Piper, Coqui VITS) | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone en la información proporcionada de datos verificables de otros modelos TTS ligeros para una comparación cuantitativa fiable. Las cifras de Piper, Coqui y similares deberían consultarse en sus respectivas fichas antes de usarlas como referencia.

## Limitaciones y advertencias

- Idioma único: solo inglés; el modelo no está entrenado ni evaluado para castellano ni para otros idiomas.
- Dataset de entrenamiento único: depende de `mythicinfinity/libritts_r`, derivado de audiolibros en inglés, lo que implica sesgos de dominio (locución leída, registro formal) y posible sesgo de hablantes y acentos presentes en LibriTTS-R.
- Calidad subjetiva medida con UTMOS22, un estimador automático; no hay MOS humano ni evaluación de inteligibilidad (WER/CER) publicada, por lo que la calidad percibida en producción puede diferir.
- Ausencia de información sobre arquitectura interna, mecanismo multi-hablante y límites de longitud de texto; esto impide anticipar el comportamiento con entradas largas o fuera de distribución.
- Sin datos de robustez frente a texto con abreviaturas, números, nombres propios o caracteres no ingleses.
- El autor reporta 64+ voces, pero no se documenta el identificador de hablante ni su correspondencia con el dataset; no hay garantía de que todas tengan la misma calidad.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de origen (`libritts_r`) puede imponer sus propias condiciones; conviene revisar la licencia de LibriTTS-R antes de un uso comercial a gran escala.
- Repositorio sin descargas ni "likes" en el momento de la consulta y creado en la misma fecha que la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- Las métricas de rendimiento y calidad proceden únicamente del autor y no están verificadas de forma independiente.
- El tamaño del repo (0,1 GB) incluye assets y documentación además de los ficheros ONNX; conviene comprobar el contenido exacto antes de empaquetar en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rudrajadaun/HummingSpeech-18M-ONNX
- Modelo base en Hugging Face: https://huggingface.co/rudrajadaun/HummingSpeech-18M
- Dataset de entrenamiento: https://huggingface.co/datasets/mythicinfinity/libritts_r
- No se han encontrado en la información disponible papers, blogs, repositorios de código, demos ni enlaces adicionales del autor.
