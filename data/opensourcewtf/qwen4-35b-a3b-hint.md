# OpensourceWTF/Qwen4-35B-A3B-HINT

## Resumen

Qwen4-35B-A3B-HINT es un paquete cuantizado del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. El paquete lo publica OpensourceWTF y aplica una cuantización mixta propia: los expertos enrutados usan HINT4L (formato de tabla de búsqueda de 4 bits) y el tronco y la cabeza MTP usan HINT8 (8 bits con rotación de Hadamard). La cuantización se eligió con GPTQ a partir de hessianos del modelo BF16 sobre texto de RedPajama.

El pack ocupa 22,82 GB en disco sin la tabla n-gram y declara una divergencia KL media de 0,0402 frente al modelo BF16, con el mismo token más probable en el 92,15 % de las posiciones. Está pensado para servirse en Apple silicon mediante el servidor mlx-serve y el plugin CommunityServe `qwen4_hint8`, que ejecuta los productos int8 en los aceleradores neuronales (NAX) de los chips Apple M5.

Su relevancia está en que reduce el peso de un MoE de 35B a 4,709 bits por peso en las capas lineales cuantizadas manteniendo una fidelidad de distribución alta, lo que permite ejecutar el modelo en equipos con memoria unificada de gama alta en lugar de requerir GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4, con cabeza MTP; cuantizacion HINT4L/HINT8 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (A3B en el nombre del modelo base, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4L (4 bits, tabla de busqueda) y HINT8 (8 bits con rotacion de Hadamard); 4,375 bits/peso en expertos, 8,125 en tronco, 4,709 en el conjunto de pesos lineales cuantizados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 22,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4. En este paquete, los pesos de los expertos enrutados se almacenan en HINT4L: cada bloque de 256 pesos se multiplica por una matriz de Hadamard con signo de 256 puntos, se guarda un código de 4 bits por peso, una escala f32 por bloque de 256 pesos y un selector de 4 bits por grupo de 16 pesos que elige una de las 16 filas de una tabla int8 fija (las tablas viven en los kernels TurboNAX, no en el repo). El tronco y la cabeza MTP usan HINT8, con la misma rotación y un código int8 por peso más una escala f32 por bloque. La cuantización se determinó con GPTQ usando hessianos del modelo BF16 sobre texto de RedPajama.

El modelo base incorpora una tabla de búsqueda n-gram por capa de embedding de 20,48 mil millones de valores. Desde el 13 de diciembre de 2026 esa tabla ya no está en este repositorio: se trasladó a OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL en formato HINT4XL (12,16 GB frente a 40,96 GB en BF16) y debe descargarse junto al pack para servirlo. La cuantización se sirve con el plugin `qwen4_hint8` de CommunityServe, que requiere una compilación de main en el commit `a17e8340` o posterior.

## Capacidades

- Generación de texto autoregresiva con el modelo base Qwen4-35B-A3B.
- Razonamiento y matemáticas: no disponible como capacidad verificada en la información proporcionada.
- Generación de código: no disponible como capacidad verificada en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Cabeza MTP (multi-token prediction) incluida en el pack, cuantizada en HINT8.
- Tabla n-gram de embedding de 20,48 mil millones de valores, distribuida en repositorio separado.
- Ejecución acelerada en Apple silicon mediante mlx-serve y el plugin `qwen4_hint8` sobre NAX de chips M5.

## Casos de uso

- Inferencia local en Apple silicon de gama alta: el pack de 22,82 GB más la tabla n-gram de 12,16 GB permite ejecutar el MoE en un Mac con memoria unificada amplia usando mlx-serve, sin GPU dedicada.
- Servicio de chat con mlx-serve: el plugin `qwen4_hint8` expone el modelo como servidor LLM y aprovecha los aceleradores neuronales de M5 para los productos int8.
- Evaluación de cuantización: el pack sirve como referencia reproducible para medir KLD, tasa de mismo top-1 y ratio de perplejidad frente al BF16, con metodología documentada sobre Wikitext-2 (36 ventanas de 8.192 tokens, 294.876 posiciones).
- Despliegue con decodificación MTP: la cabeza MTP cuantizada en HINT8 está incluida y puede usarse para predicción multi-token en el servidor.
- Investigación sobre formatos de cuantización: HINT4L (selector de 4 bits por grupo de 16 pesos sobre tabla int8 fija) y HINT8 (Hadamard + int8) son formatos propios publicados con sus kernels en TurboNAX, útiles para estudiar compromisos bits/peso frente a fidelidad.
- Integración en pipelines de evaluación de modelos: el `hint4l_report.json` y el bloque `hint4l_quant` de `config.json` permiten auditar la configuración de cuantización de forma programática.

## Benchmarks y rendimiento

| Pack | Mean KLD ± SE | Mismo top-1 ± SE | Ratio PPL ± SE | p99 KLD | Max KLD |
|---|---:|---:|---:|---:|---:|
| HINT4L con tabla n-gram de 4 bits (pack actual desde 2026-12-13) | 0,040220 ± 0,000880 | 92,15 ± 0,12 % | 1,000668 ± 0,000664 | 0,4427 | 9,697 |
| HINT4L con tabla n-gram BF16 (pack hasta 2026-12-13) | 0,039183 ± 0,000824 | 92,21 ± 0,12 % | 1,000051 ± 0,000710 | 0,4358 | 8,693 |

Medición: KLD entre las distribuciones del siguiente token del BF16 y del pack sobre Wikitext-2 test, 36 ventanas de 8.192 tokens, 294.876 posiciones puntuadas, vocabulario completo. Referencia BF16 en oMLX 0.8.5; pack en el plugin `qwen4_hint8` con TurboNAX. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Velocidad: no medida en este pack; se midió en una compilación anterior del repositorio (ver sección Speed de la model card, no incluida en la información proporcionada).

## Requisitos de hardware

- Almacenamiento: 22,82 GB para el pack sin la tabla n-gram; 12,16 GB adicionales para OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL.
- Memoria para inferencia: no disponible de forma explícita; el tamaño en disco da una cota inferior aproximada de unos 35 GB sumando pack y tabla n-gram.
- GPU recomendadas: no disponible para GPUs convencionales; el pack está orientado a Apple silicon con chips de la familia M5 por el uso de NAX.
- Cabe en GPU de consumo: no disponible (no hay datos de VRAM ni de ejecución en RTX).
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (commit `a17e8340` o posterior); kernels TurboNAX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpensourceWTF/Qwen4-35B-A3B-HINT | no disponible | no disponible | HINT4L/HINT8 (safetensors) | apache-2.0 | Cuantización de Qwen4-35B-A3B; KLD 0,0402 frente a BF16; requiere mlx-serve y plugin |
| Qwen/Qwen4-35B-A3B (BF16) | no disponible | no disponible | BF16 | apache-2.0 | Modelo base de referencia; tabla n-gram BF16 de 40,96 GB |
| OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL | no disponible | no disponible | HINT4XL (safetensors) | no disponible en la información | Solo la tabla n-gram en formato de 4 bits, 12,16 GB; se usa junto al pack |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El pack no incluye la tabla n-gram: sin descargar Qwen4-35B-A3B-NGRAM-HINT4XL, el modelo se sirve sin esa tabla y los números de calidad publicados corresponden al pack con la tabla.
- Dependencia de software muy específica: requiere mlx-serve, el plugin CommunityServe `qwen4_hint8` en el commit `a17e8340` o posterior y los kernels TurboNAX; no hay soporte documentado para otros motores de inferencia.
- Orientado a Apple silicon M5: los productos int8 se ejecutan en los aceleradores neuronales (NAX) de esa familia de chips; no se documenta ejecución en GPU NVIDIA o AMD.
- La medición de KLD incluye rutas int8 del propio plugin (indexer de atención, router), por lo que mide el pack tal como lo sirve el plugin, no los pesos aislados.
- No se ha medido la KLD sobre el commit `a17e8340` de main, solo sobre la rama del pull request 106.
- La velocidad no está medida en este pack.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento multilingüe.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar los términos de la licencia enlazada del modelo base.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Tabla n-gram en formato HINT4XL: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
