# netprojects/Loyal-6GB-MLX-1.75bit

## Resumen

Loyal-6GB-MLX-1.75bit es un reempaquetado en formato MLX de 1,75 bits del modelo LoyalAI/loyal-6gb, publicado por el usuario netprojects (Paris Michalas, NetProjects). Esta variante reempaqueta los pesos ternarios originales (valores -1, 0 y +1 multiplicados por una escala por grupo) almacenando 5 pesos por byte, lo que reduce el tamaño de descarga un 18 % respecto al puerto MLX de 2 bits (6,82 GB frente a 8,34 GB) sin recuantizar nada.

El modelo esta orientado a Apple Silicon. Es un modelo ternario que parte del modelo original de LoyalAI, convertido a GGUF y posteriormente portado a MLX, y ahora reempaquetado con la libreria mlx-ternary-pack. Incluye 400 capas empaquetadas y mantiene intactas las capas no empaquetadas (norms y otras). No se ha recuantizado: los pesos estan bit a bit comprobados contra el original, de modo que las metricas de calidad del modelo original aplican sin cambios.

Su relevancia practica es el ahorro de memoria en equipos con poca RAM unificada: en modo small ocupa menos de 10 GB de pico en un MacBook Pro M5 Max y genera a 46 tokens/s, y presenta una API compatible con OpenAI para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: LoyalAI/loyal-6gb; pesos ternarios -1/0/+1 con escala por grupo, 400 capas empaquetadas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1,75 bits por peso (5 pesos por byte), pesos ternarios con escala fp16 por grupo; modos de ejecucion small, fast y stock (MLX 2-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 6,82 GB; runtime Python incluido (mlx_ternary_pack_model.py) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura, tamano de parametros, datos de entrenamiento ni proceso de alineacion en la informacion proporcionada. El autor indica que el modelo base es LoyalAI/loyal-6gb y que los pesos ternarios son propiedad de LoyalAI, leidos de su GGUF original a traves del puerto MLX de 2 bits (netprojects/Loyal-6GB-MLX, revision 9741db5c). Este repack no recuantiza: almacena 5 pesos por byte con escala fp16 por grupo, lo que da 1,75 bits por peso ponderado, y conserva sin cambios las capas no empaquetadas (norms, etc.). Se verifico que los 32 primeros tokens generados con decodificacion greedy coinciden con el modelo original.

El runtime mlx-ternary-pack ofrece tres modos sobre los mismos ficheros: small (pesos empaquetados en memoria, menor consumo), fast (desempaquetado a 2 bits al cargar con kernels propios) y stock (capas 2-bit nativas de MLX, salida identica al puerto de 2 bits). Repo con 6,8 GB y archivo trit-manifest.json con SHA-256 por fichero y tensor para verificacion.

## Capacidades

- Generacion de texto y conversacion: pipeline text-generation y etiquetado conversational.
- Inferencia local en Apple Silicon mediante MLX.
- Servidor con API compatible con OpenAI para despliegue local (comando server).
- Modos de eficiencia configurables (small, fast, stock) segun prioridad memoria/velocidad.
- Carga directa con mlx-lm 0.32.2+ usando --trust-remote-code.
- Soporte de verificacion de integridad bit a bit con mlx-ternary-pack verify.
- Capacidades de razonamiento, codigo, vision, tool calling o agentes: no disponibles en la informacion.

## Casos de uso

- Generacion de texto local en portatiles Apple Silicon: el modo small ocupa 9,5 GB de pico en un M5 Max, lo que permite ejecutar el modelo en equipos de 16 GB de RAM unificada sin depender de la nube.
- Prototipado de aplicaciones conversacionales: el servidor compatible con OpenAI permite sustituir una API remota por un endpoint local para desarrollo y pruebas de integracion.
- Despliegue en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse por completo en local no se envian datos a terceros.
- Evaluacion comparativa de tecnicas de empaquetado ternario: el repositorio incluye manifiesto SHA-256 y verificacion bit a bit, util para replicar experimentos de cuantizacion ternaria en MLX.
- Automatizacion de procesamiento de texto por lotes en Mac: los 46-52 tokens/s permiten procesar prompts cortos y respuestas medianas de forma interactiva.
- Investigacion en inferencia de bajo bit: los tres modos permiten medir el compromiso entre memoria y velocidad (small 9,5 GB / 46 tok/s, fast 12,4 GB / 52 tok/s, stock 13,1 GB / 50 tok/s) sobre un mismo conjunto de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de rendimiento medidos por el autor (MacBook Pro M5 Max, mlx-ternary-pack 0.3.0, MLX 0.33.0, mlx-lm 0.32.2; decodificacion greedy de 128 tokens tras un prompt de unos 2.000, mediana de tres ejecuciones):

| Modo | Velocidad de decodificacion | Memoria pico |
|---|---|---|
| small | 46 tok/s | 9,5 GB |
| fast | 52 tok/s | 12,4 GB |
| stock (MLX 2-bit) | 50 tok/s | 13,1 GB |

## Requisitos de hardware

- Memoria pico medida: 9,5 GB (small), 12,4 GB (fast) y 13,1 GB (stock) en MacBook Pro M5 Max.
- GPU recomendadas: chips Apple Silicon (M-series); el autor mide sobre M5 Max. No hay datos para GPUs NVIDIA/AMD, ya que el runtime es MLX.
- Cabe en portatiles Apple Silicon con RAM unificada de 12-16 GB o superior en modo small; no es ejecutable en GPUs consumer NVIDIA con este runtime.
- Opciones de despliegue: CLI mlx-ternary-pack (generate, chat, server con API OpenAI-compatible), mlx-lm 0.32.2+ con --trust-remote-code, y biblioteca Python mediante patch_mlx_lm().
- Latencia y throughput: 46-52 tok/s de decodificacion segun modo; con procesamiento del prompt en bloques de 512 tokens en modo small.
- Requiere instalar mlx-ternary-pack desde el repositorio de GitHub para obtener los comandos y los modos de eficiencia.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Cuantizacion | Memoria pico | Velocidad | Licencia |
|---|---|---|---|---|---|
| Loyal-6GB-MLX-1.75bit | 6,82 GB | 1,75 bits | 9,5 GB (small) | 46 tok/s | Apache-2.0 |
| Loyal-6GB-MLX (puerto 2-bit) | 8,34 GB | 2 bits | no disponible (memoria similar a fast segun el autor) | inferior a fast | Apache-2.0 (no confirmado en la informacion) |
| LoyalAI/loyal-6gb (original GGUF) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere Apple Silicon y MLX: no es portable a CUDA ni a llama.cpp.
- Los modos small y fast suman en un orden distinto al de las capas 2-bit de MLX, por lo que en respuestas largas pueden elegir otra palabra en empates practicos; para salida identica al puerto de 2 bits hay que usar el modo stock.
- La carga con mlx-lm exige --trust-remote-code, ya que el repositorio incluye codigo Python (mlx_ternary_pack_model.py).
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas o longitud de contexto: son no disponibles en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe inferirse de el el tamano de pesos ni la VRAM.
- Licencia Apache-2.0, segun la metadata del repositorio; el autor indica que los derechos del modelo y el entrenamiento son de LoyalAI. No se detallan restricciones adicionales.
- Los numeros de rendimiento proceden de una sola configuracion (M5 Max) y pueden variar en otros chips.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Loyal-6GB-MLX-1.75bit
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Puerto MLX de 2 bits: https://huggingface.co/netprojects/Loyal-6GB-MLX
- Repositorio mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.25680871
- Web del autor: https://netprojects.com
