# SZLHOLDINGS/SZL-Khipu-1.5B-GGUF

## Resumen

SZL-Khipu-1.5B-GGUF es la versión cuantizada en formato GGUF de SZL-Khipu-1.5B, un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5B) desarrollado por SZLHOLDINGS. Se trata de un fine-tune de Qwen/Qwen2.5-1.5B-Instruct orientado a una tarea muy concreta: proponer planes de recuperación (retrieval plans) en formato JSON sobre un conjunto de identificadores candidatos ("handles") suministrados por un controlador externo. El modelo no ejecuta esos planes ni tiene acceso a ningún grafo privado: únicamente emite una propuesta que debe ser validada y ejecutada por el sistema que lo invoca.

La relevancia de esta ficha es acotada: el propio autor etiqueta el artefacto como "research", "proposal-only" y con la promoción a producción bloqueada. El resultado de abstención registrado del modelo base es de 2/6, y la cuantización no levanta ese bloqueo. Aun así, el repositorio acumula más de 15.000 descargas en el Hub y ofrece cuatro niveles de cuantización (F16, Q8_0, Q5_K_M y Q4_K_M) con hashes SHA-256 publicados, lo que lo convierte en un caso interesante para estudiar despliegues GGUF de modelos pequeños con contratos de salida estrictos.

La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. No hay información pública sobre arquitectura interna, datos de entrenamiento ni benchmarks comparativos en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es un fine-tune de Qwen/Qwen2.5-1.5B-Instruct; no se detalla la arquitectura interna) |
| Parametros totales | 1.543.714.304 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

Tamaños de archivo registrados por el autor:

| Archivo | Bytes |
|---|---:|
| SZL-Khipu-1.5B-F16.gguf | 3.093.668.768 |
| SZL-Khipu-1.5B-Q8_0.gguf | 1.646.572.448 |
| SZL-Khipu-1.5B-Q5_K_M.gguf | 1.125.049.760 |
| SZL-Khipu-1.5B-Q4_K_M.gguf | 986.047.904 |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo en la documentación disponible. El único dato estructural es que SZL-Khipu-1.5B deriva de Qwen/Qwen2.5-1.5B-Instruct mediante un fine-tune, y que esta versión GGUF es una cuantización del modelo base SZLHOLDINGS/SZL-Khipu-1.5B. Por tanto, la arquitectura subyacente corresponde a la de la familia Qwen2.5, aunque el autor no documenta capas, cabezas de atención ni dimensiones del modelo.

Tampoco hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio incluye recibos de entrenamiento y evaluación firmados con Ed25519 sobre JSON canónico, junto con una clave pública declarada por el repositorio, pero la revisión documentada no verificó esas firmas de forma independiente. La tarea para la que fue ajustado el modelo es la generación de un plan JSON de recuperación (con salidas del tipo NAVIGATE o ABSTAIN) sobre handles candidatos proporcionados por el controlador.

## Capacidades

- Generación de texto en inglés orientada a un contrato de salida específico: un plan JSON de recuperación sobre handles candidatos.
- Emisión de decisiones NAVIGATE o ABSTAIN, es decir, el modelo puede proponer navegar hacia un handle o abstenerse.
- Uso en modo conversacional (`llama-cli -cnv` en el ejemplo del autor).
- Integración con llama.cpp y Ollama mediante GGUF.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión, audio, tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingüe más allá del inglés.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Enrutamiento de consultas sobre catálogos de handles: el modelo recibe una consulta y una lista de handles candidatos y propone un plan JSON de navegación o abstención. Es adecuado porque su fine-tune está orientado exactamente a ese contrato de salida, siempre que el controlador valide la pertenencia de los handles de forma independiente.
- Prototipos de investigación sobre recuperación con abstención: útil para estudiar el comportamiento de un modelo de 1,5B al decidir entre navegar y abstenerse, dado que el autor publica el resultado de abstención (2/6) como evidencia de investigación.
- Evaluación de cuantizaciones GGUF en tareas estructuradas: los cuatro niveles (F16, Q8_0, Q5_K_M, Q4_K_M) permiten comparar el efecto de la cuantización sobre la validez del JSON de salida, aunque el autor advierte de que no hay evaluación comparativa publicada.
- Despliegue local en CPU con Ollama: el ejemplo del autor crea un Modelfile apuntando al Q4_K_M verificado por SHA-256, lo que permite ejecutar el modelo en equipos sin GPU para demos de investigación.
- Validación de pipelines de contratos de salida: el modelo puede servir como caso de prueba para verificar que un sistema controlador rechaza planes inválidos o handles fuera de membresía antes de ejecutar cualquier acción.
- Integración en entornos de laboratorio con llama.cpp: el repositorio fija una revisión concreta (`7c39154b22ccb5e2151b4dd53e0d36965dfbc920`) y hashes SHA-256, lo que facilita reproducir experimentos en un entorno aislado de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación mencionado es el resultado de abstención del modelo base, registrado como 2/6, que el autor cita como bloqueo de release y no como benchmark comparativo. El autor indica explícitamente que no se ha establecido ningún resultado comparativo de calidad o memoria de ejecución tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia basada en el tamaño de los archivos, el Q4_K_M ocupa 986.047.904 bytes (aproximadamente 0,92 GiB) y el F16 ocupa 3.093.668.768 bytes (aproximadamente 2,88 GiB); el autor advierte de que el tamaño de archivo no equivale a la memoria pico en ejecución.
- GPU recomendadas: no disponible. El autor no publica recomendaciones de GPU.
- Cabe en GPU de consumo: previsiblemente sí en el caso de las cuantizaciones Q4_K_M y Q5_K_M por tamaño de archivo, pero no hay confirmación oficial ni medición de memoria pico.
- Opciones de despliegue: llama.cpp (con revisión fijada y verificación SHA-256) y Ollama mediante Modelfile. El autor enlaza una receta de CPU en el repositorio szl-serve.
- Latencia y throughput estimados: no disponible. El autor declara que no se ha establecido ningún resultado comparativo de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-GGUF | 1.543.714.304 | No disponible | Sin benchmarks publicados; abstención 2/6 en el base | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen2.5-1.5B-Instruct | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| SZLHOLDINGS/SZL-Khipu-1.5B | No disponible en la información proporcionada | No disponible | Abstención 2/6 registrada | No disponible en la información proporcionada | Hugging Face |

La comparativa se limita a los modelos mencionados en la documentación del propio repositorio. No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Uso exclusivamente de propuesta: el modelo no autoriza, ejecuta ni firma recibos; el controlador conserva la autoridad de acceso, aprobación y ejecución.
- El resultado de abstención del modelo base es 2/6 y la cuantización no levanta ese bloqueo de release; la promoción a producción está bloqueada según el autor.
- No se ha establecido ninguna evaluación comparativa de calidad tras la cuantización; el autor no hace ranking de calidad, velocidad ni eficiencia energética entre niveles.
- No hay información sobre sesgos conocidos ni sobre riesgo de alucinación más allá del contrato de salida; la validación de la membresía de los handles debe hacerse de forma independiente.
- El idioma declarado es únicamente inglés; no se documenta soporte de otros idiomas.
- La longitud de contexto no está disponible, lo que impide planificar usos con ventanas largas.
- Las firmas Ed25519 de los recibos de entrenamiento y evaluación no fueron verificadas de forma independiente en la revisión documentada.
- Los comandos de ejemplo del autor no se ejecutaron durante la revisión de la model card; deben validarse antes de su uso.
- La licencia Apache 2.0 permite uso comercial, pero el estado de investigación y el bloqueo de promoción deben tenerse en cuenta antes de cualquier despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- Revisión fijada del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/tree/7c39154b22ccb5e2151b4dd53e0d36965dfbc920
- Registro de publicación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/blob/7c39154b22ccb5e2151b4dd53e0d36965dfbc920/publication.json
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Repositorio szl-forge (khipu-gguf): https://github.com/szl-holdings/szl-forge/tree/main/khipu-gguf
- Evidencia de la model card: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-gguf/card/README.md
- Repositorio szl-serve: https://github.com/szl-holdings/szl-serve
