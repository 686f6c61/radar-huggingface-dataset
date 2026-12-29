# Twu31/Skydive-Style-Looped-Transformer

## Resumen

Skydive-Style-Looped-Transformer es un modelo de visión por computador orientado a *GUI grounding* y control de interfaz gráfica, desarrollado por el usuario Twu31 bajo el paraguas del proyecto SkyWiggle. Su propósito es actuar como política visual: recibe una instrucción en lenguaje natural y los píxeles actuales de la pantalla, y propone la siguiente acción (un punto de clic, un desplazamiento, una tecla o la señal de finalización) sin necesidad de GPU ni de servidor de inferencia.

El modelo destaca por su extrema eficiencia: el checkpoint completo ocupa 920.972 bytes e incluye el controlador visual y cinco redes de visión, con 280.873 parámetros totales según los metadatos del Hub. La arquitectura es un Transformer con reutilización de bloques (*looped transformer*): un controlador de 141.420 parámetros selecciona entre 30 intenciones y reutiliza un único bloque Transformer de 4.872 parámetros en una o dos pasadas, con una compuerta aprendida que decide la profundidad de cómputo.

Es relevante ahora porque demuestra que es posible destilar conocimiento desde un profesor MoE cuantizado a INT4 (Qwen4-35B-A3B) hacia un estudiante diminuto que ejecuta en CPU con latencia de microsegundos, abriendo la puerta a agentes de *computer use* locales, privados y sin coste de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer con bloque compartido y controlador de intenciones |
| Parametros totales | 280.873 (metadatos del Hub); 141.420 en el controlador + 4.872 en el bloque Transformer reutilizado + cinco redes de visión |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa un fotograma y el historial reciente de acciones) |
| Tipos de cuantizacion | No disponible; el estudiante usa computo FP32 con dos tablas de embeddings en FP16 |
| Idiomas soportados | No disponibles (se documentan instrucciones en chino e ingles traducidas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 920.972 bytes) |

## Arquitectura y entrenamiento

El modelo es un *looped transformer* de dos pasadas sobre un bloque compartido de 4.872 parámetros. En la primera pasada lee todas las claves y valores pero solo calcula la salida de estado; una compuerta aprendida puede devolver una propuesta en ese punto, y una puntuación de riesgo léxico puede diferir la decisión. La segunda pasada completa el contexto restante y lo lee a través de los mismos pesos. La lectura final combina el nuevo estado, la distribución original de intención, la evidencia de pantalla y dos representaciones de la instrucción: una que suma características de caracteres y pares adyacentes, y otra que las pondera según su posición, lo que permite distinguir "elige A en vez de B" de "elige B en vez de A". En los simuladores de teclado y menú, la política usó una sola pasada en 417 de 435 decisiones.

El entrenamiento se basa en destilación de conocimiento (*knowledge distillation*) desde un profesor: Qwen4-35B-A3B cuantizado a INT4 con tamaño de grupo 32. El bloque Transformer compartido de TinyLoop se transfirió al controlador visual. En tiempo de ejecución no se carga ningún checkpoint de Qwen. El conjunto de entrenamiento y el número de tokens no están disponibles en la información proporcionada, y no se reporta uso de RLHF ni DPO.

## Capacidades

- Propuesta de acciones GUI: puntos de clic, desplazamientos (*scroll*), pulsaciones de tecla y señal de finalización (`done`).
- *GUI grounding* a partir de píxeles y descripción textual de la tarea.
- Comprensión de instrucciones en lenguaje natural (documentadas en chino e inglés, con ejemplos traducidos).
- Razonamiento de varios pasos: desplazarse hasta encontrar un valor, cambiar de panel, localizar un control y verificar resultados mediante el anfitrión.
- Navegación de menús y descarte de diálogos (por ejemplo, Help → About → Escape).
- Decisión adaptativa de profundidad de cómputo mediante compuerta aprendida.
- Ejecución en CPU sin GPU ni servidor de inferencia.
- No se documentan capacidades de generación de texto libre, código, matemáticas, multilingüismo general, *tool calling* ni modo de razonamiento explícito.

## Casos de uso

- Automatización de escritorio local sin GPU: el modelo propone acciones sobre interfaces Windows y macOS a partir de capturas de pantalla, ejecutándose en una CPU de consumo (el autor reporta 0,0162 ms de mediana por nueva propuesta en un Intel Core i5-14600KF).
- Agentes de *computer use* en entornos con requisitos de privacidad: al no cargar ningún modelo grande en tiempo de ejecución ni requerir servidor, los píxeles nunca salen del dispositivo.
- Rellenado y verificación de formularios: dado el soporte de clic, tecleo y señal de finalización, puede encadenar localización de campos y comprobación del resultado por parte del anfitrión.
- Navegación asistida de menús y diálogos: el caso de Help → About → Escape se completó en 18 de 18 variaciones, útil para secuencias de administración de aplicaciones.
- Extracción de datos entre paneles: el escenario de desplazarse en un panel hasta revelar un número y pulsar la tecla coincidente en otro panel se resolvió en 54 de 54 sesiones (297 decisiones), aplicable a migración de valores entre vistas.
- Telemetría y control de bucle cerrado: con latencias de microsegundos a milisegundos según el caso, encaja en bucles de control que reconstruyen fotogramas en tiempo real (8,75 ms de mediana al ciclar imágenes distintas).
- Prototipado de investigación en control visual: su tamaño (menos de 1 MB) permite iterar y reproducir experimentos en máquinas sin acelerador.

## Benchmarks y rendimiento

| Escenario | Mediana | P95 | Aciertos de tecla |
|---|---:|---:|---:|
| Nuevo objetivo con la instantánea actual | 0,0162 ms | 0,0865 ms | 1.296/1.296 |
| Reenviar píxeles idénticos | 0,1232 ms | 0,2847 ms | 1.296/1.296 |
| Ciclar imágenes distintas | 8,7476 ms | 12,3298 ms | 1.296/1.296 |

Cada fila cubre seis pantallas sintéticas × nueve dígitos × 24 rondas en un Intel Core i5-14600KF. Los tiempos miden la llamada Python hasta la propuesta devuelta, excluyendo captura, voz, entrega de entrada y renderizado.

| Instrucción (traducida) | Tarea | Sesiones completadas |
|---|---|---:|
| Encontrar el número amarillo a la derecha y pulsar la tecla coincidente en el otro panel | Buscar desplazándose, leer el dígito, cambiar de panel, localizar tecla y finalizar | 54/54 |
| Abrir About desde el menú Help y cerrarlo | Help → About → Escape → finalizar | 18/18 |
| Abrir el selector de archivos desde el menú File y cancelar | File → Open → Escape → finalizar | 15/18 |

En las tres sesiones fallidas del tercer escenario, el segundo punto cayó sobre View. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU con cómputo FP32 y embeddings en FP16.
- GPU recomendadas: no se requiere GPU; los datos del autor corresponden a un Intel Core i5-14600KF.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: API Python independiente incluida en el repositorio; aplicaciones de escritorio para Windows y macOS publicadas en GitHub Releases; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 0,0162 ms (nuevo objetivo), 0,1232 ms (píxeles idénticos) y 8,7476 ms (imágenes distintas); P95 de 0,0865 ms, 0,2847 ms y 12,3298 ms respectivamente. El rendimiento (*throughput*) no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Skydive-Style-Looped-Transformer | 280.873 | No disponible | 54/54, 18/18 y 15/18 en simuladores sintéticos | Apache 2.0 | Hugging Face, GitHub Releases |
| Qwen4-35B-A3B (INT4, profesor) | 35B (MoE) | No disponible | No disponible en la información | No disponible en la información | Hugging Face |
| Alternativas de *GUI grounding* de gran escala | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos de *GUI grounding* no está disponible en la información proporcionada. La única relación documentada es la de destilación desde Qwen4-35B-A3B INT4, que actúa como profesor offline y no se carga en tiempo de ejecución.

## Limitaciones y advertencias

- Los resultados reportados provienen de simuladores sintéticos con controles generados y variaciones controladas de tamaño de fuente (11 a 16 píxeles), posiciones de ventana y profundidades de desplazamiento; no hay validación en interfaces reales.
- El escenario de menú File → Open → Cancel falló en 3 de 18 sesiones, con el segundo punto cayendo sobre View; la fiabilidad en menús densos no está garantizada.
- El modelo solo propone acciones: la entrega de entrada, la comprobación del resultado y la gestión de errores recaen en el anfitrión, que necesita confirmaciones separadas.
- No se documentan sesgos, composición del dataset de entrenamiento ni número de tokens; no es posible evaluar sesgos conocidos.
- No se documentan idiomas soportados oficialmente; los ejemplos usan chino e inglés, y el comportamiento en castellano no está verificado.
- Riesgo de alucinación de coordenadas no cuantificado fuera de los simuladores; la compuerta de riesgo léxico y la segunda pasada mitigan pero no eliminan decisiones erróneas.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte del autor.
- La reproducibilidad de los píxeles de menú depende de la versión de Pillow indicada en la configuración de pruebas del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Skydive-Style-Looped-Transformer
- Pesos: https://huggingface.co/Twu31/Skydive-Style-Looped-Transformer/blob/main/model.safetensors
- Profesor Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Profesor cuantizado INT4 (GPTQ, grupo 32): https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/199fc3d80034e295a5ea8746db6d7e1e70c42e03
- Aplicaciones Windows y macOS: https://github.com/twu3202/SkyWiggle/releases/latest
