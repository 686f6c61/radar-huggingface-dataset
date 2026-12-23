# wallawalla47/Muse-Glimmer-1.5-30B-NVFP4-Infernix

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Infernix es un artefacto empaquetado por el usuario wallawalla47 que contiene el modelo multimodal Meta Muse Glimmer 1.5 30B NVFP4 (texto, codificacion de vision y drafter DFlash2) en un unico fichero de 19,3 GB para el motor de inferencia Infernix, un runtime C++/CUDA. El modelo original es de Meta y esta cuantizado en NVFP4 mediante destilacion con conciencia de cuantizacion; este empaquetado no recuantiza los pesos, solo los reorganiza en los layouts que lee Infernix.

La relevancia de este artefacto es su objetivo de ejecucion local en una unica GPU de consumo NVIDIA RTX 5090 (Blackwell, sm_120a, 32 GB), con el modelo completo en VRAM (16,3 GiB con drafter; 17,9 GiB anadiendo vision) y soporte de decodificacion especulativa DFlash2. El autor advierte explicitamente de que se trata de trabajo aficionado generado en gran parte con IA y no revisado por Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (contexto completo alcanzable con 1 peticion en RTX 5090) |
| Tipos de cuantizacion | NVFP4 (pesos principales), MXFP8 (encoder de vision), KV cache INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional de Meta) |
| Formato de pesos | .infernix (fichero unico propietario de 19.300.036.868 bytes) |

## Arquitectura y entrenamiento

El modelo base es Meta Muse Glimmer 1.5 30B NVFP4, un modelo multimodal conversacional (pipeline image-text-to-text) cuyos pesos han sido cuantizados en NVFP4 por Meta mediante destilacion con conciencia de cuantizacion, lo que permite almacenar codigos y escalas sin recuantizacion posterior. El artefacto de Infernix incluye en un solo fichero el modelo de texto, el encoder de vision (para imagenes y video) y el drafter DFlash2 de Meta para decodificacion especulativa.

Los componentes de atencion, MLP, embeddings y cabeza de salida se almacenan con los codigos NVFP4, escalas de bloque y multiplicadores de Meta, junto con las escalas de entrada calibradas del MLP. Las normas conservan los valores del checkpoint original. El encoder de vision usa MXFP8 de Meta y NVFP4 en la primera matriz de cada MLP. El drafter DFlash2 reutiliza el embedding y la cabeza de salida del propio modelo. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento: el modelo razona siempre, con niveles de esfuerzo `low`, `medium`, `high` y `xhigh` (etiquetas think).
- Multimodalidad: procesamiento de imagenes y video mediante `--vision` (entrada image-text-to-text).
- Decodificacion especulativa DFlash2 con verificacion completa de tokens por el modelo principal, sin alterar la salida.
- Servidor compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages APIs.
- Concurrencia de hasta 8 peticiones simultaneas (`--max-concurrency 1..8`).
- LoRA dinamico con puerta de ablacion condicional para modelos de chat.
- Muestreo por defecto de Meta: temperatura 1.0, top-p 0.95, top-k 64.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: ejecucion de un modelo de 30B con vision y contexto de hasta 1M tokens en una unica RTX 5090, adecuado para analisis de documentos largos con imagenes intercaladas.
- Analisis de video e imagenes en local: el encoder de vision integrado en el artefacto permite describir o razonar sobre contenido visual sin depender de APIs externas.
- Procesamiento de documentos extensos: la ventana de 1.048.576 tokens permite ingerir libros, contratos o bases de codigo completas en una sola peticion.
- Servidor de inferencia compatible con APIs de OpenAI y Anthropic: integracion como backend en aplicaciones existentes sin reescribir clientes, gracias a la compatibilidad de endpoints.
- Ablacion de comportamiento en chat: el LoRA dinamico con puerta permite reemplazar respuestas de rechazo por un adaptador especifico cuando la puerta lo predice, util en investigacion sobre alineamiento.
- Investigacion en decodificacion especulativa: el drafter DFlash2 integrado y la verificacion completa por el modelo principal permiten estudiar ganancias de throughput sin perdida de fidelidad en la salida.
- Despliegue con concurrencia moderada: hasta 8 peticiones simultaneas con INT8 KV, util en equipos compartidos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA RTX 5090 (Blackwell, sm_120a, 32 GB), unica tarjeta probada y sobre la que se ha ajustado el artefacto.
- VRAM: 16,3 GiB con drafter; 17,9 GiB anadiendo `--vision`. Con 1 peticion se alcanza el contexto completo de 1.048.576 tokens; 4 peticiones comparten espacio para ~1,6 millones de tokens.
- Disco: 19,3 GB.
- Motor: Infernix en version `main` >= commit `2b65fa6ea` o release de Windows posterior a `windows-2026.12.15`. No probado en Linux.
- Despliegue: servidor Infernix (`infernix-serve.exe`) con `--max-context auto --kv-dtype int8 --spec dflash2 --draft-tokens auto`. No compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-Infernix | 30B | 1.048.576 | Apache 2.0 | Fichero .infernix para Infernix |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B | no disponible | Apache 2.0 | Pesos NVFP4 de Meta |
| Muse-Glimmer-1.5-30B-NVFP4-assistant (drafter) | no disponible | no disponible | no disponible | Drafter DFlash2 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de trabajo aficionado generado en gran parte con IA (segun el autor, Claude Opus 5.5), probablemente incompleto o no del todo preciso.
- No revisado por Meta; la conversion es responsabilidad de wallawalla47.
- Solo probado en RTX 5090 y Windows; comportamiento en otras GPUs o en Linux no verificado.
- Dependencia estricta de una version concreta de Infernix; builds anteriores no soportan el modelo.
- Requiere respetar la USAGE_POLICY.md de Meta ademas de la licencia Apache 2.0.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados no especificados.
- Repositorio con 75 descargas y 0 likes; ecosistema muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Muse-Glimmer-1.5-30B-NVFP4-Infernix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Guia Muse Glimmer 1.5: https://github.com/Wallawalla47/Infernix/blob/main/docs/muse-glimmer.md
- Documentacion Dynamic LoRA: https://github.com/Wallawalla47/Infernix/blob/d01979a7e143792b63ed996825db8ad0be472927/docs/lora.md#dynamic-lora
- Puerta de ablacion: https://huggingface.co/wallawalla47/Muse-Glimmer-1.5-30B-NVFP4-Infernix/resolve/main/ablation/gate-v1/gate.safetensors
- Adaptador LoRA sugerido: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
