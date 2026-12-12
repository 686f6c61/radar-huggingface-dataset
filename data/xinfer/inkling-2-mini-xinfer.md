# Xinfer/Inkling-2-Mini-Xinfer

## Resumen

Inkling-2-Mini-Xinfer es un artefacto cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo Inkling-2-Mini, un transformer disperso de tipo Mixture of Experts (MoE) con 26.400 millones de parametros totales y 3.400 millones de parametros activos por token. Lo distribuye el usuario Xinfer sobre el modelo base `neroued/Inkling-2-Mini-NInfer` y esta pensado especificamente para ejecutarse en GPUs de consumo de la familia NVIDIA RTX 40/50 (Blackwell incluida) con tan solo 8, 12 o 16 GB de VRAM, apoyandose en tecnicas de offload de expertos a CPU y decodificacion especulativa.

El paquete resuelve un problema concreto: hacer viable un MoE de gran tamano en hardware de escritorio con Windows 11 y 32 GB de RAM, fragmentando los pesos en seis shards de menos de 4 GB y empleando el runtime Xinfer junto con DirectStorage. Incorpora el componente DSpark para decodificacion especulativa, lo que reduce la latencia en generacion autoregresiva sin necesidad de una GPU de datacenter.

Es relevante ahora porque demuestra que los modelos MoE de escala media pueden desplegarse en estaciones de trabajo modestas mediante empaquetado nativo y offload selectivo de expertos, un patron que gana traccion frente a la dependencia de VRAM unificada. La licencia es Apache 2.0 y el pipeline declarado es text-generation. No se dispone de informacion publica sobre benchmarks, idiomas soportados ni composicion del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Mixture of Experts) con decodificacion especulativa DSpark |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada `--max-context 16384`) |
| Tipos de cuantizacion | No disponible (artefacto empaquetado en formato `.xinfer` v1; KV cache en fp8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xinfer` v1 (6 shards de menos de 4 GB; 20,20 GB / 18,81 GiB en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts dispersa: de los 26,4B de parametros totales, solo 3,4B se activan por token, lo que reduce el coste computacional por paso de inferencia a costa de un mayor footprint de memoria. Esta version concreta es una cuantizacion y empaquetado del modelo `neroued/Inkling-2-Mini-NInfer`, distribuida en seis shards `.xinfer` v1 de menos de 4 GB cada uno para facilitar la carga parcial y el uso de DirectStorage en Windows. Incluye dos componentes declarados: `text` y `dspark`.

La innovacion tecnica principal es la integracion de DSpark como mecanismo de decodificacion especulativa, con un parametro recomendado de `--draft-tokens 7`, que acelera la generacion al proponer varios tokens por paso y validarlos en paralelo. Ademas, el runtime admite `--embedding-host` para mantener las capas de embedding en host y `--kv-dtype fp8` para comprimir la cache KV a 8 bits, reduciendo el consumo de VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con pipeline declarado `text-generation`.
- Razonamiento y generacion de contenido en lenguaje natural (capacidades especificas de codigo o matematicas no documentadas).
- Decodificacion especulativa mediante DSpark con hasta 7 tokens borrador por paso.
- Ejecucion en GPUs de consumo con offload de expertos MoE a CPU (HostExperts).
- Soporte de cache KV en fp8 para reducir huella de memoria.
- Carga fragmentada de pesos con DirectStorage en Windows 11.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo Windows 11: el modelo puede ejecutarse en una RTX 5080 o similar con 16 GB de VRAM y 32 GB de RAM gracias al offload de expertos a CPU, permitiendo asistentes de texto sin depender de la nube.
- Prototipado de asistentes conversacionales: con 16.384 tokens de contexto y decodificacion especulativa, es adecuado para dialogos multi-turno de longitud media en entornos de desarrollo.
- Evaluacion de modelos MoE en hardware de consumo: sirve para medir throughput y latencia reales de un MoE de 26,4B con 3,4B activos en GPUs RTX 40/50 antes de escalar a produccion.
- Generacion de texto por lotes en local: el formato fragmentado y DirectStorage permiten arranques rapidos y carga bajo demanda de shards en pipelines de generacion offline.
- Desarrollo y pruebas de integraciones con el runtime Xinfer: util para validar configuraciones de `--kv-dtype fp8`, `--memory-headroom` y `--spec dspark` en entornos controlados.
- Educacion e investigacion: permite experimentar con decodificacion especulativa y arquitecturas MoE dispersas en un equipo de sobremesa, sin acceso a clusters.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8, 12 o 16 GB de VRAM en GPUs NVIDIA RTX 40/50 Series, segun el preset declarado; el preset recomendado es "16GB + 32GB MoE Offload".
- RAM del sistema: 32 GB recomendados.
- Almacenamiento: aproximadamente 21 GiB libres en SSD NVMe.
- GPUs compatibles: NVIDIA RTX 40/50 Series (arquitectura Blackwell incluida, como la RTX 5080); no se documenta soporte para A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en RTX 40/50 con 8, 12 o 16 GB de VRAM mediante offload de expertos a CPU.
- Opciones de despliegue: runtime Xinfer (`xinfer.exe`) en Windows 11; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El artefacto esta empaquetado exclusivamente para el runtime Xinfer en Windows 11; no es directamente utilizable en ecosistemas como transformers, vLLM o llama.cpp sin conversion adicional.
- Depende de GPUs NVIDIA RTX 40/50 Series; no se documenta compatibilidad con GPUs AMD, Intel ni con aceleradores de datacenter.
- Requiere 32 GB de RAM y unos 21 GiB de almacenamiento en NVMe; en configuraciones inferiores el rendimiento puede degradarse por el offload de expertos a CPU.
- El contexto maximo recomendado es de 16.384 tokens; no se documenta soporte para ventanas mayores.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad en tareas especificas (codigo, matematicas, vision).
- No se han publicado benchmarks; no es posible comparar su rendimiento con alternativas de forma objetiva.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base y el proceso de cuantizacion pueden estar sujetos a condiciones adicionales no detalladas en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xinfer/Inkling-2-Mini-Xinfer
- Modelo base: https://huggingface.co/neroued/Inkling-2-Mini-NInfer
- Repositorio del runtime Xinfer: https://github.com/Judge-M/Xinfer
