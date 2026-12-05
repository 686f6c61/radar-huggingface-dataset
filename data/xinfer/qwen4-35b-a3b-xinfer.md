# Xinfer/Qwen4-35B-A3B-Xinfer

## Resumen

Qwen4-35B-A3B-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario Xinfer y no constituye un modelo nuevo, sino una distribucion optimizada del modelo base de Qwen para ejecutarse en un unico GPU de consumo: NVIDIA RTX 5080 (arquitectura Blackwell `sm_120`, 16 GB de VRAM) junto con 32 GB de RAM del sistema y una unidad NVMe SSD, sobre Windows 11.

El problema que resuelve es practico: en lugar de descargar aproximadamente 105,9 GB de pesos BF16 en formato Safetensors y convertirlos localmente en CUDA, este repositorio entrega directamente un conjunto de shards `.xinfer` de 34,66 GB (32,28 GiB), lo que supone una descarga unas 3,3 veces menor. El runtime Xinfer, construido sobre Neroued/ninfer, gestiona el offload de las capas MoE hacia RAM y el streaming de embeddings por capa desde disco mediante Windows DirectStorage 1.4.0.

Es relevante porque demuestra una via para servir un MoE de 35B en hardware de escritorio de gama alta, con decodificacion especulativa mediante el componente MTP (multi-token prediction) integrado y contexto configurable de hasta 65.536 tokens. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con componente MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 65.536 tokens (configurado via `--max-context 65536`; maximo del modelo base no disponible) |
| Tipos de cuantizacion | Formato propietario `.xinfer` v1 con chunks Zstd; KV cache en fp8 (`--kv-dtype fp8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (shards de <4 GB, 9 ficheros, 34.656.657.408 bytes totales) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de requerir el conjunto completo de pesos en memoria o en almacenamiento. El artefacto Xinfer conserva los componentes `text` y `mtp`; este ultimo habilita decodificacion especulativa nativa (hasta 3 draft tokens con `--spec mtp --draft-tokens 3`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro alineamiento, mas alla de lo que publique la model card del modelo base. La innovacion tecnica de este artefacto concreto es el empaquetado: shards de menos de 4 GB con chunks Zstd (5 de 2195 son crudos, alineados a 4K para Disk-PLE y spans de embedding), streaming de embeddings por capa desde NVMe via DirectStorage, offload de expertos MoE a RAM del host y un preset de memoria (`16GB + 32GB MoE Offload`) ajustado a un RTX 5080.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Razonamiento y conversacion multi-turno con contexto de hasta 65.536 tokens.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Servidor compatible con la API de OpenAI (`xinfer-serve.exe`) para integracion en aplicaciones existentes.
- Reutilizacion de prefijos (`--prefix-reuse`) para prompts con cabeceras comunes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en estacion de trabajo: ejecutar el modelo con `xinfer-serve.exe` en un RTX 5080 y exponer una API compatible con OpenAI en `127.0.0.1:8080` para herramientas internas, sin depender de la nube.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y reutilizacion de prefijos, se pueden analizar contratos, informes o bases de codigo manteniendo una cabecera de instrucciones cacheada entre peticiones.
- Generacion de codigo en un IDE: el servidor local compatible con OpenAI permite conectarlo a extensiones de autocompletado o chat sin enviar el codigo fuera de la maquina.
- Prototipado y evaluacion de modelos MoE: el artefacto permite probar un MoE de 35B en hardware de consumo, util para investigacion sobre offload, cuantizacion y decodificacion especulativa.
- Despliegue en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse integramente en local, los datos no salen del equipo.
- Benchmarking de infraestructura: medir latencia y throughput de un MoE con offload MoE a RAM y streaming desde NVMe, comparando configuraciones de `--prefill-chunk`, `--draft-tokens` y `--kv-dtype`.
- Educacion y demostraciones: mostrar el funcionamiento de un MoE de gran tamano en una sola GPU de 16 GB con fines docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB (RTX 5080, `sm_120`); el preset recomendado es `16GB + 32GB MoE Offload`.
- RAM del sistema: 32 GB recomendados.
- Almacenamiento: aproximadamente 35 GB libres en NVMe SSD; los embeddings por capa se transmiten bajo demanda via Windows DirectStorage 1.4.0.
- GPU recomendadas: NVIDIA RTX 5080 (Blackwell). Otras GPU no estan validadas en la informacion disponible.
- Sistema operativo: Windows 11 x64.
- Despliegue: runtime Xinfer (`xinfer.exe`, `xinfer-serve.exe`, `xinfer-swap.exe`) y Xinfer Desktop con instalacion en un clic. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.xinfer` es propietario.
- Argumentos recomendados: `--kv-dtype fp8 --max-context 65536 --memory-headroom 256MiB --prefill-chunk 512 --spec mtp --draft-tokens 3 --prefix-reuse --host-cache-capacity 0B --no-cuda-graph`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Xinfer | 35B | 3B | 65.536 | `.xinfer` v1 | Apache-2.0 | RTX 5080 16 GB + 32 GB RAM |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Safetensors BF16 (~105,9 GB) | Apache-2.0 | Multi-GPU o GPU de datacenter |
| Alternativas de 30-40B MoE | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de otras alternativas verificadas en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto esta atado a un runtime propietario (Xinfer) y a un formato (`.xinfer` v1); no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Requiere Windows 11 x64 y una RTX 5080; no se documenta soporte para Linux ni para otras GPU.
- La inferencia depende de streaming desde NVMe y offload a RAM, por lo que el rendimiento puede degradarse con discos lentos o poca RAM.
- El modelo base puede alucinar y presentar sesgos; no se documentan evaluaciones de seguridad ni de sesgo en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Uso comercial permitido por Apache-2.0, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del runtime Xinfer por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xinfer/Qwen4-35B-A3B-Xinfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Runtime base ninfer: https://github.com/Neroued/ninfer
