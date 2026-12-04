# NoaHimesaka1873/LegalGenderRecognitionWithoutForcedMedicalProcedures

## Resumen

LegalGenderRecognitionWithoutForcedMedicalProcedures es un agente de reinforcement learning para Tetris Battle, no un modelo de lenguaje. Lo desarrolla el usuario de Hugging Face NoaHimesaka1873 en el contexto de la asignatura Understanding Machine Learning de la HUFS (Hankuk University of Foreign Studies, Corea del Sur) durante el curso 2026-2, y compite en una clasificación con el apodo `#신체침해강요없는성별정정`. El nombre del repositorio es una reivindicación política: en Corea del Sur las directrices del Tribunal Supremo siguen exigiendo esterilización forzada y cirugía genital irreversible para modificar el marcador de género legal, y la organización Rainbow Action litiga para eliminar esos requisitos.

Técnicamente se trata de una red residual convolucional de aproximadamente 2,4 millones de parámetros empaquetada en un único fichero ONNX de unos 9,2 MB. El modelo consume directamente fotogramas RGB de 384x640x3 y extrae en el propio grafo 8 canales espaciales del tablero más un vector de contexto de 64 dimensiones, de modo que no requiere un pipeline de preprocesado externo. Está entrenado con un pipeline que combina clonación de comportamiento, DAgger y PPO anclado con KL sobre un profesor de bitboard optimizado para batalla.

Su relevancia es limitada fuera del ámbito docente y del juego: no procesa lenguaje natural, no tiene capacidades multilingües ni de generación de texto, y su ventana de contexto no es aplicable en el sentido habitual. Resulta interesante como ejemplo compacto de agente con extracción de características dentro del grafo y latencia inferior a 4 ms en un solo hilo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TRe(n)sNet (Tetris/Trans Residual Network): CNN residual de 6 bloques con convoluciones axiales 5x1 y 1x5 y condicionamiento FiLM |
| Parametros totales | ~2,4 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: fotograma uint8 [1, 384, 640, 3] + contexto de 64 dimensiones) |
| Tipos de cuantizacion | no disponible (se distribuye como model.onnx, ~9,2 MB) |
| Idiomas soportados | no aplica (agente de juego, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (model.onnx, fichero unico) |

## Arquitectura y entrenamiento

La red es una CNN residual de 6 bloques con convoluciones axiales de 5x1 y 1x5, una eleccion que reduce el coste computacional frente a convoluciones cuadradas manteniendo el campo receptivo en las dos dimensiones del tablero. El condicionamiento FiLM inyecta el vector de contexto de 64 dimensiones en las activaciones intermedias, lo que permite que una misma red module su comportamiento segun el estado de la partida (pieza activa, hold, cola de siguientes piezas, basura pendiente y alturas del oponente). La extraccion de caracteristicas ocurre dentro del grafo ONNX: a partir del fotograma se generan 8 canales espaciales (locked, active, ghost, garbage, holes, row_fill, row_coord, col_coord) y el vector de contexto de 64 dimensiones, eliminando la necesidad de un preprocesador en Python.

El entrenamiento sigue tres etapas. Primero, clonacion de comportamiento sobre 4.000 partidas generadas por un profesor de bitboard optimizado para batalla (`StrongTeacher`), ejecutado en una RX 9070 XT con PyTorch en ROCm y `bfloat16`. Despues, dos rondas de DAgger para corregir el covariate shift en situaciones de pila alta, donde el profesor y el alumno divergen mas. Por ultimo, un calentamiento del critico seguido de PPO anclado con KL y Prioritized Fictitious Self-Play (PFSP) para estabilizar el entrenamiento contra una poblacion de oponentes. El resultado declarado es una latencia inferior a 4 ms en un solo hilo de CPU, sin penalizacion de tick.

## Capacidades

- Juego de Tetris Battle en tiempo real a partir de fotogramas RGB sin preprocesado externo.
- Extraccion de caracteristicas del tablero dentro del grafo ONNX (8 canales espaciales y contexto de 64 dimensiones).
- Condicionamiento por contexto de juego mediante FiLM: pieza activa, hold, siguientes cinco piezas, basura pendiente y estado del oponente.
- Inferencia de baja latencia en CPU (menos de 4 ms por fotograma en un hilo).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni uso como agente conversacional.
- No tiene capacidades multilingues, de vision general, audio ni generacion de texto.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Agente de referencia para Tetris Battle: el modelo se puede cargar en ONNX Runtime y alimentar con capturas de pantalla del juego para generar acciones en tiempo real, aprovechando la extraccion de caracteristicas integrada en el grafo.
- Docencia de reinforcement learning: sirve como ejemplo completo de un pipeline BC + DAgger + PPO con self-play en un entorno con estado parcialmente observable, adecuado para asignaturas de aprendizaje por refuerzo.
- Benchmark de latencia en CPU: con menos de 4 ms por inferencia en un solo hilo, es util para comparar runtimes de ONNX (ONNX Runtime, OpenVINO) en tareas de vision de baja resolucion.
- Estudio de condicionamiento FiLM: el modelo ilustra como inyectar un vector de contexto tabular en una CNN de vision, patron reutilizable en otros dominios con estado auxiliar.
- Base para experimentos de self-play: la configuracion PFSP y el anclaje KL documentados permiten reproducir o modificar el esquema de entrenamiento contra poblaciones de oponentes.
- Prueba de despliegue ONNX en entornos sin GPU: al ser un unico fichero de 9,2 MB, se puede empaquetar en contenedores ligeros o en dispositivos de borde para inferencia de vision en tiempo real.
- Ejemplo de extraccion de caracteristicas in-graph: util para quienes quieran mover el preprocesado de Python a ONNX y reducir dependencias en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una latencia inferior a 4 ms en un solo hilo de CPU y ausencia de penalizacion de tick; no se aportan metricas de win rate, puntos por minuto ni comparaciones numericas con otros agentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el modelo de 9,2 MB ocupa un espacio despreciable (por debajo de 100 MB incluyendo buffers de activacion a 384x640).
- GPU recomendadas: cualquiera con soporte ONNX Runtime; el entrenamiento se realizo en una AMD RX 9070 XT con ROCm, pero la inferencia no requiere GPU.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor reporta menos de 4 ms por inferencia en un solo hilo de CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), OpenVINO, TensorRT y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: menos de 4 ms por fotograma en un hilo de CPU, sin penalizacion de tick; el throughput exacto en otros runtimes no esta disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes de Tetris Battle ni referencias con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Tetris Battle; no es un modelo de lenguaje y no puede usarse para tareas de texto, codigo o conversacion.
- La licencia no esta especificada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No se declaran sesgos, pero al entrenarse contra un profesor de bitboard concreto y una poblacion de self-play limitada, el comportamiento puede estar sobreajustado a ese estilo de juego.
- Riesgo de alucinacion no aplica en el sentido de lenguaje, pero si existe riesgo de acciones erroneas en estados de tablero no vistos durante el entrenamiento (especialmente pilas altas).
- Depende de la resolucion y el formato exactos del fotograma (384x640x3, uint8); cambios en la captura o en la interfaz del juego pueden degradar la extraccion de caracteristicas in-graph.
- El repositorio indica un tamano de 0.0 GB y cero descargas, lo que sugiere que el fichero puede no estar disponible publicamente o que las metricas aun no se han actualizado.
- No hay informacion sobre idiomas porque el modelo no procesa lenguaje; la unica referencia cultural es el nombre del repositorio y el apodo de la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoaHimesaka1873/LegalGenderRecognitionWithoutForcedMedicalProcedures
- Rainbow Action (campana citada en la model card): https://rainbowaction.kr/
