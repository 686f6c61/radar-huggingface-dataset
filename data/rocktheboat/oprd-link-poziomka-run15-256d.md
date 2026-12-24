# RockTheBoat/OPRD-Link-Poziomka-Run15-256D

## Resumen

OPRD-Link-Poziomka-Run15-256D es un adaptador de entrenamiento publicado por el usuario RockTheBoat que implementa un esquema de destilación por transporte óptimo entre un modelo docente denso de 40 bloques (Instruktor Lotnictwa 7B 2) y un modelo estudiante MoE de 16 bloques y 256 dimensiones (Poziomka Run15, step 5214). No es un modelo generativo en sí: el fichero principal, `link.pt`, contiene dos planes de transporte congelados que mapean cada bloque del estudiante a una distribución sobre los bloques del docente.

La relevancia técnica está en cómo resuelve el desajuste estructural entre docente y estudiante: en lugar de una correspondencia uno a uno entre capas, aprende una asignación probabilística usando transporte de Sinkhorn balanceado (ε = 0,05), con dos señales independientes (estados ocultos y cambios en el residual stream) y bases PCA propias por par de bloques. El resultado son dos matrices de planes de transporte que se mantienen fijas durante el entrenamiento del estudiante.

El repositorio ocupa aproximadamente 0,8 GB y contiene únicamente los artefactos del adaptador (`link.pt`, `report.json`, `manifest.json`) junto con la imagen de diagnóstico de los planes. El modelo no puede generar texto ni fusionarse como LoRA; el estudiante entrenado sí se ejecuta de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de destilacion (transporte optimo entre bloques); docente denso de 40 bloques, estudiante MoE de 16 bloques |
| Parametros totales | 4,12B (estudiante Poziomka Run15); docente no disponible en esta ficha |
| Parametros activos | ~1,15B (estudiante MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto `link.pt` en formato propio `oprd-link-1`) |
| Idiomas soportados | pl (polaco) |
| Licencia | No disponible |
| Formato de pesos | `link.pt` (formato `oprd-link-1`), `report.json`, `manifest.json` |

## Arquitectura y entrenamiento

El adaptador opera sobre un estudiante MoE de 16 bloques con 256 dimensiones y 4,12B de parámetros totales (~1,15B activos), destilado desde un docente denso de 40 bloques. El mecanismo central es un plan de transporte óptimo que, para cada bloque del estudiante, define una distribución sobre los 40 bloques del docente. Se calculan dos planes distintos: uno sobre los estados ocultos producidos por cada bloque y otro sobre el cambio que cada bloque introduce en el residual stream. Cada señal dispone de bases PCA independientes, mapas de Procrustes ortogonal y factores de escala para los 640 pares de bloques posibles, con cuatro permutaciones por par que reorganizan las coordenadas en 32 grupos de ocho. El emparejamiento usa estadísticas de pesos y activaciones, incluyendo características de routing del MoE.

El proceso de calibración generó una respuesta por conversación sobre 4.096 prompts de entrenamiento en polaco, con temperatura 1 y hasta 256 tokens nuevos, muestreando hasta 64 posiciones por respuesta. El conjunto se dividió en 3.276 conversaciones (197.047 posiciones) para el ajuste y 820 conversaciones (49.667 posiciones) para la estimación del transporte. El transporte de Sinkhorn balanceado usa ε = 0,05 y peso de gap de 1. Los dos planes permanecen congelados durante el entrenamiento posterior del estudiante.

Como diagnóstico de calibración, el coseno medio entre todos los pares es 0,62399 en ajuste y 0,62419 en held-out para estados ocultos (0,35761 y 0,35458 para cambios en el residual), frente a 0,01734 y 0,01352 del control con tokens desplazados cíclicamente. El coseno ponderado por transporte sube a 0,67745 y 0,40442. El número efectivo de bloques docentes por bloque estudiante es 28,97 (estados ocultos) y 25,59 (residual), y los dos planes comparten el 82,34 % de su masa.

## Capacidades

- Generación de planes de transporte óptimo entre bloques de un docente y un estudiante de arquitecturas distintas (densa frente a MoE).
- Supervisión dual: estados ocultos y cambios en el residual stream como señales independientes.
- Calibración reproducible con split disjunto por conversación y control de tokens desplazados.
- Inspección programática del adaptador mediante `load_link` y acceso a las matrices `plan` de cada señal.
- No genera texto, no es un LoRA fusionable y no puede usarse como modelo de inferencia.
- Dirigido exclusivamente al par de checkpoints indicado y a vocabularios con token IDs compartidos.

## Casos de uso

- Destilación de un estudiante MoE compacto a partir de un docente denso de mayor profundidad: el adaptador asigna cada uno de los 16 bloques del estudiante a una combinación ponderada de los 40 bloques del docente, permitiendo aprovechar la supervisión completa del docente.
- Investigación en transferencia de conocimiento entre arquitecturas heterogéneas: los planes de transporte hacen explícito qué bloques del docente informan a cada bloque del estudiante, algo útil para analizar cómo se redistribuye el conocimiento en modelos MoE.
- Reproducción de experimentos de destilación con transporte de Sinkhorn: el repositorio incluye `manifest.json` con hashes y ajustes de calibración, lo que facilita reproducir exactamente la configuración usada.
- Ajuste de un modelo para una tarea o dominio concreto (en este caso, prompts en polaco): el estudiante puede entrenarse con los planes congelados sin necesidad de recalibrar si se mantiene el mismo par de checkpoints.
- Auditoría de correspondencia entre capas: los diagnósticos de coseno y el número efectivo de bloques docentes por bloque estudiante permiten validar que el transporte aprendido no es trivial (frente al control con tokens desplazados).
- Base para experimentos de destilación con routing supervisado: el emparejamiento incorpora características de routing del MoE, útil si se quiere estudiar cómo se alinea el enrutado del estudiante con el docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye diagnósticos de calibración del propio transporte, recogidos en la sección de arquitectura: cosenos medios (0,624 / 0,357), coseno ponderado (0,677 / 0,404), control desplazado (0,017 / 0,014), bloques docentes efectivos (28,97 / 25,59) y solapamiento de masa entre planes (82,34 %). La model card indica explícitamente que la calidad de las respuestas y la transferencia de conocimiento requieren una evaluación separada con la herramienta Łodyga.

## Requisitos de hardware

- Inferencia: no aplica al adaptador, que no genera texto. El coste corresponde al entrenamiento del estudiante y a la ejecución del docente y del estudiante simultáneamente durante la destilación.
- El estudiante MoE tiene 4,12B de parámetros totales y ~1,15B activos; el docente es denso con 40 bloques y no se especifica su tamaño exacto en la información disponible.
- VRAM estimada: no disponible en la información proporcionada.
- La carga del adaptador para inspección se ejecuta en CPU (`load_link(path, "student", "cpu")`), por lo que el diagnóstico de los planes no necesita GPU.
- No se indican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput.
- El entrenamiento requiere un rig configurado y la variable `LINK_ADAPTER` apuntando a la ruta de `link.pt`; el cargador verifica hashes de los checkpoints.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de destilación MoE mediante transporte óptimo entre bloques. Los checkpoints involucrados (docente Instruktor Lotnictwa 7B 2 y estudiante Poziomka Run15) son referenciados en la model card, pero no se aportan datos para una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de generación: `link.pt` no produce texto, no se puede fusionar como LoRA y solo funciona como adaptador de entrenamiento.
- El adaptador está calibrado para un par concreto de checkpoints con token IDs compartidos; cambiar cualquiera de los dos modelos exige recalibrar.
- Los diagnósticos publicados miden calibración, no calidad: la card advierte explícitamente de que la calidad de las respuestas y la transferencia de conocimiento necesitan evaluación independiente.
- Licencia no disponible para el adaptador; las condiciones de uso dependen de las model cards de los modelos originales.
- El repositorio no incluye prompts ni secuencias generadas, por lo que la reproducibilidad completa de la calibración depende del código fuente.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- El idioma de entrenamiento es el polaco; no se ha documentado un rendimiento multilingüe.
- El tamaño declarado del repo (0,8 GB) corresponde principalmente al fichero `link.pt`; no está claro si incluye los checkpoints o solo los mapas congelados, lo que conviene verificar antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/OPRD-Link-Poziomka-Run15-256D
- Docente: https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf
- Estudiante: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Repositorio OPRD-Link: https://github.com/adamo1139/OPRD-Link
- Instrucciones de entrenamiento: https://github.com/adamo1139/OPRD-Link#trening-ucznia
- Borrador de investigación en polaco: https://github.com/adamo1139/OPRD-Link/blob/main/WIP_OPRD_Link.md
- Herramienta de evaluación Łodyga: https://github.com/adamo1139/lodyga
