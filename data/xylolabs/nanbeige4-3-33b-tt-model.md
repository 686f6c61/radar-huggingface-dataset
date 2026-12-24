# Xylolabs/Nanbeige4.3-33B-tt-model

## Resumen

Nanbeige4.3-33B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de lenguaje Nanbeige/Nanbeige4.3-33B, de 33.000 millones de parametros, sobre aceleradores Tenstorrent Blackhole P150 mediante el stack de software tensix-runner, tensix-kernels y ttnn 0.83.0. El repositorio no contiene pesos nuevos, sino los scripts, manifiesto e instrucciones para cargar los pesos cuantizados en formato bfp4 (4 bits de bloque flotante) desde Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix (22,09 GB) y servir el modelo con una API HTTP compatible con OpenAI.

El problema que resuelve es la portabilidad de un modelo de 33B a hardware de inferencia no-GPU: Blackhole P150/P300 frente a soluciones basadas en CUDA, con soporte oficial del gestor tt-model-manager de Tenstorrent. Resulta relevante porque demuestra la viabilidad de modelos de mas de 30B en un unico chip con 4 bits de cuantizacion, con cifras medidas de throughput de 22,62 tokens/s (1 chip), 37,48 tokens/s (2 chips) y 46,19 tokens/s (4 chips) sobre un QuietBox 2 (4x Blackhole p300c, 180 W TDP).

Arquitectura subyacente: no disponible en la model card del bundle; se hereda del modelo base Nanbeige/Nanbeige4.3-33B. Longitud de contexto de servicio declarada: 4.224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Nanbeige4.3-33B) |
| Parametros totales | 33.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp4-packed (formato Blackhole, 22,09 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts del bundle y pesos del modelo base) |
| Formato de pesos | bfp4-packed (los pesos se descargan del repo Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix, commit d82e6179e1fb) |

## Arquitectura y entrenamiento

La model card de este repositorio corresponde a un bundle de despliegue: no detalla la arquitectura ni el entrenamiento del modelo, que se documentan en la ficha del modelo base Nanbeige/Nanbeige4.3-33B. La informacion disponible indica unicamente que el modelo se ejecuta con los kernels de Xylolabs (tensix-runner y tensix-kernels, con commits fijados en install.sh) sobre ttnn 0.83.0 y que los pesos se almacenan en bfp4-packed, una cuantizacion de 4 bits en bloque adaptada a la arquitectura Tensix de Blackhole.

Como rasgo tecnico del paquete, destaca que el primer arranque compila kernels TT-NN para cada longitud de prompt en el directorio .tt-cache, lo que implica un coste de compilacion inicial pero elimina ese overhead en inferencias posteriores con la misma longitud de prompt. El servidor HTTP expone una API compatible con OpenAI y soporta comprobacion de tool calling mediante el comando tt-model check --tools.

## Capacidades

- Generacion de texto auto-regresiva con ventana de contexto de hasta 4.224 tokens.
- Servicio mediante API HTTP compatible con OpenAI, lo que facilita reutilizar clientes y frameworks existentes.
- Soporte de tool calling (verificado con tt-model check --tools).
- Cuantizacion bfp4 a 4 bits, que reduce el peso a 22,09 GB y permite ejecutar el modelo en uno o varios chips Blackhole.
- Escalado horizontal entre 1, 2 y 4 chips (perfiles p150, p300 y p300x2) con aumento medido de throughput.
- Compatibilidad con Tenstorrent tt-model-manager, que cubre descarga, servicio, comprobacion y parada del modelo.
- Idiomas, razonamiento avanzado, codigo, matematicas, vision u otras capacidades: no disponibles en la informacion de este bundle (habran de consultarse en el modelo base).

## Casos de uso

- Inferencia local en centros de datos con Blackhole: despliegue de un modelo de 33B en un unico chip P150 con cuantizacion bfp4, util cuando no haya GPUs CUDA disponibles y se quiera evitar el coste energetico de una solucion GPU equivalente (91,1 W medidos en p150).
- Prototipos de aplicaciones de chat: el servidor HTTP compatible con OpenAI permite conectar directamente clientes tipo chat-completions sin adaptar codigo, con un max_model_len de 4.224 tokens para prompts y respuestas.
- Evaluacion de hardware Tenstorrent: el repositorio incluye perfiles medidos (p150, p300, p300x2) que sirven para dimensionar una instalacion concreta en funcion de los requisitos de TTFT y throughput (por ejemplo, 719 ms de TTFT en p150 frente a 217,6 ms en p300x2 con ISL 512).
- Integracion en pipelines con tool calling: el soporte de funciones verificable con tt-model check --tools permite exponer herramientas a un agente sencillo, siempre que se acepte un servidor de una sola peticion en cola.
- Entornos de investigacion con hardware heterogeneo: usar Blackhole junto a GPUs para comparar precision (KL divergence y answer-check documentados en el repo de pesos) y throughput del mismo modelo cuantizado a 4 bits frente a bf16/fp16.
- Pruebas de compatibilidad y cuadros de mando internos: al basarse en tt-model-manager, se puede automatizar pull, serve y check dentro de scripts de validacion de un cluster de chips Tenstorrent.
- Educacion y demostraciones de cuantizacion bfp4: el bundle y su manifiesto (Apache-2.0) son material reutilizable para explicar como se empaquetan pesos de 4 bits para una arquitectura distinta a la GPU.

## Benchmarks y rendimiento

Datos de rendimiento medidos sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), ISL 512, OSL 128, 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | d4096 tg (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 719,3 | 711,8 | 22,62 | 91,1 | 3,976 | 21,18 |
| p300 | 2 | 729,1 | 702,2 | 37,48 | 167,5 | 4,350 | 34,59 |
| p300x2 | 4 | 217,6 | 2,353,2 | 46,19 | 281,1 | 5,913 | 42,49 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card remite al repositorio Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix para los datos de KL divergence y answer-check accuracy.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole P150 (perfil minimo, 1 chip) o configuraciones P300/P300x2 (2 y 4 chips). En el ejemplo de QuietBox 2 se usan 4x Blackhole p300c con 180 W TDP.
- Memoria: los pesos bfp4 ocupan 22,09 GB; el chip debe poder alojar ese peso mas el estado de ejecucion y el cache de kernels TT-NN.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager instalado.
- Software: ttnn 0.83.0, SFPI 7.96.0 (provisionado por install.sh en el entorno virtual del bundle), tensix-runner y tensix-kernels con commits fijados.
- No se ha documentado el despliegue en GPUs NVIDIA/AMD ni en llama.cpp, Ollama, vLLM en CUDA o TGI; el repositorio esta etiquetado con vllm pero solo como referencia del ecosistema, sin instrucciones de uso en GPU.
- Latencia y throughput: TTFT de 719,3 ms (1 chip), 729,1 ms (2 chips) y 217,6 ms (4 chips) con ISL 512; tg de 22,62, 37,48 y 46,19 tok/s respectivamente.
- Concurrencia: servidor de una sola peticion (max_num_seqs = 1), por lo que no es adecuado para cargas concurrentes.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo comparte categoria (decoders de ~33B en cuantizacion de 4 bits) con otros modelos abiertos de tamano similar, pero no hay datos de benchmarks que permitan comparar rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-33B (base) | 33B | no disponible | apache-2.0 | Hugging Face |
| Nanbeige4.3-33B-tt-model (este) | 33B (bfp4) | 4.224 tokens en servicio | apache-2.0 | Hugging Face, Tenstorrent Blackhole |
| Alternativas de ~30B en 4 bits | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Servidor OpenAI HTTP de una sola peticion (max_num_seqs = 1): no soporta batching concurrente y la latencia se degrada en cola.
- Ventana de contexto limitada a 4.224 tokens en la configuracion del servidor, muy por debajo de modelos modernos de 32K o 128K.
- El primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache; conviene precalentar con las longitudes esperadas antes de medir latencias de produccion.
- La calidad del modelo depende del modelo base Nanbeige4.3-33B; la cuantizacion bfp4 introduce perdida de precision que debe validarse (ver KL divergence y answer-check en el repo de pesos).
- Idiomas soportados, sesgos y riesgos de alucinacion: no disponibles en la informacion de este bundle; deben consultarse en el modelo base.
- Restricciones de licencia: pesos y scripts bajo Apache-2.0, sin clausulas de uso comercial restrictivas conocidas; no obstante, el proyecto es de comunidad y no esta afiliado ni respaldado por Tenstorrent Inc., cuyas marcas registradas (Tenstorrent, Tensix, Blackhole, Wormhole) no deben usarse de forma sugestiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha: es un proyecto reciente (creado el 20 de diciembre de 2026) sin validacion externa amplia.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-tt-model
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (repo de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
