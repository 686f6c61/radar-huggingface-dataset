# OpensourceWTF/Qwen4-35B-A3B-HINT4

## Resumen

Qwen4-35B-A3B-HINT4 es un pack cuantizado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. La cuantizacion la publica OpensourceWTF mediante TurboNAX, su biblioteca de kernels int8 para GPU y herramientas de cuantizacion. El pack combina dos formatos propios: HINT4L (4 bits con tabla de consulta) para los expertos enrutados del MoE y HINT8 (8 bits con rotacion de Hadamard) para el tronco y la cabeza MTP.

El modelo resuelve el problema del despliegue de un MoE de gran tamano en hardware Apple silicon: reduce el peso en disco a 22,82 GB (sin la tabla n-gram) con 4,375 bits por peso en los expertos y 4,709 bits por peso sobre todas las lineas cuantizadas. Se sirve mediante el plugin `qwen4_hint8` de CommunityServe sobre mlx-serve, que ejecuta los productos int8 en los aceleradores neuronales (NAX) de los chips Apple M5.

Su relevancia actual radica en que mantiene una fidelidad alta frente al modelo BF16: divergencia KL media de 0,0402 y el mismo token mas probable en el 92,15 % de las posiciones, con 20.143,6 tok/s de prefill y 232,55 tok/s de decodificacion a 16K en modo greedy. La tabla n-gram de 20,48 mil millones de valores se distribuye en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con tronco transformer, cabeza MTP y embedding por capa con tabla n-gram |
| Parametros totales | 35B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | A3B (segun el nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4L (4 bits con tabla de consulta, grupos de 16), HINT8 (int8 con rotacion de Hadamard, bloques de 256), GPTQ para la seleccion de codigos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 22,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con parametros totales de 35B y activos de 3B segun su denominacion. El pack cuantizado aplica HINT8 al tronco y a toda la cabeza MTP, y HINT4L a los expertos enrutados. HINT8 multiplica cada bloque de 256 pesos por una matriz de Hadamard con signo de 256 puntos, almacena un codigo int8 por peso y una escala f32 por bloque (`s = max(a / 127, 1e-20)`); los kernels aplican la misma rotacion a las activaciones de entrada, de modo que el producto coincide con el de pesos sin rotar. HINT4L usa la misma rotacion y una escala f32 por bloque de 256 pesos, pero el cuantizador ajusta las escalas a los pesos en lugar de aplicar la regla de HINT8; almacena un codigo de 4 bits por peso y un selector de 4 bits por grupo de 16 pesos que elige una de las 16 filas de una tabla int8 fija incluida en los kernels TurboNAX.

Los codigos GPTQ se seleccionaron a partir de las matrices de Hessian del modelo BF16 sobre texto de RedPajama. El pack no incluye la tabla n-gram del embedding por capa (20,48 mil millones de valores), que ocupa 12,16 GB en formato HINT4XL y se publica en un repositorio aparte. La evaluacion de calidad se realizo sobre el conjunto de test de Wikitext-2 en 36 ventanas de 8.192 tokens (294.876 posiciones puntuadas) comparando contra la version BF16 en oMLX 0.8.5.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen4-35B-A3B.
- Razonamiento y codigo: capacidades heredadas del modelo base, no detalladas en la informacion disponible.
- Cabeza MTP (multi-token prediction) cuantizada a HINT8, util para decodificacion especulativa.
- Embedding por capa con tabla n-gram de 20,48 mil millones de valores (repositorio separado), que actua como memoria de asociaciones de n-gramas.
- Soporte de agentes y tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking o vision: no disponible.

## Casos de uso

- Inferencia local en Apple silicon: el pack esta disenado para mlx-serve con el plugin `qwen4_hint8` y ejecuta los productos int8 en los aceleradores neuronales de los chips Apple M5, lo que permite servir un MoE de 35B en un portatil o estacion de trabajo Mac sin GPU dedicada.
- Decodificacion especulativa: la cabeza MTP cuantizada a HINT8 permite generar varios tokens candidatos por paso y validarlos, reduciendo la latencia en escenarios interactivos donde la decodificacion a 232,55 tok/s es el cuello de botella.
- Servicio de chat con contexto largo: con 16K tokens evaluados en los benchmarks y 20.143,6 tok/s de prefill, el modelo es adecuado para conversaciones multi-turno con documentos extensos en entornos de desarrollo local.
- Prototipado de pipelines de agentes: al ser un MoE con 3B parametros activos, el coste por token es bajo, lo que facilita iterar sobre bucles de razonamiento multi-paso antes de desplegar en produccion.
- Evaluacion de cuantizacion en investigacion: el pack incluye `hint4l_report.json` y el bloque `hint4l_quant` de `config.json`, utiles para reproducir las metricas de KLD y comparar formatos HINT4L frente a HINT8 o BF16.
- Distribucion de modelos grandes en entornos con almacenamiento limitado: 22,82 GB en disco frente a los 40,96 GB de la tabla BF16 original, lo que reduce el coste de descarga y almacenamiento en equipos de desarrollo.
- Uso como base para fine-tuning o evaluacion comparativa: al mantener una divergencia KL media de 0,0402 frente al BF16, sirve como referencia cuantizada en estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

| Metrica | HINT4L con tabla n-gram de 4 bits | HINT4L con tabla BF16 (hasta 2026-12-13) |
|---|---:|---:|
| KLD media ± SE | 0,040220 ± 0,000880 | 0,039183 ± 0,000824 |
| Mismo token top-1 ± SE | 92,15 ± 0,12 % | 92,21 ± 0,12 % |
| Ratio de perplejidad ± SE | 1,000668 ± 0,000664 | 1,000051 ± 0,000710 |
| KLD p99 | 0,4427 | 0,4358 |
| KLD max | 9,697 | 8,693 |

| Metrica de velocidad | Valor |
|---|---:|
| Prefill (16K, greedy) | 20.143,6 tok/s |
| Decodificacion (16K, greedy) | 232,55 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 22,82 GB para los pesos del pack, mas 12,16 GB si se carga la tabla n-gram HINT4XL (total aproximado de 35 GB).
- GPU recomendadas: chips Apple M5 con aceleradores neuronales (NAX), requisito del plugin `qwen4_hint8` para ejecutar los productos int8 en GPU.
- No cabe en GPU consumer NVIDIA con 24 GB si se carga la tabla n-gram; sin ella, el pack de 22,82 GB queda al limite de una RTX 4090, aunque el plugin de servicio es especifico de Apple silicon.
- Opciones de despliegue: mlx-serve con el plugin `qwen4_hint8` de CommunityServe (commit `a17e8340` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20.143,6 tok/s de prefill y 232,55 tok/s de decodificacion a 16K en modo greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-HINT4 (este pack) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, 285 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NGRAM-HINT4XL | tabla n-gram de 20,48 mil millones de valores | no disponible | Apache 2.0 | Hugging Face, repo separado |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El plugin `qwen4_hint8` debe compilarse desde CommunityServe main en el commit `a17e8340` o posterior; versiones anteriores no leen el formato de fila HINT4XL de la tabla n-gram.
- El pack no incluye la tabla n-gram; sin descargar `Qwen4-35B-A3B-NGRAM-HINT4XL` y colocarla junto al pack, el modelo pierde el embedding n-gram y la calidad medida no se reproduce.
- Las metricas de KLD se midieron con los ajustes internos del plugin, que incluyen rutas int8 en tiempo de ejecucion (indexador de atencion, router); no miden los pesos aislados.
- La KLD maxima alcanza 9,697 en algunas posiciones, lo que indica divergencias localizadas frente al BF16.
- El recuento de parametros no esta verificado y no debe inferirse de el el tamano de pesos ni la VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales; consultar el LICENSE del repositorio base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles; no asumir cobertura multilingue ni ventanas superiores a las 16K evaluadas.

## Enlaces

- Hugging Face del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de la tabla n-gram: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4XL
- mlx-serve: https://github.com/ddalcu/mlx-serve
