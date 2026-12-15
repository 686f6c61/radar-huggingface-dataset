# zzongyoo/qwen35-4b-metro-kg-74

## Resumen

`zzongyoo/qwen35-4b-metro-kg-74` es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base `Qwen/Qwen3.5-4B` y publicado por el usuario `zzongyoo`. Su propósito concreto es la extracción de grafos de conocimiento (knowledge graph extraction) en formato JSON a partir de documentos y esquemas proporcionados por el usuario, aplicado al dominio del metro de Seúl: guías de transbordo por línea de origen e instalaciones de ascensores.

El adaptador se entrenó con el dataset `zzongyoo/metro-kg-extraction-74`, compuesto por 395 documentos derivados de fuentes oficiales (272 de entrenamiento, 40 de validación y 83 de test, con partición por estación), a los que se añadieron 480 filas de datos comunes de políticas y cine coreano. El resultado es un modelo especializado en un único dominio y en un único idioma (coreano), con licencia Apache 2.0 y pesos distribuidos tanto en formato PEFT/safetensors como en GGUF.

Su relevancia es acotada pero ilustrativa: muestra un caso real de adaptación LoRA de bajo rango (rank 16, alpha 32, all-linear) sobre un modelo de 4B para una tarea estructurada de extracción de entidades, relaciones y eventos, con métricas internas de triple F1 de 1.000 en validación y test propios, pero un rendimiento mucho más bajo (0.224 de ranking score, triple F1 0.390) en el conjunto de desarrollo público, lo que evidencia un fuerte sobreajuste al dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; rango 16, alpha 32, all-linear |
| Parametros totales | No disponible (el recuento de parametros del adaptador no esta verificado; el tamano del repo es de 4.6 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita; la longitud maxima de entrenamiento fue de 3072 tokens |
| Tipos de cuantizacion | GGUF Q8_0 disponible (usado en la evaluacion publica dev); no se detallan otras cuantizaciones |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors y GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT en precisión BF16 con LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales (`all-linear`) del modelo base Qwen3.5-4B. La configuración de entrenamiento emplea una tasa de aprendizaje de 1e-4, 2 épocas, longitud máxima de secuencia de 3072 tokens, tamaño de batch de 2 con acumulación de gradiente de 8, y se detiene en el checkpoint del paso 92 (2 épocas) con una pérdida de validación de 0.014954. El entrenamiento se realizó en una GPU NVIDIA RTX PRO 4500 de 32 GB.

Los datos de entrenamiento provienen del dataset `zzongyoo/metro-kg-extraction-74`: 395 documentos construidos a partir de material oficial sobre el metro urbano de Seúl (guías de transbordo por línea de origen y especificaciones de instalación de ascensores), divididos por estación en 272 de entrenamiento, 40 de validación y 83 de test. A estos se añadieron 480 filas de datos comunes de políticas y cine coreano, resultando en 729 filas de entrenamiento, 63 de validación y 83 de test. Las respuestas de referencia se generaron convirtiendo tablas originales mediante código y revisando manualmente 30 filas. No se menciona el uso de RLHF ni DPO; el método es exclusivamente SFT con LoRA.

## Capacidades

- Extracción de grafos de conocimiento en JSON a partir de un esquema y un documento proporcionados por el usuario, identificando entidades, relaciones y eventos.
- Generación de texto conversacional en coreano (el modelo base es conversacional y el adaptador mantiene ese formato).
- Especialización en el dominio del metro de Seúl: información de transbordos por línea de origen y especificaciones de ascensores.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; de hecho, la model card señala que la tasa de respuesta a preguntas multi-salto en el conjunto público dev fue baja.
- Capacidades multilingües: limitadas al coreano según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Extracción estructurada de entidades y relaciones desde documentación oficial del metro de Seúl: el adaptador convierte tablas y textos de transbordos y ascensores en triples JSON siguiendo un esquema dado, lo que permite poblar una base de datos de grafo de conocimiento de forma automatizada.
- Construcción de asistentes de consulta sobre normativa y equipamiento de estaciones: al recibir un esquema y un documento, el modelo devuelve un JSON con entidades y relaciones que puede alimentar un motor de consultas posterior.
- Validación de pipelines de extracción de información: sirve como referencia para comparar el rendimiento de modelos generalistas frente a un adaptador especializado en extracción de KG en coreano.
- Prototipado de sistemas de información al pasajero basados en grafos: los triples extraídos sobre transbordos por línea de origen pueden alimentar un grafo consultable para responder preguntas sobre rutas y accesibilidad.
- Investigación sobre sobreajuste en adaptadores LoRA: el contraste entre triple F1 de 1.000 en test propio y 0.390 en dev público lo convierte en un caso de estudio útil para analizar generalización de adaptadores de dominio.
- Despliegue ligero en local con llama.cpp: al estar disponible en GGUF Q8_0, puede ejecutarse con `llama-server` en una máquina de desarrollo para probar la extracción de KG sin infraestructura de GPU de gran tamaño.

## Benchmarks y rendimiento

| Metodo | Triple F1 validacion propia | Triple F1 test propio | Ranking score dev publico |
|---|---:|---:|---:|
| Qwen original | 0.828 | No medido | No medido |
| SFT (adaptador) | 1.000 | 1.000 | 0.224 |

Datos adicionales de la evaluacion publica dev con GGUF Q8_0 sobre 129 documentos: triple F1 de 0.390 y tasa de respuesta a preguntas CQ de 3/52. La evaluacion interna se realizo con el script oficial `scorers.py` sobre 40 documentos de validación y 83 de test; tras corregir dos celdas de la capa M en un documento de referencia de validación, se volvieron a puntuar las respuestas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base es de 4B y el adaptador se distribuye en GGUF Q8_0, por lo que el requisito real depende del modelo base cuantizado; el tamaño del repo (4.6 GB) incluye pesos del adaptador y artefactos.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento se realizó en una NVIDIA RTX PRO 4500 de 32 GB.
- Cabe en GPU de consumo: no confirmado en la información; por el tamaño del modelo base (4B) y la disponibilidad de GGUF Q8_0 es plausible en GPUs de consumo con suficiente VRAM, pero no se especifica.
- Opciones de despliegue: `llama-server` con GGUF Q8_0 (comando documentado: `llama-server -hf zzongyoo/qwen35-4b-metro-kg-74:Q8_0 --port 8090`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zzongyoo/qwen35-4b-metro-kg-74 | Adaptador LoRA sobre Qwen3.5-4B (total no disponible) | No disponible (entrenamiento a 3072 tokens) | Triple F1 1.000 en test propio; 0.390 en dev publico | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre del modelo) | No disponible | Triple F1 0.828 en validacion propia del adaptador | No disponible en la informacion | Hugging Face |
| Otros adaptadores de extraccion de KG en coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA de extracción de KG en coreano) en la información proporcionada.

## Limitaciones y advertencias

- Fuerte sobreajuste al dominio: el adaptador obtiene triple F1 de 1.000 en su test propio pero solo 0.224 de ranking score y 0.390 de triple F1 en el conjunto dev público, lo que indica poca generalización fuera de los dos tipos de tabla usados en el entrenamiento.
- Baja tasa de respuesta a preguntas multi-salto en dev público (3/52), por lo que no es fiable para razonamiento multi-paso.
- Se detectaron tres documentos de entrenamiento en los que faltaban valores de la capa M en la respuesta de referencia, lo que puede introducir errores sistemáticos.
- El modelo no puede determinar el estado operativo en tiempo real de las instalaciones ni rutas de transbordo sin escalones a partir únicamente de su salida.
- Idioma limitado al coreano; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado antes de un despliegue comercial.
- El recuento de parámetros del adaptador no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación en la generación de triples JSON cuando el documento de entrada no contiene la información solicitada o el esquema es ambiguo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zzongyoo/qwen35-4b-metro-kg-74
- Dataset: https://huggingface.co/datasets/zzongyoo/metro-kg-extraction-74
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
