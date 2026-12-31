# netprojects/SenseNova-Loop-9B-LayerFit-MLX-3bit

## Resumen

SenseNova-Loop-9B-LayerFit-MLX-3bit es una cuantización de 3 bits del modelo de razonamiento SenseNova-Loop-9B de SenseNova, empaquetada para Apple Silicon con el formato MLX. La conversión la firma NetProjects (Paris Michalas) y emplea LayerFit, una receta de búsqueda por capa que reparte el presupuesto de bits donde más impacto tiene, en lugar de aplicar la misma precisión a todas las capas. El resultado ocupa 5,3 GB en disco y mantiene en coma flotante las normas, los routers de bucle, la torre de visión y la cabeza MTP de borrador.

El modelo base es un transformer con bucles («looped transformer») de 9.000 millones de parámetros, orientado a razonamiento y conversación, con entrada de imagen y decodificación especulativa mediante cabeza MTP. La versión cuantizada conserva esas capacidades y añade un modo de razonamiento opcional mediante etiquetas think, que se activa con `enable_thinking=True` en la plantilla de chat.

Su relevancia práctica está en que permite ejecutar un modelo de 9B con visión en Mac con 8-16 GB de memoria unificada, cuando las builds bf16 o de 8 bits no caben en esos equipos. El autor publica además que, a igual tamaño, LayerFit 3-bit mejora la concordancia Top-1 con bf16 del 72,5 % al 80,3 % y reduce el error KL un 53 % frente a una cuantización 3-bit estándar de su propio banco de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), atención lineal y lineal completa, con torre de visión y cabeza MTP (según etiquetas y model card) |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits mixta por capa (LayerFit); existen builds 4-bit, 6-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), más `vision.safetensors` en bfloat16 |

## Arquitectura y entrenamiento

El modelo base, `sensenova/SenseNova-Loop-9B`, es un transformer con bucles: un bloque de capas se aplica repetidamente bajo el control de routers, lo que aumenta la profundidad efectiva de cómputo sin incrementar el número de parámetros. Las etiquetas del repositorio citan «mhc» y «qwen3_5», y la model card menciona atención clásica y bloques de atención lineal en distintas capas, además de una torre de visión y una cabeza MTP para decodificación especulativa.

Sobre el entrenamiento no hay datos en la información disponible: no se indica número de tokens, composición del dataset ni si se usó RLHF o DPO. La capa de cuantización sí está documentada: LayerFit mide la degradación de cada componente (atención, bloques de atención lineal, MLP de cada capa, embeddings y cabeza de salida) a baja precisión y redistribuye el presupuesto de bits con un tamaño total fijo. La receta exacta se publica en `layerfit-recipe.json`, y las normas en float32, los routers de bucle, la torre de visión y la cabeza MTP se mantienen sin cuantizar.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat.
- Modo de razonamiento opcional mediante etiquetas think, activable con `enable_thinking=True`; desactivado por defecto en el ejemplo de la model card.
- Entrada de imagen: la torre de visión acepta una o varias imágenes por petición mediante `scripts/generate_vision.py` del runtime `sensenova-loop-mlx` v0.3.0, con límite por defecto de unos 1 megapíxel por imagen y hasta 16,7 MP configurable.
- Decodificación especulativa con la cabeza MTP incluida en los pesos, aunque solo accesible a través del runtime citado y no de `mlx_lm.server`.
- Capacidades multilingües: no documentadas; el banco de pruebas menciona pasajes retenidos en varios idiomas, pero no se enumeran idiomas soportados.
- Código, matemáticas y tool calling: no documentados explícitamente en la información disponible.

## Casos de uso

- Asistente local en MacBook con 16 GB de memoria unificada: la build de 5,3 GB deja margen para sistema, contexto y caché KV, y se sirve con `mlx_lm.server` exponiendo una API compatible con OpenAI para clientes locales.
- Chat con análisis de imagen: el runtime v0.3.0 permite pasar una o varias fotos a `scripts/generate_vision.py` para describir escenas, leer documentos fotografiados o resumir capturas, manteniendo la torre de visión en bf16.
- Procesamiento por lotes sin GPU: un script sobre `mlx_lm.generate` puede clasificar, resumir o reescribir documentos por lotes en Apple Silicon sin depender de CUDA ni de servicios en la nube.
- Razonamiento con presupuesto de cómputo controlado: activando el modo de pensamiento para tareas de matemáticas o lógica y desactivándolo para respuestas cortas, usando el mismo modelo y el mismo archivo de pesos.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP incluida permite experimentar con generación acelerada en el runtime `sensenova-loop-mlx`, útil para evaluar el coste de razonamiento antes de pasar a producción.
- Entorno con memoria muy ajustada (8 GB): el autor indica que la build 3-bit entra en 8 GB «tight», lo que permite demos y pruebas de concepto en Mac con 8 GB, aceptando pérdida de precisión en capas críticas.
- Evaluación comparativa de cuantizaciones: para equipos que quieran medir el impacto de LayerFit frente a una cuantización uniforme, el repositorio publica la receta y los números de referencia de su propio banco de pruebas.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización, medidos el 27 de noviembre de 2026 en un MacBook Pro M5 Max, comparando pesos de lenguaje frente a su build bf16, pasajes retenidos en varios idiomas y GSM8K con el modo de pensamiento desactivado (30 preguntas):

| Prueba | 3-bit estándar | LayerFit 3-bit |
|---|---|---|
| Concordancia Top-1 con bf16 | 72,5 % | 80,3 % |
| Error KL | 0,5978 | 0,2791 (53 % menor) |
| GSM8K (30 preguntas) | 27/30 | 29/30 |

La comparación es frente a una cuantización 3-bit estándar creada por el propio autor para la prueba; no se publica una build 3-bit estándar. No hay datos de benchmarks del modelo base ni comparaciones con modelos de terceros en la información disponible.

## Requisitos de hardware

- Memoria en disco: 5,3 GB (el repositorio ocupa 5,4 GB).
- Memoria unificada sugerida por el autor: 8 GB (justo) o 16 GB; la build 4-bit indica 16 GB.
- Plataforma: Apple Silicon exclusivamente; requiere Python 3.11 o superior y `mlx-lm` 0.32 o superior.
- Inferencia de texto: `mlx_lm.load` y `mlx_lm.server` con `trust_remote_code=True`.
- Inferencia con imagen y decodificación MTP: runtime `sensenova-loop-mlx` v0.3.0, más `pillow`; se descarga con `hf download` o clonando el repositorio.
- VRAM para GPU CUDA (A100, H100, RTX 4090): aplicable; el formato MLX no está pensado para CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Build | Tamano | Memoria de Mac sugerida | Precisión |
|---|---|---|---|
| SenseNova-Loop-9B LayerFit MLX 3-bit (esta) | 5,3 GB | 8 GB (justo) o 16 GB | 3 bits mixta |
| SenseNova-Loop-9B LayerFit MLX 4-bit | 6,4 GB | 16 GB | 4 bits mixta |
| SenseNova-Loop-9B MLX 6-bit / 8-bit / bf16 | Mayor | No disponible | 6, 8 bits y bf16 |
| 3-bit estándar del autor (solo banco de pruebas) | Mismo presupuesto | No disponible | 3 bits uniforme |

No hay en la información disponible comparaciones con modelos de otras familias o con versiones GGUF del mismo modelo base.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce pérdida de precisión: 80,3 % de concordancia Top-1 con bf16 y 29/30 en GSM8K en el banco del autor, frente a un techo de 30/30 en esa prueba concreta.
- Solo funciona en Apple Silicon y con `mlx-lm` 0.32 o superior; no es directamente utilizable en CUDA ni en servidores x86 convencionales.
- La entrada de imagen y la decodificación MTP no están disponibles en `mlx_lm.server`, solo en el runtime `sensenova-loop-mlx` v0.3.0.
- Cada imagen consume memoria adicional; el límite por defecto es de unos 1 megapíxel y subirlo a 16,7 MP exige mucha más memoria.
- El idioma y el multilingüismo no están documentados; no se puede asumir un rendimiento concreto en castellano.
- La model card no detalla sesgos, riesgo de alucinación, longitud de contexto máxima ni datos de entrenamiento.
- Licencia Apache-2.0, igual que el modelo base; la model card incluye el aviso de que NetProjects no está afiliada a SenseNova, y LayerFit es una marca de NetProjects.
- Los números de LayerFit proceden de un banco de pruebas propio con 30 preguntas de GSM8K y pasajes retenidos, sin terceros independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Runtime para visión y MTP (v0.3.0): https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- NetProjects: https://netprojects.com
