# twenim/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es un paquete multimodal preconvertido del modelo Qwen/Qwen4-35B-A3B (35B parametros totales, 3B activos en arquitectura MoE) que incluye torre de vision nativa y dos drafters de decodificacion especulativa sin perdida (DFlash-2 y MTP nativo de Qwen4). Lo publica el usuario twenim en Hugging Face con licencia Apache-2.0, y su proposito es ofrecer una distribucion lista para servir en el runtime Vok, con variantes cuantizadas en FP4, codebook de 3 bits y FP8.

El modelo resuelve el problema de desplegar un MoE multimodal de 35B en hardware de consumo: la rama fp4 ocupa 34,15 GB y puede ejecutarse con 8-32 GB de VRAM, mientras que la rama cb3 baja a 20,3 GB para equipos con 12-16 GB de VRAM. Incluye soporte de tool calling, MCP, endpoints compatibles con OpenAI y Anthropic, y un script-guard activado por defecto para evitar fugas de caracteres chinos entre sistemas de escritura.

Es relevante ahora porque combina un MoE de gran tamano con vision, decodificacion especulativa integrada y cuantizacion agresiva en un unico paquete, algo poco comun en el ecosistema open source. La contrapartida principal es que el formato de pesos propietario (Vok safetensors con `quant_method: gizstack`) no es cargable directamente por transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision nativa |
| Parametros totales | 35B (segun nombre y model card) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de despliegue usan `--context 8192` |
| Tipos de cuantizacion | FP4 (E2M1 con escalas de bloque E4M3), codebook 3 bits (cb3), FP8 E4M3; n-grams Q4_0 y Q2_0 |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en layout Vok (`quant_method: gizstack`); no cargable por transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token, al que se anade una torre de vision nativa (`visual.safetensors`, 893 MB, cargada bajo demanda y omitible con `--no-vision`). El paquete integra dos drafters para decodificacion especulativa: DFlash-2 (396 MB, por defecto) y el MTP nativo de Qwen4 (503 MB, seleccionable con `--draft mtp`). Solo el drafter seleccionado se carga en VRAM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable del paquete es la cuantizacion en tres variantes (FP4 con escalas de bloque, codebook de 3 bits para expertos y FP8) combinada con n-grams cuantizados (Q4_0 de 11,52 GB en fp4/fp8, Q2_0 de 6,4 GB en cb3), ademas del `--script-guard` activado por defecto para bloquear fugas de caracteres chinos entre sistemas de escritura.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Razonamiento y matematicas (capacidades heredadas del modelo base Qwen4-35B-A3B; sin benchmarks publicados en la informacion disponible).
- Generacion de codigo y soporte de tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso mediante MCP (`/mcp`) y endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y Anthropic (`/v1/messages`).
- Capacidades multilingues en ingles, chino, coreano, japones y otros idiomas.
- Vision nativa: procesamiento de imagenes junto con texto.
- Decodificacion especulativa con DFlash-2 o MTP nativo, seleccionable en tiempo de ejecucion.
- Gestion de VRAM mediante `/v1/sleep` y `/v1/wake` en Linux CUDA, y `/api/models/unload` en cualquier sistema operativo.
- Script-guard para evitar mezcla de caracteres entre sistemas de escritura.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto configurable (por ejemplo 8192 tokens en equipos de 8 GB) y puede servir multiples slots concurrentes (hasta 64 en una RTX 5090), lo que permite atender varias sesiones simultaneas en una sola GPU.
- Generacion de codigo en produccion: al soportar tool calling y exponer una API compatible con OpenAI, puede integrarse en pipelines de CI/CD o en asistentes de codigo que invocan herramientas externas mediante function calling.
- Asistentes con vision para soporte tecnico: la torre de vision nativa permite analizar capturas de pantalla, diagramas o fotos de producto y responder en texto, con la opcion de desactivar la vision (`--no-vision`) para ahorrar VRAM cuando no se necesita.
- Agentes autonomos con MCP: el endpoint `/mcp` y el soporte multi-paso permiten conectar el modelo a servidores de herramientas y construir flujos agenticos que consultan APIs externas.
- Despliegue en portatiles de gama media: la rama cb3 (20,3 GB) con 12-16 GB de VRAM y 16-24 GB de RAM permite ejecutar el modelo en equipos que no pueden alojar la version fp4; en una RTX 4060 Laptop de 8 GB se reportan 19-23 tok/s en chat individual con DFlash-2 y 28 GB de RAM libre.
- Servicio local compatible con Claude Code: el endpoint Anthropic nativo (`/v1/messages`) y el comando `vok connect claude` permiten usar el modelo como backend local para herramientas de programacion que hablan el protocolo de Anthropic.
- Fine-tuning y reutilizacion del drafter: los finetunes propios en safetensors o GGUF de Qwen4 pueden convertirse con `vok convert` y reutilizar el drafter de este repositorio, reduciendo el coste de montar un despliegue especulativo propio.
- Procesamiento por lotes en multi-GPU: con `--device gpu:0,1` y sharding por pipeline, se pueden repartir 35B entre dos GPU de 16 GB para servir 16 slots concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card enlaza a VokBench (https://bench.vok.sh/models/qwen4-35b-a3b) con comparativas de velocidad entre motores (Basalt, llama.cpp, vLLM, SGLang, Strata, MLX), pero los valores concretos no estan incluidos en la informacion proporcionada.

El unico dato de rendimiento explicito es el throughput en una RTX 4060 Laptop de 8 GB: 19-23 tok/s en chat individual con DFlash-2 y 28 GB de RAM libre.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Rama fp4 (34,15 GB): 8-32 GB+ de VRAM y 32 GB+ de RAM.
  - Rama cb3 (20,3 GB): 12-16 GB de VRAM y 16-24 GB de RAM.
  - Rama fp8 (49,79 GB): 48-96 GB de VRAM.
- GPU recomendadas: RTX 5090 (32 GB), RTX 4090 (24 GB), RTX 4070 Ti SUPER / RTX 5080 (16 GB), RTX 4060 Laptop (8 GB), AMD Radeon 8060S (Strix Halo, ROCm UMA), Apple Silicon M4 Pro de 48 GB, PRO 6000, H100/H200 y L40S para la rama fp8.
- Cabe en GPU de consumo: si, con la rama fp4 en RTX 4090 (100% en VRAM con 4 slots y KV de 8 bits), RTX 4070 Ti SUPER / 5080 (tiering automatico VRAM/RAM con KV de 4 bits) y RTX 4060 Laptop de 8 GB (2 slots, contexto 8192, KV de 4 bits).
- Opciones de despliegue: exclusivamente el runtime Vok (`vok >= 0.4.6`) mediante `vok serve`, con endpoints OpenAI, Anthropic, MCP y monitor local. No es compatible con vLLM, SGLang, llama.cpp ni transformers.
- Latencia y throughput: 19-23 tok/s en RTX 4060 Laptop de 8 GB con DFlash-2; no hay mas datos numericos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 | 35B totales / 3B activos (MoE) | No disponible (ejemplos con 8192) | Apache-2.0 | Solo runtime Vok |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 (segun este repo) | Formato original, cargable por herramientas estandar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos (MoE) | No disponible | No disponible | Modelo base del drafter |
| vok-sh/Qwen3.5-9B-Vok-Q4 | 9B (no MoE, segun nombre) | No disponible | No disponible | Runtime Vok, 7,43 GB |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos usan el layout Vok safetensors con `quant_method: gizstack` y no se pueden cargar directamente con transformers, vLLM, SGLang ni llama.cpp. El despliegue queda atado al runtime Vok (version minima 0.4.6).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad en la informacion disponible; el comportamiento del modelo base en tareas de razonamiento no esta verificado aqui.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: la model card declara en, zh, ko, ja y multilingual, pero no se detalla la cobertura del espanol ni de otros idiomas.
- Fugas entre sistemas de escritura: la existencia del `--script-guard` activado por defecto indica que el modelo base puede mezclar caracteres chinos en texto de otros idiomas; conviene mantenerlo activo en produccion.
- Restricciones de licencia: Apache-2.0 para pesos, toolchain y `@vok/llm`, lo que permite uso comercial con las obligaciones habituales de atribucion.
- Caveat de produccion: al exponer el servidor en `--host 0.0.0.0` es necesario configurar `--api-key` o `VOK_AI_API_KEY`; el paquete incluye drafters y vision que consumen VRAM adicional si se cargan.
- El recuento de parametros del repositorio no esta verificado por la plataforma; el tamano de 35B/3B activos procede del nombre y la model card, no de una comprobacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/twenim/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Vok (referenciado en la model card): https://huggingface.co/vok-sh/Qwen4-35B-A3B-Vok-NV4
- Documentacion del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalacion de Vok: https://vok.sh/install
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Paquetes de Vok: https://vok.sh/packages
- VokBench del modelo: https://bench.vok.sh/models/qwen4-35b-a3b
- Demo en video: https://youtu.be/SxB13uQ-HUg
- Modelo alternativo mencionado: https://huggingface.co/vok-sh/Qwen3.5-9B-Vok-Q4
