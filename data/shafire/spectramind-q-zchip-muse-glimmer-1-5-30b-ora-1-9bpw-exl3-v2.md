# shafire/SpectraMind-Q-ZChip-Muse-Glimmer-1.5-30B-Ora-1.9bpw-EXL3-V2

## Resumen

SpectraMind Q ZChip Muse Glimmer 1.5 30B EXL3 V2 es una cuantización EXL3 de 1,9 bits por peso del modelo Muse-Glimmer 1.5 30B de Ora, publicada por el usuario shafire junto con un adaptador LoRA de rango 8 calibrado específicamente para tareas de matemáticas y lógica. El paquete completo ocupa 7,0 GB en el repositorio (6,94 GB de pesos EXL3 más un adaptador de 13,58 MB) y está diseñado para inferencia local en una GPU consumer de 8 GB, en concreto una RTX 3050.

La propuesta del autor es ofrecer tres modos de respuesta sobre los mismos ficheros: un modo por defecto con razonamiento V2, un modo corto que reserva los últimos 16 tokens para la respuesta final y un modo rápido que aplica el multiplicador del adaptador V1 para réplicas directas. El modelo es solo de texto, con soporte únicamente para inglés y licencia Apache 2.0.

Su relevancia radica en demostrar que un modelo de 30B cuantizado a 1,9 bpw puede ejecutarse en hardware muy limitado con velocidades de decodificación cercanas a los 18,5 tokens por segundo, aunque con un alcance de evaluación muy reducido (24 preguntas) y sin benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base de tipo transformer con adaptador LoRA de rango 8 sobre 48 proyecciones |
| Parametros totales | No disponible (el nombre del modelo indica 30B en el modelo base, sin verificar) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible como límite oficial; la configuración de prueba usa una caché de 1.024 tokens |
| Tipos de cuantizacion | EXL3 a 1,9 bits por peso (formato ExLlamaV3) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantización EXL3 (ExLlamaV3) más adaptador LoRA en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Muse-Glimmer 1.5 30B ni sobre sus datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí documenta el autor es el proceso de construcción de esta variante: se parte de la cuantización EXL3 de 1,9 bpw de Ora y se le transfiere un adaptador de atención y una normalización ZChip provenientes de la ejecución Muse Q ZChip Fit3.

La V2 mantiene los códigos de proyección EXL3 y la normalización de la V1, pero reduce a la mitad todas las matrices B de los 48 LoRA (conservando las matrices A y el rango 8). El multiplicador seleccionado fue 0,5, elegido mediante una calibración sobre 10 preguntas de desarrollo ejecutadas en una RTX 3050, donde el adaptador a fuerza completa obtenía 5/10 frente a 10/10 con el multiplicador 0,5. El autor aclara que se trató de una calibración de parámetros sin nuevo entrenamiento por gradientes, y que las 10 preguntas de desarrollo quedan excluidas de los resultados de test. El modo rápido duplica el multiplicador en tiempo de ejecución para recuperar el comportamiento de la V1.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento (se mencionan etiquetas think en el flujo de generación, con presupuesto de tokens configurable).
- Razonamiento matemático y lógico en preguntas de respuesta corta (números, nombres, sí/no); la evaluación del autor cubre 12 preguntas de matemáticas y 12 de lógica.
- Tres modos de operación: razonamiento por defecto (presupuesto de 256 tokens), respuesta corta con cabecera reservada (96 tokens) y modo rápido con el adaptador V1.
- Decodificación voraz (greedy) y bajo esfuerzo de razonamiento en la configuración de referencia del lanzador.
- Capacidad de verificación de carga del adaptador: el lanzador comprueba que el LoRA se aplica en las 48 proyecciones.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente local de matemáticas y lógica en equipos con GPU de 8 GB: el modelo está calibrado explícitamente para responder preguntas de respuesta corta con el modo `--short`, reservando 16 tokens finales para el resultado, y ha obtenido 24/24 en el test reducido del autor.
- Inferencia privada en escritorio Windows sin conexión: el paquete completo (7,0 GB) cabe en el almacenamiento de un equipo doméstico y se ejecuta con ExLlamaV3 sobre una RTX 3050, lo que permite procesar consultas sensibles sin salida a la nube.
- Prototipado de pipelines de razonamiento con presupuesto de tokens ajustado: los tres modos permiten comparar el coste en tokens frente a la exactitud de la respuesta sobre el mismo conjunto de ficheros, útil para estudiar el efecto del presupuesto de generación.
- Evaluación comparativa de cuantizaciones de baja precisión: el autor incluye scripts (`benchmark.py`, `development.py`, `calibrate.py`) que permiten reproducir la comparación entre EXL3 a 1,9 bpw y un GGUF IQ3_S del mismo modelo base, con métricas de tokens por segundo y latencia mediana.
- Base para experimentos de ajuste de adaptadores LoRA: la metodología de escalado de matrices B a partir de un adaptador V1 fijado es reproducible y sirve como plantilla para calibrar adaptadores de rango bajo sin reentrenamiento.
- Punto de partida para fine-tuning posterior en inglés: al estar publicado en safetensors con licencia Apache 2.0 y con el adaptador separado de los pesos, es posible descargar solo `model.safetensors` (sin adaptador) y partir del modelo base cuantizado para experimentos propios.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos disponibles son una comparación local sobre 24 preguntas (12 de matemáticas y 12 de lógica) y dos sondas de velocidad de 64 tokens, ejecutadas secuencialmente en el mismo equipo Windows:

| Modelo | Decode tok/s | Respuesta mediana | Matematicas | Logica | Exactas |
|---|---:|---:|---:|---:|---:|
| V2 respuestas cortas | Ver V2 | 18,85 s | 12/12 | 12/12 | 24/24 |
| V2 adaptador solo | 18,45 | 4,77 s | 11/12 | 7/12 | 18/24 |
| SpectraMind Fit3 V1 | 18,41 | 0,77 s | 8/12 | 5/12 | 13/24 |
| Original Ora EXL3 | 18,73 | 5,11 s | 11/12 | 8/12 | 19/24 |
| SpectraMind Q ZChip IQ3_S GGUF | 2,39 | 7,38 s | 9/12 | 9/12 | 18/24 |

En la primera comparación con límite de 96 tokens, V2 acertó 18 respuestas frente a 13 de la V1; todos los fallos de V2 llegaron al límite de tokens. Con un presupuesto de 256 tokens, V2 igualó 24 de 24 claves frente a 23 de Original Ora, generando 2.023 tokens frente a 2.136 (aproximadamente un 5% menos). El autor advierte que la prueba de presupuesto ampliado reutilizó respuestas ya completadas y no establece una ventaja general de razonamiento, y que la fila de respuestas cortas corresponde a una ejecución posterior bajo mayor presión de memoria de GPU.

## Requisitos de hardware

- Huella en disco: 7,0 GB de repositorio (6,94 GB de pesos EXL3 y 13,58 MB de adaptador); el autor indica que el modelo completo ocupa 6,94 GB y que cabe en una GPU de 8 GB como la RTX 3050 con la caché de 1.024 tokens usada en las pruebas.
- GPU objetivo declarada: RTX 3050 de 8 GB; los tags del repositorio incluyen `rtx-3050` y `local-inference`.
- No se han publicado mediciones de VRAM para cuantizaciones alternativas ni para GPU de gama alta (A100, H100, RTX 4090), por lo que esos datos figuran como no disponibles.
- Entorno probado: Windows, Python 3.12, PyTorch 2.10.0 con CUDA 12.8, ExLlamaV3 1.7.6 y Jinja2.
- Opciones de despliegue: el autor solo documenta ExLlamaV3 mediante el lanzador `chat.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato EXL3 es específico de ExLlamaV3).
- Rendimiento medido: 18,45 tokens/s de decodificación con el adaptador V2 y 18,41 tokens/s con la V1; latencia mediana de 4,77 s para V2 solo, 18,85 s para V2 en modo de respuesta corta, 0,77 s para la V1 y 5,11 s para Original Ora. El GGUF IQ3_S del mismo modelo rinde 2,39 tokens/s.
- El autor advierte que la comparación entre runtimes está limitada por diferencias de tokenizador, plantilla de prompt y descarga a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind Q ZChip V2 (este) | No disponible (30B en el nombre del base) | 1.024 tokens en la config de prueba | 24/24 exactas en modo corto; 18,45 tok/s | Apache 2.0 | Hugging Face, safetensors EXL3 |
| SpectraMind Fit3 V1 | No disponible | 1.024 tokens en la config de prueba | 13/24 exactas a 96 tokens; 18,41 tok/s | No disponible en la información | Hugging Face, safetensors EXL3 |
| Original Ora 1.9 bpw EXL3 | No disponible | No disponible | 19/24 exactas a 96 tokens; 18,73 tok/s | No disponible en la información | Hugging Face, safetensors EXL3 |
| SpectraMind Q ZChip IQ3_S GGUF | No disponible | No disponible | 18/24 exactas a 96 tokens; 2,39 tok/s | No disponible en la información | Hugging Face, GGUF |

Los cuatro modelos proceden del mismo linaje (Muse-Glimmer 1.5 30B) y la comparación se limita a las métricas publicadas por el autor en su entorno local, por lo que no sustituye a una evaluación estándar.

## Limitaciones y advertencias

- Evaluación muy reducida: 24 preguntas y dos sondas de velocidad, en un único equipo y con decodificación voraz; no hay benchmarks públicos (MMLU, GSM8K, HumanEval) que permitan comparar con otros modelos de la misma familia.
- La puntuación de 10/10 del adaptador se obtuvo sobre 10 preguntas de desarrollo que quedan excluidas del test; el propio autor califica la configuración de respuesta corta como exploratoria y pendiente de probar con más preguntas.
- Riesgo de alucinación no cuantificado: no se han publicado estudios de fidelidad, calibración ni tasas de error fuera del conjunto de 24 preguntas.
- Idioma: solo inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Contexto: la configuración probada usa 1.024 tokens de caché; no se especifica la longitud de contexto máxima del modelo base ni su comportamiento más allá de ese valor.
- Solo texto: es una publicación text-only, sin visión ni audio.
- Cuantización agresiva (1,9 bpw): el autor reconoce que la comparación con el GGUF IQ3_S está limitada por diferencias de runtime, y la pérdida de calidad frente al modelo original sin cuantizar no está medida.
- Dependencia de ExLlamaV3: los pesos EXL3 requieren una versión concreta (1.7.6) del wheel de ExLlamaV3, que debe coincidir con la versión de Python, PyTorch y CUDA; no hay ruta documentada para otros motores de inferencia.
- Hay que cargar el adaptador: el autor advierte que cargar solo `model.safetensors` omite el LoRA y cambia el comportamiento del modelo.
- Recuento de parámetros sin verificar y licencia heredada: la licencia Apache 2.0 se aplica a esta publicación, pero no se documentan las condiciones de licencia del modelo base Ora ni del modelo Muse-Glimmer 1.5 30B originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el mismo día (30 de diciembre de 2026), sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-ZChip-Muse-Glimmer-1.5-30B-Ora-1.9bpw-EXL3-V2
- Modelo base directo: https://huggingface.co/shafire/SpectraMind-Q-ZChip-Muse-Glimmer-1.5-30B-Ora-1.9bpw-EXL3
- SpectraMind Fit3 V1: https://huggingface.co/shafire/SpectraMind-Q-ZChip-Muse-Glimmer-1.5-30B-Ora-1.9bpw-EXL3
- Original Ora 1.9 bpw EXL3: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR/tree/8131e6afa60f6443c59df9e5362cd31376ba7498/exllamav3
- Muse Q ZChip Glimmer 1.5 30B GGUF: https://huggingface.co/shafire/Muse-Q-ZChip-Glimmer-1.5-30B-GGUF
- ExLlamaV3 (release 1.7.6): https://github.com/turboderp-org/exllamav3/releases/tag/v1.7.6
- Ficheros incluidos en el repositorio: `RESULTS.md`, `benchmark.py`, `calibration.json`, `SHA256SUMS.txt`, `development.py`, `calibrate.py`
