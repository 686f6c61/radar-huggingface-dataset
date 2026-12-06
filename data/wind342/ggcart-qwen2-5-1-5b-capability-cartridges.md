# wind342/ggcart-qwen2.5-1.5b-capability-cartridges

## Resumen

`ggcart-qwen2.5-1.5b-capability-cartridges` es un banco de tres "cartuchos de capacidad" (capability cartridges) publicados por el usuario wind342 para el modelo base Qwen2.5-1.5B-Instruct en cuantizacion Q4_K_M. No se trata de un modelo nuevo ni de un fine-tune convencional: cada cartucho es un pequeno modulo de 25-37 KB que anade una transformacion de entrada `P` y una cabeza de lectura `H` alrededor del modelo GGUF, dejando los pesos del modelo base byte a byte intactos (Δθ = 0). El objetivo es incorporar capacidades especificas —conversion de lenguaje IoT a JSON compacto, enrutado de incidencias en seis clases y aritmetica simbolica— sin degradar el comportamiento nativo del modelo.

La propuesta es relevante por su eficiencia extrema: el banco completo ocupa 86,39 KB frente a los 2.436,47 KB de un LoRA secuencial de rango 8 equivalente, y ademas preserva al 100% la retencion nativa y anula la deriva de logits (0,0 frente a 27,03 del LoRA). Esto lo convierte en una alternativa interesante para escenarios de aprendizaje continuo donde no se puede permitir el olvido catastrofico ni el coste de almacenar adaptadores grandes.

El proyecto se apoya en los papers arXiv:2611.01345 (framework TLI) y arXiv:2612.03180, con implementacion en el repositorio GitHub del autor. La inferencia solo requiere NumPy, sin PyTorch ni parches de llama.cpp, y esta pensada para llama.cpp b13030 sobre el GGUF concreto de Qwen2.5-1.5B-Instruct Q4_K_M. El modelo esta publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores externos (transformacion de entrada `P` + cabeza de lectura `H`) sobre transformer Qwen2 (GGUF Q4_K_M) |
| Parametros totales | Modelo base Qwen2.5-1.5B (1.500 millones aprox.); cartuchos: 12.433 + 12.368 + 18.516 = 43.317 parametros en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B) |
| Tipos de cuantizacion | Modelo base en Q4_K_M; cartuchos en formato binario propio `.ggcart` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base) + ficheros `.ggcart` (cartuchos) |

## Arquitectura y entrenamiento

Los cartuchos implementan la formula `Y_k(x) = H_ψk(F_θ(P_φk(x)))`, donde `F_θ` es el modelo GGUF congelado, `P_φk` es una transformacion de entrada especifica de la tarea y `H_ψk` es una cabeza de lectura que proyecta la salida del modelo hacia el espacio de la tarea. El modelo base no se modifica en ningun momento: los pesos permanecen identicos y eliminar un cartucho restaura el comportamiento nativo con deriva de logits medida de 0,0.

Se publican tres cartuchos: `T1_json_iot.ggcart` (24,9 KB, 12.433 parametros) para convertir lenguaje IoT a JSON compacto; `T2_incident_route.ggcart` (24,7 KB, 12.368 parametros) para enrutado de incidencias en seis clases; y `T3_symbolic_ops.ggcart` (36,7 KB, 18.516 parametros) para aritmetica simbolica sobre un conjunto held-out. El banco completo suma 86,39 KB, frente a los 2.436,47 KB del LoRA secuencial de rango 8 usado como comparador. La seleccion de cartucho es task-aware y se incluyen hashes de fichero y de payload en la release.

El metodo se apoya en el framework TLI descrito en arXiv:2611.01345 y en arXiv:2612.03180, y la inferencia solo necesita NumPy: no requiere runtime de PyTorch ni parches en el codigo de llama.cpp. La compatibilidad esta declarada explicitamente para el GGUF `Qwen2.5-1.5B-Instruct Q4_K_M` y llama.cpp b13030.

## Capacidades

- Conversion de lenguaje natural de dominio IoT a JSON compacto (cartucho T1).
- Clasificacion y enrutado de incidencias en seis clases (cartucho T2).
- Aritmetica simbolica sobre un conjunto held-out (cartucho T3).
- Conservacion del comportamiento nativo del modelo base: retencion exacta del 100% en 24 prompts nativos.
- Conmutacion en caliente de capacidades (hot-swappable) sin recargar el modelo base.
- Eliminacion de cartuchos con deriva de logits nula (0,0), lo que permite revertir a estado nativo sin efectos residuales.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking mas alla de las que ya ofrece el modelo base Qwen2.5-1.5B-Instruct.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Telemetria IoT a JSON estructurado: el cartucho T1 traduce descripciones en lenguaje natural de dispositivos y eventos a JSON compacto, lo que permite integrar el modelo en pipelines de ingestion de datos sin un fine-tune completo del modelo base.
- Triaje automatico de incidencias: el cartucho T2 clasifica tickets o alertas en seis categorias de enrutado, adecuado para mesas de ayuda o sistemas de monitorizacion donde se necesita clasificacion rapida y determinista.
- Calculo simbolico en asistentes tecnicos: el cartucho T3 resuelve operaciones aritmeticas sobre expresiones held-out, util para validacion de formulas o calculo en dominios de ingenieria donde no se quiere depender de la aritmetica nativa del LLM.
- Aprendizaje continuo sin olvido catastrofico: el banco de cartuchos permite anadir tareas nuevas sucesivamente manteniendo la retencion nativa al 100%, lo que encaja en entornos donde el modelo debe evolucionar sin perder comportamiento previo.
- Despliegue en hardware de consumo: con un modelo base Q4_K_M y cartuchos de decenas de KB, el conjunto cabe en una RTX 4060 Ti de 8 GB y puede servirse con llama.cpp en entornos de borde.
- Experimentacion e investigacion en adaptadores ligeros: el banco sirve como referencia reproducible para comparar tecnicas de adaptacion (cartuchos frente a LoRA) con metricas de retencion y deriva de logits.
- Conmutacion de tareas en produccion: al ser hot-swappable, un mismo servidor puede alternar entre las tres capacidades segun la peticion sin recargar el modelo, reduciendo el coste de memoria frente a mantener tres adaptadores LoRA cargados.

## Benchmarks y rendimiento

Resultados publicados por el autor en llama.cpp b13030 sin modificar, sobre RTX 4060 Ti 8 GB con backend Vulkan. El benchmark de runtime usa el mismo prompt y un flujo fijo de 64 tokens de decodificacion, con dos ejecuciones de calentamiento y nueve medidas.

| Medida | Nativo | LoRA secuencial | Banco ggcart |
|---|---:|---:|---:|
| Media de tres tareas | 0,00% | 12,78% | **75,28%** |
| Retencion exacta en 24 prompts nativos | 100,00% | 37,50% | **100,00%** |
| Deriva maxima de logits nativos | 0,0 | 27,0312 | **0,0** |
| Tasa de decodificacion mediana | 217,945 tok/s | 212,193 tok/s | **214,701 tok/s** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-1.5B en Q4_K_M ocupa aproximadamente 1 GB; los cartuchos anaden menos de 100 KB. El conjunto es apto para GPUs de 4-8 GB.
- GPU recomendadas: RTX 4060 Ti 8 GB (probada por el autor con Vulkan), asi como cualquier GPU consumer con 4 GB o mas; para mayor throughput, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en tarjetas de gama media como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: llama.cpp b13030 (version objetivo), con runtime de inferencia que solo requiere NumPy para los cartuchos; no se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: 214,701 tok/s de mediana en decodificacion de 64 tokens sobre RTX 4060 Ti, practicamente identico al nativo (217,945 tok/s) y ligeramente superior al LoRA secuencial (212,193 tok/s).

## Comparativa con modelos similares

| Modelo / enfoque | Parametros anadidos | Tamano | Retencion nativa | Deriva de logits | Licencia |
|---|---|---:|---:|---:|---|
| ggcart (este banco) | 43.317 | 86,39 KB | 100,00% | 0,0 | Apache-2.0 |
| LoRA secuencial rango 8 (comparador) | No disponible | 2.436,47 KB | 37,50% | 27,0312 | No disponible |
| Qwen2.5-1.5B-Instruct nativo | 0 | Modelo base | 100,00% | 0,0 | Apache-2.0 |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de la misma categoria (por ejemplo, adaptadores LoRA de otros autores o modelos de 1-2B con fine-tune completo).

## Limitaciones y advertencias

- Los cartuchos estan calibrados para el GGUF concreto `Qwen2.5-1.5B-Instruct Q4_K_M` y llama.cpp b13030; otras cuantizaciones o versiones del runtime pueden no ser compatibles.
- La seleccion de cartucho es task-aware: el sistema debe saber que capacidad aplicar en cada peticion, no hay enrutado automatico documentado.
- Las capacidades cubiertas son muy especificas (JSON IoT, enrutado de incidencias, aritmetica simbolica); no sustituyen a un fine-tune generalista.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de las tres tareas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los cartuchos no eliminan los sesgos del modelo base.
- Idiomas soportados no especificados: se desconoce si los cartuchos funcionan igual de bien fuera del ingles.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct para uso comercial.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion (2026-12-06) son futuras respecto a la mayoria de releases publicos, lo que sugiere que debe validarse su reproducibilidad antes de usarlo en produccion.
- Los papers referenciados (arXiv:2611.01345 y arXiv:2612.03180) deben consultarse para verificar el metodo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wind342/ggcart-qwen2.5-1.5b-capability-cartridges
- Repositorio GitHub: https://github.com/wind342/ggcart
- Release del metodo: https://huggingface.co/wind342/pythia-1b-append-only-capability-paths
- Paper framework TLI: https://arxiv.org/abs/2611.01345
- Paper adicional: https://arxiv.org/abs/2612.03180
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
