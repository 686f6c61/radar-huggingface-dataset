# odelpa/qwen3-8b-chem-v5

## Resumen

qwen3-8b-chem-v5 es un adaptador QLoRA de rango 16 sobre el modelo base Qwen/Qwen3-8B, desarrollado por Giovanni Del Papa (odelpa), investigador independiente. Su proposito es especializar un modelo de lenguaje generalista de 8.000 millones de parametros en tareas de quimica, manteniendo congelados los pesos originales e inyectando ~43,6 millones de parametros entrenables en todas las proyecciones de atencion y MLP del transformer.

El adaptador se entrena sobre 11.839 ejemplos de quimica con licencias permisivas (4,70 millones de tokens) durante una sola epoca, en una GPU de portatil de 12 GB (RTX 4080), en aproximadamente 2,15 horas. La evaluacion se realiza en 4-bit NF4, zero-shot y sin modo thinking, con puntuacion por probabilidad de letra y bootstrap pareado de 10.000 remuestreos.

La relevancia de esta ficha radica en su metodologia: el autor define una regla de aceptacion (gate) antes de ejecutar el test sellado y reporta tanto el resultado de desarrollo (que falla el gate) como el del test sellado (que lo pasa), lo que constituye un ejemplo de evaluacion pre-registrada poco habitual en adaptadores de dominio publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA/QLoRA |
| Parametros totales | ~8.000 M (base) + ~43,6 M entrenables (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_seq_length 2048) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento e inferencia evaluada; GGUF Q4_K_M para la version Ollama |
| Idiomas soportados | en, it |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M (merge para Ollama) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only. Los modulos adaptados son todas las proyecciones de atencion y MLP: q, k, v, o, gate, up y down. La configuracion LoRA es r=16, alpha=32 y dropout 0,05, con la actualizacion estandar W = W0 + (alpha/r)·BA. El entrenamiento usa QLoRA en 4-bit NF4, una epoca, 370 pasos, schedule coseno, learning rate 3e-5, warmup 0,05, longitud maxima de secuencia 2048, micro-batch 32 y semilla 3407.

El dataset consta de 11.839 ejemplos de quimica con licencias permisivas (4,70 millones de tokens), algunos derivados de Wikipedia bajo CC BY-SA 4.0. Se aplico un filtro de licencia y descontaminacion previo al entrenamiento. La particion es fija: 1.083 ejemplos de desarrollo y 2.529 de test sellado. La evaluacion emplea inferencia 4-bit NF4, zero-shot, sin modo thinking, puntuacion por probabilidad de letra e intervalos de confianza bootstrap pareados al 95% con 10.000 remuestreos (semilla 42). La regla de aceptacion exige que el limite inferior del IC agrupado sea no negativo y que ningun benchmark pierda mas de 1 punto ni tenga un IC enteramente por debajo de cero.

## Capacidades

- Generacion de texto y respuesta a preguntas de quimica en formato de eleccion multiple (MMLU chemistry, ChemBench, MMLU-Pro chemistry).
- Razonamiento visible mediante modo thinking del modelo base; puede desactivarse con `"think": false` en la API para replicar la configuracion de evaluacion.
- Soporte multilingue limitado a ingles e italiano segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion proporcionada.
- No se documenta vision, audio ni otras modalidades.
- El adaptador modifica el comportamiento del modelo base en el dominio de quimica; conserva las capacidades generales del Qwen3-8B subyacente, aunque no se reportan evaluaciones fuera de quimica.

## Casos de uso

- Resolucion de preguntas de quimica tipo examen: el adaptador mejora un 8,45 puntos en MMLU-Pro chemistry (de 29,13% a 37,58%), lo que lo hace util para entornos de practica y autoevaluacion academica donde se requiera razonamiento quimico de nivel avanzado.
- Asistencia en docencia de quimica: puede generar explicaciones y resolver cuestiones de eleccion multiple en ingles o italiano, con la ventaja de ejecutarse en hardware de consumo mediante la imagen Ollama Q4_K_M (~5 GB de disco, 8 GB de RAM/VRAM recomendados).
- Prototipado de tutores virtuales de quimica: al ser un adaptador PEFT de ~0,2 GB, se puede cargar sobre el base Qwen3-8B en entornos con recursos limitados y combinarse con otras capas de prompting.
- Evaluacion comparativa de metodos de fine-tuning: su protocolo pre-registrado con gate y test sellado lo convierte en referencia metodologica para investigadores que disenen experimentos de adaptacion de dominio.
- Despliegue en portatiles o estaciones de trabajo sin GPU de datacenter: el entrenamiento se completo en una RTX 4080 de 12 GB, y la inferencia cuantizada cabe en GPUs de consumo.
- Filtrado y clasificacion de contenido quimico: la puntuacion por probabilidad de letra usada en la evaluacion sugiere utilidad para tareas de scoring sobre opciones discretas en dominios cientificos.

## Benchmarks y rendimiento

Resultados del test sellado (n = 2.529, ejecutado una vez el 17 de noviembre de 2026) y del split de desarrollo (n = 1.083), base frente a adaptador, inferencia 4-bit NF4 zero-shot sin thinking:

| Split | Benchmark | n | Base | Adaptador | Diferencia [IC 95%] |
|---|---|---:|---:|---:|---|
| Test sellado | Agrupado | 2529 | 47,61% | 52,63% | +5,02 [+3,24, +6,76] PASS |
| Test sellado | MMLU chemistry | 233 | 63,95% | 67,81% | +3,86 [−0,43, +8,15] |
| Test sellado | ChemBench MCQ | 1503 | 54,82% | 58,22% | +3,39 [+1,13, +5,72] |
| Test sellado | MMLU-Pro chemistry | 793 | 29,13% | 37,58% | +8,45 [+5,17, +11,73] |
| Desarrollo | Agrupado | 1083 | 50,69% | 51,89% | +1,20 [−1,29, +3,79] FAIL |
| Desarrollo | MMLU chemistry | 100 | 64,00% | 63,00% | −1,00 [−6,00, +4,00] |
| Desarrollo | ChemBench MCQ | 644 | 60,09% | 58,70% | −1,40 [−4,97, +2,02] |
| Desarrollo | MMLU-Pro chemistry | 339 | 28,91% | 35,69% | +6,78 [+2,36, +11,21] |

En el test sellado se ganaron 328 items y se perdieron 201. La regla de aceptacion pre-especificada se cumple en el test sellado y falla en desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB de disco para la version GGUF Q4_K_M; se recomiendan al menos 8 GB de RAM o VRAM, con degradacion a CPU si hay menos.
- GPU recomendadas: RTX 4080 (12 GB) fue suficiente para el entrenamiento QLoRA; para inferencia cuantizada basta una GPU de consumo con 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (imagen `ollamagdp/qwen3-8b-chem-v5` con merge Q4_K_M), PEFT/Transformers con el adaptador crudo sobre Qwen/Qwen3-8B. No se documentan vLLM, llama.cpp ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores de quimica en la informacion disponible. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-8b-chem-v5 (adaptador) | ~8.000 M + 43,6 M | no disponible | Apache-2.0 | Hugging Face, Ollama |
| Qwen/Qwen3-8B (base) | ~8.000 M | no disponible | Apache-2.0 | Hugging Face |
| Otros adaptadores de quimica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El split de desarrollo falla la regla de aceptacion (agrupado +1,20 puntos con IC que cruza cero; ChemBench −1,40), lo que indica variabilidad en el rendimiento segun la particion.
- Algunos ejemplos de entrenamiento derivan de Wikipedia bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion si el modelo reproduce contenido derivado.
- La evaluacion se realizo en 4-bit NF4 sobre el adaptador sin fusionar; la version GGUF Q4_K_M de Ollama es una aproximacion del objeto evaluado, no el mismo objeto.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Soporte de idiomas limitado a ingles e italiano; no se garantiza calidad en castellano.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo puede generar razonamiento visible (thinking); para replicar la configuracion evaluada debe desactivarse con `"think": false`.

## Enlaces

- Hugging Face: https://huggingface.co/odelpa/qwen3-8b-chem-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ollama: https://ollama.com/ollamagdp/qwen3-8b-chem-v5
- Paper (DOI concepto): https://doi.org/10.5281/zenodo.24326181
- Paper (version v1.1): https://zenodo.org/records/24326339
- Licencia CC BY 4.0 del articulo: https://creativecommons.org/licenses/by/4.0/
