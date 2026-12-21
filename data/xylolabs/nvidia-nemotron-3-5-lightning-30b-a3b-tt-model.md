# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model

## Resumen

Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model es un paquete de despliegue, no un modelo nuevo: empaqueta los pesos cuantizados en `bfp4-packed` del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 para ejecutarlo sobre hardware Tenstorrent Blackhole (un chip P150, o configuraciones p300/p300x2) mediante los proyectos tensix-runner y tensix-kernels sobre `ttnn==0.83.0`. Expone un servidor HTTP compatible con la API de OpenAI.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 30B parámetros totales y 3B activos por token (según el nombre del checkpoint), lo que permite un coste de inferencia propio de un modelo de 3B manteniendo la capacidad de uno de 30B. La relevancia de esta ficha radica en que documenta una alternativa de inferencia sobre aceleradores Tenstorrent, fuera del ecosistema NVIDIA CUDA, con métricas de rendimiento y consumo energético publicadas.

Los pesos se cargan desde el repositorio hermano Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix (`bfp4-packed/`, 19,55 GB, commit `dab1728c9554`). Los scripts y el manifiesto del paquete son Apache-2.0; los pesos heredan la licencia openmdw-1.1 del modelo de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun tags y nombre del checkpoint |
| Parametros totales | 30B (segun nombre del checkpoint) |
| Parametros activos | 3B (segun nombre del checkpoint, sufijo A3B) |
| Longitud de contexto | 4224 tokens en el servidor incluido (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4-packed (formato propio de Tenstorrent/Xylolabs); el modelo base esta en BF16 |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | openmdw-1.1 (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp4-packed (19,55 GB); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de NVIDIA con 30B parámetros totales y aproximadamente 3B activos por token. No se dispone en la información proporcionada de detalles sobre número de expertos, dimensión oculta, número de capas, datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO; todos esos datos deben consultarse en la model card de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16.

La innovación de este repositorio es de despliegue: los pesos se empaquetan en `bfp4-packed`, un formato de 4 bits en bloque orientado a los núcleos Tensix de Tenstorrent Blackhole, y se ejecutan con tensix-runner y tensix-kernels sobre `ttnn==0.83.0`. El primer arranque empaqueta las cachés locales de MoE y compila kernels TT-NN por longitud de prompt, lo que implica un coste de compilación inicial. El servidor HTTP es compatible con OpenAI y admite tool calling (`tt-model check --tools`).

## Capacidades

- Generación de texto mediante servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Razonamiento multi-turno limitado por la ventana de contexto efectiva de 4224 tokens (`max_model_len`).
- Capacidad MoE: 3B parámetros activos por token sobre 30B totales, según el nombre del checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio o modo de razonamiento explícito: no disponibles.
- Ejecución en hardware Tenstorrent Blackhole (P150 de un chip, p300 de dos chips, p300x2 de cuatro chips).

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en un Blackhole P150 o en un QuietBox 2 con cuatro chips p300c, usando `tt-model pull` y `tt-model serve` para levantar un endpoint compatible con OpenAI en el puerto 20000.
- Sustitución de endpoints OpenAI en aplicaciones existentes: al exponer una API compatible, clientes que ya consumen `chat/completions` pueden redirigirse al servidor local sin cambios de código, siempre que respeten el límite de una petición simultánea.
- Evaluación de eficiencia energética: el repositorio publica vatios y julios por token (0,690 J/tok en P150, 0,977 J/tok en p300, 1,388 J/tok en p300x2), lo que permite comparar el coste energético frente a GPUs en cargas de generación de texto con ISL 512 y OSL 128.
- Prototipado de agentes con tool calling: el modelo admite function calling, por lo que se puede integrar en un bucle de agente de un solo hilo para tareas de consulta a APIs o ejecución de herramientas, teniendo en cuenta la ventana de 4224 tokens.
- Generación de texto en entornos de laboratorio o investigación: útil para estudiar el comportamiento de un MoE de 30B/3B cuantizado a 4 bits en bloque y medir divergencia KL frente al modelo BF16 (referenciada en el repositorio de pesos).
- Despliegue en infraestructura no CUDA: escenario de soberanía tecnológica o de proveedores alternativos donde se quiera evitar dependencia de NVIDIA, con un stack Linux x86_64, TT-KMD >= 2.11 y tt-model-manager.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card, medidos en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`), con ISL 512, OSL 128 y un usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 598,9 | 854,9 | 91,09 | 67,4 | 0,690 |
| p300 | 2 | 500,8 | 1022,4 | 110,59 | 113,5 | 0,977 |
| p300x2 | 4 | 477,9 | 1071,3 | 130,11 | 199,9 | 1,388 |

Notas de la tabla original: con d4096, tg es de 89,80 en p150, 110,94 en p300 y 128,05 en p300x2. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; la model card remite al repositorio de pesos para la divergencia KL y la precisión de answer-check.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole, al menos un P150; configuraciones validadas p300 (2 chips) y p300x2 (4 chips, QuietBox 2).
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, tt-model-manager; `install.sh` instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Memoria de pesos: 19,55 GB en `bfp4-packed`; no aplica el cálculo de VRAM de GPU porque no se ejecuta en CUDA.
- No cabe en GPU de consumo: el paquete está orientado exclusivamente a aceleradores Tenstorrent; no se documenta despliegue en RTX, A100 ni H100.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` (servidor HTTP compatible con OpenAI); los tags mencionan vllm, pero la model card solo documenta el flujo de tt-model.
- Latencia y throughput: TTFT de 477,9 a 598,9 ms y generación de 91,09 a 130,11 tok/s según el número de chips (ISL 512, OSL 128, un usuario).
- Consumo: 67,4 W en p150, 113,5 W en p300 y 199,9 W en p300x2.
- Limitación operativa: `max_num_seqs = 1`, es decir, una sola petición concurrente; el primer arranque compila kernels por longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model (este) | 30B totales / 3B activos | 4224 en el servidor | Tenstorrent Blackhole | openmdw-1.1 (pesos), Apache-2.0 (bundle) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | No disponible | GPU (formato BF16) | openmdw-1.1 |
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | No disponible | Tenstorrent Blackhole | openmdw-1.1 |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a otras alternativas; la comparación se limita a formato, hardware y licencia.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no apto para cargas con concurrencia sin añadir una capa de encolado.
- Ventana de contexto efectiva limitada a 4224 tokens (`max_model_len`), muy inferior a la de muchos modelos comparables.
- El primer arranque empaqueta cachés locales de MoE y compila kernels TT-NN por longitud de prompt, lo que añade latencia inicial.
- Dependencia de hardware específico: solo funciona en Tenstorrent Blackhole con TT-KMD >= 2.11 y `ttnn==0.83.0`; no hay ruta documentada para GPU.
- Licencia openmdw-1.1 en los pesos: conviene revisar sus términos antes de uso comercial; los scripts del bundle son Apache-2.0.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se detallan idiomas soportados, sesgos ni riesgos de alucinación en la información proporcionada; deben consultarse en la model card del modelo base de NVIDIA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Pesos cuantizados: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
