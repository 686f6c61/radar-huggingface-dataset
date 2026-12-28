# samartho4/conewise-mib-circuits

## Resumen
`conewise-mib-circuits` es un conjunto de circuitos mecanísticos (subgrafos de conexiones internas) extraídos de GPT-2 small y Qwen2.5-0.5B para el track de circuitos del Mechanistic Interpretability Benchmark (MIB), en su variante a nivel de arista. Lo publica el usuario samartho4 bajo el paraguas de la librería `conewise`, una herramienta en Python para experimentos de interpretabilidad que no requiere GPU.

El repositorio no contiene pesos de un modelo generativo, sino artefactos de interpretabilidad: para cada combinación de modelo y tarea (IOI en GPT-2 small, IOI en Qwen2.5-0.5B y opción múltiple en Qwen2.5-0.5B) se ofrecen nueve circuitos con límites de tamaño que van del 0,1% al 50% de todas las conexiones. Existen dos familias: `circuits/abs-True`, optimizada para la métrica CMD (fidelidad prompt a prompt respecto al modelo completo), y `circuits/abs-False`, optimizada para CPR (fuerza de la tarea, con amplificación de hasta 12 veces sobre el modelo original).

Su relevancia radica en que proporciona circuitos reproducibles y evaluados con intervalos bootstrap del 95% sobre el split público del benchmark, además del código de búsqueda y de generación de prompts, lo que facilita replicar y comparar métodos de descubrimiento de circuitos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo generativo; son grafos de circuitos (subconjuntos de conexiones) sobre GPT-2 small y Qwen2.5-0.5B |
| Parámetros totales | No disponible (los modelos base son GPT-2 small, ~124M, y Qwen2.5-0.5B, ~0.5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica; artefactos de análisis, no pesos cuantizables |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos de circuitos en el formato de la librería `conewise` (carpetas `circuits/abs-True` y `circuits/abs-False`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento
Los circuitos se obtienen mediante búsqueda algorítmica, no mediante entrenamiento de red neuronal. Para `abs-True` se realiza una pasada forward y otra reverse sobre el circuito actual para obtener el error por prompt y el efecto de cada conexión, y se seleccionan los interruptores (añadir o eliminar conexiones) que cancelan los errores de todos los prompts de forma conjunta, acreditando a cada conexión solo la ganancia en la que coinciden grupos separados de prompts y validando en prompts no usados en la selección. Para `abs-False` se sigue un bucle iterativo de gradiente del logit difference respecto a cada conexión (similar a IterReLin), con escalado de gradientes, limitación del peso de la evidencia procedente de circuitos grandes y votación de los últimos circuitos.

Los prompts emplean los patrones de frase de los splits públicos de entrenamiento y validación del MIB, rellenados con nombres y objetos de esos splits y con otros nuevos (para GPT-2, 88 nombres públicos y 131 nuevos). El código de generación de prompts (`wider_prompts.py`) y la descripción detallada de ambas búsquedas (`how-it-works.md`) están incluidos en el repositorio. Existen nueve circuitos por modelo y tarea, con tamaños máximos del 0,1%, 0,2%, 0,5%, 1%, 2%, 5%, 10%, 20% y 50% de todas las conexiones; en `abs-False`, los circuitos del 50% retienen en realidad entre el 20% y el 36% de las conexiones, porque los mayores no puntuaban mejor al seleccionarlos.

## Capacidades
- Localización de circuitos a nivel de arista en GPT-2 small y Qwen2.5-0.5B para las tareas IOI (indirect object identification) y múltiple opción.
- Evaluación dual: CMD (fidelidad prompt a prompt frente al modelo completo, menor es mejor) y CPR (fuerza de la tarea, mayor es mejor).
- Amplificación de comportamiento: los circuitos `abs-False` pueden superar la fuerza del modelo completo (hasta 12x en GPT-2 small, 10x en Qwen2.5-0.5B con múltiple opción y 6x en Qwen2.5-0.5B con IOI).
- Reproducibilidad mediante el código de búsqueda incluido en `code/conewise`, sin necesidad de GPU.
- Generación de prompts ampliados con vocabulario nuevo para probar generalización a nombres y objetos no vistos.
- No ofrece generación de texto, razonamiento general, código, visión ni tool calling: es un artefacto de análisis, no un asistente.

## Casos de uso
- Estudio de mecanismos internos de GPT-2 small y Qwen2.5-0.5B: usar los circuitos `abs-True` como representación fiel del comportamiento del modelo para analizar qué conexiones sostienen una tarea.
- Validación de métodos de descubrimiento de circuitos: servir de referencia contra la que comparar nuevas técnicas de localización en el track de circuitos del MIB.
- Pruebas de generalización a vocabulario nuevo: emplear el conjunto de prompts con nombres y objetos no vistos para medir hasta dónde llega el circuito más allá del dataset público.
- Auditoría de amplificación de sesgos/circuitos: los circuitos `abs-False` amplifican la tarea hasta 12x; sirven para estudiar qué componentes concentran la señal y cómo se refuerza.
- Investigación académica en interpretabilidad mecanística: base para experimentos de ablación de edición de aristas y análisis de atribución.
- Reproducción de resultados del benchmark MIB: replicar métricas CMD y CPR y verificar intervalos bootstrap sobre el split público.
- Docencia y aprendizaje: el repositorio incluye el código y la documentación de las dos búsquedas, útil para enseñar técnicas de circuit discovery.

## Benchmarks y rendimiento
Resultados del split público de test (intervalos bootstrap del 95%):

| Modelo, tarea | Prompts | CMD de `abs-True` | CPR de `abs-False` |
|---|---:|---:|---:|
| GPT-2 small, IOI | 1.000 | 0.0049 (0.0042 a 0.0055) | 8.96 (8.79 a 9.13) |
| Qwen2.5-0.5B, IOI | 1.000 | 0.0043 (0.0034 a 0.0051) | 4.68 (4.61 a 4.74) |
| Qwen2.5-0.5B, múltiple opción | 50 | 0.0010 (0.0008 a 0.0029) | 7.65 (7.37 a 7.98) |

Fidelidad en el split público de test (1 = efecto del modelo completo, 0 = efecto del prompt contrafactual):

**`abs-True`**

| Modelo, tarea | 0.1% | 0.2% | 0.5% | 1% | 2% | 5% | 10% | 20% | 50% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-2 small, IOI | 0.507 | 0.978 | 0.955 | 0.977 | 0.971 | 0.981 | 0.994 | 1.010 | 0.999 |
| Qwen2.5-0.5B, IOI | 0.864 | 0.930 | 0.942 | 0.963 | 0.967 | 0.993 | 1.004 | 0.991 | 0.999 |
| Qwen2.5-0.5B, múltiple opción | 0.996 | 1.003 | 0.988 | 0.991 | 1.012 | 1.001 | 1.005 | 1.000 | 0.999 |

**`abs-False`**

| Modelo, tarea | 0.1% | 0.2% | 0.5% | 1% | 2% | 5% | 10% | 20% | 50% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-2 small, IOI | 0.18 | 0.18 | 2.96 | 5.77 | 9.25 | 10.96 | 11.70 | 11.89 | 11.93 |
| Qwen2.5-0.5B, IOI | 1.40 | 2.99 | 4.20 | 4.95 | 5.39 | 5.81 | 5.85 | 5.98 | 5.98 |
| Qwen2.5-0.5B, múltiple opción | 2.53 | 3.42 | 5.71 | 7.37 | 8.78 | 9.64 | 9.89 | 10.02 | 10.02 |

Resultados con vocabulario nuevo (nombres, objetos y sustantivos que no aparecen en ningún split público ni en las búsquedas):

| Modelo, tarea | Prompts | CMD de `abs-True` | CPR de `abs-False` |
|---|---:|---:|---:|
| GPT-2 small, IOI | 1.000 | 0.0037 (0.0032 a 0.0043) | 7.99 (7.84 a 8.14) |
| Qwen2.5-0.5B, IOI | 1.000 | 0.0035 (0.0025 a 0.0047) | 4.03 (3.98 a 4.08) |
| Qwen2.5-0.5B, múltiple opción | 500 | 0.0009 (0.0007 a 0.0013) | 7.66 (7.57 a 7.75) |

## Requisitos de hardware
- No requiere GPU para usar el código de búsqueda: la librería `conewise` funciona en CPU.
- El procesado de prompts y evaluación de circuitos sobre GPT-2 small (~124M) y Qwen2.5-0.5B (~0.5B) cabe en cualquier GPU consumer, y con frecuencia incluso en CPU; no se detallan requisitos de VRAM en la información disponible.
- El tamaño del repositorio es de 0,1 GB, por lo que el almacenamiento necesario es mínimo.
- No hay datos de latencia ni throughput publicados.
- Opciones de despliegue: no aplica un servidor de inferencia (vLLM, llama.cpp, Ollama, TGI); el uso es mediante la librería `conewise` y el código incluido en la carpeta `code`.

## Comparativa con modelos similares

| Método | Enfoque | Métricas reportadas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `conewise-mib-circuits` | Búsqueda iterativa con escalado de gradientes y validación por grupos (abs-True/abs-False) | CMD y CPR con intervalos bootstrap en dos modelos y dos tareas | Apache 2.0 | Hugging Face |
| IterReLin (`WhyNotZJ/mib-circuits-reline`) | Bucle iterativo de gradiente del logit difference (base de `abs-False`) | No disponible en la información | No disponible | Hugging Face |
| Entradas públicas de MIB | Múltiples métodos listados en las notas del benchmark | No disponible en la información | No disponible | Leaderboard de MIB |

La página enlaza notas del benchmark con puntuaciones de otras entradas públicas sobre los mismos prompts, pero el detalle numérico no está incluido en la información disponible.

## Limitaciones y advertencias
- Los circuitos `abs-False` presentan puntuaciones grandes por amplificación del comportamiento; hay que interpretar el CPR con cautela, ya que no refleja fidelidad al modelo completo.
- El leaderboard del MIB usa un split privado distinto del público, por lo que sus puntuaciones pueden diferir de las reportadas aquí.
- En la tarea IOI, el split privado incluye nombres y objetos ausentes en los datos públicos; las métricas pueden degradarse con vocabulario no visto.
- Los tamaños de circuito son límites superiores: en `abs-False` los circuitos etiquetados como 50% retienen en realidad entre el 20% y el 36% de las conexiones.
- No es un modelo de lenguaje desplegable: no genera texto ni soporta tareas generales; usarlo como si lo fuera es un error de uso.
- La licencia Apache 2.0 permite uso comercial de los artefactos, pero los modelos base (GPT-2 y Qwen2.5) tienen sus propias licencias y deben respetarse al distribuir derivados.
- Repositorio recién creado (27-12-2026), con 0 descargas y 0 likes: no hay todavía validación comunitaria.
- Sesgos: no disponibles (no hay evaluación de sesgos en la información proporcionada).

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/samartho4/conewise-mib-circuits
- Leaderboard del MIB: https://huggingface.co/spaces/mib-bench/leaderboard
- Notas del benchmark: https://huggingface.co/samartho4/conewise-mib-circuits/blob/main/code/conewise/benchmarks/mib/README.md
- Código de generación de prompts: https://huggingface.co/samartho4/conewise-mib-circuits/blob/main/code/conewise/benchmarks/mib/wider_prompts.py
- Descripción detallada de las búsquedas: https://huggingface.co/samartho4/conewise-mib-circuits/blob/main/code/conewise/docs/how-it-works.md
- Artículo de referencia del benchmark: https://arxiv.org/abs/2504.13151
- Artículos adicionales referenciados: https://arxiv.org/abs/2211.00593 , https://arxiv.org/abs/2310.10348 , https://arxiv.org/abs/2403.17806
- Entrada IterReLin: https://huggingface.co/WhyNotZJ/mib-circuits-reline
