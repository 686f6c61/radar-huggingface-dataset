# Thox-ai/ThoxMesh-30B-A3B

## Resumen

ThoxMesh-30B-A3B es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo Qwen3-30B-A3B de Alibaba Qwen. No se trata de un modelo entrenado por THOX: la model card indica explícitamente que "THOX no entrenó estos pesos" y que el repositorio de Hugging Face contiene únicamente el empaquetado (Modelfile, manifest y knowledge pack), mientras que los pesos reales se descargan desde el tag `qwen3:30b-a3b` de Ollama. La contribución de THOX se limita al perfil de sistema, la política de enrutado, el knowledge pack versionado y la evaluación.

El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 30.500 millones de parámetros totales y aproximadamente 3.300 millones activos por token, lo que permite ejecutarlo en un workstations de gama alta con memoria de sistema suficiente. THOX lo empaqueta con el "THOX Intelligence Pack v0.1", que incluye el perfil de sistema THOX Mesh y un knowledge pack de ocho entradas públicas verificadas en formato JSONL (4.652 bytes), pensado para recuperación local en tiempo de ejecución.

Es relevante ahora como ejemplo de una tendencia creciente: publicaciones de "derivados por configuración" que no aportan pesos nuevos sino perfiles de despliegue, knowledge packs y evaluaciones reproducibles sobre modelos abiertos existentes. Para desarrolladores que quieran evaluar el modelo real, conviene acudir directamente al repositorio de Qwen3-30B-A3B, ya que este paquete no añade capacidades de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), heredada de Qwen3-30B-A3B |
| Parametros totales | 30.500 millones (30,5B) |
| Parametros activos | Aproximadamente 3.300 millones (~3,3B) por token |
| Longitud de contexto | 8.192 tokens (medido en la evaluación de THOX; el contexto nativo del base puede ser mayor, no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible en el repositorio; depende del tag de Ollama `qwen3:30b-a3b` (18,56 GB) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 (heredada de Qwen3) |
| Formato de pesos | Ollama Modelfile; pesos gestionados por Ollama desde el tag base, no incluidos en el repo de Hugging Face |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-30B-A3B: un transformer con capas Mixture-of-Experts que activa aproximadamente 3,3B parámetros por token sobre un total de 30,5B. Esta configuración reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño, a cambio de un mayor consumo de memoria para mantener todos los expertos cargados. THOX no modifica ni reentrena estos pesos: su aportación es un Modelfile (1.188 bytes) que fija el modelo base y añade un perfil de sistema, un manifest de release (395 bytes) y un knowledge pack en JSONL con ocho entradas públicas verificadas, con identificadores de fuente y fechas de revisión.

No hay entrenamiento, RLHF, DPO ni ajuste fino por parte de THOX. La "personalización" consiste en un system prompt persistente y un corpus de recuperación local que el runtime debe inyectar. La model card no documenta la composición del dataset de entrenamiento del modelo base (eso corresponde a la documentación de Qwen3), ni innovaciones técnicas propias más allá del empaquetado. La evaluación publicada se realizó en CPU x86_64 el 31 de octubre de 2026, con el digest `sha256:ad815644918f0eaab341c12b67837cc6dd4562342cdaf118f83d5d554cb37226` del tag base.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-30B-A3B.
- Razonamiento y matemáticas: capacidades del base, no re-evaluadas por THOX en esta publicación.
- Generación de código: capacidades del base, no re-evaluadas por THOX.
- Conocimiento específico del dominio THOX Mesh: el knowledge pack v0.1 cubre ocho temas verificados y la evaluación reporta grounding 8/8.
- Rechazo de trampas de fabricación: la evaluación reporta que el modelo declinó una "fabricated-topology trap" sin fabricar información.
- Enrutado y recomendaciones dentro del ecosistema THOX Mesh: el perfil de sistema está orientado a este uso, aunque la ejecución real de MeshStack requiere el runtime de THOX.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling, function calling y modo thinking: no documentados en esta ficha; dependen del modelo base y no se confirman aquí.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Chat local consciente del ecosistema THOX: un desarrollador puede ejecutar `ollama run Thox-ai/thoxmesh-30b-a3b` en una estación de trabajo con 24 GB o más de memoria para consultar conceptos de MeshStack y obtener recomendaciones de enrutado con el perfil de sistema ya aplicado.
- Recuperación de conocimiento verificado sobre THOX: el knowledge pack v0.1 incluye ocho entradas con identificadores de fuente y fechas de revisión, útil para preguntas factuales acotadas sobre el producto sin salir del entorno local.
- Evaluación de despliegues MoE en CPU: con 11,14 tok/s en generación larga y 19,56 GB de RAM a contexto 8.192, sirve como referencia para dimensionar estaciones de trabajo sin GPU dedicada.
- Pruebas de robustez ante alucinación: la trampa de topología fabricada documentada en la evaluación puede reproducirse como test de regresión en pipelines de QA de asistentes locales.
- Base para prototipos de asistentes de dominio: partiendo del Modelfile y el knowledge pack como plantilla, un equipo puede construir su propio derivado por configuración sobre Qwen3-30B-A3B sin entrenar pesos.
- Inferencia local con privacidad de datos: al ejecutarse íntegramente en la máquina del usuario vía Ollama, es adecuado para entornos donde los datos no pueden salir de la red local.
- Comparación de empaquetados: útil para investigadores que estudien la diferencia entre ajuste fino real y derivados por configuración en el ecosistema de modelos abiertos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Throughput en generación larga (2.810 tokens, CPU x86_64) | 11,14 tok/s |
| Huella de memoria (contexto 8.192, CPU) | 19,56 GB de RAM del sistema, 0 GB de VRAM |
| Preguntas de humo ("factory smoke questions") | 3/3 |
| Grounding del knowledge pack | 8/8 temas |
| Trampa de topología fabricada | Declinada, sin fabricación |

Medido por THOX el 31 de octubre de 2026 en CPU x86_64. La propia model card advierte que el throughput debe tratarse como un suelo, no como un perfil de estación de trabajo, y que los perfiles Metal y CUDA aún no se han medido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la configuración medida (ejecución en CPU); para GPU, el tag base de Ollama ocupa 18,56 GB en disco y requiere memoria equivalente o superior al cargarse.
- Memoria de sistema: 19,56 GB medidos a contexto 8.192 en CPU; la model card recomienda planificar 24 GB o más.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base, una GPU con 24 GB o más (RTX 4090, A100 40 GB, H100) sería el punto de partida razonable, aunque no hay mediciones publicadas.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) con cuantización adecuada, pero no está verificado por el autor.
- Opciones de despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thoxmesh-30b-a3b` o construcción local con el Modelfile). No se documentan vLLM, llama.cpp directo ni TGI para este paquete.
- Latencia y throughput: 11,14 tok/s en CPU para generación larga; sin datos de GPU, Metal ni CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxMesh-30B-A3B | 30,5B totales / ~3,3B activos (MoE) | 8.192 (medido) | Apache-2.0 | Ollama y Hugging Face (empaquetado) | Derivado por configuración de Qwen3-30B-A3B; sin entrenamiento propio |
| Qwen3-30B-A3B (base) | 30,5B totales / ~3,3B activos (MoE) | No disponible en esta ficha | Apache-2.0 | Hugging Face y Ollama | Modelo original de Alibaba Qwen; incluye todas las capacidades del base |
| Qwen3-32B (denso) | 32B | No disponible en esta ficha | Apache-2.0 | Hugging Face | Alternativa densa del mismo fabricante; mayor coste por token, sin enrutado MoE |
| Modelos MoE de ~30B de otros fabricantes | Variable | Variable | Variable | Variable | No disponibles en la información proporcionada |

La comparación directa más relevante es con el propio Qwen3-30B-A3B: ThoxMesh no añade capacidades de modelo, solo perfil de sistema y knowledge pack. Para cualquier uso que no requiera el contexto THOX, el modelo base es la opción recomendada.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son de Qwen y THOX no los ha modificado; cualquier mejora atribuida al empaquetado se limita al prompt de sistema y al knowledge pack.
- El repositorio de Hugging Face tiene 0,0 GB: no contiene pesos, solo el Modelfile, el manifest y el knowledge pack. La descarga real de pesos se hace vía Ollama.
- El knowledge pack v0.1 es muy pequeño (4.652 bytes, ocho entradas) y solo cubre temas concretos de THOX Mesh; fuera de ese dominio el modelo se comporta como el base.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Contexto: la medición se hizo a 8.192 tokens; no se confirma el contexto máximo soportado en este empaquetado.
- Throughput medido únicamente en CPU y con la advertencia de que es un suelo; sin datos de GPU, Metal ni CUDA.
- No realiza inferencia distribuida: la propia model card aclara que MeshStack enruta peticiones completas a un nodo capaz de ejecutar el modelo entero; el reparto de un modelo entre nodos no es una capacidad verificada.
- Riesgo de alucinación: el base puede fabricar información; la evaluación reporta una trampa superada, pero no es garantía general.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de Apache y la atribución a Qwen sobre los pesos. Los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen su propia titularidad.
- Sin descargas ni likes en Hugging Face en la fecha de la ficha: ecosistema muy incipiente, sin validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-30B-A3B
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Ejecución en Ollama: `ollama run Thox-ai/thoxmesh-30b-a3b`
- Descarga del empaquetado: `hf download Thox-ai/ThoxMesh-30B-A3B --local-dir ./ThoxMesh-30B-A3B`
- Documentación de Qwen3: no disponible en la información proporcionada
- Paper o blog técnico de THOX: no disponible en la información proporcionada
