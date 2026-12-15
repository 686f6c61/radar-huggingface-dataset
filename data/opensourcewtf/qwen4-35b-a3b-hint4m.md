# OpensourceWTF/Qwen4-35B-A3B-HINT4M

## Resumen

Qwen4-35B-A3B-HINT4M es un pack cuantizado del modelo Qwen4-35B-A3B, un mixture-of-experts (MoE) desarrollado por el equipo Qwen. Lo publica el usuario OpensourceWTF mediante TurboNAX, su biblioteca de kernels int8 y herramientas de cuantizacion, y esta disenado para ejecutarse en Apple silicon a traves del servidor mlx-serve y su plugin CommunityServe `qwen4_hint8`.

El pack aplica dos formatos propietarios: HINT4M (4 bits con tabla de busqueda) a los expertos enrutados y HINT8 (8 bits con rotacion de Hadamard) al tronco y a la cabeza MTP. Los codigos se seleccionan con GPTQ a partir de hessianos del modelo BF16 sobre texto de RedPajama. El resultado ocupa 22,32 GB en disco (sin la tabla n-gram, que se distribuye aparte) y mantiene una KLD media de 0,0436 frente al modelo BF16.

Su relevancia actual es practica: permite servir un MoE de 35B parametros en hardware Apple M5 con aceleradores neuronales (NAX), algo que el modelo BF16 original no permite por tamano. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), derivada de Qwen4-35B-A3B; incluye cabeza MTP |
| Parametros totales | 35B segun el nombre del modelo base (recuento sin verificar) |
| Parametros activos | A3B segun el nombre del modelo base (recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4M (4 bits, tabla de busqueda, grupos de 32 con selector de 4 bits) en expertos enrutados; HINT8 (8 bits con rotacion de Hadamard de 256 puntos) en tronco y cabeza MTP; 4,250 bits/peso en expertos, 8,125 en tronco, 4,595 sobre todas las lineas cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack HINT4M/HINT8); tabla n-gram en formato HINT4XL (`L4G16M8-B128F`) en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con expertos enrutados y una cabeza MTP (multi-token prediction). Este repositorio no es un entrenamiento nuevo sino una cuantizacion post-entrenamiento: los expertos enrutados usan HINT4M, que aplica una rotacion de Hadamard de 256 puntos, una escala f32 por bloque de 256 pesos y, por cada grupo de 32 pesos, un selector de 4 bits que elige una fila de una tabla int8 fija de 16 filas; cada codigo de 4 bits elige uno de los 16 valores de esa fila. El tronco y la cabeza MTP usan HINT8, con rotacion de Hadamard, codigo int8 por peso y escala f32 por bloque. Los codigos se eligen con GPTQ usando hessianos del modelo BF16 sobre texto de RedPajama.

La innovacion destacable es el soporte de ejecucion en Apple silicon: el plugin `qwen4_hint8` de CommunityServe ejecuta los productos int8 en los aceleradores neuronales (NAX) de los chips Apple M5. Ademas, el modelo base incorpora una tabla de busqueda n-gram por capa de embedding de 20,48 mil millones de valores, que este pack ya no incluye (se movio el 2026-12-13 a un repositorio aparte en formato HINT4XL de 12,16 GB, frente a 40,96 GB en BF16).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (capacidades especificas no detalladas en la informacion disponible).
- Cabeza MTP (multi-token prediction) incluida en el pack, cuantizada en HINT8.
- Tabla de busqueda n-gram por capa de embedding (distribuida en repositorio aparte) para mejorar la prediccion del siguiente token.
- Ejecucion en Apple silicon mediante mlx-serve y el plugin CommunityServe `qwen4_hint8`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple M5: el pack de 22,32 GB permite ejecutar un MoE de 35B en un M5 Ultra con 512 GB usando mlx-serve y el plugin `qwen4_hint8`, aprovechando los aceleradores neuronales para los productos int8.
- Servidor de LLM en Apple silicon para equipos pequenos: mlx-serve actua como servidor compatible con API, adecuado para desplegar un asistente interno en estaciones de trabajo Mac.
- Evaluacion de tecnicas de cuantizacion: el pack incluye informes de KLD, tasa de top-1 coincidente y ratio de perplejidad, util para investigar el impacto de HINT4M/HINT8 frente a BF16.
- Prototipado de aplicaciones con MoE de gran tamano sin GPU dedicada: al caber en memoria unificada de Apple silicon, permite probar flujos de generacion de texto y razonamiento en local.
- Integracion en pipelines de investigacion sobre cuantizacion post-entrenamiento: los formatos HINT4M/HINT8 y las tablas n-gram HINT4XL son reproducibles con TurboNAX y GPTQ.
- Despliegue con tabla n-gram opcional: descargando el repositorio `Qwen4-35B-A3B-NGRAM-HINT4XL` junto al pack se recupera la KLD de 0,0436 frente a 0,0424 con la tabla BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad frente al modelo BF16:

| Pack | Mean KLD ± SE | Same top-1 token ± SE | PPL ratio ± SE | p99 KLD | Max KLD |
|---|---:|---:|---:|---:|---:|
| HINT4M con tabla n-gram de 4 bits (actual) | 0,043615 ± 0,000948 | 91,80 ± 0,13 % | 1,001276 ± 0,000802 | 0,4925 | 8,902 |
| HINT4M con tabla n-gram BF16 (hasta 2026-12-13) | 0,042352 ± 0,000901 | 91,94 ± 0,12 % | 1,000186 ± 0,000724 | 0,4705 | 8,328 |

Medido sobre Wikitext-2 test en 36 ventanas de 8.192 tokens (294.876 posiciones) contra el BF16 en oMLX 0.8.5, en un M5 Ultra de 512 GB. La velocidad no fue medida.

## Requisitos de hardware

- VRAM/memoria estimada: 22,32 GB en disco sin la tabla n-gram; con la tabla HINT4XL aparte, 12,16 GB adicionales. La memoria en ejecucion no esta medida.
- GPU recomendadas: Apple M5-family con aceleradores neuronales (NAX); el autor midio en un M5 Ultra de 512 GB.
- Cabe en consumer GPU: no disponible; el pack esta orientado a Apple silicon via mlx-serve, no a GPU NVIDIA/AMD.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (commit `a17e8340` o posterior) y TurboNAX.
- Latencia y throughput: no medidos ("Speed: Not measured").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B MoE (A3B) | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-HINT4M (este) | 35B MoE (A3B), 4,595 bits/peso | no disponible | Apache 2.0 | Hugging Face, 81 descargas |
| Qwen4-35B-A3B-NGRAM-HINT4XL | tabla n-gram de 20,48 mil millones de valores, 12,16 GB | no disponible | Apache 2.0 | Hugging Face |

No hay datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El pack solo se ejecuta con mlx-serve y el plugin CommunityServe `qwen4_hint8` (commit `a17e8340` o posterior); no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Requiere hardware Apple M5-family para aprovechar los kernels NAX; en otras plataformas no hay soporte documentado.
- La tabla n-gram no esta incluida en este repositorio desde el 2026-12-13; sin descargar el repositorio `Qwen4-35B-A3B-NGRAM-HINT4XL` la calidad cae (KLD 0,0424 con BF16 frente a 0,0436 con la tabla de 4 bits).
- La medicion de KLD incluye rutas int8 del plugin (indexer de atencion, router), por lo que mide el pack tal como lo sirve el plugin, no los pesos aislados.
- El recuento de parametros (35B/A3B) procede del nombre del modelo y no esta verificado.
- Idiomas soportados, sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el fichero LICENSE del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram HINT4XL: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- mlx-serve: https://github.com/ddalcu/mlx-serve
