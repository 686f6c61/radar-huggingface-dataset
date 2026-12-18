# showf/hebnikud-v8

## Resumen

HebNikud v8 es un modelo de grafema a fonema (G2P) para hebreo que convierte texto hebreo sin vocalizar (sin nikud) en fonemas IPA con acentuación, pensado para alimentar sistemas de texto a voz (TTS) y pipelines de procesamiento de lenguaje natural en hebreo. Lo publica el usuario showf bajo licencia Apache-2.0 y se distribuye exclusivamente en formato ONNX, con variantes FP16 e INT8.

El modelo es un reemplazo directo de `notmax123/RenikudPlus`: mantiene la misma firma de cuatro entradas ONNX, incluyendo los campos `speaker` y `target_speaker`, y está construido sobre `notmax123/RenikudPlus` y `dicta-il/dictabert-large-char`. Su relevancia radica en que cubre una tarea muy específica y poco servida —la vocalización y fonemización del hebreo moderno, incluido argot, textos rabínicos y voces interactivas— con artefactos ligeros (612 MB en FP16 y 310 MB en INT8) que se ejecutan en GPU CUDA o CPU.

El repositorio ocupa 0,9 GB e incluye los pesos ONNX y un wrapper Python autocontenido (`renikud_onnx.py`) que depende solo de `onnxruntime` y `numpy`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `notmax123/RenikudPlus` y `dicta-il/dictabert-large-char`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 y INT8 (cuantizacion dinamica) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`hebnikud-v8-fp16.onnx`, `hebnikud-v8-int8.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se indica únicamente que deriva de `notmax123/RenikudPlus` y de `dicta-il/dictabert-large-char`, y que expone una firma ONNX de cuatro entradas que incluye `speaker` y `target_speaker`, lo que sugiere un componente de condicionamiento por hablante orientado a TTS. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es de empaquetado y despliegue: dos artefactos ONNX listos para producción (FP16 para GPU CUDA, INT8 para CPU) más un wrapper de un solo archivo. El autor afirma que el modelo no usa datos privados de usuarios ni presenta fuga de benchmarks, y que es intercambiable con `notmax123/RenikudPlus` sin cambios en la interfaz de entrada.

## Capacidades

- Fonemización G2P de hebreo sin vocalizar a IPA con acentuación.
- Vocalización (nikud) y renikud de texto hebreo.
- Condicionamiento por hablante mediante las entradas `speaker` y `target_speaker`.
- Manejo de hebreo moderno, argot y registros específicos (textos de Torá, Halajá y voces interactivas según los benchmarks).
- Inferencia en GPU CUDA (FP16) y en CPU (INT8) con `onnxruntime`.
- Integración en pipelines de TTS y NLP mediante el wrapper `renikud_onnx.py`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento extendido.

## Casos de uso

- Síntesis de voz en hebreo (TTS): el modelo genera la secuencia de fonemas IPA acentuados que necesita un sintetizador para producir habla inteligible a partir de texto sin nikud, que es el formato habitual en el que se escribe el hebreo.
- Lectura automática de noticias y artículos: al procesar texto plano sin vocalizar, permite alimentar un lector de pantalla o un sistema de audio con pronunciación correcta, incluida la acentuación.
- Asistentes de voz y sistemas de respuesta por voz (IVR): la evaluación específica de IVR en los benchmarks indica que el modelo está pensado para este escenario, donde el texto de entrada llega sin marcas de vocalización.
- Accesibilidad para personas con discapacidad visual: conversión de documentos hebreos a audio mediante la cadena G2P más TTS, con el wrapper ONNX integrado en el pipeline.
- Procesamiento de textos rabínicos y litúrgicos: los benchmarks de Torá y Halajá muestran que el modelo cubre registros con vocabulario y pronunciación particulares que los sistemas genéricos suelen fallar.
- Normalización de texto para NLP: la salida con nikud y fonemas sirve como paso previo para tareas de análisis morfológico, búsqueda fonética o corrección de pronunciación.
- Servidor TTS autoalojado: el proyecto `showf68/hebvoice` combina HebNikud v8 con el modelo BlueV3 y 12 voces MIT, lo que permite desplegar un servicio completo de voz en hebreo sin dependencias propietarias.

## Benchmarks y rendimiento

Resultados publicados por el autor en cuatro conjuntos de evaluación retenidos:

| Modelo | MILIM-Bench (1.653) ↑ | MILIM slang ↑ | gt.tsv PER ↓ | gt.tsv WER ↓ | gt.tsv Exact ↑ | Torah / Halakha / IVR WER ↓ | Ear Traps (48) WER ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `thewh1teagle/renikud` | 58,0 % | 55,0 % | 2,93 % | 13,67 % | 24,4 % | 22,49 % | 17,70 % |
| `notmax123/RenikudPlus` | 70,9 % | 73,5 % | 2,14 % | 10,20 % | 30,0 % | 18,16 % | 12,92 % |
| `showf/hebnikud-v8` | 71,8 % | 74,8 % | 2,13 % | 10,05 % | 31,2 % | 15,48 % | 8,85 % |

Las mejoras frente a `notmax123/RenikudPlus` son de 0,9 puntos en MILIM-Bench, 1,3 puntos en MILIM slang, 0,15 puntos de WER en `gt.tsv`, 1,2 puntos en Exact y reducciones de WER de 2,68 puntos en Torá/Halajá/IVR y 4,07 puntos en Ear Traps. No se han publicado datos de latencia o throughput más allá de la estimación de 8-11 ms por frase en GPU con FP16.

## Requisitos de hardware

- VRAM estimada: el artefacto FP16 ocupa unos 612 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más de VRAM; el artefacto INT8 ocupa unos 310 MB y está pensado para CPU.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para la variante FP16; el autor reporta 8-11 ms por frase en GPU CUDA sin especificar el modelo de tarjeta.
- GPU de consumo: sí, cabe en tarjetas de gama media y baja (por ejemplo, series RTX 30/40 de 8 GB o menos) e incluso en GPUs integradas con más de 1 GB de memoria disponible.
- Despliegue: `onnxruntime` con el wrapper `renikud_onnx.py`; el proyecto `showf68/hebvoice` ofrece un servidor TTS completo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: aproximadamente 8-11 ms por frase en GPU CUDA con FP16 según el autor; no se publican cifras para CPU con INT8.

## Comparativa con modelos similares

| Modelo | Tarea | Licencia | Formato | Rendimiento (MILIM-Bench) | Disponibilidad |
|---|---|---|---|---|---|
| `showf/hebnikud-v8` | G2P / nikud hebreo | Apache-2.0 | ONNX FP16 e INT8 | 71,8 % | Hugging Face |
| `notmax123/RenikudPlus` | G2P / nikud hebreo | Apache-2.0 | no disponible | 70,9 % | Hugging Face |
| `thewh1teagle/renikud` | G2P / nikud hebreo | no disponible | no disponible | 58,0 % | Hugging Face |

HebNikud v8 supera a los dos modelos comparables en todas las métricas publicadas y mantiene compatibilidad de interfaz con `notmax123/RenikudPlus`. La ventaja más marcada se da en Torá/Halajá/IVR (15,48 % de WER frente a 18,16 %) y en Ear Traps (8,85 % frente a 12,92 %).

## Limitaciones y advertencias

- Solo cubre hebreo; no hay soporte multilingüe documentado.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar la cobertura de dialectos o registros.
- Riesgo de alucinación en vocalización: como todo modelo G2P, puede asignar nikud o fonemas incorrectos en palabras ambiguas, nombres propios y neologismos; los WER de 10 % en `gt.tsv` indican que persisten errores.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de `notmax123/RenikudPlus` y `dicta-il/dictabert-large-char`; conviene verificar las condiciones de los modelos base antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- No se documentan límites de longitud de entrada ni comportamiento con textos muy largos.
- La arquitectura y el número de parámetros no están publicados, lo que limita el análisis técnico y la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/showf/hebnikud-v8
- Modelo base: https://huggingface.co/notmax123/RenikudPlus
- Servidor TTS en GitHub: https://github.com/showf68/hebvoice
- Demo en Google Colab: https://colab.research.google.com/github/showf68/hebvoice/blob/main/colab/HebVoice_demo.ipynb
- Portal de modelos de IA en hebreo: https://showf68.github.io/hebstt/
- Modelo de referencia `thewh1teagle/renikud`: no disponible como enlace en la información proporcionada
- Modelo base `dicta-il/dictabert-large-char`: no disponible como enlace en la información proporcionada
