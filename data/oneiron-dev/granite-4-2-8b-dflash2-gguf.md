# oneiron-dev/granite-4.2-8b-dflash2-GGUF

## Resumen

Granite 4.2 8B DFlash2 es un modelo borrador (draft model) para decodificación especulativa en llama.cpp, disenado para acelerar la inferencia del modelo IBM Granite 4.2 8B. Lo desarrolla el autor independiente oneiron-dev y se distribuye en formato GGUF bajo licencia Apache 2.0. No es un modelo de proposito general: su unica funcion es proponer tokens candidatos que el modelo objetivo (Granite 4.2 8B) verifica en bloque, reduciendo el coste por token generado.

Tecnicamente es una red compacta de 4 capas y aproximadamente 740 millones de parametros, con un tamano en disco de solo 440 MB en cuantizacion Q4_K_M. Reutiliza las tablas de embedding y salida del modelo objetivo en tiempo de ejecucion, por lo que no las incluye en sus pesos. Su ventana de contexto es de 2.048 tokens y emplea un mecanismo de seleccion con rango 256 y top 16 sobre las activaciones del objetivo.

Su relevancia es practica: permite obtener ganancias de velocidad de hasta 2,47x en llamadas a herramientas y 1,66x de media en decodificacion sobre una RTX 4090, sin modificar el cliente ni el modelo servido. Requiere llama.cpp b12377 o superior para el tipo de especulacion `draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa (4 capas, block size 8, target taps [1, 10, 19, 28, 37]) |
| Parametros totales | 740.468.736 (dato de safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M y BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El borrador es una red de 4 capas que parte de los MLP y las normas de las capas 36 a 39 del modelo objetivo Granite 4.2 8B. Incorpora un mecanismo de seleccion con rango 256 y top 16, un token de mascara 100264 (`<|unused_11|>`) y toma activaciones de las capas [1, 10, 19, 28, 37] del objetivo. Tanto la version BF16 como la Q4_K_M toman prestadas en tiempo de ejecucion las tablas de embedding y de salida del modelo objetivo, de modo que no las incluyen en sus pesos.

El entrenamiento se realizo sobre las respuestas greedy del propio modelo objetivo a 3.200 prompts. El checkpoint publicado se selecciono unicamente con datos de validacion. La cuantizacion Q4_K_M se genero con `llama-quantize` (llama.cpp `4c4a0f0`, sin imatrix) y su eleccion se hizo sobre 48 prompts de desarrollo independientes, donde alcanzo 1,073x frente al borrador BF16. No se mencionan fases de RLHF ni DPO.

## Capacidades

- Aceleracion de decodificacion especulativa para Granite 4.2 8B en llama.cpp mediante el tipo `draft-dflash2`.
- Propuesta de tokens candidatos verificados por el modelo objetivo; no genera texto de forma autonoma.
- Rendimiento especialmente alto en llamadas a herramientas: 2,47x sobre prompts de tool calling.
- Mejora en razonamiento (1,61x) y codigo (1,57x) segun las pruebas del autor.
- Generalizacion a esquemas de herramientas no vistos: 3,00x sobre 104 esquemas nuevos.
- Funciona con muestreo a temperatura 0,7 y 1,0 (1,81x y 1,79x respectivamente).
- Soporte de servicio concurrente limitado: 1,26x con 4 peticiones en vuelo y 1,14x con 8.
- No soporta tool calling, agentes ni capacidades multilingues por si mismo; hereda el comportamiento del modelo objetivo.

## Casos de uso

- Servicio de agentes con tool calling: el borrador acelera hasta 2,47x la generacion de llamadas a herramientas, el escenario donde mas se beneficia, ideal para pipelines de agentes que encadenan muchas invocaciones cortas.
- Asistentes de codigo en produccion: con 1,57x en prompts de codigo, reduce la latencia percibida en autocompletado y generacion de fragmentos dentro de IDE o CI/CD.
- Razonamiento multi-paso: 1,61x en prompts de razonamiento permite servir cadenas de pensamiento mas largas con menor tiempo de respuesta.
- Despliegue en una sola GPU consumer: el borrador Q4_K_M ocupa 440 MB, por lo que cabe junto al objetivo en una RTX 4090 y permite servir Granite 4.2 8B con mayor throughput sin hardware adicional.
- Entornos con esquemas de herramientas variables: la ganancia de 3,00x en 104 esquemas no vistos indica que sirve para APIs dinamicas donde el borrador no fue entrenado especificamente.
- Evaluacion y benchmarking de decodificacion especulativa: util como referencia reproducible para medir el impacto de draft models en llama.cpp con flags documentados.
- Servicio multiusuario moderado: con 4 peticiones concurrentes mantiene 1,26x, adecuado para equipos pequenos; por encima de 8 peticiones el autor recomienda no usarlo.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 4090 con llama.cpp upstream, 52 prompts reservados:

| Comparacion | Ratio | Intervalo 95% |
|---|---:|---:|
| Draft Q4_K_M / decodificacion plana | 1,656x | 1,497-1,824 |
| Draft BF16 / decodificacion plana | 1,539x | 1,388-1,703 |
| Draft Q4_K_M / draft BF16 | 1,076x | 1,055-1,093 |

| Categoria (13 prompts) | Plano tok/s | BF16 tok/s | Q4_K_M tok/s | Q4_K_M / plano |
|---|---:|---:|---:|---:|
| tools | 142,1 | 330,1 | 351,5 | 2,47x |
| reasoning | 144,2 | 213,3 | 232,3 | 1,61x |
| code | 144,7 | 210,5 | 226,9 | 1,57x |
| chat | 144,6 | 129,7 | 140,2 | 0,97x (mas lento) |

Ponderado por tokens de salida, la ganancia global es de 1,32x (190.618 frente a 144.377 tokens/s totales). Con 4 y 8 peticiones en vuelo y rafaga 2-8-2: 1,26x, 1,14x y 1,20x. La longitud de aceptacion agrupada es de 2,04 para ambos borradores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: 440 MB en Q4_K_M y 1,48 GB en BF16, adicionales a la del modelo objetivo.
- Modelo objetivo: Granite 4.2 8B Q4_K_M ocupa 5,35 GB, por lo que el conjunto completo ronda los 5,8 GB en Q4_K_M.
- GPU probada: una RTX 4090 (sm_89, CUDA). Cabe en GPUs consumer con al menos 8 GB de VRAM para el conjunto en Q4_K_M.
- Despliegue: llama-server de llama.cpp b12377 o superior, con flags `-md`, `-ngld 99`, `--spec-type draft-dflash2`, `--spec-draft-n-max 7` y `--spec-draft-p-min 0`.
- Contexto de servicio probado: `-c 2048 -np 1` con `-fa on` y `--jinja`.
- Throughput medido: 351,5 tok/s en tool calling y 232,3 tok/s en razonamiento sobre RTX 4090; el rendimiento absoluto varia segun la maquina.
- Por encima de 8 peticiones concurrentes, el autor recomienda ejecutar sin el borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite 4.2 8B DFlash2 draft (Q4_K_M) | 740 M | 2.048 | Draft especulativo para Granite 4.2 8B | apache-2.0 | GGUF en HF |
| Granite 4.2 8B DFlash2 draft (BF16) | 740 M | 2.048 | Mismo borrador sin cuantizar | apache-2.0 | GGUF en HF |
| Granite 4.2 8B (objetivo) | no disponible | no disponible | Modelo base servido | apache-2.0 | GGUF en HF |

No se dispone de datos sobre otros draft models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo acelera Granite 4.2 8B; no es un modelo generativo autonomo y no puede usarse sin el objetivo.
- En chat abierto el rendimiento es ligeramente inferior (0,97x), por lo que no aporta en conversacion general.
- La decodificacion especulativa altera algunas salidas: 36 de 52 completaciones greedy difirieron en algun token, aunque todas las primeras diferencias fueron casi empates en el top-2 del objetivo (margen maximo 0,423).
- Contexto limitado a 2.048 tokens en el borrador.
- Solo idioma ingles declarado.
- Rendimiento degradado con concurrencia: 1,14x con 8 peticiones; no recomendado por encima de ese umbral.
- Requiere llama.cpp b12377 o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- Los resultados absolutos dependen de la maquina; el autor advierte que las comparaciones deben hacerse dentro de una misma ejecucion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/granite-4.2-8b-dflash2-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- GGUF del objetivo: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Release de llama.cpp b12377: https://github.com/ggml-org/llama.cpp/releases/tag/b12377
- PR de llama.cpp #32016: https://github.com/ggml-org/llama.cpp/pull/32016
