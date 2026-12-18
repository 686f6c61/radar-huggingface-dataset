# OpensourceWTF/Qwen4-35B-A3B-HINT4L

## Resumen

Qwen4-35B-A3B-HINT4L es un paquete cuantizado del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. El paquete lo publica OpensourceWTF y su objetivo es reducir el espacio en disco y el coste de inferencia del modelo original mediante formatos propietarios de cuantizacion: HINT4L para los expertos enrutados y HINT8 para el tronco y la cabeza MTP.

La relevancia de este paquete radica en que consigue un tamaño en disco de 22,82 GB (sin la tabla n-gram) frente a los 40,96 GB que ocupa la tabla n-gram en BF16, manteniendo una divergencia KL media de 0,0402 respecto al modelo BF16 y coincidencia en el token mas probable en el 92,15 % de las posiciones. Esta pensado para ejecutarse en Apple silicon mediante el servidor mlx-serve y el plugin CommunityServe `qwen4_hint8`, que aprovecha los aceleradores neuronales (NAX) de los chips Apple M5.

El modelo base es un MoE de 35B parametros totales con 3B activos (segun la nomenclatura A3B), lo que permite un rendimiento alto con un coste computacional reducido por token. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4, con cabeza MTP (multi-token prediction) |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4L (4 bits para expertos enrutados), HINT8 (8 bits con rotacion Hadamard para tronco y cabeza MTP), GPTQ para seleccion de codigos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Bits por peso | 4,375 (expertos enrutados), 8,125 (tronco), 4,709 (media sobre todos los pesos lineales cuantizados) |
| Tamano en disco | 22,82 GB (sin tabla n-gram); tabla n-gram en repositorio separado: 12,16 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token. El paquete HINT4L aplica dos formatos de cuantizacion propietarios desarrollados por OpensourceWTF dentro de su biblioteca TurboNAX (kernels int8 para GPU y herramientas de cuantizacion). HINT8 multiplica cada bloque de 256 pesos por una matriz de Hadamard con signo de 256 puntos, almacena un codigo int8 por peso y una escala f32 por bloque (`s = max(a / 127, 1e-20)`). Los kernels aplican la misma rotacion a las activaciones de entrada, de modo que el producto es equivalente al de los pesos sin rotar.

HINT4L usa la misma rotacion y una escala f32 por bloque de 256 pesos, pero el cuantizador ajusta las escalas a los pesos en lugar de aplicar la regla de HINT8. Cada peso se almacena con un codigo de 4 bits, y cada grupo de 16 pesos incluye un selector de 4 bits que elige una de las 16 filas de una tabla int8 fija; el codigo elige uno de los 16 valores de esa fila. Las tablas residen en los kernels TurboNAX, por lo que el paquete no las almacena. Los codigos GPTQ se seleccionaron a partir de las matrices Hessianas del modelo BF16 sobre texto de RedPajama.

El modelo base incorpora una tabla de busqueda n-gram por capa de embedding con 20,48 mil millones de valores. En este paquete, desde el 13 de diciembre de 2026, la tabla no se incluye y se distribuye por separado en el repositorio OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL en formato HINT4XL, donde ocupa 12,16 GB frente a los 40,96 GB del BF16 original. La cabeza MTP se actualizo el 12 de diciembre de 2026.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen4-35B-A3B (capacidades detalladas del modelo base no disponibles en la informacion proporcionada).
- Inferencia optimizada en Apple silicon mediante mlx-serve y el plugin CommunityServe `qwen4_hint8`, con ejecucion de productos int8 en los aceleradores neuronales (NAX) de los chips Apple M5.
- Soporte de decodificacion especulativa mediante la cabeza MTP (multi-token prediction).
- Aprovechamiento de la tabla n-gram opcional (repositorio separado) para la capa de embedding.
- Capacidades de tool calling, agentes, vision o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos Apple silicon de gama M5: el paquete esta disenado para ejecutarse con mlx-serve y el plugin `qwen4_hint8`, aprovechando los aceleradores neuronales del chip. Es adecuado porque el tamaño en disco de 22,82 GB cabe en la memoria unificada de equipos Apple de gama alta y el formato HINT4L reduce el ancho de banda de memoria necesario.
- Servicio de generacion de texto de baja latencia en entornos de desarrollo: con 20.143,6 tok/s de prefill y 232,55 tok/s de decode a 16K en modo greedy, el paquete permite respuestas interactivas en aplicaciones de chat o asistentes locales.
- Evaluacion de tecnicas de cuantizacion: el paquete incluye informes de calidad (`hint4l_report.json`) con KLD, tasa de coincidencia top-1 y ratio de perplejidad frente al BF16, lo que lo hace util como caso de estudio para investigadores que comparan metodos de cuantizacion.
- Despliegue de modelos MoE de 35B en estaciones de trabajo con memoria unificada limitada: la reduccion a 4,375 bits por peso en los expertos enrutados permite cargar el modelo donde el BF16 (40,96 GB solo para la tabla n-gram) no cabria.
- Integracion en pipelines de investigacion sobre decodificacion especulativa: la cabeza MTP actualizada y el formato HINT8 del tronco permiten experimentar con prediccion multi-token en un entorno controlado.
- Prototipado de servidores LLM en Apple silicon: el plugin CommunityServe y mlx-serve proporcionan una pila de servidor completa para probar configuraciones de inferencia con el modelo cuantizado.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 (evaluado sobre Wikitext-2 test, 36 ventanas de 8.192 tokens, 294.876 posiciones):

| Paquete | KLD media ± SE | Mismo token top-1 ± SE | Ratio PPL ± SE | p99 KLD | KLD max |
|---|---:|---:|---:|---:|---:|
| HINT4L con tabla n-gram de 4 bits (paquete actual desde 2026-12-13) | 0,040220 ± 0,000880 | 92,15 ± 0,12 % | 1,000668 ± 0,000664 | 0,4427 | 9,697 |
| HINT4L con tabla n-gram BF16 (paquete hasta 2026-12-13) | 0,039183 ± 0,000824 | 92,21 ± 0,12 % | 1,000051 ± 0,000710 | 0,4358 | 8,693 |

Rendimiento de inferencia (greedy, a 16K):

| Metrica | Valor |
|---|---|
| Prefill | 20.143,6 tok/s |
| Decode | 232,55 tok/s |

La KLD se midio con el plugin `qwen4_hint8` en configuracion integrada (incluye rutas int8 en tiempo de ejecucion, como el indexador de atencion y el router), por lo que mide el paquete tal como lo sirve el plugin, no solo los pesos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el paquete ocupa 22,82 GB en disco sin la tabla n-gram; con la tabla HINT4XL (12,16 GB) el total ronda los 35 GB. La memoria necesaria para inferencia sera al menos ese tamano mas el espacio de trabajo de contexto y activaciones (no cuantificado en la informacion disponible).
- GPU recomendadas: chips Apple M5-family con aceleradores neuronales (NAX), segun el diseno del plugin `qwen4_hint8` y mlx-serve.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a Apple silicon.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (compilado desde CommunityServe main en el commit `a17e8340` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20.143,6 tok/s de prefill y 232,55 tok/s de decode a 16K en modo greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 | Hugging Face |
| Qwen4-35B-A3B-HINT4L (este paquete) | 35B totales / 3B activos | no disponible | Apache 2.0 | HINT4L + HINT8 | Hugging Face |
| Qwen4-35B-A3B-NGRAM-HINT4XL | tabla n-gram de 20,48 mil millones de valores | no disponible | Apache 2.0 | HINT4XL | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a otros modelos de la misma categoria. La comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La tabla n-gram no esta incluida en este repositorio desde el 13 de diciembre de 2026; es necesario descargar el repositorio separado Qwen4-35B-A3B-NGRAM-HINT4XL (12,16 GB) y colocarlo junto al paquete para obtener el comportamiento completo.
- El plugin `qwen4_hint8` debe compilarse desde CommunityServe main en el commit `a17e8340` o posterior; versiones anteriores no leen el formato de tabla HINT4XL.
- Las mediciones de KLD se realizaron con configuracion integrada del plugin (incluidas rutas int8 en tiempo de ejecucion), por lo que no aislan el efecto de los pesos cuantizados.
- La KLD maxima de 9,697 y el p99 de 0,4427 indican que existen posiciones concretas con divergencia notable respecto al BF16, lo que puede afectar a tareas sensibles a la distribucion exacta de probabilidades.
- Dependencia de hardware Apple M5-family: el paquete no esta pensado para GPU NVIDIA u otros aceleradores segun la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4L
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de la tabla n-gram: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
