# OpensourceWTF/Qwen4-35B-A3B-HINT4

## Resumen

Qwen4-35B-A3B-HINT4 es un paquete cuantizado del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. La cuantizacion la ha realizado el usuario OpensourceWTF mediante su biblioteca TurboNAX, que incluye kernels int8 para GPU y herramientas de cuantizacion. El paquete emplea dos formatos propietarios: HINT4L (4 bits con tabla de consulta) para los expertos enrutados y HINT8 (8 bits con rotacion de Hadamard) para el tronco y la cabeza MTP.

El modelo base tiene 35.000 millones de parametros totales con 3.000 millones activos por token (segun la nomenclatura A3B), lo que lo situa en la categoria de MoE de gran escala con coste de inferencia reducido. Este paquete ocupa 22,82 GB en disco sin la tabla n-gram, que se distribuye en un repositorio separado de 12,16 GB. La relevancia actual radica en que permite ejecutar un modelo de 35B en hardware Apple Silicon de la familia M5 mediante mlx-serve y el plugin CommunityServe `qwen4_hint8`, con una divergencia KL media de 0,0402 frente al modelo BF16 de referencia.

La licencia es Apache 2.0, lo que facilita el uso comercial. El paquete esta orientado a despliegue en servidores LLM para Apple Silicon con aceleradores neuronales (NAX) en chips M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con cabeza MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4L (4 bits, tabla de consulta con selector de 4 bits por grupo de 16 pesos), HINT8 (8 bits con rotacion de Hadamard), GPTQ para seleccion de codigos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (22,8 GB en disco sin tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye una cabeza MTP (multi-token prediction) que se actualizo el 12 de diciembre de 2026, y una tabla de consulta n-gram por capa de embedding con 20.480 millones de valores, distribuida en el repositorio `OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL` en formato HINT4XL (12,16 GB frente a 40,96 GB en BF16).

La cuantizacion se realizo con TurboNAX, la biblioteca del autor con kernels int8 para GPU y herramientas de cuantizacion. El formato HINT8 multiplica cada bloque de 256 pesos por una matriz de Hadamard con signo de 256 puntos, almacena un codigo int8 por peso y una escala f32 por bloque (`s = max(a / 127, 1e-20)`). El formato HINT4L usa la misma rotacion y anade un selector de 4 bits por cada grupo de 16 pesos que elige una de las 16 filas de una tabla int8 fija; el codigo de 4 bits elige uno de los 16 valores de esa fila. Los codigos se seleccionaron con GPTQ a partir de las matrices Hessianas del modelo BF16 sobre texto de RedPajama. El numero de tokens de entrenamiento del modelo base no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (las capacidades concretas del modelo base no se detallan en la informacion proporcionada).
- Cabeza MTP (multi-token prediction) para decodificacion especulativa.
- Tabla de consulta n-gram por capa de embedding con 20.480 millones de valores, en repositorio separado.
- Ejecucion en Apple Silicon M5 mediante mlx-serve y el plugin CommunityServe `qwen4_hint8`, que usa los aceleradores neuronales (NAX) de la GPU.
- Soporte de cuantizacion int8 en rutas de ejecucion como el indexador de atencion y el router.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon M5: el paquete esta disenado para ejecutarse en mlx-serve con el plugin `qwen4_hint8`, aprovechando los aceleradores neuronales (NAX) de la GPU de los chips M5. Es adecuado porque el formato HINT4L/HINT8 reduce el peso a 22,8 GB y los kernels TurboNAX ejecutan los productos int8 en hardware especifico.
- Servidor LLM de bajo coste en estaciones de trabajo Mac: con 22,8 GB de pesos, el modelo cabe en la memoria unificada de un Mac con 32 GB o mas, lo que permite servir un MoE de 35B sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el paquete incluye informes de calidad (KLD, tasa de mismo token top-1, ratio de perplejidad) frente al modelo BF16, lo que lo hace util para investigar el impacto de la cuantizacion 4/8 bits en modelos MoE.
- Experimentacion con decodificacion especulativa: la cabeza MTP actualizada permite probar tecnicas de prediccion multi-token en el servidor mlx-serve.
- Aplicaciones de generacion de texto con requisitos de privacidad: al ejecutarse localmente en Apple Silicon, los datos no salen del dispositivo, lo que es adecuado para entornos con restricciones de confidencialidad.
- Integracion en pipelines de investigacion sobre MoE: el formato HINT4L con tabla de consulta y selector de 4 bits por grupo de 16 pesos permite estudiar el compromiso entre compresion y fidelidad de distribucion de tokens.
- Uso comercial con licencia Apache 2.0: la licencia permisiva facilita integrar el paquete en productos, siempre que se cumplan las condiciones de la licencia del modelo base.

## Benchmarks y rendimiento

| Paquete | KLD media ± EE | Mismo token top-1 ± EE | Ratio de perplejidad ± EE | KLD p99 | KLD max |
|---|---:|---:|---:|---:|---:|
| HINT4L con tabla n-gram de 4 bits (desde 2026-12-13) | 0,040220 ± 0,000880 | 92,15 ± 0,12 % | 1,000668 ± 0,000664 | 0,4427 | 9,697 |
| HINT4L con tabla n-gram BF16 (hasta 2026-12-13) | 0,039183 ± 0,000824 | 92,21 ± 0,12 % | 1,000051 ± 0,000710 | 0,4358 | 8,693 |

Las metricas se midieron sobre el conjunto de test de Wikitext-2, preparado como en el codigo de OPTQ (GPTQ), en 36 ventanas de 8.192 tokens, puntuando 294.876 posiciones sobre el vocabulario completo. La referencia es el modelo BF16 de Qwen4-35B-A3B ejecutado en oMLX 0.8.5. La KLD es la divergencia KL entre las distribuciones de siguiente token del modelo BF16 y del paquete. La velocidad no se midio en este paquete; se midio en una compilacion anterior del repositorio (dato no incluido en la informacion proporcionada).

## Requisitos de hardware

- VRAM estimada para inferencia: 22,82 GB de pesos en disco sin la tabla n-gram; con la tabla HINT4XL se anaden 12,16 GB. En memoria unificada de Apple Silicon se requiere al menos 32 GB para el paquete base.
- GPU recomendadas: Apple Silicon de la familia M5 (los kernels TurboNAX usan los aceleradores neuronales NAX de la GPU de los chips M5). No se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para GPU dedicadas; en Apple Silicon M5 con memoria unificada suficiente, si.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (compilado desde main en el commit `a17e8340` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Referencia de calidad; tabla n-gram BF16 de 40,96 GB |
| Qwen4-35B-A3B-HINT4 (este paquete) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (185 descargas, 4 likes) | 22,82 GB sin tabla n-gram; KLD media 0,0402 |
| Qwen4-35B-A3B-NGRAM-HINT4XL | tabla n-gram de 20.480 millones de valores | no disponible | Apache 2.0 | Hugging Face | 12,16 GB; tabla n-gram en formato HINT4XL |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no incluye la tabla n-gram: debe descargarse por separado el repositorio `OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL` (12,16 GB) y colocarse junto al paquete para el funcionamiento completo.
- Requiere el plugin CommunityServe `qwen4_hint8` compilado desde main en el commit `a17e8340` o posterior; versiones anteriores no soportan el lector del formato HINT4XL.
- La ejecucion esta orientada a Apple Silicon M5 con mlx-serve; no se documenta soporte para otras plataformas o servidores LLM.
- La cuantizacion introduce divergencia respecto al modelo BF16: KLD media de 0,0402, KLD p99 de 0,4427 y KLD max de 9,697; el mismo token top-1 se mantiene en el 92,15 % de las posiciones.
- Las metricas de calidad se midieron con los ajustes integrados del plugin, que incluyen rutas int8 en tiempo de ejecucion (indexador de atencion, router), por lo que reflejan el paquete tal como lo sirve el plugin, no solo los pesos.
- El recuento de parametros del modelo base no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Los idiomas soportados no estan disponibles en la informacion proporcionada.
- La licencia Apache 2.0 es permisiva, pero se remite a la licencia del modelo base Qwen4-35B-A3B para las condiciones completas.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de la tabla n-gram: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
