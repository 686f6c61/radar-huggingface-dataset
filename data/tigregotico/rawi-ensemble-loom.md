# TigreGotico/rawi-ensemble-loom

## Resumen

rawi-ensemble-loom es un paquete GGUF que empaqueta el ensemble de diacritización del árabe formado por los modelos rawi-v2 y rawi-v3, ambos desarrollados por TigreGotico. El artefacto no es un transformer generativo al uso, sino un contenedor de inferencia para el motor loom: incluye 16 grafos (las dos redes BiLSTM del ensemble y sus componentes) más un driver en Lua que aplica la compuerta de ensemble. El modelo resuelve una tarea concreta y bien delimitada: restaurar las marcas diacríticas (harakat) sobre texto árabe no vocalizado.

Con 4.864.150 parámetros totales y un tamaño de repositorio de 0,1 GB, es un modelo muy pequeño y especializado, pensado para ejecutarse en CPU. Se distribuye en dos variantes de precisión, F16 y F32, con paridad verificada frente a la salida ONNX en fp32. La relevancia actual reside en que demuestra el formato loom GGUF como vía de despliegue de redes recurrentes bidireccionales fuera del ecosistema habitual de llama.cpp, con latencias de decenas de milisegundos por frase en hardware de consumo.

La licencia Apache 2.0 y el soporte exclusivo del idioma árabe lo sitúan como una pieza de preprocesado lingüístico para pipelines de TTS, búsqueda o enseñanza del árabe, más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 2 redes BiLSTM (rawi-v2 + rawi-v3) con compuerta de ensemble, empaquetadas como 16 grafos en un GGUF loom |
| Parametros totales | 4.864.150 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias completas por frase; sin límite declarado) |
| Tipos de cuantizacion | F16 y F32 (sin cuantización de bloque tipo Q4/Q8) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes `rawi_ensemble.f16.gguf` y `rawi_ensemble.f32.gguf`); checkpoints originales en `.pth` en el Hub |

## Arquitectura y entrenamiento

Cada red del ensemble sigue una estructura BiLSTM: una capa de embedding, dos capas BiLSTM (cada una compuesta por una proyección de entrada y una celda por dirección) y una cabeza de salida que produce 75 logits por token, correspondientes a las posibles combinaciones de diacríticos. El driver en Lua combina las salidas de ambas redes mediante una compuerta de ensemble y devuelve `gated_logits` en disposición row-major con forma T × 75.

La innovación técnica destacable está en la implementación de la recurrencia: cada capa BiLSTM calcula la mitad de entrada (`W_ih x + b`) para toda la secuencia en un único producto matricial y después realiza un barrido paso a paso que solo añade `W_hh h` (referencias ADR-137 y ADR-144 del proyecto loom.cpp). Esto reduce el coste del bucle recurrente. El modelo base se entrenó presumiblemente sobre corpus árabe diacritizado, aunque la model card no detalla el número de tokens ni la composición del dataset, ni menciona RLHF o DPO (no aplicables a una tarea de etiquetado secuencial). La paridad se valida contra una salida ONNX en fp32 sobre 934 frases (24.477 caracteres).

## Capacidades

- Diacritización del árabe: asigna a cada carácter una distribución sobre 75 posibles etiquetas de diacríticos y devuelve los logits correspondientes.
- Procesamiento de secuencias completas por frase mediante recurrencia bidireccional, lo que aprovecha contexto a izquierda y derecha de cada carácter.
- Normalización de entrada definida: NFD, eliminación de símbolos (categoría So) y de marcas combinantes (categoría Mn), mapeo con `char_to_idx` del vocabulario de rawi-v2 y `<UNK>` para caracteres desconocidos.
- Ejecución en CPU con el runtime `loom-py-rt` 1.0.0 o superior.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre: es un modelo discriminativo de etiquetado.

## Casos de uso

- Preprocesado para síntesis de voz en árabe: la diacritización previa es necesaria para que un TTS pronuncie correctamente palabras ambiguas; el modelo procesa frases completas en decenas de milisegundos y encaja en un pipeline de baja latencia.
- Enseñanza del árabe y materiales didácticos: añadir vocalización automática a textos sin harakat para estudiantes, con la ventaja de que la salida es determinista y verificable frente a la referencia ONNX.
- Búsqueda y recuperación de información en árabe: normalizar y vocalizar índices para mejorar el emparejamiento entre consultas diacritizadas y documentos sin diacríticos.
- Corrección ortográfica y lingüística: detectar vocalizaciones improbables en textos parcialmente diacritizados y proponer la secuencia más probable según los logits.
- Etiquetado de corpus para entrenamiento: generar anotaciones de diacritización a escala sobre grandes volúmenes de texto árabe no vocalizado, con throughput alto en CPU.
- Despliegue en entornos sin GPU: al ser un modelo de 4,86 M de parámetros y 0,1 GB, puede ejecutarse en servidores modestos o dispositivos embebidos con el runtime loom, sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a esta tarea. La model card sí reporta métricas de paridad y velocidad:

| Metrica | F32 | F16 |
|---|---|---|
| Latencia mediana por frase (Ryzen 3 3250U, 1 hilo) | 23,3 ms | 31,8 ms |
| Barrido por paso sin proyección | 27,4 ms | 43,0 ms |
| Diferencias de argmax vs ONNX fp32 (sobre 24.477 caracteres) | 0 | 2 |
| Máxima diferencia absoluta vs ONNX fp32 | 1,3e-5 | 0,015 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 0,1 GB en disco y una fracción mínima en memoria (los pesos F32 rondan los 19,5 MB).
- GPU recomendadas: no aplica; el runtime documentado es CPU (`loom-py-rt`). Cualquier CPU x86 moderna es suficiente.
- Cabe en cualquier GPU de consumo y en la mayoría de sistemas embebidos, aunque no hay soporte GPU documentado.
- Opciones de despliegue: `loom-py-rt` 1.0.0 o superior (Python) y el binario de ejemplo `rawi_run` compilado contra loom.cpp; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 23,3 ms por frase en F32 y 31,8 ms en F16 sobre un AMD Ryzen 3 3250U con un solo hilo para el barrido.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| rawi-ensemble-loom | 4,86 M | Diacritización del arabe | no disponible | Apache 2.0 | GGUF loom |
| rawi-v2 (modelo base) | no disponible | Diacritización del arabe | no disponible | Apache 2.0 | `.pth` / ONNX |
| rawi-v3 (modelo base) | no disponible | Diacritización del arabe | no disponible | Apache 2.0 | `.pth` |
| CATT / Mishkal (referencias del dominio) | no disponible | Diacritización del arabe | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (árabe) y una sola tarea; no sirve para generación de texto ni para otros idiomas.
- La salida son logits (T × 75), no texto diacritizado: el consumidor debe aplicar argmax y reconstruir la secuencia, lo que añade complejidad de integración.
- La variante F16 introduce 2 discrepancias de argmax sobre 24.477 caracteres respecto a fp32; para aplicaciones sensibles a la exactitud conviene usar F32.
- Dependencia de un runtime poco extendido (`loom-py-rt`, loom.cpp) y de una rama no fusionada de loom-exporter (`feat/projected-bi-recurrent-call`) para reconstruir el GGUF, lo que aumenta el riesgo de mantenimiento.
- El preprocesado de entrada es estricto (NFD, eliminación de categorías So y Mn); un tratamiento distinto degrada los resultados sin aviso.
- No se documentan sesgos del corpus de entrenamiento ni tasas de error por tipo de palabra (por ejemplo, nombres propios o préstamos).
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TigreGotico/rawi-ensemble-loom
- Modelo base rawi-v2: https://huggingface.co/TigreGotico/rawi-v2
- Modelo base rawi-v3: https://huggingface.co/TigreGotico/rawi-v3
- Runtime loom-py-rt: https://pypi.org/project/loom-py-rt/
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Pull request de referencia (BiRecurrentCall): https://github.com/loom-ai-org/loom-exporter/pull/99
