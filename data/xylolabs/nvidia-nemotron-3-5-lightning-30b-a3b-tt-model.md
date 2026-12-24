# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer de tipo Mixture of Experts (MoE) de 30.000 millones de parametros totales y 3.000 millones activos, sobre aceleradores Tenstorrent Blackhole (un chip P150 o configuraciones de varios chips P300). El bundle combina scripts de compilacion, manifiestos y pesos ya empaquetados en formato bfp4 (19,55 GB) alojados en el repositorio hermano Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix.

El problema que resuelve es la brecha de software entre el ecosistema NVIDIA y el hardware de Tenstorrent: proporciona un servidor HTTP compatible con OpenAI, gestionado mediante tt-model, que carga los pesos cuantizados desde una cache local y ejecuta los kernels TT-NN sobre ttnn 0.83.0. Es relevante porque demuestra inferencia de un MoE de 30B en hardware no-NVIDIA con un consumo de 67,4 W en el perfil de un chip y 199,9 W en configuracion de cuatro chips, lo que abre alternativas de coste y consumo frente a GPUs convencionales.

El repositorio no contiene pesos ni informacion adicional del modelo original: todo lo relativo a arquitectura, datos de entrenamiento, benchmarks de razonamiento o idiomas debe consultarse en la model card de NVIDIA. La informacion disponible aqui es exclusivamente de despliegue y rendimiento en Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura del modelo base; detalles de capas no disponibles |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 4.224 tokens como max_model_len en el servidor incluido; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp4 (empaquetado en bfp4-packed/, 19,55 GB) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (pesos); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | Pesos bfp4 empaquetados en el repositorio Tenstorrent-Tensix; el modelo base se distribuye en BF16 (safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: 30.000 millones de parametros totales con 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. Esta ficha no dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas, la dimension oculta ni los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO o destilacion), ya que la model card de Xylolabs no los detalla y remite al modelo base de NVIDIA.

La aportacion tecnica del bundle es de infraestructura, no de arquitectura del modelo: los pesos se convierten a bfp4 y se organizan en una cache local de MoE, y se compilan kernels TT-NN especificos para cada longitud de prompt mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0. El servidor expone una API compatible con OpenAI y soporta tool calling (verificable con tt-model check --tools). La primera ejecucion empaqueta las caches locales de MoE y compila los kernels, lo que incrementa el tiempo de arranque inicial.

## Capacidades

- Generacion de texto autoregresiva en un servidor HTTP compatible con OpenAI.
- Soporte de tool calling / function calling, comprobable mediante el comando tt-model check --tools.
- Razonamiento en modo multi-paso y uso como agente: capacidades declaradas por el pipeline text-generation del modelo base, no verificadas en esta ficha.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Capacidad de codigo, matematicas o vision: no disponible en la informacion proporcionada.
- Capacidad de thinking mode o etiquetas think: no disponible.

## Casos de uso

- Inferencia en entornos con hardware Tenstorrent: despliegue de un MoE de 30B sobre un unico chip Blackhole P150 con 67,4 W de consumo, adecuado para laboratorios que ya disponen de aceleradores Tenstorrent y quieren evitar GPUs NVIDIA.
- Evaluacion comparativa de hardware: medir throughput (91 a 130 tokens/s) y latencia TTFT (478 a 599 ms) en distintos perfiles (P150, P300, P300x2) para decidir la configuracion minima viable de un servicio.
- Servicio de generacion de texto de baja concurrencia: el servidor limita max_num_seqs a 1, por lo que encaja en prototipos, pruebas internas o aplicaciones de un unico usuario, no en produccion con trafico elevado.
- Agentes con herramientas en entornos controlados: el soporte de tool calling permite integrar el modelo en flujos de automatizacion sencillos con un contexto de 4.224 tokens, suficiente para tareas acotadas de extraccion o clasificacion.
- Investigacion en cuantizacion bfp4: el repositorio hermano publica divergencia KL y precision de answer-check, lo que permite estudiar el efecto de bfp4 frente a BF16 en un MoE real.
- Demostraciones de soberania tecnologica o edge computing: ejecutar un modelo de 30B en un dispositivo de ~67 W abre escenarios de despliegue en local con restricciones de consumo energetico.

## Benchmarks y rendimiento

La model card no reporta benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K). Si publica mediciones de rendimiento de inferencia en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512 y OSL 128:

| Perfil | Chips | Usuarios | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Consumo (W) | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 1 | 598,9 | 854,9 | 91,09 | 67,4 | 0,690 |
| p300 | 2 | 1 | 500,8 | 1.022,4 | 110,59 | 113,5 | 0,977 |
| p300x2 | 4 | 1 | 477,9 | 1.071,3 | 130,11 | 199,9 | 1,388 |

La model card indica ademas valores de d4096 (contexto mayor): 89,80 tok/s en p150, 110,94 en p300 y 128,05 en p300x2. Para divergencia KL y precision de answer-check se remite al repositorio Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent Blackhole, al menos un chip P150; configuraciones P300 (2 chips) y P300x2 (4 chips) para mayor rendimiento.
- Memoria: los pesos bfp4 ocupan 19,55 GB, mas la cache local de MoE y los kernels compilados; no se especifica el requisito exacto de memoria por chip.
- Entorno de sistema: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0 (provisionado por install.sh en el entorno virtual del bundle).
- No es compatible con GPU consumer NVIDIA ni AMD: el bundle esta ligado a TT-NN y tensix-kernels.
- Despliegue: tt-model (pull, serve, check, stop) sobre el puerto 20000 con API compatible con OpenAI; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: 91,09 tok/s y 598,9 ms de TTFT en un chip P150; hasta 130,11 tok/s y 477,9 ms con cuatro chips, con concurrencia de un solo usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B (base, BF16) | 30B totales / 3B activos | No disponible | No disponible | openmdw-1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | No disponible | Divergencia KL y answer-check publicadas en el repo hermano | openmdw-1.1 | Hugging Face (pesos bfp4, 19,55 GB) |
| Este bundle (tt-model) | 30B totales / 3B activos | 4.224 en servidor incluido | No disponible | openmdw-1.1 + Apache-2.0 scripts | Hugging Face; ejecucion solo en Tenstorrent Blackhole |

No se dispone de datos para comparar con otros MoE de 30B (por ejemplo, familias Qwen o Mixtral) en el contexto de esta informacion; cualquier comparativa de calidad deberia hacerse contra la model card de NVIDIA.

## Limitaciones y advertencias

- Servidor de un solo request simultaneo (max_num_seqs = 1): no apto para produccion con concurrencia real.
- Contexto efectivo limitado a 4.224 tokens por max_model_len, muy inferior al contexto nativo que pueda soportar el modelo base.
- Arranque lento en la primera ejecucion por empaquetado de caches locales de MoE y compilacion de kernels TT-NN por longitud de prompt.
- Dependencia estricta de versiones concretas (ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0, commits fijados de tensix-runner y tensix-kernels): cualquier actualizacion puede romper la ejecucion.
- La cuantizacion bfp4 introduce perdida de precision frente a BF16; aunque el repositorio hermano reporta metricas, el impacto en tareas de razonamiento, codigo o agentes no esta cuantificado aqui.
- Riesgo de alucinacion: inherente al modelo base y no evaluado en esta ficha; no hay datos de benchmarks de calidad que lo documenten.
- Sesgos: no disponibles; la model card no analiza sesgos ni recomienda mitigaciones.
- Idiomas: no disponibles; no se puede asegurar correcto funcionamiento en castellano ni en otros idiomas.
- Licencia de los pesos: openmdw-1.1, cualquier uso comercial debe revisar los terminos de dicha licencia; los scripts y el manifiesto son Apache-2.0, con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model
- Pesos bfp4 empaquetados: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (imagenes y assets del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
