# Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX

## Resumen

`Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX` es una colección de grafos ONNX cuantizados del modelo base `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, publicado por el usuario Younicorn. El modelo original es un XLM-RoBERTa afinado para una tarea de etiquetado de tokens (*token classification*) que combina dos subtareas: la **restauración de puntuación** (incluida la detección de final de frase) y el **truecasing** (recuperación de mayúsculas y minúsculas correctas a partir de texto en minúsculas o mal capitalizado).

El problema que resuelve es habitual en pipelines de ASR (*speech recognition*) y en normalización de texto: las transcripciones automáticas suelen carecer de puntuación y de capitalización. Este modelo permite reconstruir ambos elementos en 49 idiomas cubiertos por XLM-RoBERTa (entre ellos español, inglés, francés, alemán, árabe, chino, hindi, etc.), y la versión ONNX empaqueta seis precisiones distintas en un solo repositorio (fp16, q8f16, int16, q8, q4f16 y mxfp4) para ejecutarse directamente con ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.

Su relevancia práctica reside en la portabilidad y el tamaño: la variante `q8` ocupa 279 MB y la `q4f16` 434 MB, lo que permite desplegar el modelo en CPU, en navegador (WebGPU/WASM) o en dispositivos con poca memoria, sin renunciar a una fidelidad de salida superior al 0,99 en similitud coseno frente al grafo float32 de referencia. El repositorio completo pesa 3,3 GB (incluye todos los pesos externos `.onnx_data` de todas las precisiones) y acumula 196 descargas con 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) exportado a ONNX; tarea de token classification |
| Parametros totales | no disponible (modelo base de tamano no especificado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa admite normalmente 512 tokens, pero no se indica en la model card) |
| Tipos de cuantizacion | fp16, q8f16 (pesos int8 + computo fp16), int16 (A16W8), q8 (int8 dinamico), q4f16, mxfp4 (FP4 en bloques de 32, OCP Microscaling) |
| Idiomas soportados | 49 idiomas: af, am, ar, bg, bn, de, el, en, es, et, fa, fi, fr, gu, hi, hr, hu, id, is, it, ja, kk, kn, ko, ky, lt, lv, mk, ml, mr, nl, or, pa, pl, ps, pt, ro, ru, rw, so, sr, sw, ta, te, tr, uk, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`), una variante por precision en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es un XLM-RoBERTa (encoder Transformer multilingue basado en RoBERTa) afinado para etiquetado de tokens, con dos cabezas o tareas superpuestas: predicción de signos de puntuación y de fronteras de frase (`punctuation`, `sentence-boundary-detection`) y predicción de uso correcto de mayúsculas (`truecasing`). La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; dado que es un modelo de clasificación de tokens, esos métodos de alineación no resultan aplicables.

La aportación de esta variante es la **exportación a ONNX con cuantización sistemática**: el autor mantiene el grafo float32 como referencia (no publicado) y deriva de él seis precisiones. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. En `mxfp4`, los pesos se almacenan como floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); el rendimiento de esta variante solo es aprovechable en GPUs que computan FP4, ya que ONNX Runtime 1.29 no dispone de kernel FP4 en el equipo de pruebas.

## Capacidades

- Restauración de puntuación sobre texto sin signos: inserción de puntos, comas, signos de interrogación y exclamación.
- Detección de fronteras de frase (*sentence-boundary detection*) en texto continuo.
- Truecasing: recuperación de mayúsculas iniciales, nombres propios y siglas a partir de texto en minúsculas o mal capitalizado.
- Etiquetado de tokens (*token classification*) como pipeline principal.
- Cobertura multilingue en 49 idiomas, incluidos español, inglés, francés, alemán, portugués, italiano, árabe, chino, japonés, hindi, ruso y ucraniano.
- Inferencia en entornos heterogéneos: GPU (CUDA), CPU, NPU, WebGPU, WASM y WebNN.
- Compatibilidad con cualquier programa ONNX Runtime (Python, C++, C#, transformers.js) y con la librería `onnxruntime-web` 1.30 o posterior para WebGPU.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: el modelo es exclusivamente un clasificador de tokens.

## Casos de uso

- **Puntuación de transcripciones ASR**: tras un sistema de reconocimiento de voz que devuelve texto en minúsculas y sin puntuación, este modelo reconstruye frases y mayúsculas. La variante `q8` (279 MB) puede ejecutarse en CPU a 44,2 textos/s, lo que la hace adecuada para servidores sin GPU.
- **Enriquecimiento en el navegador**: la variante `q4f16` (434 MB) corre en WebGPU a 1772,8 textos/s y la `fp16` a 1877,8 textos/s (en una RTX 4070 Ti), lo que permite puntuar dictados o notas de usuario directamente en la interfaz del cliente sin enviar texto a servidor.
- **Detección de fronteras de frase para subtitulado**: a partir de un flujo continuo de ASR, el modelo marca dónde termina una frase, permitiendo segmentar subtítulos con una longitud y ritmo razonables antes de traducirlos.
- **Normalización de texto previa a pipelines de NLP**: corpus que llegan en minúsculas o sin puntuación (boletines, mensajes, transcripciones) se normalizan para alimentar después un modelo de traducción, resumen o extracción.
- **Preprocesado multilingue en un único modelo**: al cubrir 49 idiomas, se evita mantener un modelo distinto por idioma; el coste de almacenamiento es de 279–434 MB por variante.
- **Ejecución en dispositivos de borde sin GPU**: la variante `int16` (857 MB) apunta a NPU, CPU, WebNN y WASM; la `q8` (279 MB) funciona en CPU y WASM, adecuadas para portátiles o entornos servidor sin acelerador.
- **Corrección de capitalización en formularios y chats**: normalizar nombres, siglas y comienzos de frase en entradas de usuario antes de almacenarlas o compararlas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad (similitud coseno frente al grafo float32, 1 = idéntico) y de calidad *punct_f1* en los datasets FLEURS de inglés y francés, además de velocidad y memoria medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | punct_f1 (en) | punct_f1 (fr) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 556 MB | GPU, CPU, WebGPU, WASM | 83,26 % | 88,87 % | 1877,8 textos/s (GPU) | 837 MB |
| q8f16 | 476 MB | GPU, CPU, WebGPU, WASM | 83,33 % | 88,72 % | 1766,0 textos/s (GPU) | 731 MB |
| int16 | 857 MB | NPU, CPU, WebNN, WASM | 83,62 % | 88,83 % | no medido | no medido |
| q8 | 279 MB | CPU, WASM | 82,82 % | 87,77 % | 44,2 textos/s | 341 MB |
| q4f16 | 434 MB | GPU, CPU, WebGPU, WASM | 84,01 % | 86,34 % | 1772,8 textos/s (GPU) | 649 MB |
| mxfp4 | 431 MB | TensorRT, CPU | 82,83 % | 88,29 % | no medido (sin kernel FP4) | no medido |

No se han publicado resultados de benchmarks de tipos MMLU, HumanEval o GSM8K, ya que el modelo no es un modelo generativo y no aplica dichas evaluaciones.

## Requisitos de hardware

- **Memoria**: la variante `q8` requiere alrededor de 341 MB de proceso a carga ligera; `q4f16` unos 649 MB; `q8f16` unos 731 MB; `fp16` unos 837 MB. Estas cifras crecen con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- **GPU**: el autor ha medido en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; cualquier GPU con soporte CUDA y al menos ~1 GB libre puede ejecutar las variantes fp16/q8f16/q4f16. La variante `mxfp4` está pensada para GPUs que computan FP4 (TensorRT).
- **Cabe en GPU de consumo**: sí, las variantes `q4f16` y `q8f16` (434–476 MB) caben sobradamente en GPUs como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores.
- **CPU**: `q8` funciona en CPU sin acelerador a 44,2 textos/s en un i7-8700K; `int16` apunta a NPU, WebNN y CPU; `q8` y `q4f16` funcionan en WASM.
- **Navegador**: `q8f16`, `fp16` y `q4f16` corren por WebGPU con `onnxruntime-web` 1.30 o posterior (importar `onnxruntime-web/webgpu`); el import clásico `onnxruntime-web` usa un proveedor WebGPU antiguo en el que `q8f16` no carga y algunos grafos `fp16` producen salidas incorrectas. WASM funciona en ambos imports.
- **Latencia y throughput**: en GPU, 1766–1877 textos/s (fp16, q8f16, q4f16); en CPU con `q8`, 44,2 textos/s. No se han medido int16 ni mxfp4 por falta de hardware o kernel.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#, transformers.js) es la vía principal; cualquier framework compatible con ONNX (por ejemplo, TensorRT para `mxfp4`) puede cargar los grafos. No se mencionan vLLM, llama.cpp, Ollama ni TGI: son runtimes orientados a modelos generativos y no constan como soporte en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto | Licencia | Idiomas | Disponibilidad | Notas |
|---|---|---|---|---|---|---|---|
| Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX | ONNX cuantizado (token classification) | no disponible | no disponible | apache-2.0 | 49 | Repo ONNX con 6 precisiones, 3,3 GB totales | Variantes q8 (279 MB) y q4f16 (434 MB); soporte WebGPU/WASM |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase (modelo base) | XLM-RoBERTa original | no disponible | no disponible | apache-2.0 | 49 | Hugging Face | Mismo modelo sin cuantizar; grafo float32 no publicado en este repo |
| Otros modelos de puntuación en español/inglés (de propia elección del usuario) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | La model card no cita comparativas con otros sistemas |

## Limitaciones y advertencias

- **No es un modelo generativo**: solo predice etiquetas por token; no produce texto nuevo, no razona, no llama a herramientas y no soporta agentes.
- **Etiquetas think**: la model card no menciona etiquetas think ni ninguna modalidad de razonamiento.
- **Fidelidad y semántica**: las métricas *punct_f1* oscilan entre 82,82 % y 84,01 % en FLEURS-inglés y entre 86,34 % y 88,87 % en FLEURS-francés; hay margen de error. La fidelidad coseno frente a float32 se describe como superior a 0,99 para las variantes listadas, pero el autor no publica los valores de similitud exactos en la tabla.
- **No cubre todos los idiomas**: aunque son 49, no incluye lenguas ibéricas como catalán, gallego o euskera; el español sí está.
- **mxfp4 sin rendimiento medido**: ONNX Runtime 1.29 no tiene kernel FP4 en el hardware de pruebas; la calidad se midió decodificando los pesos a float16. Su velocidad y memoria reales solo se obtienen con GPUs que computan FP4.
- **WebGPU requiere `onnxruntime-web` 1.30+**: el import clásico provoca errores con `q8f16` y con algunos `fp16`.
- **Licencia**: apache-2.0, hereda la del modelo base; permite uso comercial sin restricciones adicionales documentadas en la model card.
- **Sesgos**: la model card no documenta sesgos; al ser un modelo de etiquetado, puede heredar sesgos del XLM-RoBERTa subyacente y del corpus de entrenamiento del autor original.
- **Contexto**: no se indica explícitamente la longitud máxima; si es la habitual de XLM-RoBERTa (512 tokens), textos más largos deberán dividirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX
- Modelo base original: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos más allá de los dos enlaces anteriores.
