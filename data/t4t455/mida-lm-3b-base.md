# t4t455/Mida-LM-3B-Base

## Resumen

Mida-LM-3B-Base es un checkpoint experimental de la familia Mida LM (Mida Models & AI), entrenado de forma descentralizada por una red de workers independientes mediante el algoritmo DiLoCo (Distributed Low-Communication training). El repositorio actúa como coordinador: almacena el checkpoint global en float16, un fichero de metadatos con el número de ronda y un directorio `deltas/` con las actualizaciones cuantizadas en int8 que suben los participantes. Cada worker sincroniza los pesos, ejecuta un round local de entrenamiento sobre el dataset Mida-SFT-Mix (45.000 ejemplos) y publica su delta; el primer worker que detecta al menos dos deltas actúa como agregador y aplica un paso externo de Nesterov con momento 0,9.

El punto de partida declarado es Qwen/Qwen2.5-0.5B-Instruct (Apache-2.0), aunque el nombre del repositorio indica 3B y el tamaño del repo es de 1,3 GB, lo que resulta coherente con un checkpoint de ~0,5B en fp16 y no con 3B. La arquitectura, por tanto, hereda la de Qwen2.5 (transformer denso con RoPE, GQA y SwiGLU) en su variante de 0,5B. El modelo está orientado a un asistente conversacional en ruso con una personalidad definida ("Mida"), y su relevancia principal es metodológica: demuestra un flujo de entrenamiento distribuido sobre hardware heterogéneo y gratuito (Colab T4, Kaggle, portátiles) usando el Hub de Hugging Face como capa de coordinación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de Qwen2.5-0.5B-Instruct) |
| Parametros totales | No disponible de forma explícita; el nombre indica 3B, pero el tamaño del repo (1,3 GB) y la base declarada (Qwen2.5-0.5B) apuntan a ~0,5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Pesos globales en float16; deltas de entrenamiento cuantizadas en int8 con escala por tensor (max|Δ|/127) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`checkpoint.safetensors`, `momentum.safetensors`) y PyTorch (`deltas/*.pt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer denso decoder-only con atención de consultas agrupadas (GQA), embeddings rotatorios (RoPE) y FFN con activación SwiGLU. La model card no documenta cambios estructurales respecto al checkpoint semilla; el proyecto contempla ampliar la arquitectura a medida que la red acumule recursos de cómputo, pero no se especifica ningún plan concreto ni dimensiones objetivo.

El entrenamiento sigue el protocolo DiLoCo en cuatro fases: (1) inner step con AdamW local, learning rate por defecto 1e-4 y un número configurable de pasos; (2) cálculo de la delta Δ = W_local − W_global y cuantización int8 por tensor con escala max|Δ|/127 (compresión aproximada de 4x); (3) outer step con media de las deltas de la red y optimizador de Nesterov con momento μ = 0,9, según la fórmula m = μ·m + mean(Δ), W_global += m; (4) sincronización publicando el nuevo `checkpoint.safetensors` en el Hub, archivando deltas e incrementando el contador de ronda. La coordinación entre agregadores se resuelve con un lock best-effort (`deltas/.lock`); los conflictos de commit se sobrescriben y la red se recupera por sí misma. El dataset de entrenamiento es Mida-SFT-Mix (45.000 ejemplos, corpus general más un ancla de personalidad), y el carácter del modelo se define con Mida-Personality-Dataset. No se documenta uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en ruso, con un estilo de asistente definido (respuestas cortas y con carácter).
- SFT sobre un mix de corpus general y ancla de personalidad, orientado a mantener un tono consistente.
- Participación en entrenamiento descentralizado como worker o como agregador (no es una capacidad de inferencia, sino del ecosistema del repositorio).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: limitadas al ruso según el campo `language`.
- Modo de razonamiento (thinking), visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional en ruso para prototipos: el modelo está afinado con un ancla de personalidad y responde en estilo de asistente breve, adecuado para demos de chat y pruebas de UX antes de invertir en modelos mayores.
- Investigación en entrenamiento descentralizado: sirve como banco de pruebas reproducible para estudiar DiLoCo, cuantización int8 de deltas, agregación con Nesterov y tolerancia a fallos en una red de workers voluntarios.
- Experimentos de personalización por SFT: el par dataset de personalidad + pipeline de deltas permite medir cómo un estilo concreto sobrevive a la agregación de pesos entre nodos.
- Docencia y formación en ML distribuido: el flujo completo (worker en Colab T4, subida de delta, agregación, publicación de checkpoint) es un ejemplo práctico de entrenamiento colaborativo sin clúster central.
- Evaluación de robustez de agregación: con deltas int8 y locks best-effort, el repositorio permite estudiar condiciones de carrera, conflictos de commit y recuperación automática del estado global.
- Generación de texto en entornos con recursos muy limitados: al partir de un checkpoint de ~0,5B en fp16, puede ejecutarse en GPU de consumo o incluso CPU para tareas de chat sencillas en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un checkpoint de ~0,5B en fp16 se sitúa en torno a 1-2 GB, y en cuantizaciones de 8 o 4 bits por debajo de 1 GB (estimación basada en el tamaño del repo, no confirmada por el autor).
- GPU recomendadas: no disponibles; el autor menciona compatibilidad con CUDA, ROCm, MPS, DirectML y CPU para el worker de entrenamiento.
- GPU de consumo: el worker está pensado para ejecutarse en Google Colab con T4 gratuita, lo que implica que cabe en GPU de gama media y en equipos sin GPU.
- Requisitos de nodo para entrenamiento: ~8 GB de RAM libre para el checkpoint actual de 0,5B; en nodos con GPU se reduce gracias a fp16/autocast y gradient checkpointing.
- Opciones de despliegue: el repositorio usa `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mida-LM-3B-Base | ~0,5B (según base declarada; el nombre indica 3B) | No disponible | Descentralizado DiLoCo sobre Qwen2.5-0.5B-Instruct | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (según documentación pública de Qwen2.5) | Preentrenamiento + SFT + RLHF centralizado | Apache-2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación pública de Qwen2.5) | Preentrenamiento + SFT + RLHF centralizado | Apache-2.0 | Hugging Face, ampliamente adoptado |

La comparativa se limita a la familia Qwen2.5 porque el propio autor declara Qwen2.5-0.5B-Instruct como checkpoint semilla; no se dispone de datos de benchmarks de Mida-LM-3B-Base para comparar rendimiento.

## Limitaciones y advertencias

- Inconsistencia entre el nombre del repositorio (3B) y la evidencia disponible (base Qwen2.5-0.5B, repo de 1,3 GB): conviene verificar el número real de parámetros antes de planificar despliegues.
- Proyecto de investigación community-driven: el autor advierte explícitamente de no usarlo donde un error tenga un coste alto.
- Riesgo de alucinación propio de un modelo de ~0,5B sin benchmarks publicados; no hay evaluación de calidad ni de seguridad.
- Idioma limitado al ruso; el rendimiento en castellano u otros idiomas no está garantizado.
- Entrenamiento descentralizado con agregación best-effort: la calidad del checkpoint depende de la participación y de la heterogeneidad de los nodos, sin garantías de convergencia.
- Sin datos de contexto máximo confirmados en la model card; no asumir la ventana de 32.768 tokens de Qwen2.5 sin verificación.
- Licencia Apache-2.0: permite uso comercial, pero el proyecto no ofrece garantías ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo y sin validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t4t455/Mida-LM-3B-Base
- Historial de rondas (commits): https://huggingface.co/t4t455/Mida-LM-3B-Base/commits/main
- Dataset de entrenamiento: https://huggingface.co/datasets/t4t455/Mida-SFT-Mix
- Espacio de estado de la red: https://huggingface.co/spaces/t4t455/Mida-LM-Swarm-Coordinator
- Checkpoint semilla: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
