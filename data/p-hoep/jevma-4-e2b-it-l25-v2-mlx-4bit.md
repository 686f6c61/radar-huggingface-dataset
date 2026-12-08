# p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit

## Resumen

jevma-4-E2B-it-L25-v2-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Jevma-4-E2B-it-L25-v2, desarrollado por el usuario p-hoep. Se trata de un modelo de decision de "System 1" (respuesta en un solo paso, sin cadena de razonamiento explicita) construido sobre una arquitectura Gemma 4 de 25 capas, con 3.303.875.865 parametros totales y un peso en disco de 1,78 GB. Su proposito es resolver tareas de clasificacion y seleccion entre opciones multiples: dado un contexto y un conjunto de alternativas, el modelo elige la mas adecuada y devuelve una salida con esquema estricto.

La relevancia de esta variante concreta reside en que es la unica del conjunto L25-v2 optimizada para Apple Silicon mediante Metal y MLX, lo que permite ejecutarla en local en equipos Mac con memoria unificada. Incorpora innovaciones tecnicas poco habituales en modelos de este tamano: una cabeza de decision equivariante en float32 (EquivariantOptionHead), 6 tokens de pausa latentes, temperatura aprendida por prompt y truncado de contextos por la parte central. El modelo esta pensado exclusivamente para ingles y se distribuye bajo licencia Apache 2.0.

El modelo se publico en diciembre de 2026 y cuenta con 42 descargas y ningun "like" en Hugging Face, lo que indica una adopcion muy temprana y un ecosistema reducido. Su pipeline declarado es text-classification y su uso esta orientado a la toma de decisiones acotada, no a la generacion libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (25 capas), con EquivariantOptionHead en float32 |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048+ tokens (contextos truncados por la parte central) |
| Tipos de cuantizacion | 4 bits (MLX); la familia incluye variantes de 4, 6 y 8 bits y ONNX Q4 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo se basa en la familia Gemma 4 con 25 capas y una cabeza de decision especifica denominada EquivariantOptionHead, implementada en float32 para preservar precision numerica en la seleccion entre opciones. La arquitectura incorpora 6 tokens de pausa latentes que actuan como estado interno de computacion antes de emitir la decision, y una temperatura aprendida por prompt que ajusta la calibracion de la salida de forma individualizada. El truncado de contextos por la parte central (middle truncation) permite manejar entradas de 2048 o mas tokens conservando tanto el inicio como el final del contexto, que suelen ser las zonas mas informativas.

El entrenamiento se realizo sobre el dataset SargeDev/jev-distill-corpus-v3, un corpus de destilacion segun su nombre. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal declarada es el caracter "equivariante" de la cabeza de decision, que busca que la eleccion entre opciones sea estable ante permutaciones del orden de las alternativas, junto con la calibracion de probabilidades medida mediante ECE y Brier en el benchmark JevBench.

## Capacidades

- Clasificacion y decision entre opciones multiples: dado un contexto y una lista de alternativas, devuelve la opcion seleccionada con esquema estricto (100% de validez de esquema en JevBench).
- Decision en un solo paso ("System 1"): no genera cadenas de razonamiento largas, lo que reduce latencia.
- Numero ilimitado de opciones candidatas, segun la model card.
- Calibracion de confianza: la temperatura aprendida por prompt y las metricas ECE y Brier permiten usar las probabilidades como señal de confianza.
- Manejo de contextos de 2048 o mas tokens mediante truncado central.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es de un solo paso.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: tokens de pausa latentes y cabeza equivariante; vision y audio no disponibles.

## Casos de uso

- Triaje de incidencias en operaciones: dado un contexto de alerta (por ejemplo, CPU al 100% en una replica y pool de conexiones agotado), el modelo elige entre acciones como "activar failover", "reiniciar el demonio primario" o "silenciar alertas". El ejemplo de la model card ilustra exactamente este escenario.
- Enrutamiento de tickets de soporte: clasificar una consulta entrante en una de varias categorias o colas de atencion, aprovechando la validez estricta del esquema de salida para integrarlo en un pipeline automatizado.
- Moderacion de contenido acotada: seleccionar entre categorias de politica predefinidas para cada mensaje, con la ventaja de que el modelo devuelve una opcion valida sin texto libre.
- Clasificacion de documentos o correos: asignar etiquetas entre un conjunto abierto de opciones sin limite de alternativas, util en bandejas de entrada compartidas.
- Decisiones de negocio acotadas: seleccionar entre estrategias predefinidas (por ejemplo, aprobar, escalar o rechazar una solicitud) con una señal de confianza calibrada que permite fijar umbrales de derivacion a revision humana.
- Ejecucion local en Mac para prototipado: al ser una variante MLX de 1,78 GB, permite iterar en un portatil Apple Silicon sin GPU dedicada, integrandolo en scripts de evaluacion o demos internas.
- Evaluacion de calibracion en investigacion: las metricas ECE y Brier publicadas y la cabeza equivariante lo hacen util como banco de pruebas para estudiar decision con opciones multiples y estabilidad ante permutaciones.

## Benchmarks y rendimiento

Resultados oficiales en JevBench sobre las 231 tareas publicas (48 easy, 72 original, 111 hard), ejecutados en Apple Silicon Metal con 100% de validez estricta de esquema:

| Split | Precision | ECE (menor mejor) | Brier (menor mejor) | Parafraseo | Latencia p50 | Latencia p95 |
|---|---|---|---|---|---|---|
| easy | 100,00% | 0,0313 | 0,0121 | no disponible | 268,2 ms | 1563,4 ms |
| original | 80,56% | 0,0944 | 0,2579 | 77,8% | 395,2 ms | 4035,6 ms |
| hard | 46,85% | 0,1654 | 0,6811 | no disponible | 3095,0 ms | 6327,5 ms |

Comparativa dentro de la familia L25-v2 (seleccion de variantes):

| Variante | Hardware | Disco (GB) | Precision easy | Precision original | Precision hard | p50/p95 original |
|---|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2 | RTX 5090 | 6,28 | 100,00% | 84,72% | 45,95% | 17,1 / 17,5 ms |
| MLX-4bit (esta) | Apple Silicon Metal | 1,78 | 100,00% | 80,56% | 46,85% | 395,2 / 4035,6 ms |
| ONNX-Q4 | RTX 5090 (ORT CPU) | 2,02 | 100,00% | 81,94% | 47,75% | 353,8 / 444,1 ms |
| MLX-6bit | Apple Silicon Metal | 2,55 | 100,00% | 86,11% | 43,24% | 380,4 / 4000,6 ms |
| MLX-8bit | Apple Silicon Metal | 3,32 | 100,00% | 83,33% | 44,14% | 340,4 / 2866,1 ms |
| 8bit | RTX 5090 | 5,06 | 100,00% | 83,33% | 45,05% | 74,9 / 76,0 ms |
| 4bit | RTX 5090 | 4,51 | 100,00% | 75,00% | 40,54% | 27,8 / 28,4 ms |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,78 GB en disco para los pesos en 4 bits; en ejecucion conviene reservar algo mas para el estado de inferencia, aunque la model card no especifica el consumo exacto en memoria.
- Hardware objetivo: Apple Silicon con Metal y MLX (Mac con chip M1 o posterior). La model card indica "Apple Silicon Metal" como hardware de referencia.
- GPU dedicadas: no es el objetivo de esta variante; para RTX 5090 existen las variantes 4bit, 8bit y ONNX-Q4.
- Cabe en GPU de consumo: si, en Macs con memoria unificada; en GPUs NVIDIA consumer no esta pensada esta compilacion.
- Opciones de despliegue: libreria mlx y mlx-lm de Apple; el paquete jevmma_mlx proporciona la clase JevmmaMLX con metodo decide(). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: p50 de 268 ms (easy), 395 ms (original) y 3095 ms (hard); p95 de hasta 6327 ms en hard. El throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision original (JevBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-MLX-4bit | 3,30 B | 2048+ | 80,56% | Apache 2.0 | Hugging Face (MLX) |
| jevma-4-E2B-it-L25-v2 (original) | 3,30 B (aprox.) | 2048+ | 84,72% | Apache 2.0 | Hugging Face (RTX 5090) |
| jevma-4-E2B-it-L25-v2-MLX-6bit | 3,30 B (aprox.) | 2048+ | 86,11% | Apache 2.0 | Hugging Face (MLX) |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | 3,30 B (aprox.) | 2048+ | 81,94% | Apache 2.0 | Hugging Face (ONNX) |

No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada; los unicos puntos de referencia son las variantes del propio modelo.

## Limitaciones y advertencias

- Solo ingles: no se declara soporte de otros idiomas, por lo que su uso en castellano no esta validado.
- Precision limitada en tareas dificiles: 46,85% en el split hard de JevBench, insuficiente para decisiones de alto riesgo sin supervision humana.
- Degradacion frente al modelo original: la cuantizacion a 4 bits reduce la precision en el split original de 84,72% a 80,56% y empeora la calibracion (ECE de 0,0682 a 0,0944).
- Latencia alta en tareas dificiles: p95 de 6327,5 ms en hard, muy superior a las variantes para RTX 5090 (17,5 ms p95 en el modelo original).
- Riesgo de alucinacion: aunque el esquema de salida es estricto, la seleccion de opciones puede ser incorrecta cuando el contexto es ambiguo o excede la ventana de 2048 tokens.
- Sesgos: la model card no documenta sesgos conocidos; al entrenarse sobre un corpus de destilacion no detallado, el riesgo de sesgo heredado no puede descartarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento deben verificarse por separado.
- Ecosistema reducido: 42 descargas y ningun "like" sugieren poca validacion independiente; conviene evaluar en el dominio propio antes de produccion.
- Dependencia de Apple Silicon: no ejecutable en GPUs NVIDIA ni en entornos sin Metal; para esos casos deben usarse las variantes ONNX o las nativas de RTX 5090.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Variante MLX 6 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit
- Variante MLX 8 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit
- Variante 8 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-8bit
- Variante 4 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- Benchmark JevBench: https://huggingface.co/fstandhartinger/jevbench
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
