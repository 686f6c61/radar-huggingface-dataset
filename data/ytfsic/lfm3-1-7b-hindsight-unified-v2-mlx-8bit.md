# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit es una cuantizacion en 8 bits para MLX (Apple Silicon) del modelo ytfsic/LFM3-1.7B-Hindsight-Unified-v2, un LLM de 1.7B parametros afinado especificamente para tareas de memoria de agentes con el framework Hindsight. El modelo base parte de la familia LFM3 (arquitectura "liquid" segun las etiquetas del autor) y ha sido especializado en extraccion de hechos y entidades (Retain), consolidacion de memorias, actualizacion de modelos mentales y respuesta a preguntas sobre memorias almacenadas (Reflect).

Su relevancia radica en que permite ejecutar localmente el ciclo completo de memoria de un agente de IA sin depender de un modelo fronterizo: el autor reporta que, en 200 comparaciones de sintesis de Hindsight contra un modelo fronterizo (usando la variante GGUF Q8_0), el modelo logro 105 victorias, 51 empates y 44 derrotas. La cuantizacion MLX-8bit ocupa 1.991 GB y esta pensada para ejecutarse en Apple Silicon con Metal, manteniendo el tokenizador y la arquitectura Python empaquetados junto a los pesos.

El modelo es bilingue (ingles y portugues), genera salidas estructuradas en JSON y soporta tool calling, lo que lo hace adecuado como componente de memoria en pipelines de agentes. La licencia es lfm1.0 (etiquetada como "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo "liquid" (LFM3), segun etiquetas del autor; detalles internos no disponibles |
| Parametros totales | 1.7B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit (esta variante); el proyecto ofrece tambien MLX 6-bit mixed, GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M, BF16 safetensors y ONNX BF16 |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (MLX 8-bit); tamano del repo 2.0 GB, pesos 1.991 GB |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia LFM3 con arquitectura "liquid" (etiqueta `liquid`), aunque no se detallan capas, atencion ni mecanismos internos concretos. El modelo es un fine-tune del checkpoint ytfsic/LFM3-1.7B-Hindsight-Unified-v2, orientado a tareas de memoria de agentes: extraccion de hechos, extraccion de entidades, consolidacion de memoria, actualizacion de modelos mentales y recuperacion aumentada por memoria (Reflect). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es la especializacion en salidas JSON estructuradas para el framework Hindsight, con dos modos de operacion: modo por defecto (para Retain, extraccion de hechos) y modo "thinking" (para respuestas finales de Reflect, edicion de modelos mentales y consolidacion). El autor advierte que la evaluacion publicada se realizo sobre la variante GGUF Q8_0, no sobre esta cuantizacion MLX-8bit; para esta ultima solo se reporta que los pesos reconstruidos coincidieron con el modelo fuente en el token top-1 en 260 de 264 posiciones muestreadas sobre 22 fragmentos sinteticos, y que dicha coincidencia no garantiza paridad de calidad de memoria.

## Capacidades

- Generacion de texto y salidas estructuradas en JSON.
- Extraccion de hechos (Retain) y extraccion de entidades.
- Consolidacion de memorias y actualizacion de modelos mentales.
- Recuperacion y respuesta basada en memorias almacenadas (Reflect).
- Tool calling / function calling.
- Modo "thinking" opcional para tareas de reflexion y consolidacion.
- Capacidades bilingues: ingles y portugues.
- Orientado a agentes de memoria a largo plazo en ejecucion local.
- No se indica soporte de vision, audio ni otros modalidades.

## Casos de uso

- Memoria local de agentes de IA: el modelo actua como extractor de hechos y entidades (Retain) en un agente que mantiene memoria a largo plazo, ejecutandose en Apple Silicon sin depender de APIs externas.
- Consolidacion de memoria en asistentes personales: procesa conversaciones acumuladas y fusiona o actualiza recuerdos, usando el modo thinking para las ediciones de consolidacion.
- Recuperacion aumentada por memoria (Reflect): responde preguntas del usuario basandose exclusivamente en memorias almacenadas, lo que permite construir un asistente con memoria persistente y trazable.
- Extraccion de informacion estructurada de conversaciones: genera JSON con hechos y entidades a partir de transcripciones, integrable en pipelines de ETL de datos conversacionales.
- Agentes multi-paso con tool calling: el modelo puede invocar herramientas de recuperacion (recall) y generar consultas de busqueda, segun los resultados reportados por el autor.
- Prototipado en local para desarrolladores: gracias a los 1.991 GB de pesos en MLX-8bit, permite probar el ciclo completo de memoria de Hindsight en un Mac antes de desplegar en produccion con otras variantes (GGUF, ONNX, BF16).
- Atencion en portugues e ingles: util para aplicaciones bilingues de memoria de agentes dirigidas a mercados lusofonos y angloparlantes.

## Benchmarks y rendimiento

El autor reporta una evaluacion cualitativa de 200 comparaciones de sintesis de Hindsight contra un modelo fronterizo, realizada con la variante GGUF Q8_0 (no con esta MLX-8bit):

| Metrica | Resultado |
|---|---|
| Victorias | 105 |
| Empates | 51 |
| Derrotas | 44 |
| Puntos fuertes | Redaccion de consultas de busqueda y llamadas a recall |
| Puntos debiles | Acortar respuestas y fusionar memorias |
| Pruebas estrictas de Retain (24 casos) | Q8_0: 20/24; Q6_K: 19/24; Q5_K_M: 18/24; Q4_K_M: 19/24 |
| Pantalla corta (120 casos) | Q4_K_M 111 vs Q8_0 110, aunque Q4_K_M fallo un caso de atribucion de hablante que Q8_0 supero |
| Coincidencia de token top-1 (MLX-8bit vs fuente) | 260 de 264 posiciones en 22 fragmentos sinteticos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos MLX-8bit ocupan 1.991 GB; el repo completo 2.0 GB.
- GPU recomendadas: Apple Silicon con Metal (la libreria es MLX); el autor incluye una opcion `--cpu` para pruebas basicas de generacion.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con al menos ~2-3 GB de memoria libre para los pesos mas overhead de inferencia.
- Opciones de despliegue: MLX (mlx==0.32.5, mlx-lm==0.32.2, transformers==5.26.0) con los scripts `lfm3_mlx.py` y `run_mlx.py` incluidos; para otros entornos el autor recomienda GGUF Q8_0 con llama.cpp, LM Studio, Ollama o Docker, BF16 con Transformers, y ONNX BF16 con ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria (LLM pequenos especializados en memoria de agentes). El propio autor compara contra un "modelo fronterizo" no identificado en las 200 comparaciones de sintesis, pero sin especificar cual ni aportar metricas estandar comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit | 1.7B (no verificado) | No disponible | lfm1.0 | Hugging Face (MLX) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La evaluacion publicada (105/51/44) corresponde a GGUF Q8_0, no a esta cuantizacion MLX-8bit; la coincidencia de tokens top-1 (260/264) no garantiza paridad de calidad de memoria.
- El autor advierte que cuantizaciones agresivas pueden hacer perder habilidades especificas aunque el JSON parezca correcto; recomienda revisar quien dijo que antes de guardar memorias en Retain.
- Riesgo de alucinacion en extraccion de hechos: el autor sugiere revisar los hechos propuestos antes de almacenarlos.
- Debilidades reportadas: acortar respuestas y fusionar memorias.
- Solo soporta ingles y portugues; no se indica cobertura de otros idiomas.
- Longitud de contexto no disponible, lo que limita planificar aplicaciones con documentos largos.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar los terminos del archivo LICENSE antes de uso comercial.
- Requiere mantener juntos el codigo Python de arquitectura y el tokenizador empaquetados; el autor recomienda revisar `lfm3_mlx.py` y `run_mlx.py` antes de ejecutarlos.
- Dependencia de versiones concretas (mlx 0.32.5, mlx-lm 0.32.2, transformers 5.26.0) y de Apple Silicon para el rendimiento previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Checkpoint fuente (BF16): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Variante GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Variante MLX 6-bit mixed: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Variante ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Coleccion Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Repositorio Hindsight: https://github.com/hindsightai/hindsight
- Guia de despliegue (DEPLOYMENT.md): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit/blob/main/DEPLOYMENT.md
- Ejemplos de peticiones y respuestas (examples.json): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit/blob/main/examples.json
- Discusiones del modelo fuente: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Referencias arXiv citadas en las etiquetas: arxiv:2612.00514 y arxiv:2512.12818
