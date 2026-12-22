# Xylolabs/KV1-1.2B-tt-model

## Resumen

KV1-1.2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje klein-ml/KV1-1.2B (1.200 millones de parametros) sobre un chip Tenstorrent Blackhole P150, un acelerador de IA no-GPU. No es un modelo nuevo: es un export empaquetado con scripts, manifiesto y pesos en formato bfp8 (2,35 GB) pensado para el stack de Tenstorrent (ttnn 0.83.0, tensix-runner, tensix-kernels y tt-model-manager), con servidor HTTP compatible con la API de OpenAI.

El interes practico es la portabilidad: permite servir un modelo transformer de 1,2B en hardware alternativo a NVIDIA, con una ventana de contexto efectiva limitada a 4.224 tokens y un unico slot de inferencia (max_num_seqs = 1). La etiqueta "lfm2" en los tags sugiere que el modelo base pertenece a la familia LFM2 de Liquid AI, aunque la model card no detalla la arquitectura interna.

El proyecto es comunitario e independiente de Tenstorrent Inc. La licencia del bundle es Apache-2.0, mientras que los pesos heredan la licencia lfm1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta "lfm2" en los tags; detalle interno no disponible) |
| Parametros totales | 1.200 millones (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8 (Block Floating Point 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp8 (2,35 GB), cargados desde Xylolabs/KV1-1.2B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; se limita a indicar que es un export de klein-ml/KV1-1.2B para Tenstorrent Blackhole. Los tags incluyen "lfm2", lo que apunta a la familia LFM2, pero no se proporcionan detalles sobre numero de capas, atencion, datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO.

La innovacion tecnica relevante de este export es la cuantizacion bfp8 (block floating point de 8 bits) aplicada a los pesos para ejecutarlos en los nucleos Tensix del chip Blackhole P150, junto con el stack tensix-runner/tensix-kernels y la integracion con tt-model-manager. Un detalle importante: aunque KV1 tiene una cache KV entrenada de 2 bits, en este export esa caracteristica esta desactivada (kv1_enabled: false) y la cache almacena claves y valores en BF16.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Servidor HTTP compatible con OpenAI, lo que facilita integrarse con clientes y SDKs existentes.
- Soporte de tool calling: la model card incluye un comando de verificacion `tt-model check --tools`.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Prototipado en hardware Tenstorrent: desarrolladores que quieran evaluar el chip Blackhole P150 con un modelo de 1,2B sin depender de GPUs NVIDIA, usando `tt-model pull` y `tt-model serve`.
- Pruebas de integracion con API OpenAI: el servidor expone un endpoint compatible, por lo que se puede conectar a clientes existentes (LangChain, SDK de OpenAI) para validar flujos de inferencia en hardware alternativo.
- Asistentes de texto ligeros en entornos de un solo usuario: con max_num_seqs = 1, encaja en escenarios de demo, laboratorio o estacion de trabajo individual donde no se requiere concurrencia.
- Evaluacion de cuantizacion bfp8: util para investigar el impacto de bfp8 frente a BF16 en tareas de generacion con modelos de ~1,2B.
- Validacion de tool calling en pipelines agenticos simples: el comando `tt-model check --tools` permite comprobar el soporte de funciones antes de integrarlo en un agente.
- Benchmarking de latencia en Blackhole: el paquete sirve como referencia reproducible para medir tiempos de arranque (8 minutos la primera vez compilando kernels, 33 segundos las siguientes) y throughput en un chip P150.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Xylolabs/KV1-1.2B-Tenstorrent-Tensix para mediciones de rendimiento y precision, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole P150 (1 chip), Linux x86_64, TT-KMD >= 2.11.
- VRAM: no aplica GPU; los pesos bfp8 ocupan 2,35 GB en el chip.
- GPU recomendadas: no aplica (el export esta orientado a Tenstorrent, no a CUDA).
- Cabe en GPU consumer: no es el objetivo de este paquete; para GPU habria que usar el modelo base klein-ml/KV1-1.2B en otro formato.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`), con ttnn 0.83.0, tensix-runner y tensix-kernels. El tag "vllm" aparece en el repositorio, pero la model card describe el servidor HTTP de tt-model.
- Latencia y throughput: no disponibles en cifras; se menciona que el primer arranque tarda 8 minutos (compilacion de kernels TT-NN en 4 nucleos de Ryzen 9 9950X) y el segundo 33 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-tt-model | 1,2B | 4.224 | Blackhole P150 | lfm1.0 (pesos) / Apache-2.0 (bundle) | HF, 0 descargas |
| klein-ml/KV1-1.2B (base) | 1,2B | no disponible | GPU estandar | lfm1.0 | HF |
| Xylolabs/KV1-1.2B-Tenstorrent-Tensix | 1,2B | no disponible | Blackhole P150 | lfm1.0 | HF (pesos bfp8) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (max_num_seqs = 1): no apto para cargas concurrentes en produccion.
- Contexto limitado a 4.224 tokens.
- La cache KV entrenada de 2 bits del modelo KV1 esta desactivada en este export; se usa BF16, lo que aumenta el consumo de memoria frente al diseno original.
- Primer arranque lento (8 minutos) por compilacion de kernels TT-NN.
- Dependencia de hardware muy especifico (Blackhole P150, TT-KMD >= 2.11, ttnn 0.83.0) y de commits fijados en install.sh.
- Licencia lfm1.0 para los pesos: hay que revisar sus terminos antes de uso comercial.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sin datos publicados de benchmarks ni de idiomas soportados en este repositorio.
- Riesgo de alucinacion propio de un modelo de 1,2B; no se documentan mitigaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-tt-model
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Pesos bfp8: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix/blob/34cdd8f41fd3448fb95507fe8fe36d18bfccded4/LICENSE
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
