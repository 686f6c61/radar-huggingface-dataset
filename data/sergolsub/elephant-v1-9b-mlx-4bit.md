# sergolsub/elephant-v1-9B-MLX-4bit

## Resumen

Elephant-v1-9B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo base baselabs/elephant-1, publicada por el usuario sergolsub. El modelo original, desarrollado por Basel Labs, es un transformer de aproximadamente 9.400 millones de parámetros orientado a la toma de decisiones estructuradas: en lugar de generar texto libre, clasifica entradas en categorías definidas por el usuario (tipos de decisión noul, choice y score) mediante cabezas de decisión específicas. Esta versión concreta está pensada para ejecutarse en Apple Silicon a través de la librería mlx_lm.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización agresiva (4 bits) sobre un modelo de 9B con métricas de degradación medidas explícitamente contra el original en bf16 y contra una conversión intermedia de 8 bits. El autor publica precisión, perplejidad y divergencia KL de las probabilidades de decisión, lo que permite evaluar con rigor el coste de calidad de comprimir el modelo de 18,84 GB a 7,43 GB.

El modelo no es un generador de propósito general ni un chat: su interfaz es una función `decide()` que recibe un texto y un conjunto de preguntas tipadas con criterios, y devuelve decisiones. Esto lo encuadra en la categoría de modelos de clasificación y enrutamiento, no en la de asistentes conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tags); cabezas de decisión adicionales |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX affine, group size heredado del 8-bit); existe versión 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout MLX), 3 shards; repo de 7,4 GB |
| Modelo base | baselabs/elephant-1 |
| Librería | mlx |
| Tamaño en disco | 7,43 GB |
| Memoria pico residente | 8,24 GB (medido en Mac mini M4 Pro 48 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 9,4B parámetros etiquetado en Hugging Face con la familia qwen3_5, lo que sugiere una arquitectura derivada de la línea Qwen 3.5. Sobre esa base, baselabs/elephant-1 añade un modo de decisión con cabezas específicas (los ficheros `decision_config.json`, `joint_config.json` y `onejev_mlx.py` del repo dan fe de esta glue de inferencia). La interfaz no genera texto libre: produce una probabilidad sobre opciones tipadas —noul (sí/no), choice (selección entre criterios) y score (puntuación ordinal sobre una lista de criterios)—.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card solo documenta el proceso de cuantización: la versión 4-bit se obtuvo desquantizando la conversión 8-bit del mismo autor y requantizando en affine 4-bit con el mismo group size, sin reentrenamiento ni cambios de arquitectura. Se midió la divergencia KL de las probabilidades de decisión contra el original bf16, con una KL media de 3,28e-02 nats (p95 1,15e-01, máximo 4,82e-01) sobre 100 filas de evaluación.

## Capacidades

- Toma de decisiones estructuradas: clasificación binaria (noul), selección entre opciones con criterios (choice) y puntuación ordinal (score).
- Enrutamiento de tickets y peticiones: asignación a equipos o colas según criterios definidos en la llamada.
- Evaluación de severidad e impacto sobre una escala de criterios.
- Detección de intención (por ejemplo, si el cliente pide un reembolso).
- Interfaz programática vía `OneJev.decide(texto, especificación_de_preguntas)` con múltiples preguntas por llamada.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte multilingüe explícito.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una pregunta de tipo choice con criterios como billing o shipping, y devuelve el equipo adecuado. Es adecuado porque su salida es directamente una distribución sobre opciones, sin necesidad de parsear texto.
- Detección de intención de reembolso: con una pregunta noul ("¿el cliente quiere un reembolso?"), el modelo clasifica la petición en una sola llamada de ~1,6 s de latencia mediana en M4 Pro.
- Triaje de severidad de incidencias: usando el tipo score con criterios ordinales (cosmetic, annoying, blocks), permite priorizar colas de trabajo de soporte técnico.
- Moderación o filtrado por categorías: clasificación de contenido en categorías predefinidas con criterios explícitos, aprovechando que las opciones se definen en tiempo de inferencia.
- Enrutamiento en pipelines de agentes: el modelo actúa como router barato que decide qué herramienta o subagente debe manejar una petición, antes de invocar un LLM generativo mayor.
- Clasificación por lotes en local: al caber en 8,24 GB de memoria pico, puede ejecutarse en un Mac mini M4 Pro para procesar colas de decisiones sin depender de la nube.
- Etiquetado asistido de datos: generar etiquetas estructuradas sobre corpus de texto con criterios configurables, útil para construir datasets de entrenamiento.

## Benchmarks y rendimiento

Datos medidos por el autor en Mac mini M4 Pro 48 GB, MLX 4-bit, sobre el mismo conjunto de evaluación para todas las versiones:

| Versión | Accuracy | noul | choice | score | PPL | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 92,2% | 95,0% | 92,0% | 88,0% | 1,771 | referencia | 18,84 GB | 735 ms |
| 8-bit | 92,2% | 95,0% | 92,0% | 88,0% | 1,769 | 3,05e-04 | 11,4 GB | 657 ms |
| 4-bit (esta ficha) | 86,7% | 92,5% | 84,0% | 80,0% | 1,897 | 3,28e-02 | 7,43 GB | 1654 ms |

Desglose de la divergencia KL por filas (100 filas evaluadas):

| Par | Media | p95 | Máximo |
|---|---|---|---|
| original → 8-bit | 3,05e-04 | 1,23e-03 | 2,04e-03 |
| 8-bit → 4-bit | 3,28e-02 | 1,25e-01 | 4,64e-01 |
| original → 4-bit | 3,28e-02 | 1,15e-01 | 4,82e-01 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8,24 GB de memoria pico residente medida; 7,43 GB en disco.
- Hardware de referencia: Mac mini M4 Pro con 48 GB de memoria unificada; carga en 4,98 s.
- Cabe en Apple Silicon con al menos 16 GB de memoria unificada (recomendable 24 GB o más para margen).
- No está pensado para GPU NVIDIA: el formato es MLX, no GGUF ni safetensors estándar de transformers.
- Despliegue: librería `mlx_lm` y el loader propio `onejev_mlx.py` incluido en el repo; el autor menciona un servidor `/v1/systemone` y un `serve.patch`.
- Latencia medida: 1654 ms mediana por decisión; throughput sostenido de 0,89 decisiones cortas por segundo.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elephant-v1-9B-MLX-4bit (esta ficha) | 9,41B | no disponible | MLX safetensors 4-bit | MIT | Hugging Face, 121 descargas |
| baselabs/elephant-1 (original bf16) | 9,41B | no disponible | safetensors bf16 | MIT | Hugging Face (upstream) |
| sergolsub/elephant-v1-9B-MLX-8bit | 9,41B | no disponible | MLX safetensors 8-bit | MIT | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría de toma de decisiones estructuradas. La comparativa se limita a las tres versiones del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- Degradación de calidad medible: la cuantización a 4 bits reduce la precisión del 92,2% al 86,7%, con caída notable en choice (92,0% → 84,0%) y score (88,0% → 80,0%). Para tareas sensibles, la versión 8-bit conserva la calidad del original con la mitad del tamaño.
- Latencia más alta que las otras versiones: 1654 ms frente a 735 ms (bf16) y 657 ms (8-bit), más del doble.
- El modelo no es un generador de texto: no debe usarse para chat, redacción ni generación de código. Su interfaz es exclusivamente de decisión.
- No se documentan idiomas soportados; no hay garantía de comportamiento correcto en castellano.
- Riesgo de alucinación no evaluado: al ser un clasificador, el fallo se manifiesta como asignación errónea de categoría, no como texto inventado.
- Licencia MIT heredada del upstream; en caso de conflicto prevalece la del repositorio original baselabs/elephant-1.
- Dependencia de código propio del autor (`onejev_mlx.py`, `serve.patch`): no es un modelo estándar de transformers y requiere el loader incluido.
- Sin auditoría de KL a nivel de pesos por tensor: el autor indica que no se ejecutó `kl_weight_audit.py` para este repo.
- Solo compatible con Apple Silicon vía MLX; no desplegable en infraestructura NVIDIA estándar sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/elephant-v1-9B-MLX-4bit
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Versión 8-bit del mismo autor: https://huggingface.co/sergolsub/elephant-v1-9B-MLX-8bit
