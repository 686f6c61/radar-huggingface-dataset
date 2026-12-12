# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit es una cuantizacion en 8 bits para MLX de un ajuste fino del modelo LiquidAI LFM3 de 1.700 millones de parametros, especializado en memoria de agentes mediante el framework Hindsight. Lo publica el usuario ytfsic y su proposito es ejecutar localmente las cuatro operaciones de memoria de Hindsight: Retain (extraccion de hechos y entidades), actualizacion de modelos mentales, consolidacion de memorias y Reflect (respuestas basadas en memorias recuperadas). El modelo base es ytfsic/LFM3-1.7B-Hindsight-Unified-v2, del que esta version es una conversion cuantizada.

La relevancia practica esta en que permite sustituir las llamadas a un modelo frontera por un modelo de 1,7B ejecutado en Apple Silicon, manteniendo los modelos de embeddings, recuperacion, reranking y decision existentes. Segun la model card, en 200 comparaciones de sintesis de Hindsight frente a un modelo frontera, la version GGUF Q8_0 obtuvo 105 victorias, 51 empates y 44 derrotas. El modelo es bilingue ingles-portugues y esta pensado para despliegues locales con MLX en macOS.

El checkpoint pesa 1,991 GB en este formato MLX-8bit y el repositorio ocupa 2,0 GB. La licencia es lfm1.0 (Liquid AI Foundation Model License), que impone restricciones al uso comercial. Los pesos se distribuyen en safetensors y la libreria de referencia es mlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Liquid LFM3; detalles internos no disponibles) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX-8bit (esta version); el ecosistema incluye MLX-6bit-mixed, GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M, BF16 safetensors y ONNX BF16 |
| Idiomas soportados | ingles y portugues |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de LFM3, la familia de modelos de lenguaje de Liquid AI; la model card no detalla la arquitectura interna mas alla de etiquetarlo como "liquid" y de tratarse de un transformer de 1,7B. Sobre esa base se aplico un ajuste fino orientado a tareas de memoria de agentes dentro del framework Hindsight, que cubre extraccion estructurada de hechos y entidades, consolidacion de memorias y generacion de respuestas condicionadas a memorias recuperadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion principal es el diseno de tareas: el modelo emite JSON estructurado para Retain y para las ediciones de modelos mentales, y admite un modo de razonamiento (etiquetas think) para respuestas finales de Reflect y para cambios de consolidacion. La model card advierte que las cuantizaciones agresivas pueden degradar habilidades especificas aunque el JSON siga siendo valido; en 24 pruebas estrictas de Retain, Q8_0 supero 20, Q6_K 19, Q5_K_M 18 y Q4_K_M 19. Esta exportacion MLX-8bit reconstruyo los pesos con coincidencia del token superior en 260 de 264 posiciones muestreadas sobre 22 extractos sinteticos, aunque el autor senala que la coincidencia de tokens no garantiza la calidad de memoria.

## Capacidades

- Extraccion de hechos y entidades (Retain) con salida JSON estructurada, incluyendo casos de cero o multiples hechos.
- Actualizacion de modelos mentales a partir de nueva informacion.
- Consolidacion y fusion de memorias existentes.
- Reflect: respuesta a preguntas basada exclusivamente en memorias recuperadas.
- Generacion de consultas de busqueda y llamada a la herramienta de recall (punto fuerte segun la evaluacion del autor).
- Tool calling y function calling para integrarse en pipelines de agentes.
- Modo de razonamiento opcional (etiquetas think) para respuestas finales y ediciones.
- Bilinguismo ingles-portugues.
- Salida estructurada JSON con esquemas definidos por la aplicacion.

## Casos de uso

- Memoria a largo plazo de agentes conversacionales: el modelo procesa cada turno con Retain para extraer hechos relevantes y almacenarlos en la capa de memoria, manteniendo los embeddings y el recuperador existentes.
- Asistentes personales locales en macOS: con MLX en Apple Silicon se puede ejecutar el ciclo completo de memoria sin enviar datos a la nube, algo adecuado para informacion sensible.
- Consolidacion periodica de memorias: ejecutar el modelo en modo thinking para fusionar memorias redundantes o resolver contradicciones antes de persistirlas.
- Generacion de consultas de recuperacion: el modelo destaca en escribir queries de busqueda y decidir cuando invocar recall, lo que lo hace util como planificador de recuperacion en un RAG de agentes.
- Atencion al cliente con historial: extraer quien dijo que y cuando a partir de conversaciones multi-turno, con la advertencia de revisar la atribucion de hablante antes de guardar hechos.
- Investigacion sobre memoria de agentes: al ser un modelo pequeno y bilingue con resultados publicados por tarea, sirve como linea base reproducible para comparar estrategias de memoria.
- Despliegue en entornos con recursos limitados: al ocupar 1,991 GB en MLX-8bit, cabe en equipos de consumo y permite prototipar el ciclo de Hindsight sin GPU dedicada.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Comparaciones de sintesis Hindsight (200, GGUF Q8_0 frente a modelo frontera) | 105 victorias, 51 empates, 44 derrotas |
| Pruebas estrictas de Retain (24, GGUF Q8_0) | 20 superadas |
| Pruebas estrictas de Retain (24, GGUF Q6_K) | 19 superadas |
| Pruebas estrictas de Retain (24, GGUF Q5_K_M) | 18 superadas |
| Pruebas estrictas de Retain (24, GGUF Q4_K_M) | 19 superadas |
| Cribado corto Q4_K_M frente a Q8_0 (120 casos) | 111 frente a 110 |
| Coincidencia de token superior MLX-8bit (264 posiciones) | 260 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a evaluaciones internas del autor sobre tareas de Hindsight y no son directamente comparables con benchmarks generales.

## Requisitos de hardware

- VRAM/RAM estimada: 1,991 GB de pesos en MLX-8bit; el proceso completo requiere espacio adicional para el runtime y el contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) con Metal; el autor indica que se puede forzar CPU con `--cpu`.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama media; en el ecosistema GGUF, Q8_0 ocupa 1,846 GB y Q6_K 1,428 GB, aptos para GPUs de consumo con suficiente memoria.
- Despliegue: MLX (mlx 0.32.5, mlx-lm 0.32.2, transformers 5.26.0), llama.cpp, LM Studio, Ollama, Docker, ONNX Runtime en CPU y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit | 1,7B | no disponible | Memoria de agentes (Hindsight) | lfm1.0 | MLX-8bit, MLX-6bit-mixed, GGUF, BF16, ONNX |
| LFM3-1.7B-Hindsight-Unified-v2 (checkpoint fuente) | 1,7B | no disponible | Memoria de agentes (Hindsight) | lfm1.0 | BF16 safetensors (3,458 GB) |
| Modelo frontera usado como referencia en la evaluacion | no disponible | no disponible | Proposito general | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se realizo con GGUF Q8_0, no con esta exportacion MLX-8bit; la coincidencia de tokens en 260 de 264 posiciones no demuestra paridad de calidad de memoria.
- Las cuantizaciones agresivas pueden perder habilidades especificas (por ejemplo, atribucion de hablante) aunque el JSON generado sea valido.
- El autor recomienda revisar los hechos propuestos por Retain antes de guardarlos, por riesgo de errores de atribucion o de extraccion.
- El modelo es mas debil acortando respuestas y fusionando memorias que generando consultas de busqueda o invocando recall.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente en tareas generativas; Reflect debe limitarse a memorias recuperadas, pero no hay garantia formal.
- Idiomas: solo ingles y portugues; no se documenta soporte de castellano.
- Licencia lfm1.0: restricciones para uso comercial; revisar el archivo LICENSE antes de desplegar en produccion.
- Longitud de contexto no documentada; planificar el truncado de conversaciones largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Checkpoint fuente: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Version GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Version MLX-6bit-mixed: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Version ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Coleccion Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Repositorio Hindsight: https://github.com/hindsightai/hindsight
- Guia de despliegue: DEPLOYMENT.md (incluido en el repositorio del modelo)
- Ejemplos de peticiones: examples.json (incluido en el repositorio del modelo)
- Discusiones: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Paper referenciado: arxiv:2612.00514
- Paper referenciado: arxiv:2512.12818
