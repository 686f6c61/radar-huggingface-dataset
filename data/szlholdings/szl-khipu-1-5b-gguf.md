# SZLHOLDINGS/SZL-Khipu-1.5B-GGUF

## Resumen

SZL-Khipu-1.5B-GGUF es la distribución en formato GGUF del modelo SZL-Khipu-1.5B, un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct desarrollado por SZLHOLDINGS. El modelo está diseñado para una tarea muy concreta: proponer planes de recuperación (retrieval) en formato JSON sobre un conjunto de identificadores (handles) que le suministra un controlador externo. No ejecuta los planes, no autoriza accesos y no emite recibos firmados; su función es estrictamente propositiva dentro de una arquitectura donde la autorización y la ejecución recaen en el controlador.

Con 1.543.714.304 parámetros y una licencia Apache 2.0, se presenta como un artefacto de investigación con promoción a producción bloqueada por el propio autor. La model card indica explícitamente que el modelo padre registra un resultado de abstención de 2/6 en su evaluación held-out, un fallo que la cuantización no resuelve. Es relevante ahora porque ilustra un patrón creciente de modelos pequeños y especializados con contratos de salida estrictos, publicados junto a recibos de evidencia firmados y con un énfasis explícito en la trazabilidad y la verificación de artefactos.

La información disponible es limitada: no se detallan la composición del dataset de entrenamiento, los hiperparámetros ni resultados comparativos post-cuantización. La ficha refleja únicamente lo que la model card y los metadatos del repositorio declaran.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-1.5B-Instruct) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct y se distribuye como ajuste fino sobre esa base. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La tarea objetivo es la generación de un plan de recuperación en JSON a partir de una consulta y un conjunto de handles candidatos, con dos salidas posibles: NAVIGATE o ABSTAIN.

El repositorio incluye recibos de entrenamiento y evaluación firmados con Ed25519 sobre JSON canónico, junto con una clave pública declarada por el repositorio. La revisión de publicación indica que las firmas validaron contra esa clave, aunque la identidad externa del firmante no se establece de forma independiente. La evaluación held-out registrada para el modelo pre-cuantizado reporta validez de plan 11/11, grounding 4/5 y abstención 2/6. Estos resultados pertenecen al artefacto evaluado y no establecen el comportamiento de los ficheros GGUF derivados.

## Capacidades

- Generación de planes de recuperación en JSON sobre handles suministrados por el controlador, con salida NAVIGATE o ABSTAIN.
- Generación de texto conversacional heredada de la base Qwen2.5-1.5B-Instruct.
- Modo proposal-only: propone planes pero no ejecuta ni autoriza accesos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el alcance declarado es la propuesta de un único plan.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales: ninguna adicional declarada (sin visión, audio ni modo thinking).

## Casos de uso

- Investigación sobre planificación de recuperación: el modelo propone un plan JSON a partir de una consulta y handles candidatos, lo que permite estudiar cómo modelos pequeños estructuran decisiones de navegación frente a abstención.
- Evaluación de contratos de salida estrictos: sirve para medir la tasa de validez de planes JSON en un pipeline controlado, con la salvedad del fallo de abstención documentado (2/6).
- Demostraciones educativas de arquitecturas proposal-only: ilustra cómo separar la propuesta del modelo de la autorización y ejecución del controlador, útil en docencia sobre sistemas con separación de privilegios.
- Pruebas de verificación de artefactos: el repositorio incluye hashes SHA-256 y revisiones fijadas, lo que lo convierte en un caso práctico para ejercitar flujos de descarga verificada y comprobación de integridad en CI.
- Experimentación con cuantizaciones en llama.cpp: permite comparar el comportamiento de F16, Q8_0, Q5_K_M y Q4_K_M sobre la misma tarea, aunque el autor no publica ranking de calidad ni de velocidad.
- Despliegue local en CPU con Ollama: el tamaño de Q4_K_M (986.047.904 bytes) permite ejecutar el modelo en equipos sin GPU para experimentos de laboratorio, siempre con validación independiente de la pertenencia de los handles.

## Benchmarks y rendimiento

| Evaluación (modelo pre-cuantizado) | Resultado |
|---|---|
| Validez de plan | 11/11 |
| Grounding | 4/5 |
| Abstención | 2/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluaciones comparativas post-cuantización en la información disponible. El autor declara explícitamente que no establece ningún ranking de calidad, velocidad o memoria de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el tamaño de fichero orientativo es de 3,09 GB en F16, 1,65 GB en Q8_0, 1,13 GB en Q5_K_M y 0,99 GB en Q4_K_M. El tamaño de fichero no equivale a memoria pico en ejecución.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con al menos unos pocos GB de VRAM libre para las cuantizaciones Q4_K_M y Q5_K_M, aunque el autor no publica mediciones de memoria en ejecución.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama mediante Modelfile apuntando al fichero verificado, y descarga vía hf download con revisión fijada.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SZL-Khipu-1.5B-GGUF | 1,54 B | no disponible | Apache 2.0 | Proposal-only de planes de retrieval |
| Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en esta ficha | Apache 2.0 | Instrucción general |
| Modelos de retrieval-planning especializados | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparativas de rendimiento frente a alternativas. La comparación con Qwen2.5-1.5B-Instruct es estructural (es su base), no de rendimiento.

## Limitaciones y advertencias

- Fallo de abstención documentado: el modelo padre registra 2/6 en abstención, lo que indica que tiende a no abstenerse cuando debería. La cuantización no corrige este bloqueo de publicación.
- Uso exclusivamente proposal-only: el modelo no autoriza accesos, no ejecuta planes y no emite recibos firmados; el controlador conserva toda la autoridad.
- Promoción a producción bloqueada por el autor; el artefacto se etiqueta como research y proposal-only.
- Sin evaluación comparativa post-cuantización: no hay datos de calidad, velocidad ni memoria en ejecución para los ficheros GGUF.
- Idiomas: solo inglés según los metadatos; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación: al generar handles o rutas no presentes en el conjunto candidato, es imprescindible validar la pertenencia de los handles de forma independiente.
- Verificación de artefactos: el autor recomienda fijar una revisión exacta y comprobar el hash SHA-256 antes de usar; nunca importar una descarga no verificada en Ollama.
- Firmas: los recibos Ed25519 validaron contra la clave declarada por el repositorio, pero la identidad externa del firmante no está establecida de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones de alcance (proposal-only, sin autorización ni ejecución) son advertencias funcionales, no cláusulas de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- Revisión revisada del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/tree/7c39154b22ccb5e2151b4dd53e0d36965dfbc920
- Registro de publicación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/blob/7c39154b22ccb5e2151b4dd53e0d36965dfbc920/publication.json
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Command Lab (demo): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Repositorio de construcción: https://github.com/szl-holdings/szl-forge/tree/main/khipu-gguf
- Evidencia de la model card: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-gguf/card/README.md
- Receta de servicio: https://github.com/szl-holdings/szl-serve
