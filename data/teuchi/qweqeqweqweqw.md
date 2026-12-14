# teuchi/qweqeqweqweqw

## Resumen

`teuchi/qweqeqweqweqw` no es un modelo de lenguaje, sino un repositorio de Hugging Face que aloja una aplicación Gradio de generación automática de horarios académicos basada en Deep Q-Network (DQN). El autor publica bajo el alias `teuchi` y el artefacto principal es un conjunto de pesos en formato `.npz` entrenados con NumPy, no un transformer con pesos safetensors. El repositorio ocupa 0,0 GB y no registra descargas ni interacciones, lo que sugiere una publicación reciente o de uso interno.

El sistema resuelve un problema de satisfacción de restricciones (asignación de grupos, aulas y carga docente a franjas horarias) combinando una máscara de acciones que impide violar restricciones duras con una red neuronal que puntúa candidatos según 14 características (huecos horarios, carga diaria, repetición de asignatura, presión de carga restante, etc.). Sobre esa puntuación se aplica una búsqueda con retroceso que ordena las alternativas por valor Q y reintenta con distintos órdenes de asignaturas cuando se alcanza un callejón sin salida.

La relevancia es acotada: se trata de una demostración de aprendizaje por refuerzo aplicado a planificación combinatoria, no de un modelo fundacional. No hay información sobre parámetros, contexto, idiomas ni licencia en la model card, y el propio autor reconoce que para horarios densos con garantía de optimalidad conviene usar CP-SAT o programación lineal entera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa implementada en NumPy (agente DQN con máscara de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.npz` de precisión nativa) |
| Idiomas soportados | ruso (interfaz y documentación); el sistema en sí no procesa lenguaje natural |
| Licencia | no disponible |
| Formato de pesos | `.npz` (NumPy), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El núcleo es un agente DQN que recibe como entrada una representación de 14 características por cada par (franja horaria, aula) candidato y emite un valor Q que ordena las opciones. Las restricciones duras (solapamiento de profesor, grupo o aula, capacidad, tipo de aula) se codifican como máscara de acciones, de modo que la red no puede seleccionar movimientos inválidos; una función independiente `verify` valida el resultado final. La búsqueda combina ordenación por Q con retroceso y múltiples intentos con distinto orden de asignaturas, seleccionando el mejor horario obtenido.

El entrenamiento se realiza con `train.py`, que ejecuta episodios de simulación (el README sugiere 4000) y guarda los pesos en `weights.npz`. No se documentan el número de tokens ni la composición de un dataset, porque no hay corpus textual: los datos son instancias sintéticas de horarios. `benchmark.py` compara la red entrenada con una red sin entrenar y con una heurística manual. Los pesos están vinculados a la versión del conjunto de características, de modo que una versión antigua del programa rechaza cargarlos.

## Capacidades

- Generación automática de horarios sin conflictos a partir de grupos, aulas y carga docente.
- Codificación de restricciones duras como máscara de acciones (conflictos de profesor, grupo y aula, capacidad y tipo de aula).
- Puntuación de candidatos mediante 14 características con pesos independientes del tamaño del problema.
- Búsqueda con retroceso y reintentos con distintos órdenes de asignaturas.
- Detección previa de instancias inviables (horas de profesor o grupo superiores al número de franjas, ausencia de aulas compatibles) con mensaje explicativo.
- Verificación independiente del horario resultante mediante la función `verify`.
- Interfaz web Gradio para introducir datos y obtener el horario.
- No soporta tool calling, agentes, visión, audio ni razonamiento en lenguaje natural.

## Casos de uso

- Planificación docente en centros pequeños: el sistema asigna grupos y aulas a franjas respetando capacidad y tipo de aula, adecuado cuando el número de asignaturas y aulas es moderado y no se exige optimalidad.
- Prototipado de investigación en RL aplicado a scheduling: sirve como banco de pruebas reproducible para comparar DQN con heurísticas manuales mediante `benchmark.py`.
- Docencia y demostraciones: la interfaz Gradio permite mostrar en clase cómo una máscara de acciones evita violaciones de restricciones duras en un problema combinatorio.
- Validación de instancias antes de resolver: la comprobación de inviabilidad previa evita lanzar búsquedas sobre datos imposibles y ofrece mensajes comprensibles al usuario.
- Generación de horarios de baja densidad: cuando hay holgura de aulas y franjas, el retroceso con ordenación por Q encuentra soluciones válidas con rapidez.
- Integración como servicio interno: al ser un artefacto NumPy y Gradio, puede desplegarse en un contenedor ligero sin GPU, con requisitos de infraestructura mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `benchmark.py` para comparar la red entrenada con una red sin entrenar y con una heurística manual, pero la model card no reproduce cifras concretas de esa comparación.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: ninguna; no se requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y los pesos son un `.npz` de tamaño reducido.
- Despliegue: aplicación Gradio (`app.py`) ejecutada con Python; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del tamaño de la instancia de horarios y del número de reintentos de la búsqueda con retroceso.

## Comparativa con modelos similares

| Sistema | Enfoque | Restricciones duras | Garantía de optimalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `teuchi/qweqeqweqweqw` | DQN + búsqueda con retroceso | Máscara de acciones + `verify` | No | no disponible | Hugging Face (0 descargas) |
| CP-SAT (OR-Tools) | Programación por restricciones | Modelado explícito | Sí, con cota de optimalidad | Apache 2.0 | Google OR-Tools |
| ILP (p. ej. CBC, Gurobi) | Programación lineal entera | Modelado explícito | Sí, con cota de optimalidad | según solver | Amplia |

El propio autor recomienda CP-SAT o ILP para horarios densos con garantía de optimalidad, lo que sitúa a este repositorio como una alternativa exploratoria y no como sustituto de los solvers clásicos.

## Limitaciones y advertencias

- Una hora de carga equivale a una sola sesión; no se admiten sesiones dobles.
- No soporta preferencias de profesores ni franjas no disponibles.
- No contempla semanas pares e impares.
- No ofrece garantía de optimalidad; para horarios densos el autor remite a CP-SAT o ILP.
- Los pesos están acoplados a la versión del conjunto de características: una actualización del código invalida los `.npz` antiguos.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor.
- Sin descargas ni interacciones registradas: no hay evidencia de validación por terceros.
- El repositorio no incluye model card en inglés ni en castellano; la documentación está en ruso.
- Riesgo de alucinación no aplica (no genera texto), pero la calidad del horario depende de la distribución de instancias vista en entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/teuchi/qweqeqweqweqw
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
