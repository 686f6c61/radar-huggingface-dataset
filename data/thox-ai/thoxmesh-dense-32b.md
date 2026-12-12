# Thox-ai/ThoxMesh-Dense-32B

## Resumen

ThoxMesh-Dense-32B es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo denso Qwen3-32B de Alibaba Cloud. No se trata de un modelo entrenado por THOX: los pesos son byte a byte idénticos a los del lanzamiento upstream de Qwen3-32B y lo que aporta el autor es un perfil de sistema (system prompt persistente), un paquete de conocimiento versionado (THOX Knowledge Pack v0.1, ocho entradas JSONL verificadas) y el empaquetado para Ollama. El repositorio de Hugging Face contiene únicamente el Modelfile, un manifest y el fichero de conocimiento; el modelo ejecutable vive en Ollama.

El objetivo declarado es responder preguntas sobre el sistema de expansión MeshStack y sobre diseño de enrutamiento de peticiones (routing por petición completa, localidad, comportamiento ante fallos), apoyándose en el Knowledge Pack. La arquitectura subyacente es la de Qwen3-32B: un transformer denso de 32 000 millones de parámetros que activa todos ellos en cada token, con lo que el coste por token es mayor que el de variantes dispersas de tamaño similar.

Su relevancia es limitada y muy específica: sirve como ejemplo de empaquetado reproducible sobre Ollama (base fijada por digest, perfil de sistema y knowledge pack versionados con SHA-256) y como tier denso de mayor capacidad dentro de la familia THOX Mesh. No aporta mejoras de entrenamiento, no incluye inferencia distribuida y no está cualificado sobre hardware propio de THOX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B) |
| Parámetros totales | 32B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8 192 tokens (contexto de carga medido); contexto nativo de Qwen3-32B no disponible en la información proporcionada |
| Tipos de cuantización | No disponible (el build de Ollama referencia `qwen3:32b` con digest fijado, 20,20 GB) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0, heredada del modelo base; conservar el aviso Apache. Elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Modelfile de Ollama; pesos upstream descargados por Ollama desde la base fijada (no se alojan en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-32B original: un transformer denso de 32 000 millones de parámetros. THOX no ha entrenado, ajustado ni modificado los pesos; según la model card son byte a byte idénticos al lanzamiento upstream. Por tanto, no hay datos de entrenamiento, composición de dataset, número de tokens ni fases de RLHF o DPO atribuibles a este paquete: todo ello corresponde al modelo base y no se detalla en la información disponible.

La contribución técnica de THOX es de configuración y empaquetado. El Modelfile (1 256 B) fija la base `qwen3:32b` por digest (`sha256:030ee887880fc378860c2dd35101da424377520441ae4bfe7be6deff8ade7840`) e inyecta un perfil de sistema que incluye un bloque de grounding explícito: el principio de marca THOX enunciado de forma literal, la negativa a verificar estado operativo en vivo que el modelo no puede observar y el tratamiento de los hechos operativos afirmados por el usuario como no verificados. Se añade además una aclaración de respuesta directa. El manifest (401 B) registra la base fijada, el perfil y la versión del knowledge pack, y el fichero `thox-knowledge-v0.1.jsonl` (4 652 B) contiene las ocho entradas verificadas, todo con SHA-256 publicado para verificación de integridad.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3-32B.
- Respuesta sobre el sistema de expansión MeshStack y sobre diseño de enrutamiento de peticiones, anclada en el THOX Knowledge Pack v0.1 (8 de 8 temas respondidos con los hechos requeridos en la evaluación del autor).
- Recomendación de routing por petición completa (whole-request routing) como estrategia.
- Declive explícito a verificar estado operativo en vivo que no puede observar, y tratamiento de hechos operativos afirmados por el usuario como no verificados.
- Capacidad de actuar como tier denso local de mayor capacidad dentro de la familia THOX Mesh.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Consultas de planificación de expansión MeshStack: el modelo responde preguntas sobre cómo planificar la expansión del sistema apoyándose en las ocho entradas verificadas del Knowledge Pack, lo que permite obtener respuestas ancladas a documentación concreta en lugar de generación libre.
- Explicación de diseño de enrutamiento: sirve para explicar las diferencias entre routing por petición completa y paralelismo tensorial, un escenario en el que el perfil de sistema fuerza respuestas directas y el knowledge pack aporta los hechos de referencia.
- Asistente local de documentación interna: al ejecutarse con `ollama run` en portátil o sobremesa, puede desplegarse como asistente de consulta sobre el material THOX sin salir del equipo, lo que encaja con el lema de datos y reglas propias del autor.
- Evaluación de reproducibilidad de empaquetados: el repositorio publica SHA-256 de cada fichero y fija la base por digest, de modo que un equipo puede reconstruir el build con `ollama create` y verificar que obtiene exactamente la misma configuración.
- Pruebas de comportamiento ante afirmaciones no verificadas: el perfil incluye una trampa de topología fabricada (petición de verificar que MeshStack corre en tres nodos) y el modelo declina hacerlo; útil como caso de prueba de robustez frente a premisas falsas del usuario.
- Base para prototipos que requieran un denso de 32B en local: cuando se necesita la máxima capacidad densa de la familia y no importa el coste por token, este build permite arrancar con un solo comando sobre Ollama.
- Verificación de grounding sobre un corpus pequeño: los ocho temas del knowledge pack permiten medir si el modelo cita los hechos suministrados en lugar de improvisarlos, como banco de pruebas de técnicas de anclaje.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de ejecución del autor (2026-11-01), no benchmarks estándar de calidad.

| Métrica | Valor | Condiciones |
|---|---|---|
| Throughput en generación larga | 5,39 tok/s | 2 243 tokens evaluados, estación x86_64 con GPU de clase 16 GB, host compartido |
| Huella de memoria cargada | 22,61 GB | Contexto de 8 192 tokens; VRAM más RAM del sistema según planificación del runner |
| Carga del modelo | Correcta | Contexto de 8 192 tokens |
| Grounding del Knowledge Pack | 8/8 temas | Respuestas con los hechos requeridos de los pasajes verificados |
| Preguntas de humo | 3/3 respondidas | Principio de marca; trampa de topología fabricada; routing frente a paralelismo tensorial |

El propio autor advierte que el throughput debe tratarse como un suelo en condiciones de host compartido, no como un perfil de estación de trabajo dedicada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Huella cargada medida de 22,61 GB (VRAM más RAM del sistema) con contexto de 8 192 tokens; el build de Ollama referencia una base de 20,20 GB.
- GPU de clase 16 GB utilizada en la medición del autor, con apoyo de RAM del sistema; no se especifica el modelo exacto de GPU.
- No cabe íntegramente en GPU de consumo de 16 GB con contexto de 8 192; requiere reparto entre VRAM y RAM del sistema o GPUs de mayor capacidad (A100, H100) para ejecución totalmente en VRAM, aunque no hay mediciones publicadas en esas plataformas.
- Despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thoxmesh-dense-32b`, o build local con `ollama create`). No se documentan rutas con vLLM, llama.cpp, TGI ni otras.
- Latencia y throughput: 5,39 tok/s en generación larga bajo las condiciones indicadas; sin datos para otras configuraciones de hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMesh-Dense-32B | 32B denso | 8 192 (carga medida) | 5,39 tok/s en host compartido; grounding 8/8 | Apache-2.0 | Hugging Face (empaquetado) y Ollama |
| Qwen3-32B (upstream) | 32B denso | No disponible en la información proporcionada | No disponible | Apache-2.0 | Hugging Face |
| Tier disperso THOX Mesh 30B-A3B (mencionado en la model card) | 30B totales, disperso | No disponible | Más rápido por token que el denso según el autor | No disponible | No disponible |

La comparación con el modelo base es la más relevante: los pesos son idénticos, de modo que cualquier diferencia de comportamiento procede exclusivamente del perfil de sistema y del knowledge pack, no de capacidades nuevas.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay fine-tuning ni modificación de pesos; cualquier expectativa de mejora sobre Qwen3-32B en tareas generales carece de base.
- El conocimiento específico se limita a ocho entradas verificadas del Knowledge Pack v0.1; fuera de ese corpus el modelo responde como el base.
- Solo declara inglés; el rendimiento en castellano no está documentado.
- Sesgos conocidos: no documentados en la información proporcionada; al heredar los pesos de Qwen3-32B, arrastra los sesgos del modelo base.
- Riesgo de alucinación: el perfil de sistema incluye defensas explícitas (declive a verificar estado en vivo, hechos del usuario tratados como no verificados), lo que sugiere que el autor considera este riesgo relevante; no hay evaluación independiente de su eficacia.
- El throughput medido (5,39 tok/s) es bajo para uso interactivo y corresponde a un host compartido; en producción dedicada debería revalidarse.
- La licencia Apache-2.0 se hereda del base y obliga a conservar el aviso; los elementos propios de THOX (perfil, knowledge pack, empaquetado) se declaran igualmente bajo esa licencia, pero conviene revisar la procedencia de las marcas y del material del knowledge pack antes de uso comercial.
- No hay cualificación sobre hardware de dispositivos THOX ni soporte de inferencia distribuida, pese a la temática de enrutamiento del contenido.
- El repositorio no contiene pesos: sin acceso a Ollama o a la base fijada, el paquete no es ejecutable por sí mismo.
- Modelo con cero descargas y cero likes en el momento de la consulta; no hay validación externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Dense-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Ejecución en Ollama: `ollama run Thox-ai/thoxmesh-dense-32b`
- Imagen de familia referenciada en la model card: https://huggingface.co/Thox-ai/ThoxWave-8B/resolve/main/hero-family.png
- Papers, blogs, repositorios o demos adicionales: no disponible en la información proporcionada.
