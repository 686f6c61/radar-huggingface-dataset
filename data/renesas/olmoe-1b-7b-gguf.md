# Renesas/OLMoE-1B-7B-GGUF

## Resumen

Renesas/OLMoE-1B-7B-GGUF es un paquete de pesos GGUF derivado del modelo instructivo allenai/OLMoE-1B-7B-0125-Instruct, publicado por Renesas para su ejecución en la NPU NPX6 del SoC R-Car X5H mediante el SDK NPX_Toolkit (una distribución de llama.cpp con backend de NPU). El repositorio no introduce un modelo nuevo: redistribuye el GGUF FP16 validado de allenai en un commit concreto y añade una versión W8A8 (Q8_0 con escala por fila) generada con la herramienta de cuantización del propio SDK.

El interés es industrial y de sistemas embebidos: demuestra que un MoE de 6.919.161.856 parámetros totales y aproximadamente 1.000 millones de parámetros activos por token puede ejecutarse en una única instancia NPX6 de 12 núcleos a 1066 MHz con un rendimiento medido de 7,27 tok/s en decodificación (FP16) y 7,54 tok/s (W8A8) con batch 1, con prefill de unos 20,7-20,9 tok/s para un prompt de 512 tokens. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su integración en producto comercial sobre hardware Renesas.

Es relevante ahora porque las cifras de rendimiento y divergencia KL están verificadas contra CPU en F32, con hashes SHA-256 publicados, lo que permite reproducir el despliegue en automoción y robotica sin depender de pesos sin trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, base allenai/OLMoE-1B-7B-0125-Instruct |
| Parametros totales | 6.919.161.856 |
| Parametros activos | No disponible en la informacion proporcionada (el nombre del modelo indica 1B activos de 7B totales) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK (contexto maximo nativo no disponible) |
| Tipos de cuantizacion | FP16 y W8A8 (Q8_0 con escala por fila, `ffn_down` en FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es allenai/OLMoE-1B-7B-0125-Instruct, un modelo de mezcla de expertos con 6.919.161.856 parámetros totales según los metadatos del Hub, del que este repositorio solo publica artefactos GGUF. Los detalles concretos de número de expertos, datos de entrenamiento, número de tokens vistos, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada y deben consultarse en la model card de allenai.

La aportación técnica de este repositorio es de despliegue y cuantización. El GGUF FP16 proviene de allenai/OLMoE-1B-7B-0125-Instruct-GGUF en el commit `2ac1d27`, verificado como los mismos pesos con los que se midieron las cifras de rendimiento. El archivo W8A8 se construyó con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` del NPX_Toolkit, que cuantiza los pesos a enteros de 8 bits con una escala por fila y mantiene `ffn_down` en FP16. La validación publicada compara frente a CPU en F32 con `llama-perplexity --kl-divergence` sobre 6 fragmentos de 256 tokens, obteniendo divergencia KL de 0,002 en FP16 y 0,0089 en W8A8, con coincidencia del token top en 97,8 % y 96,3 % respectivamente. El archivo W8A8 se comprobó en placa frente a la cuantización en carga (`NPX_W8A8=1`): su perplejidad queda dentro del 2 % o por debajo y las respuestas de chat son correctas.

## Capacidades

- Generación de texto conversacional (`pipeline: text-generation`, etiqueta `conversational`), heredada del modelo instructivo de allenai.
- Ejecución como modelo instructivo, con soporte de chat mediante `llama-cli` y servicio HTTP compatible con la API de OpenAI a través de `llama-server` del SDK NPX_Toolkit.
- Razonamiento, código, matemáticas o capacidades multilingües: no disponibles de forma explícita en la información proporcionada; dependen del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Ejecución con attention flash en NPU (`-fa on`) y gestión explícita de memoria (`NPX_MEMORY_MB=18432`).
- Ejecución con ventana de 4096 tokens (`-c 4096`) y con caché de hasta 2048 tokens ya cargada en el experimento de rendimiento.

## Casos de uso

- Asistente conversacional embebido en automoción: el modelo corre en la NPU NPX6 del R-Car X5H con las herramientas `llama-cli` y `llama-server` del NPX_Toolkit, ofreciendo una API compatible con OpenAI para integrar un asistente de voz o chat dentro del habitáculo sin salir del SoC.
- Procesamiento de lenguaje natural a bordo con requisitos de memoria acotados: con `NPX_MEMORY_MB=18432` y batch 1, el modelo es adecuado para servicios de un solo usuario donde importa la latencia más que el throughput, con 7,27-7,54 tok/s de decodificación.
- Generación de respuestas sobre documentos de hasta unos 512 tokens con contexto adicional: el prefill medido es de 20,7-20,9 tok/s para 512 tokens y 20,2-20,0 tok/s con 2048 tokens en caché, útil para consultas sobre manuales o registros previamente cargados.
- Despliegue en robótica o plataforma industrial con trazabilidad de pesos: los SHA-256 de ambos archivos GGUF y el commit exacto del FP16 permiten auditar la versión de modelo desplegada en cada unidad.
- Evaluación comparativa de precisión y velocidad en NPU: la metodología publicada (`llama-bench` con `-p 512 -n 64` y `-p 512 -n 16 -d 2048`, y `llama-perplexity --kl-divergence`) sirve como test de regresión para comparar configuraciones FP16 y W8A8, además de alimentar el Renesas AI Dashboard.
- Prototipado de aplicaciones edge con llama.cpp: al reutilizar el GGUF estándar del ecosistema llama.cpp, el mismo artefacto puede probarse primero en CPU o GPU de desarrollo y después trasladarse a la placa R-Car X5H con el SDK, reduciendo el coste de portar el modelo.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con `llama-bench` pp512 y tg64:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tok (tok/s) | KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 7,27 | 20,7 | 0,002 | 97,8 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7,54 | 20,9 | 0,0089 | 96,3 % |

Con 2048 tokens ya en caché:

| SDK | Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 20,2 | 4,89 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 20,0 | 5,03 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparativas numéricas frente a otros modelos.

## Requisitos de hardware

- Hardware objetivo: SoC Renesas R-Car X5H con NPU NPX6; una instancia de NPU de 12 núcleos a 1066 MHz para las cifras publicadas.
- Memoria NPU configurada en los ejemplos: `NPX_MEMORY_MB=18432` (18 GB de presupuesto de memoria en el NPU).
- Tamaño de pesos: los parámetros totales son 6.919.161.856, lo que implica del orden de 13,8 GB en FP16 y aproximadamente 6,9 GB en un esquema de 8 bits; el repositorio ocupa 9,4 GB según los metadatos del Hub.
- GPU consumer: no disponible en la información proporcionada; las pruebas publicadas son sobre NPU R-Car X5H y comparaciones contra CPU en F32. Al ser GGUF estándar, es compatible con backends de llama.cpp en CPU y GPU, pero sin cifras publicadas aquí.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench`), además de herramientas estándar de llama.cpp para cuantizar y medir. Requiere el SDK `npx-llm-b001-1.0-rc5.tgz` (SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`) desde el portal seguro de Renesas con login myRenesas, y el driver de NPU cargado.
- Entorno validado: R-Car X5H con xOS v4.32.
- Latencia y throughput: decodificación de 7,27 tok/s (FP16) y 7,54 tok/s (W8A8) con batch 1; con 2048 tokens en caché baja a 4,89 y 5,03 tok/s. El prefill se mantiene en torno a 20 tok/s para un prompt de 512 tokens.
- Parámetros de ejecución usados: `-fa on -t 4 --no-mmap -c 4096` en FP16 y `-fa on -t 4 -c 4096` con `NPX_W8A8=1` en W8A8.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/OLMoE-1B-7B-GGUF (este) | 6.919.161.856 | 4096 en ejemplos | 7,27-7,54 tok/s decode, 20,0-20,9 tok/s prefill en NPX6 | Apache 2.0 | GGUF en Hub, ejecución vía NPX_Toolkit |
| allenai/OLMoE-1B-7B-0125-Instruct | No disponible | No disponible | No disponible | Apache 2.0 | Pesos en Hub |
| allenai/OLMoE-1B-7B-0125-Instruct-GGUF (FP16) | No disponible | No disponible | No disponible | Apache 2.0 | GGUF en Hub, commit `2ac1d27` |

No hay comparativas numéricas frente a otros modelos de la misma categoría en la información proporcionada; las cifras disponibles solo cubren FP16 frente a W8A8 sobre el mismo hardware.

## Limitaciones y advertencias

- Este repositorio es una redistribución cuantizada del modelo de allenai, no un modelo entrenado por Renesas; los límites de calidad, sesgos y alucinación son los del modelo base, cuyos detalles no están disponibles en la información proporcionada.
- El contexto máximo nativo no se indica; los ejemplos usan `-c 4096` y las pruebas de caché llegan a 2048 tokens, por lo que no conviene asumir ventanas mayores sin verificar.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas sin evaluarlo.
- El rendimiento publicado corresponde a una configuración muy concreta (una instancia NPX6, batch 1, `-fa on -t 4`). No extrapolar tok/s a otras configuraciones, precisión o número de usuarios concurrentes.
- El W8A8 no es cada byte idéntico al FP16: divergencia KL de 0,0089 y 96,3 % de coincidencia en el token top frente a F32, con perplejidad verificada dentro del 2 % o por debajo respecto a la cuantización en carga.
- Requisitos de acceso: el SDK NPX_Toolkit se obtiene desde el portal seguro de Renesas con credenciales myRenesas; sin él no es posible ejecutar en la NPU ni reproducir las cifras.
- Requisitos operativos: el driver de NPU debe estar cargado previamente y el despliegue está validado en xOS v4.32.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el texto de la licencia y las atribuciones del proyecto original; el archivo `LICENSE` del repositorio contiene el texto aplicable. El uso del SDK NPX_Toolkit se rige por sus propios términos, no incluidos aquí.
- Repositorio reciente (creado el 24 de diciembre de 2026) y sin validación comunitaria publicada (78 descargas, 0 likes): cualquier despliegue en producción debería validar las respuestas en el caso de uso concreto.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/Renesas/OLMoE-1B-7B-GGUF
- Modelo base instructivo: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- GGUF FP16 de origen: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct-GGUF/blob/2ac1d27317927518c9ef7bd99f91f3f1e4ee288d/OLMoE-1B-7B-0125-Instruct-F16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guía de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro para descargar el SDK (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
