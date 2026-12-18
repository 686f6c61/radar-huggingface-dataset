# russki/Qwen4-35B-A3B-Heretic-Strata-IQ4_XS

## Resumen

Qwen4-35B-A3B-Heretic-Strata-IQ4_XS es una cuantizacion hibrida del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, publicado por el usuario russki con licencia Apache 2.0. No es un modelo completo y autonomo: se distribuye como un parche de pesos de 383 MiB que debe combinarse con los ficheros GGUF UD-IQ4_XS de Unsloth (modelo base `unsloth/Qwen4-35B-A3B-GGUF`) mediante un script de preparacion. El binario aislado no puede cargarse directamente en un runtime GGUF.

El parche aplica una modificacion del tipo "abliterated" generada con la herramienta Heretic sobre las proyecciones de atencion y de expertos compartidos, convertidas a Q8_0, y las combina con los expertos cuantizados en IQ4_XS de Unsloth. De las 80 proyecciones del modelo, 67 difieren tras la cuantizacion y 13 coinciden con la version original. La cabeza de borrador (draft head) es el MTP Q8_0 de Unsloth.

Su relevancia practica es acotada: el autor lo publica como experimento de rendimiento en una unica RTX 3090 de 24 GB con 64 GB de RAM de sistema, midiendo una mediana agregada de 225,6 tokens/s con el motor Strata, practicamente identica a la del modelo original de Unsloth (229,7 tokens/s). La utilidad principal es servir como referencia reproducible de despliegue de un MoE de 35B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hibrida: expertos IQ4_XS, proyecciones de atencion y expertos compartidos Q8_0, draft head MTP Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Parche de pesos de 383 MiB (IQ4_XS/Q8_0) que requiere los GGUF UD-IQ4_XS de Unsloth; no es un GGUF autonomo |

## Arquitectura y entrenamiento

Se trata de un transformer de arquitectura MoE con 35B de parametros totales y 3B activos, segun la nomenclatura del modelo base Qwen4-35B-A3B. El autor no documenta la arquitectura interna, el numero de capas, el numero de expertos ni la dimension de atencion. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; el modelo parte del checkpoint base de Qwen y de la cuantizacion de Unsloth.

La innovacion tecnica de esta ficha es la manipulacion selectiva de pesos: se aplica Heretic (una herramienta de abliteration) sobre las proyecciones de atencion y los expertos compartidos, se convierten esas proyecciones a Q8_0 y se combinan con los expertos IQ4_XS de Unsloth. El resultado es un modelo hibrido en el que 67 de 80 proyecciones difieren del original. Se conserva la cabeza MTP Q8_0 de Unsloth, que habilita decodificacion especulativa. El autor no ha medido de forma separada la frecuencia de rechazo de peticiones del modelo hibrido resultante.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 35B totales y 3B activos.
- Razonamiento y matematicas: el autor reporta 24/24 en GSM8K sobre una muestra reducida.
- Conocimiento general: 30/32 en ARC-Challenge sobre una muestra reducida.
- Recuerdo en contexto largo: 6/6 en una prueba de recall de contexto largo.
- Decodificacion especulativa mediante la cabeza MTP Q8_0 heredada de Unsloth.
- Capacidad multilingue: no documentada en la informacion disponible.
- Tool calling, function calling y uso en agentes: no documentado.
- Vision, audio o modo de razonamiento extendido: no documentado.

## Casos de uso

- Inferencia local en una unica RTX 3090: el modelo esta disenado para ejecutarse en 24 GB de VRAM con 64 GB de RAM de sistema, con un runtime de aproximadamente 33 GB tras la preparacion. Es adecuado para desarrolladores que quieren probar un MoE de 35B en hardware de consumo.
- Evaluacion de tecnicas de abliteration: permite estudiar el efecto de Heretic sobre las proyecciones de atencion y expertos compartidos comparando contra el modelo original de Unsloth, con 67 de 80 proyecciones modificadas.
- Benchmarking de motores de inferencia: el autor lo usa con el motor Strata para medir throughput de decodificacion (225,6 tokens/s de mediana agregada, pico de 283,3 tokens/s), util para comparar runtimes.
- Experimentos de cuantizacion hibrida: sirve como caso de estudio de mezcla de IQ4_XS y Q8_0 en un mismo modelo MoE, con verificacion por SHA-256 de cada reemplazo.
- Pruebas de decodificacion especulativa: al conservar la cabeza MTP Q8_0, es util para medir el impacto de la decodificacion especulativa en un MoE cuantizado.
- Reproduccion de pipelines de preparacion: el script `prepare.py` y el fichero `SHA256SUMS` permiten reproducir la construccion del modelo en un entorno Linux con Python 3.12, CUDA, CMake y Ninja.

## Benchmarks y rendimiento

El autor publica mediciones de throughput con Strata sobre una RTX 3090, con nueve prompts ejecutados tres veces por build, 128 tokens de salida por peticion, sin tokens de prompt en cache y con el modo de razonamiento desactivado. La decodificacion se calcula como 127 dividido por los segundos de generacion.

| Build | Medianas por ejecucion (tokens/s) | Mediana agregada | Pico | Tiempo mediano de respuesta |
|---|---|---|---:|---:|
| Unsloth | 232,6; 233,1; 223,7 | 229,7 | 262,5 | 1,24 s |
| Heretic hybrid | 174,4; 229,6; 241,6 | 225,6 | 283,3 | 1,20 s |

Resultados de calidad sobre subconjuntos pequenos: 30/32 en ARC-Challenge, 24/24 en GSM8K y 6/6 en recall de contexto largo. El modelo original de Unsloth no se evaluo en calidad en esta ejecucion. No se publican resultados de MMLU, HumanEval ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM: el autor ejecuta el modelo en una RTX 3090 de 24 GB. El modelo cuantizado ocupa aproximadamente 33 GB de runtime ensamblado, por lo que parte de los pesos reside en RAM de sistema.
- RAM de sistema: 64 GB recomendados segun la configuracion del autor.
- Almacenamiento: 45 GB libres para la preparacion y unos 33 GB para el runtime ensamblado.
- GPU recomendadas: RTX 3090 (arquitectura CUDA 86, la usada por el autor). Otras tarjetas requieren ajustar `CMAKE_CUDA_ARCHITECTURES`.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con 64 GB de RAM de sistema; no se documentan pruebas en otras tarjetas.
- Opciones de despliegue: motor Strata (commit `a8f45982ba0c63d767e16536334919e94bac1e0b`), con servidor `serve.server` en el puerto 8091. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el autor indica que el binario aislado no puede cargarse en un loader GGUF.
- Latencia y throughput: mediana agregada de 225,6 tokens/s y tiempo mediano de respuesta de 1,20 s en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Strata-IQ4_XS | 35B totales, 3B activos | no disponible | 225,6 tokens/s (mediana agregada, RTX 3090); 30/32 ARC-Challenge, 24/24 GSM8K | Apache 2.0 | Parche de 383 MiB; requiere Unsloth UD-IQ4_XS |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales, 3B activos | no disponible | 229,7 tokens/s (mediana agregada, RTX 3090); calidad no evaluada en esta ejecucion | Apache 2.0 | GGUF completo en Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: el parche de 383 MiB no funciona en un loader GGUF sin los ficheros UD-IQ4_XS de Unsloth y el script de preparacion.
- La abliteration con Heretic puede degradar la calidad o alterar el comportamiento de rechazo; el autor declara que no ha medido de forma separada la frecuencia de rechazo del modelo hibrido.
- Los resultados de calidad provienen de subconjuntos muy pequenos (32, 24 y 6 preguntas), por lo que no son estadisticamente representativos.
- El modelo original de Unsloth no se evaluo en calidad en la misma ejecucion, de modo que no hay comparacion controlada de calidad entre ambos builds.
- Las mediciones de rendimiento se tomaron en un escritorio compartido con carga variable y con el build original ejecutado primero, lo que introduce sesgo de orden.
- El instalador empaquetado solo se ha probado sobre los 80 rangos de tensor originales, sin una instalacion limpia en maquina nueva.
- No se documentan idiomas soportados, longitud de contexto, sesgos conocidos ni riesgos de alucinacion especificos de esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/russki/Qwen4-35B-A3B-Heretic-Strata-IQ4_XS
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Motor Strata: https://github.com/alesha-pro/Strata/tree/a8f45982ba0c63d767e16536334919e94bac1e0b
