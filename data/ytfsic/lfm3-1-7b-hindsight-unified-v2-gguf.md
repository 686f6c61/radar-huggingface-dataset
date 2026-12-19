# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-GGUF es una cuantización en formato GGUF del checkpoint LFM3-1.7B-Hindsight-Unified-v2, un ajuste fino de un modelo base Liquid (familia LFM3) de 1.728.801.600 parámetros orientado a la gestión de memoria en agentes de IA locales. Lo publica el usuario ytfsic y está diseñado para integrarse con el sistema Hindsight (proyecto open source de memoria de agentes), cubriendo tareas de extracción de hechos y entidades (Retain), consolidación de memorias, actualización de modelos mentales y recuperación razonada (Reflect).

El modelo es bilingüe inglés-portugués, con soporte de salida estructurada en JSON, tool calling y un modo de razonamiento opcional (etiquetas think). Su relevancia práctica radica en que permite ejecutar localmente el ciclo completo de memoria de un agente sin depender de un modelo frontera: el autor reporta que, en 200 comparaciones de síntesis frente a un modelo frontera, la cuantización Q8_0 obtuvo 105 victorias, 51 empates y 44 derrotas.

La licencia es LFM1.0 (etiquetada como "other" en el Hub), por lo que conviene revisar sus términos antes de uso comercial. El repositorio ocupa 3,3 GB e incluye múltiples cuantizaciones (Q8_0, Q6_K, entre otras) y scripts de ejemplo para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Liquid (familia LFM3); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa 4096 tokens) |
| Tipos de cuantizacion | Q8_0 (1,846 GB), Q6_K (1,428 GB), Q5_K_M, Q4_K_M; existen tambien MLX 8-bit, MLX 6-bit mixto, BF16 Safetensors y ONNX BF16 |
| Idiomas soportados | Ingles y portugues (en, pt) |
| Licencia | LFM1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (tambien Safetensors BF16, MLX y ONNX en repos hermanos) |

## Arquitectura y entrenamiento

El modelo deriva de la familia LFM3 de Liquid, con 1,7B parámetros en un transformer ajustado específicamente para tareas de memoria de agentes mediante el sistema Hindsight. La model card describe cuatro operaciones soportadas: Retain (extracción de hechos y entidades), consolidación de memorias, actualización de modelos mentales y Reflect (respuesta a preguntas basada en memorias almacenadas). No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Como innovaciones técnicas destacables, el modelo soporta salida estructurada con JSON Schema y restricciones gramaticales mediante LLGuidance en llama.cpp (build de referencia b12774, commit 171527522), y dispone de un modo de razonamiento configurable con etiquetas think que se puede desactivar por plantilla de chat (`enable_thinking: false`). Las cuantizaciones emplean imatrix, según las etiquetas del repositorio. El autor advierte que las cuantizaciones agresivas pueden degradar habilidades concretas (por ejemplo, atribución de hablante) aunque el JSON resultante parezca correcto.

## Capacidades

- Generación de texto y salida estructurada en JSON con esquemas.
- Extracción de hechos y entidades (Retain) para construcción de memoria a largo plazo.
- Consolidación y fusión de memorias, y actualización de modelos mentales.
- Recuperación razonada sobre memorias almacenadas (Reflect), incluyendo generación de consultas de búsqueda y llamadas de recall.
- Tool calling y function calling para integrarse en pipelines de agentes.
- Razonamiento multi-paso con modo think opcional (etiquetas think).
- Bilingüe inglés-portugués.
- Compatible con endpoints y con runtimes GGUF: llama.cpp, Ollama, LM Studio, y también con MLX, ONNX y Transformers en los formatos hermanos.

## Casos de uso

- Memoria persistente de agentes locales: el modelo ejecuta el ciclo Retain/Consolidate/Reflect de Hindsight en máquina local, permitiendo que un agente recuerde hechos y entidades entre sesiones sin enviar datos a un servicio externo.
- Extracción de hechos en pipelines de conocimiento: a partir de transcripciones o conversaciones, extrae hechos y entidades en JSON estructurado para alimentar una base de conocimiento; el autor recomienda revisar los hechos propuestos antes de guardarlos.
- Consolidación de memoria a largo plazo: fusiona memorias duplicadas o relacionadas y actualiza modelos mentales del agente, tarea donde el modelo rinde de forma aceptable según la evaluación del autor.
- Asistente de atención al cliente con memoria: gestiona conversaciones multi-turno y mantiene un registro de quién dijo qué, con la advertencia de verificar la atribución de hablante en cuantizaciones bajas.
- Generación de consultas de búsqueda y recall: el autor señala que es el punto más fuerte del modelo en las comparaciones de síntesis, útil para agentes que deben decidir qué recuperar de su memoria.
- Integración en gateways LLM existentes: mediante alias de LiteLLM y endpoints compatibles, se puede enchufar como modelo de memoria junto a modelos de embedding, retrieval y decisión ya existentes.
- Despliegue en escritorio: con Q6_K (1,428 GB) o Q8_0 (1,846 GB) cabe en equipos consumer y se importa en Ollama o LM Studio para pruebas locales.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| 200 comparaciones de sintesis Hindsight vs modelo frontera (Q8_0) | 105 victorias, 51 empates, 44 derrotas |
| Pantalla corta de 120 casos (Q8_0 vs Q4_K_M) | Q8_0: 110/120; Q4_K_M: 111/120 |
| 24 pruebas estrictas de Retain | Q8_0: 20; Q6_K: 19; Q5_K_M: 18; Q4_K_M: 19 |
| Prueba de atribucion de hablante | Q8_0 superada; Q4_K_M fallida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9 GB para Q8_0 y 1,5 GB para Q6_K en inferencia, más el overhead de contexto (el ejemplo usa 4096 tokens).
- Cabe en GPU consumer de gama media y baja (por ejemplo, RTX 3060 o superiores); el autor verificó las cuantizaciones en CPU con llama.cpp (`-ngl 0`), por lo que también funciona sin GPU.
- Despliegue: llama.cpp (build b12774 o posterior con soporte LFM3 y LLGuidance), Ollama, LM Studio, Docker; MLX en Apple Silicon; ONNX Runtime en CPU; Transformers con Safetensors BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuración recomendada por el autor: temperatura 0,1, top-k 50, top-p 1, min-p 0, repeat-penalty 1,1, presence y frequency penalty 0, con `--reasoning auto --reasoning-format deepseek`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2-GGUF | 1,7B | No disponible | Memoria de agentes (Retain/Reflect) | LFM1.0 | GGUF, MLX, ONNX, Safetensors |
| Modelo frontera usado como referencia en la evaluacion del autor | No disponible | No disponible | Uso general | No disponible | No disponible |
| Otros modelos de 1-2B para extraccion estructurada | No disponible | No disponible | Extraccion JSON | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion en extraccion de hechos: el autor recomienda revisar los hechos propuestos antes de guardarlos en una memoria viva.
- Las cuantizaciones agresivas (Q4_K_M y menores) pueden perder habilidades específicas como la atribución de hablante aunque el JSON sea válido; verificar antes de usar en producción.
- El modelo está orientado a tareas de memoria y síntesis; acortar respuestas y fusionar memorias son tareas donde rinde peor según el autor.
- No copiar la restricción de "exactamente un hecho" del script de ejemplo en bancos reales: las entradas reales pueden producir cero o muchos hechos.
- Soporte lingüístico limitado a inglés y portugués; no se documenta español.
- Licencia LFM1.0: revisar restricciones de uso comercial antes de desplegar.
- Requiere una versión de llama.cpp con soporte LFM3 y LLGuidance; verificar ambos modos (Retain y Reflect) en la versión instalada antes de conectar un banco de memoria.
- El contexto máximo no está documentado en la información disponible; el ejemplo de arranque usa 4096 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Checkpoint fuente BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Colección Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Variante MLX 8-bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Variante MLX 6-bit mixto: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Variante ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Proyecto Hindsight: https://github.com/hindsightai/hindsight
- Discusiones del modelo: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Guía de despliegue (DEPLOYMENT.md): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF/blob/main/DEPLOYMENT.md
- Referencias arXiv citadas en las etiquetas: arxiv:2612.00514 y arxiv:2512.12818
