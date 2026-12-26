# OctoReasoner/MiniCPM5-2B-CodeGen-RL

## Resumen

MiniCPM5-2B-CodeGen-RL es un ajuste fino (fine-tune) con aprendizaje por refuerzo del modelo base openbmb/MiniCPM5-2B, publicado por OctoReasoner en Hugging Face. El modelo está orientado a generación de código y razonamiento sobre código (tags `code-generation` y `code-reasoning`), y se distribuye en formato safetensors bajo arquitectura Llama-compatible para la librería transformers.

Con 2.516.756.480 parámetros (aproximadamente 2,5 mil millones), el modelo se sitúa en la categoría de modelos pequeños aptos para inferencia en GPU de consumo. El entrenamiento de refuerzo se realizó con la librería verl y el algoritmo CISPO, sobre el dataset OctoReasoner/FinalMix3. Es relevante porque muestra un flujo completo de RL aplicado a un modelo de 2B para tareas de código, aunque el repositorio tiene un acceso restringido (gated) en el Hub.

La información pública disponible es escasa: no se detallan idiomas soportados, benchmarks ni resultados de evaluación, y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun tag `llama`) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 5,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B y se presenta como un fine-tune con arquitectura Llama-compatible (decoder-only con atención estándar, según los tags del Hub). El proceso de ajuste se llevó a cabo mediante aprendizaje por refuerzo usando la librería verl (versatile reinforcement learning) y el algoritmo CISPO, según los metadatos del repositorio. El dataset de entrenamiento indicado es OctoReasoner/FinalMix3.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, la longitud de contexto original del modelo base ni si se aplicaron fases adicionales de SFT, DPO o RLHF. Tampoco se documentan innovaciones técnicas específicas más allá del propio pipeline de RL con CISPO.

## Capacidades

- Generación de texto y código.
- Razonamiento sobre código (code reasoning), presumiblemente orientado a tareas de depuración y resolución de problemas de programación.
- Generación de código en formato conversacional (tags `conversational`).
- Compatibilidad con pipelines de text-generation y Text Generation Inference (TGI), según los tags `text-generation-inference` y `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Autocompletado de código en IDE: el modelo puede integrarse como backend de un plugin de autocompletado para sugerencias a nivel de función o bloque, dado su tamaño de 2,5B que permite latencia baja en GPU de consumo.
- Generación de código en pipelines de integración: puede usarse para producir parches o tests a partir de descripciones en lenguaje natural en procesos automatizados, aunque el soporte explícito de tool calling no está documentado.
- Asistente de revisión de código: con formato conversacional, puede atender peticiones de explicación o análisis de fragmentos de código en sesiones de revisión.
- Explicación y razonamiento sobre código heredado: su orientación a code reasoning lo hace adecuado para resumir o documentar módulos poco documentados.
- Prototipado de scripts y utilidades: generación rápida de scripts de automatización en entornos con restricciones de recursos, al requerir poca VRAM.
- Investigación en RL para código: el repositorio sirve como referencia reproducible de un pipeline verl + CISPO sobre un base de 2B, útil para experimentos académicos.
- Servicio de generación de código en producción autoalojado: desplegable con TGI o vLLM por su compatibilidad con transformers y safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 5-6 GB (2,5B parámetros a 2 bytes por parámetro más overhead de activaciones y KV cache).
- VRAM estimada en cuantización INT8: aproximadamente 3 GB; en INT4 (si se genera cuantización GGUF): aproximadamente 1,5-2 GB.
- GPU recomendadas para FP16: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores; A100/H100 sobradas.
- Cabe en GPU de consumo actuales (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) en FP16; en cuantización INT4 cabría en GPU de 4-8 GB.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), vLLM (compatible con arquitectura Llama), llama.cpp si se publica GGUF (no disponible actualmente), Ollama (no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B-CodeGen-RL | ~2,5B | no disponible | Apache 2.0 | Gated en Hugging Face |
| openbmb/MiniCPM5-2B (base) | ~2,5B | no disponible | no disponible en esta ficha | Público en Hugging Face |
| Alternativas de 2-3B orientadas a código | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones correspondientes.
- Riesgo de alucinación: como todo modelo de lenguaje de 2,5B, puede generar código incorrecto o inventar APIs; se recomienda validación con tests.
- Idiomas soportados no documentados: no hay garantía de calidad fuera del inglés (o del idioma de entrenamiento, no especificado).
- Longitud de contexto no documentada: no se conoce la ventana máxima, lo que limita planificar casos de uso con repositorios grandes.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- El dataset de entrenamiento (FinalMix3) no está descrito en detalle, por lo que se desconocen sesgos y composición.
- Repositorio sin descargas ni valoraciones: no hay validación de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/MiniCPM5-2B-CodeGen-RL
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Librería verl: no disponible en la información proporcionada como enlace directo.
