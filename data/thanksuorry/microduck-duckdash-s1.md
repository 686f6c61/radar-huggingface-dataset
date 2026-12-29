# Thanksuorry/microduck-duckdash-s1

## Resumen
Microduck DuckDash S1 es una política de control para robótica simulación entrenada por el proyecto independiente Microduck Sprint Lab, derivada del modelo base `pollen-robotics/microduck-policies`. Resuelve una tarea muy concreta: una carrera de sprint de 2 m en un entorno simulado MuJoCo, emitiendo 14 objetivos articulares relativos a partir de una observación de 61 valores float32 a 50 Hz.

Es un modelo pequeño exportado a ONNX, con una red estudiante de arquitectura 128-128-64 ELU entrenada por imitación (behavior cloning) sobre las etiquetas de acción del profesor de marcha público de Pollen Robotics, seguida de optimización con PPO de Stable-Baselines3 y búsqueda evolutiva CMA-ES sobre la capa de salida. No contiene pesos del profesor ni del modelo de referencia de sprint.

Su relevancia es acotada pero clara como ejemplo reproducible de destilación más refuerzo para locomoción bípeda simulada: documenta seeds, hashes SHA-256 de cada artefacto, número de pasos de entrenamiento y resultados de validación local (5/5 a 1,20 m/s con 3,812 s de media penalizada y 20/20 en arranques independientes). No hay evidencia de transferencia a hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 128-128-64 con activación ELU (actor estudiante); exportado a grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (solo ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (SHA-256 `661421f511f00c33cbe6b3b13b8ea6f2b57a746071cdcddcc8bf6b2935f86de0`) |

Interfaz: entrada float32 de forma `[1, 61]`, salida float32 de forma `[1, 14]` a 50 Hz. La normalización afín y el recorte están congelados dentro del grafo ONNX; el autor advierte de no normalizar dos veces. Observaciones: giroscopio, gravedad proyectada, posición articular relativa, velocidad retardada, acción previa y comandos. No recibe posición de carril, señal de meta ni identificador de salida.

## Arquitectura y entrenamiento
El actor es una red totalmente conectada 128-128-64 con ELU. El entrenamiento se documenta en seis etapas con seed y límite de entrenamiento por etapa:

| Etapa | Metodo | Seed | Entrenamiento hasta | Prefijo SHA-256 |
|---|---|---|---|---|
| 1 | demostraciones | 832142 | 252638 ejemplos | 9af520a1dff4 |
| 2 | bc | 17 | 24 epochs | db44c9d53d3d |
| 3 | ppo | 17 | 368640 pasos de control | ac3cab99c820 |
| 4 | search | 29 | 90 generaciones / joint | 9389e2580184 |
| 5 | search | 89 | 25 generaciones / joint | b20463f8c9e6 |
| 6 | search | 163 | 12 generaciones / legs | 661421f511f0 |

El profesor es el modelo de marcha Apache-2.0 de Pollen Robotics (SHA-256 `e36332d383997d51401897734cd3e79cf5038406feddb18b4d57ecfb141daa6c`), que comanda 0,36–0,52 m/s y etiqueta estados perturbados para comandos del estudiante de 0,20–1,20 m/s. El estudiante se inicializó aleatoriamente y aprendió por imitación; después PPO (Stable-Baselines3) optimizó actor, crítico y escala de exploración en el carril simulado, y CMA-ES optimizó la capa de salida sobre carreras completas, plegando los cambios en los pesos existentes. En inferencia solo se usa el actor estudiante. El modelo `pollen-robotics/microduck-sprint-2m-reference` se empleó únicamente como referencia de comparación.

## Capacidades
- Control locomotor simulado: política perpetua de marcha/sprint que produce 14 objetivos articulares relativos a 50 Hz.
- Seguimiento de comandos de velocidad en el rango 0,20–1,20 m/s; el punto operativo seleccionado en validación local es 1,20 m/s.
- Condicionamiento por estado propioceptivo: giroscopio, gravedad proyectada, posición articular relativa, velocidad retardada y acción previa.
- Inferencia dentro del grafo ONNX con normalización y recorte integrados.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso basado en texto ni agentes conversacionales.
- No tiene capacidades multilingües por diseño.
- No valida parada con comando cero, giro, recuperación tras caída ni marcha general.
- No recibe señal de meta, posición de carril ni identificador de salida: es una política puramente perceptiva y reactiva.

## Casos de uso
- Investigación en destilación de políticas de locomoción: reproducir el pipeline documentado (behavior cloning sobre el profesor de marcha + PPO + CMA-ES) usando las seeds y los hashes publicados para comparar estabilidad entre ejecuciones.
- Benchmark de políticas de sprint en MuJoCo: evaluar el modelo con el Arena runner v5 sin modificar y contrastarlo con `pollen-robotics/microduck-sprint-2m-reference` como línea base.
- Experimentos de robustez de arranque: generar arranques independientes en el carril simulado y medir tasa de finalización, contactos de pared y contactos no podales, replicando el protocolo de validación local documentado.
- Desarrollo de pipelines de inferencia embebida en CPU: el grafo ONNX es pequeño (MLP 128-128-64) y permite validar latencias de inferencia a 50 Hz en CPU (el autor reporta Apple Silicon M4 con ONNX Runtime 1.24.4).
- Estudio de variación de comandos: barrer comandos entre 0,20 y 1,20 m/s para caracterizar la relación entre velocidad comandada y tiempo de carrera.
- Docencia y proyectos de refuerzo: caso compacto y trazable para ilustrar la combinación de imitación, RL on-policy y búsqueda evolutiva sobre una tarea física concreta.

## Benchmarks y rendimiento

| Metrica (validacion local) | Resultado |
|---|---|
| Comando seleccionado | 1,20 m/s |
| Arena runner v5 (5 arranques) | 5/5 a 3,812 s (3,815 / 3,800 / 3,845 / 3,805 / 3,795 s); cada fallo cuenta como 50 s |
| Arranques de desarrollo | 447/448 completados; 4 con contacto de pared; 1 con contacto no podal |
| Arranques independientes tras congelar modelo y velocidad | 20/20 completados, media penalizada 3,82150 s; 0 contactos de pared; 0 contactos no podales |

Entorno de validación: Apple Silicon M4, CPU, MuJoCo 3.10.0, ONNX Runtime 1.24.4, NumPy 2.4.1, con el Arena runner v5 sin modificar. El autor no reclama puntuación de servidor ni ranking oficial. No se han publicado resultados de benchmarks en la informacion disponible más allá de esta validación local.

## Requisitos de hardware
- VRAM estimada: no disponible (el autor reporta ejecución en CPU; red MLP de 128-128-64 con entrada 61 y salida 14, del orden de decenas de miles de parámetros, aunque no se detalla el total).
- GPU recomendadas: no disponibles; la validación documentada es en CPU sobre Apple Silicon M4.
- Cabe en GPU consumer: sí, por tamaño del modelo, aunque no se han publicado mediciones específicas en GPU.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4); simulación con MuJoCo 3.10.0 y el Arena runner v5 de `microduck-arena`; librería `microduck`.
- Latencia y throughput: no disponible; la inferencia se ejecuta a 50 Hz como frecuencia de emisión de acciones.
- Tamaño del repositorio: 0,0 GB según Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Microduck DuckDash S1 | Actor MLP estudiante, ONNX | 61 → 14 a 50 Hz | Apache-2.0 | Hugging Face (`Thanksuorry/microduck-duckdash-s1`) |
| `pollen-robotics/microduck-policies` | Política de marcha de profesor | Comandos 0,36–0,52 m/s | Apache-2.0 | Hugging Face |
| `pollen-robotics/microduck-sprint-2m-reference` | Referencia de sprint | no disponible | no disponible | Hugging Face |

No se dispone de parámetros totales, ventana de contexto ni resultados de benchmarks de las alternativas en la información proporcionada; la única comparación documentada es que el modelo de referencia de sprint se usó como benchmark local sin puntuación oficial publicada.

## Limitaciones y advertencias
- Solo simulación: no hay evidencia de seguridad ni de transferencia a robot real. El autor prohíbe explícitamente usarlo para controlar hardware.
- No valida marcha general, parada con comando cero, giro ni recuperación tras caída.
- La validación (5/5 y 20/20) se hizo en un entorno concreto (MuJoCo 3.10.0, ONNX Runtime 1.24.4, Apple Silicon M4); no establece robustez entre procesadores, simuladores ni robots reales.
- No recibe posición de carril, señal de meta ni identificador de salida; depende de la observación propioceptiva y del comando.
- Riesgo de doble normalización: la normalización afín y el recorte están dentro del grafo ONNX; normalizar de nuevo fuera del grafo produce entradas inválidas.
- Sesgos y alucinación no aplican en sentido conversacional, pero sí existe sobreajuste a la distribución de carreras del carril de entrenamiento (447/448 arranques de desarrollo frente a 20/20 en arranques independientes, muestras pequeñas).
- Licencia Apache-2.0: permite uso comercial con las condiciones de la licencia; el autor declara no tener afiliación ni aval de Pollen Robotics y el modelo base marca solo la relación con el profesor.
- Sin datos de idioma ni de parámetros: no es un modelo de lenguaje y no debe evaluarse como tal.
- Resultados de la validación local no equivalen a puntuación oficial de servidor ni a ranking.

## Enlaces
- Hugging Face: https://huggingface.co/Thanksuorry/microduck-duckdash-s1
- Modelo base (políticas de microduck): https://huggingface.co/pollen-robotics/microduck-policies
- Profesor de marcha Apache-2.0 (revisión concreta): https://huggingface.co/pollen-robotics/microduck-policies/tree/088524a64e2557dc453256b6071dbb9d23888802
- Referencia de sprint 2 m: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference/tree/62afcc461f1d4a5ac22bfbff55ce4900c1afba32
- Arena runner v5: https://github.com/pollen-robotics/microduck-arena/tree/69ff0f00a4b88760d8964e39f1d7395ee44cae70
