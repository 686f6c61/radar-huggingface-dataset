# Xylolabs/GLM-4.6V-Flash-tt-model

## Resumen

GLM-4.6V-Flash-tt-model es un paquete de despliegue comunitario publicado por Xylolabs que permite ejecutar el modelo zai-org/GLM-4.6V-Flash sobre hardware Tenstorrent Blackhole (una sola chip P150) mediante los componentes tensix-runner y tensix-kernels, sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. El objetivo es ofrecer una ruta de inferencia local en aceleradores Tenstorrent alejados de CUDA, con los pesos ya convertidos a un formato empaquetado de 4 bits (bfp4-mix-packed) de 9,45 GB.

El repositorio no contiene pesos nuevos: es un bundle de scripts y manifiesto (licencia Apache-2.0) que descarga los pesos cuantizados desde Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix y los sirve a traves de tt-model-manager. El modelo base es GLM-4.6V-Flash, de zai-org, de la familia GLM-4 de Z.ai; en esta integracion solo se sirve la modalidad de texto, aunque el modelo base es multimodal (imagen y audio).

Es relevante ahora porque demuestra que un modelo de la familia GLM-4 puede ejecutarse en un unico Blackhole P150 con un rendimiento medido de 130,2 ms de TTFT y 11,57 tokens/s con ISL 512 y OSL 128 a 50 W, lo que abre la evaluacion de LLMs en hardware no NVIDIA con una interfaz compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformador decoder-only, heredada de GLM-4.6V-Flash; detalles no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | 4224 tokens (limite configurado en el bundle, max_model_len) |
| Tipos de cuantizacion | bfp4-mix-packed (4 bits empaquetado, formato Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos (hereda la de zai-org/GLM-4.6V-Flash); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | bfp4-mix-packed en directorio bfp4-mix-packed/ (9,45 GB), gestionado por tt-model-manager |
| Modelo base | zai-org/GLM-4.6V-Flash |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip); medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP) |
| Stack de ejecucion | ttnn 0.83.0, tensix-runner, tensix-kernels, TT-KMD >= 2.11, SFPI 7.96.0 |
| Servidor | HTTP compatible con OpenAI (max_num_seqs = 1) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El bundle documenta la capa de ejecucion: los pesos de GLM-4.6V-Flash se han convertido a un formato bfp4 empaquetado (bfp4-mix-packed) que se carga en una chip Blackhole P150 y se ejecuta mediante kernels Tensix compilados con TT-NN 0.83.0. El proceso de cuantizacion se asocia al proyecto tensix-bfp-gptq de Xylolabs, aunque la model card no aporta detalles sobre el algoritmo, la perdida de precision ni el numero de tokens de entrenamiento o calibracion.

No hay datos sobre datos de entrenamiento, composicion del dataset, ni fases de RLHF/DPO. Tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal. El unico dato de calidad parametrica que se enlaza es el estudio de divergencia KL y precision de answer-check publicado en el repositorio de pesos Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix, cuyos valores no se reproducen en esta ficha.

## Capacidades

- Generacion de texto autoregresiva via endpoint HTTP compatible con OpenAI.
- Soporte de tool calling: la model card incluye la orden `tt-model check --tools`, que verifica el funcionamiento de llamadas a herramientas.
- Razonamiento multi-paso y agentes: heredado del modelo base GLM-4.6V-Flash, aunque sin datos de evaluacion en esta integracion.
- Generacion de codigo y matematicas: capacidad esperable del modelo base GLM-4, no verificada en la model card.
- Multilingue: el modelo base GLM-4 tiene soporte multilingue, pero esta ficha no dispone de la lista de idiomas.
- Vision y audio: el modelo base es multimodal, pero en este bundle solo se sirve texto; las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de LLMs en hardware Tenstorrent: el bundle permite lanzar GLM-4.6V-Flash en un unico Blackhole P150 con `tt-model serve` y medir TTFT, tokens/s y consumo, util para decidir si el hardware encaja en un despliegue.
- Prototipado de asistentes de texto con API OpenAI: al exponer un servidor compatible con OpenAI en el puerto 20000, se pueden conectar clientes existentes (SDK de OpenAI, LangChain) sin reescribir integraciones.
- Agentes con tool calling en entornos de laboratorio: la verificacion `tt-model check --tools` y el soporte de llamadas a funciones permiten probar flujos de agente con una sola peticion concurrente, adecuado para demostraciones y pruebas de concepto.
- Inferencia en entornos con restricciones de consumo: los 50 W medidos en perfil p150 y los 3,931 J/token lo hacen apto para despliegues en borde o en entornos donde la energia es critica.
- Generacion de texto en contextos de hasta 4224 tokens: suficiente para resumenes de documentos cortos, clasificacion, extraccion de entidades y respuestas a preguntas sobre fragmentos.
- Banco de pruebas de cuantizacion bfp4: el repositorio enlaza metricas de divergencia KL y answer-check, por lo que sirve para comparar la fidelidad de la cuantizacion de 4 bits frente al modelo original en GPU.
- Servicio interno de un solo usuario: con max_num_seqs = 1, encaja en estaciones de trabajo individuales o asistentes personales donde no se requiere concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de inferencia en hardware Tenstorrent:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 130,2 | 3.933,7 | 11,57 | 50,0 | 3,931 | 1 chip, bfp4-mix-packed (d4096: 11,58 tok/s, modo eager) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP) con ttnn 0.83.0.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 (perfil p150). Medido en QuietBox 2, que integra 4 Blackhole p300c con 180 W TDP.
- Memoria: los pesos en bfp4-mix-packed ocupan 9,45 GB; no se especifica la memoria total del P150 ni el margen libre.
- No es compatible con GPU NVIDIA o AMD: la ruta de ejecucion es TT-NN sobre Tensix, no CUDA ni ROCm.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0 (este ultimo lo instala `install.sh` en el entorno virtual del bundle si falta).
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`), con servidor HTTP compatible con OpenAI.
- Rendimiento medido: TTFT de 130,2 ms, prefill de 3.933,7 tokens/s, generacion de 11,57 tokens/s y 3,931 J/token con ISL 512 y OSL 128.
- Limitaciones de servicio: un solo request concurrente (max_num_seqs = 1) y contexto maximo de 4224 tokens.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, por lo que la latencia inicial es mayor.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos de la misma categoria en la informacion disponible. Como referencia estructural, el propio bundle frente a sus variantes:

| Modelo | Hardware | Contexto configurado | Concurrencia | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| zai-org/GLM-4.6V-Flash | no disponible (modelo base, presumiblemente GPU) | no disponible | no disponible | no disponible | MIT |
| Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix | Tenstorrent Blackhole | no disponible | no disponible | bfp4-mix-packed (9,45 GB) | MIT |
| Xylolabs/GLM-4.6V-Flash-tt-model | 1x Blackhole P150 | 4224 | 1 usuario | bfp4-mix-packed (9,45 GB) | MIT (pesos) / Apache-2.0 (scripts) |

Alternativas comparables de otros fabricantes (por ejemplo, modelos de 7-9B en GPU) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Contexto recortado: el limite de 4224 tokens es muy inferior al que suele ofrecer el modelo base; no apto para documentos largos sin troceado previo.
- Sin concurrencia: max_num_seqs = 1 implica que una segunda peticion espera; no sirve para servidores con varios usuarios simultaneos.
- Solo texto: pese a ser un modelo multimodal en origen, las entradas de imagen y audio no se enrutan por el HTTP de este bundle.
- Latencia de arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que penaliza el primer request de cada longitud.
- Riesgo de alucinacion: no se publican tasas de error ni evaluaciones de fidelidad en la model card; hay que asumir el riesgo habitual de un modelo cuantizado a 4 bits.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre el impacto de la cuantizacion bfp4.
- Idiomas: la lista de idiomas soportados no esta disponible; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Restricciones de licencia: los pesos son MIT, los scripts del bundle Apache-2.0; en reutilizacion hay que respetar ambas y las condiciones del proyecto tensix-bfp-gptq.
- Soporte de plataforma muy especifico: requiere Linux x86_64, Blackhole P150 y TT-KMD >= 2.11; no hay ruta de ejecucion en GPU.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay senales de adopcion ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
