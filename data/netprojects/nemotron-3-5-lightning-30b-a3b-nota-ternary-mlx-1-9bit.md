# netprojects/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1.9bit

## Resumen
Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1.9bit es una redistribucion en formato ternario MLX de 1.9 bits del modelo ternario de Nota AI, que a su vez deriva del Nemotron 3.5 Lightning 30B-A3B de NVIDIA. Lo publica netprojects (otro nombre de NetProjects, de Paris Michalas) y su objetivo concreto es reducir el espacio de descarga y residencia en memoria en equipos Mac con Apple Silicon, pasando de 10,24 GB a 7,86 GB sin recuantizar los pesos. La modificacion clave es empaquetar cinco pesos ternarios en un byte junto con la escala compartida, lo que da 1,875 bits por peso en lugar de los codigos de 2 bits con escala y sesgo (2,5 bits por peso) del checkpoint original.

Arquitectonicamente hereda el diseno hibrido Mamba y mezcla de expertos del modelo base, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Segun la ficha del autor, la version ternaria conserva alrededor del 89 % del promedio del modelo completo en siete benchmarks en ingles y coreano (83,8 frente a 93,8), por lo que se posiciona como un compromiso entre huella de memoria minima y calidad cercana al modelo original. Es relevante ahora porque permite ejecutar un MoE de 30B en memoria unificada de Mac con un rendimiento de decodificacion de 214 tokens por segundo en un MacBook Pro M5 Max, frente a 65 tokens por segundo del empaquetado 2 bits.

La distribucion se orienta a la inferencia local en Apple Silicon mediante MLX, con soporte para el kernel empaquetado mlx-ternary-pack o mlx-lm 0.32.2 en adelante. No aporta capacidades nuevas de modelos, solo un formato de almacenamiento y un kernel de ejecucion mas eficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba y mezcla de expertos (MoE), con el tipo de modelo `nemotron_h` en MLX |
| Parametros totales | 30B (segun nombre y descripcion) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternario empaquetado de 1,875 bits por peso en capas ternarias (cinco pesos por byte mas escala); embeddings de tokens en 4 bits; cabeza de salida en 8 bits; router y normas sin cuantizar. El checkpoint original es de 2 bits con escala y sesgo |
| Idiomas soportados | Ingles y coreano |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `nemotron_h` de NVIDIA, que combina capas recurrentes tipo Mamba con capas de mezcla de expertos. El checkpoint ternario de Nota AI convierte los pesos de las capas pertinentes a valores -1, 0 o +1 multiplicados por una escala compartida cada 64 pesos, mientras que las capas no ternarias (embeddings de tokens, cabeza de salida, router y normas) permanecen en mayor precision. El repack de netprojects no modifica los valores: reempaqueta cinco pesos ternarios en cada byte, reduciendo los 2,5 bits por peso del formato original (codigo de 2 bits mas escala y sesgo) a 1,875 bits por peso contando la escala, con verificacion de todos los tensores byte a byte (cero diferencias). El checkpoint de Nota AI es un punto intermedio con aproximadamente el 89 % de la media del modelo completo en siete benchmarks en ingles y coreano; no se detallan en la ficha disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion practica del repositorio es el kernel `mlx-ternary-pack`: en el MLX original, cada paso convierte las escalas de los 128 expertos desde un formato de 16 bits a otro de computo, aunque el token solo use unos pocos. El kernel empaquetado convierte solo las escalas de los expertos que el token necesita, lo que explica el salto de 65 a 214 tokens por segundo en decodificacion, con un coste de lectura de prompt practicamente igual (2.768 frente a 2.784 tokens por segundo). Existe un modo `small` (por defecto) que mantiene los pesos empaquetados en memoria y un modo `fast` que descomprime a 2 bits al cargar (64 tokens por segundo, 10,2 GB y texto identico al original). El orden de suma en el modo `small` difiere del MLX de 2 bits, por lo que en respuestas largas puede elegir una palabra distinta cuando dos son practicamente en empate.

## Capacidades
- Generacion de texto y conversacion multigiro en ingles y coreano.
- Razonamiento y generacion de codigo heredados del modelo base (no se detallan performances especificas en la ficha disponible).
- Inferencia local eficiente en Apple Silicon con MLX, mediante `mlx-ternary-pack` o `mlx-lm`.
- Servidor compatible con la API de OpenAI (`mlx-ternary-pack server --port 8080`).
- Verificacion de integridad de la descarga con sumas de comprobacion de cada fichero y tensor (`mlx-ternary-pack verify`).
- Ejecucion con aproximadamente 7,9 GB de memoria para los pesos, apta para equipos Apple Silicon de gama alta.
- No se indica soporte de tool calling, modo de razonamiento explicito ni capacidades multimodales en la informacion disponible.

## Casos de uso
- Prototipado de agentes conversacionales en local en Mac: un MoE de 30B con unos 7,9 GB residentes permite mantener un asistente de chat con contexto de conversacion multigiro sin depender de la nube, aunque la longitud exacta de contexto no esta disponible.
- Demos y pruebas de evaluacion en Apple Silicon: tener el checkpoint empaquetado en 7,86 GB reduce el tiempo de descarga y el espacio en disco, lo que facilita pruebas repetidas de prompts en portatiles con memoria unificada de 32 GB o mas.
- Servidor de inferencia personal compatible con OpenAI: el modo `server` expone un endpoint que se puede conectar a clientes existentes (plugins de IDE, interfaces de chat) en una red local, con el rendimiento declarado de 214 tokens por segundo.
- Asistentes bilingues ingles-coreanos en local: los dos idiomas declarados cubren uso de soporte o documentacion en entornos que deban permanecer en el dispositivo.
- Experimentacion con cuantizacion extrema en investigacion: sirve como caso de estudio reproducible de empaquetado ternario de 1,875 bits y de kernel de escalas perezosas para MoE, con verificacion byte a byte de la reconstruccion.
- Generacion de codigo y borradores tecnicos en oficina sin GPU: al caber en la memoria unificada de un MacBook Pro M5 Max, permite asistencia de codigo y redaccion offline, aunque con la perdida de calidad aproximada del checkpoint intermedio (según el autor, 89 % de la media del original).
- Analisis de la calidad del modo de decodificacion: el modo `fast` ofrece texto identico al checkpoint original de 2 bits, lo que permite comparar en igualdad de condiciones la variante empaquetada `small`.

## Benchmarks y rendimiento
La ficha proporcionada solo incluye el promedio del checkpoint ternario frente al modelo completo en siete benchmarks en ingles y coreano, sin la tabla desglosada de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Media en siete benchmarks (ingles y coreano, original completo) | 93,8 |
| Media en siete benchmarks (checkpoint ternario de Nota AI) | 83,8 (aproximadamente 89 % del original) |
| Decodificacion, modo `small`, MacBook Pro M5 Max | 214 tokens por segundo |
| Decodificacion, modo `fast` y MLX 2 bits original | 64-65 tokens por segundo |
| Lectura de prompt, `small` | 2.784 tokens por segundo |
| Lectura de prompt, MLX 2 bits original | 2.768 tokens por segundo |
| Tamano de descarga | 7,86 GB (frente a 10,24 GB del original) |
| Memoria para los pesos | 7,9 GB (frente a 10,2 GB del original) |

Mediciones declaradas por el autor en un MacBook Pro M5 Max con MLX 0.33 y mlx-lm 0.32.2, generacion codiciosa, tras un prompt de 2.048 tokens, mediana de tres ejecuciones. No se han publicado en la informacion disponible resultados individuales por benchmark.

## Requisitos de hardware
- Memoria: aproximadamente 7,9 GB para los pesos en modo `small`; 10,2 GB en modo `fast`, mas el estado de contexto y overhead de la aplicacion (la longitud de contexto no esta disponible).
- Plataforma: Apple Silicon con MLX (probado en MacBook Pro M5 Max). No es un formato para CUDA ni para GPUs NVIDIA.
- GPU de consumo: no aplica en el sentido de GPUs dedicadas; cabe en Mac con memoria unificada suficiente, aunque el minimo exacto no esta disponible. Los 7,9 GB mas overhead sugieren configuraciones de 16 GB en adelante, y el rendimiento medido corresponde a un equipo de gama alta con M5 Max.
- Despliegue: `mlx-ternary-pack` (generate, chat, server compatible con OpenAI) o `mlx-lm` 0.32.2 o superior con `--trust-remote-code` usando el runtime incluido `mlx_ternary_pack_model.py`. No aplica vLLM, llama.cpp ni TGI.
- Latencia y throughput: 214 tokens por segundo de decodificacion y 2.784 tokens por segundo de lectura de prompt en modo `small` sobre MacBook Pro M5 Max; 64 tokens por segundo en modo `fast`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Plataforma | Tamano en memoria |
|---|---|---|---|---|---|---|
| netprojects/...Nota-Ternary-MLX-1.9bit (este) | 30B totales, ~3B activos | Ternaria 1,875 bits (mas embeddings 4 bits y cabeza 8 bits) | No disponible | openmdw-1.1 | Apple Silicon, MLX | 7,9 GB |
| nota-ai/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1014 | 30B totales, ~3B activos | Ternaria 2 bits con escala y sesgo (2,5 bits por peso) | No disponible | openmdw-1.1 (heredada) | Apple Silicon, MLX | 10,2 GB |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales, ~3B activos | BF16 | No disponible | No disponible en la ficha | GPU NVIDIA | No disponible (pesos sin cuantizar) |

El checkpoint de netprojects conserva el 89 % del promedio del modelo completo que indica la ficha de Nota AI, reduce el espacio de disco en un 23 % respecto al empaquetado 2 bits y multiplica por mas de tres la velocidad de decodificacion. El modo `fast` devuelve texto identico al de Nota AI, por lo que la eleccion entre ambos es un intercambio entre velocidad, memoria y empates de decodificacion puntuales.

## Limitaciones y advertencias
- El modelo es un checkpoint intermedio con una perdida de calidad reconocida: aproximadamente 83,8 frente a 93,8 en la media de siete benchmarks, segun la ficha del autor.
- El modo `small` puede elegir una palabra distinta de la del MLX 2 bits cuando dos candidatas son practicamente en empate, por el distinto orden de suma; no es una copia bit a bit del comportamiento de inferencia.
- La cobertura linguistica declarada se limita a ingles y coreano; no hay datos de rendimiento en castellano.
- La longitud de contexto no esta publicada en la ficha disponible, lo que impide dimensionar aplicaciones con contexto largo.
- Licencia openmdw-1.1: debe revisarse el texto de la licencia para confirmar las condiciones de uso comercial y redistribucion; no se han verificado aqui las obligaciones concretas.
- Dependencia de plataforma: solo funciona con MLX en Apple Silicon; no hay versiones para CUDA, ROCm ni CPU en este repositorio.
- Es un proyecto de terceros no afiliado a Nota AI ni a NVIDIA, con cero descargas y cero likes en el momento del registro; conviene verificar la integridad con `mlx-ternary-pack verify` antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion ternaria extrema; no se proporcionan evaluaciones de seguridad ni de sesgo.
- El recuento de parametros procede del nombre y la ficha y no esta verificada; no debe usarse para inferir tamano de pesos o VRAM al margen de los datos explicitos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1.9bit
- Modelo base ternario de Nota AI: https://huggingface.co/nota-ai/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1014
- Modelo original de NVIDIA en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio del kernel de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Coleccion de modelos ternarios MLX del autor: https://huggingface.co/collections/netprojects/175-bit-ternary-mlx-6b280f204ebe9eb3b7331397
- Sitio del autor: https://netprojects.com
