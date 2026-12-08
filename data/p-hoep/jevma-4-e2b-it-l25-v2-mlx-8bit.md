# p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit

## Resumen

jevma-4-E2B-it-L25-v2-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo jevma-4-E2B-it-L25-v2, desarrollado por el usuario p-hoep. No es un modelo de generacion de texto al uso: se trata de un modelo de decision de "System 1" (una sola pasada, sin cadena de razonamiento explicita) construido sobre una arquitectura derivada de Gemma 4 E2B de 25 capas, con una cabeza de clasificacion denominada EquivariantOptionHead en float32 que selecciona entre un conjunto de opciones dadas para un contexto determinado.

El modelo resuelve el problema de la toma de decisiones acotada y calibrada: dado un contexto (por ejemplo, un incidente de infraestructura) y una lista de opciones posibles, devuelve la opcion elegida junto con una estimacion de confianza. Incorpora mecanismos poco habituales como 6 latent pause tokens, temperatura aprendida por prompt, truncado de contexto por el medio (a partir de 2048 tokens) y soporte de un numero ilimitado de opciones. Su relevancia actual radica en que ofrece inferencia local en Apple Silicon con un consumo de disco de 3,32 GB y latencias de centenas de milisegundos, manteniendo una calibracion razonable (ECE de 0,0163 en el split easy de JevBench).

Esta variante concreta esta pensada para ejecutarse sobre Metal/MLX en hardware Apple Silicon, con licencia Apache 2.0 y un pipeline declarado de text-classification. El repositorio tiene 64 descargas y ningun "like", lo que indica un proyecto de nicho y reciente (creado en diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B, 25 capas, con EquivariantOptionHead (float32) para seleccion de opciones |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048+ tokens (truncado por el medio, middle-truncated) |
| Tipos de cuantizacion | 8 bits (MLX), con variantes 4 bits, 6 bits, 8 bits, ONNX-Q4 y fp en la familia |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura transformer de 25 capas derivada de Gemma 4 E2B (etiqueta gemma4_text). Sobre el tronco del modelo se anade una cabeza de decision, EquivariantOptionHead, en precision float32, que puntua cada una de las opciones candidatas presentadas en el prompt y selecciona una. El diseno es de "System 1": una unica pasada de inferencia sin descomposicion explicita en pasos intermedios, orientada a latencia baja. Incorpora 6 latent pause tokens, que actuan como estado latente interno para la decision, y una temperatura aprendida por prompt que ajusta la calibracion de la salida de forma individualizada.

El entrenamiento se basa en el dataset SargeDev/jev-distill-corpus-v3, un corpus de destilacion segun la nomenclatura del autor. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo base es jevma-4-E2B-it-L25-v2, que a su vez es la version sin cuantizar; esta compilacion MLX-8bit es una conversion de pesos, no un reentrenamiento. El truncado de contexto por el medio (conservando inicio y final del prompt a partir de 2048 tokens) es una decision de diseno relevante para contextos largos donde la informacion critica suele estar al principio y al final.

## Capacidades

- Seleccion de opciones: dado un contexto y una lista de opciones, devuelve la opcion elegida; admite un numero ilimitado de opciones.
- Clasificacion de texto: el pipeline declarado es text-classification, orientado a decision entre alternativas.
- Calibracion de confianza: proporciona estimaciones de probabilidad con ECE y Brier medidos en el benchmark JevBench.
- Inferencia de una sola pasada (System 1): sin cadena de razonamiento explicita, optimizada para latencia.
- Soporte de contexto de 2048+ tokens con truncado por el medio.
- Salida con esquema estricto: el benchmark reporta un 100 % de validez de esquema estricto.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el diseno es de una sola pasada).
- Vision, audio o thinking mode: no disponible.

## Casos de uso

- Triaje de incidentes en produccion: dado un contexto operativo (por ejemplo, saturacion de CPU en una replica de base de datos) y una lista de acciones posibles, el modelo selecciona la accion recomendada; su latencia p50 de 340 ms en original lo hace apto para respuestas casi interactivas.
- Enrutamiento de tickets o alertas: clasificar una alerta entre un conjunto de categorias o equipos responsables, aprovechando la validez de esquema estricto para integrarlo en pipelines automatizados.
- Decisiones de fallback en sistemas distribuidos: elegir entre estrategias de recuperacion (failover, reinicio, silenciar) con una confianza calibrada que permita fijar umbrales de escalado a intervencion humana.
- Moderacion o clasificacion de contenido: seleccionar entre categorias de politica predefinidas, con la ventaja de que el numero de opciones no esta limitado.
- Asistencia a operadores en local: desplegado en un Mac con Apple Silicon, permite tomar decisiones sobre datos que no deben salir del dispositivo, sin depender de APIs externas.
- Evaluacion de politicas o configuraciones: comparar opciones de configuracion en un entorno de laboratorio, usando la calibracion (ECE) para descartar decisiones de baja confianza.
- Prototipado rapido de clasificadores de decision: al ser Apache 2.0 y ejecutable con mlx-lm, sirve para validar flujos de decision antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados oficiales en JevBench (fstandhartinger/jevbench), 231 tareas publicas, sobre Apple Silicon Metal:

| Split | Accuracy | ECE (menor mejor) | Brier (menor mejor) | Paraphrase | Latencia p50 | Latencia p95 |
|---|---|---|---|---|---|---|
| easy | 100,00 % | 0,0163 | 0,0040 | no disponible | 309,8 ms | 789,6 ms |
| original | 83,33 % | 0,0674 | 0,2356 | 83,3 % | 340,4 ms | 2866,1 ms |
| hard | 44,14 % | 0,2251 | 0,7345 | no disponible | 2985,3 ms | 5303,7 ms |

Comparativa dentro de la familia L25-v2 (seleccion de variantes):

| Variante | Hardware | Disco (GB) | easy Acc | original Acc | hard Acc | original p50 / p95 |
|---|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2 (fp) | RTX 5090 | 6,28 | 100,00 % | 84,72 % | 45,95 % | 17,1 / 17,5 ms |
| MLX-4bit | Apple Silicon | 1,78 | 100,00 % | 80,56 % | 46,85 % | 395,2 / 4035,6 ms |
| MLX-6bit | Apple Silicon | 2,55 | 100,00 % | 86,11 % | 43,24 % | 380,4 / 4000,6 ms |
| MLX-8bit (este) | Apple Silicon | 3,32 | 100,00 % | 83,33 % | 44,14 % | 340,4 / 2866,1 ms |
| 8bit (RTX 5090) | RTX 5090 | 5,06 | 100,00 % | 83,33 % | 45,05 % | 74,9 / 76,0 ms |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 3,32 GB en disco; en Apple Silicon la memoria unificada necesaria es del orden de 3,5-4 GB para pesos mas overhead de inferencia.
- Hardware objetivo: Apple Silicon (Metal/MLX). El autor reporta benchmarks en Apple Silicon Metal con loopback local.
- GPU dedicadas: existe una variante equivalente de 8 bits para RTX 5090 (5,06 GB) y una version fp (6,28 GB); esta compilacion MLX no esta pensada para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; en el ecosistema NVIDIA, la variante 8bit para RTX 5090.
- Despliegue: mlx y mlx-lm (Python), con el paquete jevmma_mlx para la API de decision; tambien existe variante ONNX-Q4 para CPU.
- Latencia: p50 de 340 ms y p95 de 2866 ms en el split original; en easy, p50 de 310 ms y p95 de 790 ms. En el split hard la latencia sube a p50 de 2985 ms y p95 de 5304 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-MLX-8bit | 3,3 B | 2048+ | Decision System 1 con opciones | Apache 2.0 | Hugging Face (MLX) |
| jevma-4-E2B-it-L25-v2 (fp) | 3,3 B | 2048+ | Igual, sin cuantizar | Apache 2.0 | Hugging Face (RTX 5090) |
| jevma-4-E2B-it-L25-v2-MLX-6bit | 3,3 B | 2048+ | Igual, 6 bits | Apache 2.0 | Hugging Face (MLX) |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | 3,3 B | 2048+ | Igual, ONNX Q4 | Apache 2.0 | Hugging Face (ONNX) |

No se dispone de comparacion con modelos de proposito general de la misma categoria (clasificadores de decision calibrados); no disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo selecciona entre opciones proporcionadas.
- Rendimiento limitado en tareas dificiles: 44,14 % de accuracy en el split hard de JevBench, con Brier de 0,7345, lo que indica calibracion deficiente en ese regimen.
- Solo ingles: el unico idioma declarado es en; no hay soporte multilingue verificado.
- Contexto limitado y truncado por el medio a partir de 2048 tokens: informacion situada en el centro de contextos largos puede perderse.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si riesgo de seleccion erronea con confianza alta en dominios fuera de distribucion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el corpus de destilacion SargeDev/jev-distill-corpus-v3 no esta descrito en detalle.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la procedencia del modelo base Gemma 4 E2B y sus terminos asociados.
- Proyecto de nicho: 64 descargas, 0 likes, creado en diciembre de 2026; sin validacion independiente mas alla del benchmark del propio autor.
- Dependencia del ecosistema MLX: no portable directamente a CUDA sin usar las variantes equivalentes.
- El paquete de inferencia jevmma_mlx y la API de decision requieren integracion especifica; no es un modelo plug-and-play en frameworks genericos.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante MLX-4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit
- Variante MLX-6bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit
- Variante ONNX-Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Variante 8bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-8bit
- Variante 4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- Benchmark JevBench: https://huggingface.co/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
