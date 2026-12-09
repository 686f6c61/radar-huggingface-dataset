# oneiron-dev/granite-4.2-8b-dflash2-GGUF

## Resumen

Granite 4.2 8B DFlash2 es un modelo borrador (draft model) para decodificacion especulativa sobre IBM Granite 4.2 8B en llama.cpp, publicado por oneiron-dev. No es un modelo conversacional autonomo: es un componente auxiliar de 4 capas que propone hasta 7 tokens candidatos por paso, que el modelo objetivo (Granite 4.2 8B) verifica en una sola pasada. Su relevancia practica es que acelera la decodificacion del modelo grande sin cambiar el cliente ni el modelo objetivo, anadiendo un unico fichero GGUF y dos flags a `llama-server`.

El artefacto principal pesa 0,44 GB en cuantizacion Q4_K_M y se carga junto al GGUF oficial Q4_K_M de IBM. Segun las mediciones del autor en una RTX 4090 con llama.cpp upstream, ofrece una aceleracion media de 1,66x en decodificacion sobre 52 prompts reservados, con 2,47x en tool calls, 1,61x en razonamiento y 1,57x en codigo. En chat abierto el resultado es ligeramente negativo (0,97x).

La arquitectura del borrador es un transformer de 4 capas con block size 8, taps en las capas [1, 10, 19, 28, 37] del objetivo, selector de rango 256 / top 16 y contexto de 2.048 tokens. Se inicializo desde los MLP y normas de las capas 36-39 del objetivo y se entreno sobre las respuestas greedy del propio Granite 4.2 8B a 3.200 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de 4 capas para decodificacion especulativa (DFlash2), block size 8, taps [1, 10, 19, 28, 37], selector rank 256 / top 16 |
| Parametros totales | 740.468.736 (dato de safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto del borrador) |
| Tipos de cuantizacion | Q4_K_M (recomendada) y BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El borrador es un transformer pequeno de 4 capas que reutiliza las tablas de embedding y de salida del modelo objetivo en tiempo de ejecucion, por lo que no las incluye en sus pesos. Emplea block size 8, toma representaciones intermedias de las capas 1, 10, 19, 28 y 37 del objetivo (taps) y un selector de rango 256 con top 16. El token de mascara es 100264 (`<|unused_11|>`) y su ventana de contexto es de 2.048 tokens. Se inicializo a partir de los MLP y las normas de las capas 36-39 del modelo objetivo.

El entrenamiento se realizo sobre las respuestas greedy del propio Granite 4.2 8B a 3.200 prompts, y el checkpoint publicado se selecciono unicamente con datos de validacion. La cuantizacion Q4_K_M se genero con `llama-quantize` sobre llama.cpp `4c4a0f0` sin imatrix; el autor eligio el tipo de cuantizacion antes del test sellado, sobre 48 prompts de desarrollo, donde Q4_K_M alcanzo 1,073x frente al borrador BF16 y Q8_0 1,052x. El soporte de `--spec-type draft-dflash2` requiere llama.cpp b12377 o superior (PR #32016), sin necesidad de parche.

## Capacidades

- Aceleracion de decodificacion especulativa: propone hasta 7 tokens candidatos por paso que el modelo objetivo verifica en una sola pasada.
- Especialmente eficaz en tool calls (2,47x), razonamiento (1,61x) y generacion de codigo (1,57x) sobre Granite 4.2 8B Q4_K_M.
- Generaliza a esquemas de herramientas no vistos: 3,00x en 104 esquemas que el borrador nunca vio durante el entrenamiento.
- Mantiene la aceleracion con muestreo: 1,81x a temperatura 0,7 y 1,79x a temperatura 1,0.
- Soporta servicio concurrente con degradacion controlada: 1,26x con 4 peticiones en vuelo, 1,14x con 8 y 1,20x en rafagas 2 a 8 a 2.
- No aporta capacidades generativas propias: hereda el comportamiento, idioma y conocimiento del modelo objetivo.
- Integracion transparente: el cliente no cambia, solo se anaden un fichero y dos flags a `llama-server`.

## Casos de uso

- Servidores de inferencia con tool calling: en pipelines de agentes que invocan funciones con esquemas JSON, el borrador acelera 2,47x la decodificacion de las llamadas, que son la parte mas sensible a latencia en estos flujos.
- Generacion de codigo en produccion: con 1,57x en prompts de codigo, reduce el tiempo de respuesta en asistentes de autocompletado o generacion de parches integrados en CI/CD.
- Razonamiento multi-paso: 1,61x en prompts de razonamiento permite servir cadenas de pensamiento mas largas con menor coste por token generado.
- Despliegue en una sola GPU consumer: el borrador Q4_K_M ocupa 0,44 GB y cabe junto al objetivo Q4_K_M (5,35 GB) en una RTX 4090, habilitando aceleracion sin hardware adicional.
- Atencion al cliente automatizada: aunque el chat abierto no se acelera (0,97x), el modelo sigue siendo valido cuando el trafico combina consultas conversacionales con llamadas a herramientas y consultas de codigo.
- Prototipado e investigacion sobre decodificacion especulativa: sirve como referencia reproducible para medir aceptacion de borradores y comparar cuantizaciones en llama.cpp.
- Servicio multiusuario moderado: con 4 u 8 peticiones en vuelo mantiene ganancias de 1,26x y 1,14x, adecuado para endpoints con concurrencia baja o media.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4090 alquilada, llama.cpp upstream `4c4a0f0` (CUDA, sm_89, Release), test sellado del 26 de noviembre de 2026 sobre 52 prompts reservados, una peticion a la vez:

| Comparacion | Ratio | Intervalo de confianza 95% pareado |
|---|---:|---:|
| Borrador Q4_K_M / decodificacion plana | 1,656x | 1,497–1,824 |
| Borrador BF16 / decodificacion plana | 1,539x | 1,388–1,703 |
| Borrador Q4_K_M / borrador BF16 | 1,076x | 1,055–1,093 |

| Categoria (13 prompts cada una) | Plano (tok/s) | Borrador BF16 (tok/s) | Borrador Q4_K_M (tok/s) | Q4_K_M / plano |
|---|---:|---:|---:|---:|
| tools | 142,1 | 330,1 | 351,5 | 2,47x |
| reasoning | 144,2 | 213,3 | 232,3 | 1,61x |
| code | 144,7 | 210,5 | 226,9 | 1,57x |
| chat | 144,6 | 129,7 | 140,2 | 0,97x (ligeramente mas lento) |

Ponderado por tokens de salida, la ganancia es de 1,32x (190.618 frente a 144.377 tokens/s totales; las salidas cortas de tool calls son el 4% de los tokens y el chat el 30%). La longitud de aceptacion agrupada es de 2,04 para ambos borradores. En 36 de 52 completaciones greedy hubo alguna diferencia respecto a la decodificacion plana, y en todos los casos el primer token divergente era un casi-empate en el top-2 del objetivo (margen maximo 0,423). Por encima de 8 peticiones concurrentes, el autor recomienda ejecutar sin el borrador.

## Requisitos de hardware

- VRAM del borrador: 0,44 GB en Q4_K_M y 1,48 GB en BF16.
- VRAM total con objetivo: aproximadamente 5,8 GB para objetivo Q4_K_M (5,35 GB) mas borrador Q4_K_M, mas overhead de contexto y cache KV.
- GPU recomendadas: RTX 4090 (medido por el autor); cualquier GPU con suficiente VRAM para el objetivo y capacidad para el borrador.
- Cabe en GPU consumer: si, el borrador Q4_K_M de 0,44 GB cabe en tarjetas de 8 GB o mas junto al objetivo Q4_K_M con contexto de 2.048 tokens.
- Despliegue: llama.cpp b12377 o superior con `llama-server`, flags `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0`, `-ngld 99` y `-fa on`.
- Throughput medido: 351,5 tok/s en tool calls, 232,3 tok/s en razonamiento, 226,9 tok/s en codigo y 140,2 tok/s en chat sobre RTX 4090, frente a 142-145 tok/s en decodificacion plana.
- No se recomienda su uso con mas de 8 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceleracion medida | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Granite 4.2 8B DFlash2 (este) | Borrador DFlash2 Q4_K_M | 740 M | 2.048 | 1,66x media; 2,47x tools | apache-2.0 | GGUF en HF |
| Granite 4.2 8B DFlash2 BF16 | Borrador DFlash2 BF16 | 740 M | 2.048 | 1,54x media; 1,08x frente a Q4_K_M | apache-2.0 | GGUF en HF |
| Decodificacion plana de Granite 4.2 8B | Sin borrador | 8 B (objetivo) | no disponible | 1,00x (referencia) | apache-2.0 (objetivo) | GGUF en HF |

No se dispone de datos de otros borradores comparables (EAGLE, Medusa u otros) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador junto a IBM Granite 4.2 8B Q4_K_M en llama.cpp; no genera respuestas por si mismo.
- En chat abierto es ligeramente mas lento que la decodificacion plana (0,97x), por lo que no aporta beneficio en cargas puramente conversacionales.
- La aceleracion se degrada con concurrencia: 1,26x con 4 peticiones, 1,14x con 8; el autor recomienda no usarlo por encima de 8 peticiones en vuelo.
- Contexto del borrador limitado a 2.048 tokens, muy inferior al del modelo objetivo; puede limitar la aceleracion en prompts largos.
- Solo declara soporte de ingles.
- Riesgo de divergencia en la salida: 36 de 52 completaciones greedy difirieron en algun token respecto a la decodificacion plana, aunque todas las primeras diferencias fueron casi-empates en el top-2 del objetivo (margen maximo 0,423).
- Requiere llama.cpp b12377 o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- Dependencia de revision concreta del objetivo: probado con `ibm-granite/granite-4.2-8b-GGUF` en revision `93f3f6a8`; otras revisiones o cuantizaciones del objetivo no estan validadas.
- El rendimiento medido procede de una unica RTX 4090 alquilada con limite de potencia no registrado; los numeros pueden variar en otro hardware.
- Licencia apache-2.0 permite uso comercial, pero el modelo objetivo tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/granite-4.2-8b-dflash2-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- GGUF oficial del objetivo: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Release de llama.cpp b12377: https://github.com/ggml-org/llama.cpp/releases/tag/b12377
- PR de soporte draft-dflash2: https://github.com/ggml-org/llama.cpp/pull/32016
