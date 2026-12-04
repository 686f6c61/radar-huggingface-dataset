# p-hoep/jevma-4-E2B-it-L25-ONNX-Q4

## Resumen

Jevma-4-E2B-it-L25-ONNX-Q4 es la variante cuantizada a 4 bits y exportada a ONNX del modelo Jevma L25, un modelo de decisión probabilística de un solo paso (single-pass) desarrollado por el usuario p-hoep. Se construye podando el modelo multimodal `google/gemma-4-E2B-it` (licencia Apache 2.0) hasta conservar únicamente el decodificador de texto `Gemma4TextModel`, y se le acopla una cabeza de decisión (`DecisionHead`) implementada como un MLP float32 de 2 capas con dimensiones 1536 → 512 → 10, que aplica enmascaramiento dinámico de logits para entre 2 y 10 opciones.

El modelo no es un generador de texto generalista: es un clasificador de decisiones calibrado, etiquetado por el autor como "Jev (System 1)", pensado para resolver tareas de elección probabilística con baja latencia. Esta variante concreta está empaquetada como un grafo ONNX unificado con cuantización simétrica de 4 bits (`MatMulNBits` + `GatherBlockQuantized`), activaciones en float32 y una cabeza de decisión sin cuantizar, con el objetivo de ejecutarse directamente en el navegador mediante WebGPU (`onnxruntime-web`).

Su relevancia actual reside en el despliegue en el cliente: con 1,96 GB en disco y una latencia p50 de 209 ms en CUDA, permite incorporar un modelo de decisión calibrado en aplicaciones web sin depender de servidores. El autor reporta 0 fallos de esquema en las 231 tareas públicas de JevBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel podado a 25 capas) + cabeza MLP de decisión (1536 → 512 → 10) |
| Parametros totales | no disponible (repo de 6,1 GB; pesos ONNX Q4 de 1,96 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits simétrica (`MatMulNBits`, `GatherBlockQuantized`); activaciones y cabeza en float32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, del que se eliminan las capacidades multimodales para conservar solo el decodificador de texto. Sobre ese tronco podado a 25 capas (de ahí el sufijo L25) se añade una `DecisionHead` float32 de dos capas con activación intermedia de 512 unidades y salida de 10 logits, que se enmascaran dinámicamente según el número de opciones de cada tarea (entre 2 y 10). La inferencia es de un solo paso: no hay generación autoregresiva de tokens de razonamiento, sino una pasada directa que produce una distribución de probabilidad sobre las opciones.

El ajuste se realizó sobre el corpus `SargeDev/jev-distill-corpus-v3`, orientado a destilación de decisiones. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es la calibración explícita: el autor reporta métricas de Expected Calibration Error (ECE) y Brier score, lo que indica que el entrenamiento optimiza no solo la precisión sino también la fiabilidad de las probabilidades emitidas. La exportación a ONNX emplea cuantización de bloques de 4 bits en las matrices de pesos manteniendo activaciones en float32 para preservar la estabilidad numérica de la cabeza de decisión.

## Capacidades

- Clasificación de decisiones probabilísticas: elige entre 2 y 10 opciones y devuelve una distribución calibrada, no solo la etiqueta ganadora.
- Razonamiento probabilístico de un solo paso (sin cadena de pensamiento explícita).
- Calibración de confianza: métricas ECE y Brier reportadas por el autor.
- Ejecución en navegador mediante WebGPU (`onnxruntime-web`), con fallback a WASM.
- Inferencia de baja latencia (209 ms p50 en CUDA según el autor).
- Salida con esquema estricto: 0 fallos de validación en las 231 tareas de JevBench.
- Solo texto; sin visión, audio ni tool calling.
- Solo inglés; sin capacidades multilingües declaradas.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno.

## Casos de uso

- Enrutamiento de decisiones en aplicaciones web: integrar el grafo ONNX en el cliente para elegir entre un conjunto acotado de acciones (por ejemplo, mostrar un formulario, escalar a soporte o pedir más datos) sin llamada al servidor, aprovechando los 1,96 GB y la ejecución WebGPU.
- Clasificación con umbral de confianza: usar la distribución calibrada para derivar automáticamente casos de baja confianza a revisión humana, gracias a la ECE reportada de 0,0413 en tareas fáciles.
- Triaje en asistentes conversacionales: decidir la intención del usuario entre un número limitado de categorías antes de invocar un LLM generativo mayor, reduciendo coste y latencia en el camino crítico.
- Motores de decisión offline o edge: desplegar en dispositivos sin conectividad o con requisitos de privacidad estrictos, ya que el modelo corre íntegramente en el navegador sin enviar datos a un backend.
- Evaluación de sistemas de decisión: servir como baseline calibrado en pipelines de investigación que necesiten comparar políticas de decisión con métricas de calibración (ECE, Brier) además de precisión.
- Pruebas A/B y personalización: seleccionar variantes de contenido o flujos entre un conjunto discreto de opciones con latencia de dos dígitos de milisegundos en GPU, adecuado para decisiones en tiempo real dentro de una página.
- Filtrado previo en pipelines de datos: clasificar registros en categorías discretas antes de un procesamiento más costoso, con la ventaja de que el modelo puede ejecutarse en el propio navegador del operador.

## Benchmarks y rendimiento

Resultados declarados por el autor en JevBench Public (no verificados de forma independiente):

| Dataset | Tareas | Accuracy | ECE | Otras metricas |
|---|---|---|---|---|
| JevBench Public (easy) | 48 | 1,0000 | 0,0413 | — |
| JevBench Public (original) | 72 | 0,7917 | 0,0463 | 86,1 % en paráfrasis |
| JevBench Public (hard) | 111 | 0,4234 | no disponible | Brier 0,7108 |

Comparativa dentro de la familia L25 según la model card:

| Variante | Disco (GB) | easy Acc | original Acc | hard Acc | p50 original |
|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00 % | 80,56 % | 44,14 % | 18,1 ms |
| L25-MLX-4bit (Apple M2) | 1,76 | 100,00 % | 80,56 % | 44,14 % | 301,7 ms |
| L25-ONNX-Q4 (WebGPU/ORT) | 1,96 | 100,00 % | 79,17 % | 42,34 % | 209,0 ms (CUDA) |
| L25-MLX-6bit (Apple M2) | 2,53 | 100,00 % | 80,56 % | 41,44 % | 320,5 ms |
| L25-MLX-8bit (Apple M2) | 3,30 | 100,00 % | 80,56 % | 41,44 % | 453,1 ms |
| L25-MLX-3bit (Apple M2) | 1,38 | 97,92 % | 72,22 % | 36,04 % | 284,5 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el grafo ocupa 1,96 GB en disco y las activaciones son float32, por lo que se recomienda al menos 3-4 GB de memoria disponible en el dispositivo de ejecución.
- GPU de referencia del autor: RTX 5090 para la variante bf16 (18,1 ms p50); la variante ONNX Q4 reporta 209 ms p50 en CUDA.
- Cabe en GPU de consumo: sí, por tamaño; la cuantización a 4 bits está pensada para ejecución en navegador con WebGPU (Chrome, Edge, Safari) y fallback a WASM.
- Apple Silicon: el autor recomienda la variante MLX-4bit (1,76 GB) para Mac; esta variante ONNX no está optimizada para MLX.
- Opciones de despliegue: `onnxruntime-web` con `executionProviders: ['webgpu', 'wasm']`; también puede ejecutarse con ONNX Runtime nativo en CUDA o CPU.
- Latencia: 209 ms p50 en original (CUDA) según el autor; no se reporta throughput (peticiones por segundo) ni latencia en navegador.
- Almacenamiento: 6,1 GB de repositorio total (incluye pesos externos `model.onnx.data`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Despliegue |
|---|---|---|---|---|---|
| Jevma-4-E2B-it-L25-ONNX-Q4 | no disponible | no disponible | Decisión probabilística calibrada, single-pass | Apache 2.0 | ONNX / WebGPU / navegador |
| Jevma-4-E2B-it-L25 (bf16) | no disponible | no disponible | Igual, precisión completa | Apache 2.0 | CUDA (PyTorch/safetensors) |
| Jevma-4-E2B-it-L25-MLX-4bit | no disponible | no disponible | Igual, optimizado para Apple Silicon | Apache 2.0 | MLX |
| google/gemma-4-E2B-it | no disponible | no disponible | LLM multimodal generativo | Apache 2.0 | Múltiples backends |

No se dispone de datos de benchmarks de modelos de decisión comparables de terceros en la información proporcionada; la comparación se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Modelo especializado: no genera texto libre ni mantiene conversaciones; su uso fuera de tareas de clasificación/decisión entre 2 y 10 opciones no está soportado.
- Solo inglés: no hay soporte multilingüe declarado, lo que limita su uso en castellano u otros idiomas.
- Rendimiento degradado en tareas difíciles: 42,34 % de accuracy en JevBench hard, insuficiente para decisiones de alta criticidad sin supervisión humana.
- Datos de benchmarks no verificados: todas las métricas proceden del autor (`verified: false`); no hay evaluación independiente.
- Riesgo de calibración fuera de distribución: la ECE reportada se mide en JevBench; en dominios distintos la calibración puede degradarse y no debe asumirse.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `google/gemma-4-E2B-it` conviene revisar los términos de Gemma aplicables al modelo base.
- Contexto no documentado: se desconoce la longitud máxima de entrada, lo que dificulta planificar entradas largas.
- Repositorio con 0 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento ni soporte de la comunidad.
- Despliegue en navegador dependiente de WebGPU: la disponibilidad y el rendimiento varían según navegador, sistema operativo y GPU del cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Modelo base (bf16): https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Modelo original Gemma: https://huggingface.co/google/gemma-4-E2B-it
- Variante MLX 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-8bit
- Variante MLX 3-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-3bit
- Familia completa de modelos Jevma: https://huggingface.co/p-hoep
- Demo en vivo (Hugging Face Space): https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en vivo (Cloudflare Pages): https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
