# Xylolabs/Surogate3.7-35B-A3B-tt-model

## Resumen

Surogate3.7-35B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base `surogate/Surogate3.7-35B-A3B` sobre hardware Tenstorrent Blackhole, en concreto sobre un chip P150 o configuraciones multi-chip p300/p300x2 dentro de QuietBox 2. No es un modelo entrenado desde cero: es un artefacto de portabilidad que combina scripts, manifiesto y pesos cuantizados en formato bfp4-packed (21,66 GB) para el runtime `tensix-runner` y los kernels `tensix-kernels` sobre `ttnn==0.83.0`.

El modelo subyacente es un Mixture-of-Experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador. La relevancia de esta ficha radica en que demuestra inferencia MoE de gran tamano fuera de GPUs NVIDIA/AMD, con un servidor HTTP compatible con la API de OpenAI y metricas de rendimiento publicadas por el autor.

El paquete esta pensado para desarrolladores que trabajan con aceleradores Tenstorrent y necesitan un punto de partida reproducible: un comando `tt-model pull` y otro `tt-model serve` levantan el endpoint. La licencia es Apache-2.0 tanto para los scripts como para los pesos heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tags `moe`; detalles de capas no disponibles |
| Parametros totales | 35B (segun identificador `35B-A3B`) |
| Parametros activos | ~3B (segun identificador `A3B`) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor incluido) |
| Tipos de cuantizacion | bfp4-packed (formato propio para Tensix); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (21,66 GB), cargados desde `Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix` |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips) |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, `tt-model-manager` |
| Servidor | HTTP compatible con OpenAI, `max_num_seqs = 1` |

## Arquitectura y entrenamiento

El modelo base `surogate/Surogate3.7-35B-A3B` emplea una arquitectura Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La model card del paquete `tt-model` no documenta el numero de capas, dimension de atencion, numero de expertos, funcion de enrutamiento ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Tampoco se detalla si usa atencion estandar, atencion lineal o alguna variante hibrida.

La innovacion tecnica de este artefacto no reside en el entrenamiento sino en el port: los pesos se empaquetan en bfp4-packed, un formato de 4 bits con bloque compartido disenado para las unidades Tensix de Blackhole, y se ejecutan mediante kernels TT-NN compilados por longitud de prompt. La carga se realiza desde el repositorio `Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix` en la revision `3a7d3cd56da0`. El primer arranque empaqueta caches MoE locales y compila kernels por longitud de prompt, lo que anade latencia inicial.

## Capacidades

- Generacion de texto autoregresiva en modo chat o completado, con etiquetas think segun el modelo base (no verificable en la informacion disponible).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 35B-A3B de la familia Surogate, aunque la model card del paquete no las detalla.
- Soporte de tool calling: el script de verificacion `tt-model check --tools` confirma que el servidor expone el endpoint de herramientas compatible con OpenAI.
- Despliegue como servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo con clientes y orquestadores existentes.
- Ejecucion en hardware Tenstorrent Blackhole con cuantizacion bfp4, sin dependencia de CUDA.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el pipeline declarado es `text-generation`.

## Casos de uso

- Inferencia on-premise sobre aceleradores Tenstorrent: equipos con QuietBox 2 o tarjetas Blackhole P150 pueden servir el modelo con `tt-model serve` y exponer un endpoint OpenAI sin GPU NVIDIA, util en entornos con restricciones de suministro o requisitos de eficiencia energetica.
- Sustitucion de backends en aplicaciones existentes: al ser compatible con la API de OpenAI, cualquier cliente que apunte a `http://localhost:20000/v1` puede redirigirse al servidor Tenstorrent sin cambios de codigo, siempre que respete el limite de una peticion simultanea.
- Pruebas de concepto de cuantizacion bfp4 en MoE: investigadores que evaluan el impacto de 4 bits con bloque compartido sobre calidad pueden usar el paquete junto con los datos de divergencia KL y exactitud publicados en el repositorio de pesos.
- Generacion de codigo asistida en entornos con un solo usuario: con 67-95 tokens/s de generacion y 4.224 tokens de contexto, es viable para autocompletado y explicacion de fragmentos en una estacion de trabajo individual.
- Evaluacion de rendimiento y eficiencia energetica: las metricas de vatios (60,6 W en p150, 102,9 W en p300, 187,1 W en p300x2) y J/token permiten comparar el coste energetico frente a GPUs en cargas de un solo flujo.
- Prototipado de agentes con tool calling: el soporte de herramientas del servidor permite construir flujos multi-paso simples (una llamada a herramienta por turno) en entornos de desarrollo, aunque el limite de una peticion concurrente restringe escenarios de produccion con varios usuarios.
- Banco de pruebas para portar modelos MoE a Tensix: el manifiesto y los scripts de `tt-model-manager` sirven de plantilla para portar otros MoE de la familia Surogate o de terceros a Blackhole.

## Benchmarks y rendimiento

La model card publica metricas de inferencia (no de calidad) medidas en QuietBox 2 con 4 chips Blackhole p300c, TDP 180 W y `ttnn==0.83.0`:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 265,1 | 1.931,6 | 67,18 | 60,6 | 0,759 | 1 chip bfp4-packed (d4096: 66,80) |
| p300 | 512 | 128 | 1 | 208,1 | 2.460,8 | 86,60 | 102,9 | 1,073 | 2 chips bfp4-packed (d4096: 85,11) |
| p300x2 | 512 | 128 | 1 | 179,8 | 2.847,5 | 95,21 | 187,1 | 1,742 | 4 chips bfp4-packed (d4096: 93,24) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card remite al repositorio `Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix` para divergencia KL y exactitud de respuestas, datos no incluidos aqui.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo se ejecuta en memoria de los chips Tenstorrent Blackhole. Los pesos ocupan 21,66 GB en bfp4-packed y se distribuyen entre el numero de chips del perfil elegido (1, 2 o 4).
- Hardware minimo: un chip Blackhole P150 con Linux x86_64, TT-KMD >= 2.11 y `tt-model-manager` instalado.
- Configuraciones soportadas: p150 (1 chip), p300 (2 chips), p300x2 (4 chips). QuietBox 2 con 4x p300c es la plataforma de referencia.
- No cabe en GPU consumer: el runtime es especifico de Tenstorrent (`ttnn`, `tensix-kernels`); no se documenta soporte para CUDA, ROCm ni llama.cpp.
- Despliegue: `tt-model pull` y `tt-model serve` como servidor HTTP compatible con OpenAI; la referencia a `vllm` en los tags no se desarrolla en la model card.
- Latencia y throughput: TTFT de 179,8-265,1 ms y generacion de 67,18-95,21 tokens/s segun perfil, con una sola peticion concurrente.
- Primer arranque: empaqueta caches MoE locales y compila kernels TT-NN por longitud de prompt, lo que incrementa la latencia inicial. El instalador aprovisiona SFPI 7.96.0 en el entorno virtual si es necesario.

## Comparativa con modelos similares

No se dispone de datos de calidad comparables publicados en la informacion proporcionada. La tabla siguiente recoge unicamente los atributos verificables frente a alternativas de la misma categoria (MoE de ~35B totales / ~3B activos) cuando existen datos en el contexto:

| Modelo | Parametros | Contexto | Hardware | Licencia | Datos de calidad |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B-tt-model | 35B totales / ~3B activos | 4.224 tokens | Tenstorrent Blackhole | Apache-2.0 | no disponibles |
| Surogate3.7-35B-A3B (base) | 35B totales / ~3B activos | no disponible | GPU convencional | Apache-2.0 | no disponibles |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con modelos como Qwen3-30B-A3B o Mixtral no puede elaborarse con la informacion disponible; se indica explicitamente como no disponible para no introducir datos no verificados.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`): no apto para cargas concurrentes sin un balanceador que serialice las peticiones.
- Contexto limitado a 4.224 tokens (`max_model_len`), insuficiente para documentos largos o conversaciones extensas.
- Primer arranque lento por empaquetado de caches MoE y compilacion de kernels TT-NN por longitud de prompt.
- Dependencia de versiones concretas: `ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0 y revisiones fijadas de `tensix-runner` y `tensix-kernels`; actualizaciones de cualquiera de ellas pueden romper la compatibilidad.
- Requiere Linux x86_64 y hardware Tenstorrent; no hay soporte documentado para otros sistemas operativos ni aceleradores.
- Cuantizacion bfp4: la perdida de calidad frente a los pesos originales no se cuantifica en la model card, solo se remite a datos externos de divergencia KL.
- Idiomas soportados no declarados; no se puede asumir un rendimiento multilingue homogeneo.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; aplican los del modelo base Surogate3.7-35B-A3B.
- Licencia Apache-2.0 en scripts y pesos, sin restricciones comerciales conocidas, pero la model card aclara que el proyecto es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Paquete tt-model en Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-tt-model
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Pesos cuantizados bfp4-packed: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
