# yunsooJ/Qwen4-35B-A3B-SC117-GSQ-RCO-QB2

## Resumen

`yunsooJ/Qwen4-35B-A3B-SC117-GSQ-RCO-QB2` es un paquete de despliegue (contenedor `tt-model` v5.1, tipo `http-server`, imagen OCI sobre Ubuntu 24.04) que sirve una variante "abliterated" del modelo Qwen4-35B-A3B en hardware Tenstorrent. No es un modelo entrenado desde cero: empaqueta y configura la inferencia de una combinación de checkpoints derivados de `Qwen/Qwen4-35B-A3B` (arquitectura Mixture-of-Experts de 35B parámetros totales y ~3B activos, segun el sufijo A3B), cuantizada en GGUF `IQ3_XXS` y ajustada con una LoRA de corrección multilingüe (`LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`, Global v3.2, rango 37).

Su relevancia es de infraestructura más que de modelado: demuestra cómo ejecutar un MoE de 35B con contexto de hasta 1M tokens sobre un Tenstorrent QuietBox 2 (2x P300c, 4 ASICs Blackhole, 480 núcleos Tensix, 128 GB GDDR6), con aceleración específica de prefill y decode a 1M, caché de prefijos multiusuario, visión nativa Qwen4 y decodificación especulativa DFlash2. El repositorio pesa solo 0,6 GB porque los pesos no se incluyen en la imagen: se descargan de los repositorios upstream y se convierten una vez a un volumen persistente.

El pipeline declarado es `image-text-to-text`, la licencia es Apache 2.0 y el modelo base último es `Qwen/Qwen4-35B-A3B`. Los idiomas soportados no están documentados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con visión nativa Qwen4 (3D M-RoPE) y decodificación especulativa DFlash2 |
| Parámetros totales | 35B (según el identificador del modelo base `Qwen4-35B-A3B`) |
| Parámetros activos | ~3B (según el sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 1M tokens (perfiles `ctx-1m` y `ctx-1m-b2`); bandas adaptativas DFlash2 a <8K, <64K, <384K y >=384K |
| Tipos de cuantización | GGUF `IQ3_XXS` para los pesos del modelo; overlay de expertos Blackhole `BFP4C`; KV cache en BFP8 (perfil Batch=2); LoRA en BF16 con redondeo único FP32->BF16 |
| Idiomas soportados | No disponible (el paquete incluye una LoRA de corrección multilingüe, pero no se listan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF`), convertido a formato interno de Tenstorrent en `/weight-cache` |
| Hardware objetivo | Tenstorrent p300x2 (QuietBox 2: 2x P300c, 4 ASICs Blackhole, 480 núcleos Tensix, 128 GB GDDR6) |
| Runtime | `tt-lab` (commit `3b8cc5d`), contenedor `tt-model` v5.1, manifiesto schema 5.1 |
| Visión | Sidecar en CPU de host `qwen4_vision_sidecar.py`, ViT de 27 capas en BF16 con AVX-512, 0 MiB de GDDR6 |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer Mixture-of-Experts de 35B parámetros totales con aproximadamente 3B activos por token, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño. El paquete no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card de `Qwen/Qwen4-35B-A3B`. Sí se documenta la cadena de derivación: `Qwen/Qwen4-35B-A3B` -> `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` -> `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF` (revisión `a2172b7e`, cuantización `IQ3_XXS`), más la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (Global v3.2, rango 37, revisión `b34eb577`) y el módulo de decodificación especulativa `RadixArk/Qwen4-35B-A3B-Dflash2` (revisión `cb9d9b21`).

Las innovaciones técnicas están en la capa de inferencia sobre `tt-lab` (commits `82d464a` a `3b8cc5d`): prefill y decode extremos a 1M con `PF QSA blk4_fast`, softmax sin máscara en hardware `all_unmasked`, prefetch temprano de KV32, indexador `PF QSA` de 112 tiras `big_slab`, pipelining NOC0/NOC1 con doble buffer en el MoE, y DFlash2 adaptativo en cuatro bandas de contexto. Se añade descompresión mediante el dequantizador C oficial de `ggml-org/llama.cpp` (`libggml_dequant.so`), inversión del eje V-head de GDN, overlay de expertos `BFP4C` con cuatro offsets MSE y LoRA aplicada con redondeo único FP32->BF16. También hay caché de prefijos multiusuario con afinidad de prefijo, SJF y aging (>= 15 s), escritura asíncrona en NVMe y reporte de `usage.prompt_tokens_details.cached_tokens`.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Procesamiento de imagen y texto (`image-text-to-text`): visión nativa Qwen4 con 3D M-RoPE (ejes T/H/W), soporte de `image_url` en formato base64 y HTTP(S), prompts multi-imagen y peticiones concurrentes de visión y texto.
- Contexto largo de hasta 1M tokens, con prefill en frío de 58,35 s (17.960 tok/s) y decode de 188-193 tok/s a 1M de contexto.
- Decodificación especulativa DFlash2 con bandas adaptativas según la longitud del contexto.
- Caché de prefijos multiusuario (1-4 usuarios) en L1/L2 y RAM de host, con reemplazo del turno padre y cuota LRU en disco NVMe.
- Servidor HTTP compatible con la API de OpenAI (`usage.prompt_tokens_details.cached_tokens` en JSON y SSE), con `max_connections` de 128 y backlog TCP de 64.
- Soporte de batch concurrente 2 x 1M con KV en BFP8 mediante el perfil `ctx-1m-b2`.
- No se documenta soporte explícito de tool calling, function calling, modo de razonamiento con etiquetas think ni capacidades de audio en la información disponible.

## Casos de uso

- Inferencia de contexto largo en documentación técnica: el modelo puede ingerir hasta 1M tokens en una sola petición (manuales, repositorios completos, expedientes) gracias al prefill de 58,35 s y al decode sostenido de ~190 tok/s, adecuado para resúmenes y preguntas sobre corpus extensos.
- Atención al cliente multiusuario: la caché de prefijos con afinidad y SJF permite mantener 1-4 usuarios concurrentes reutilizando prefijos compartidos con latencias de 50-60 ms en L1, lo que reduce el coste de prompts largos repetidos.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` con sidecar ViT en CPU permite extraer información de capturas, diagramas o páginas escaneadas sin consumir GDDR6 del acelerador.
- Evaluación de hardware Tenstorrent: el paquete sirve como referencia reproducible (con parches, `BUILDINFO.json` y recibos de evaluación en `code/eval/`) para medir rendimiento de MoE cuantizado en Blackhole.
- Despliegue de un asistente de código o análisis estático sobre repositorios grandes: el contexto de 1M tokens y la caché de prefijos encajan con consultas repetidas sobre el mismo árbol de ficheros.
- Investigación sobre modelos "abliterated": permite estudiar el comportamiento de una variante sin rechazos en un entorno controlado y con trazas de evaluación incluidas.
- Servicio de API compatible con OpenAI en infraestructura propia: el contenedor expone endpoints JSON y SSE con contadores de caché y cola (`/health`), facilitando la integración con clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia en el hardware objetivo:

| Métrica | Valor |
|---|---|
| Prefill en frío a 1M de contexto | 58,35 s (17.960 tok/s) |
| Decode GSM8K (pooled) | 448,2 tok/s |
| Decode GSM8K (pico) | 668,8 tok/s |
| Decode a 1M de contexto | 188-193 tok/s |
| Memoria GDDR6 por canal (Batch=1) | 2.564 / 4.080 MiB |
| Memoria GDDR6 por canal (Batch=2 x 1M, BFP8 KV) | 4.039 / 4.080 MiB |
| Temperatura máxima verificada a 1M tokens | 47,9 °C con `--pf-aiclk 1325` |
| Guardado de caché de prefijo a 1M | 5,13 s -> 3,70 s con escritura NVMe asíncrona |
| Latencia de peticiones con prefijo compartido en L1 | 50-60 ms |
| Conversión inicial de pesos | ~110 s |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 (QuietBox 2), es decir, 2x P300c con 4 ASICs Blackhole, 480 núcleos Tensix y 128 GB GDDR6. No es ejecutable en GPU NVIDIA, AMD ni en CPU convencional con este paquete.
- VRAM/GDDR6: 2.564 MiB por canal en Batch=1 (perfil 1M) y 4.039 MiB por canal en Batch=2 x 1M con KV en BFP8, sobre un total de 4.080 MiB por canal.
- Visión: el ViT de 27 capas en BF16 se ejecuta en CPU del host con AVX-512, con 0 MiB de GDDR6 adicionales.
- Software necesario: Docker, Tenstorrent CLI (`uv tool install tenstorrent`) y el runtime `tt-lab` incluido en el contenedor `tt-model` v5.1.
- Despliegue: `tt serve yunsooJ/Qwen4-35B-A3B-SC117-GSQ-RCO-QB2`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI; el runtime es específico de Tenstorrent.
- Almacenamiento: volumen persistente `/weight-cache` para los checkpoints convertidos y cuota configurable de caché de prefijos en disco NVMe (`--prefix-cache-disk-gb`).
- Latencia y throughput: ver la tabla de benchmarks (17.960 tok/s de prefill, 188-193 tok/s de decode a 1M, 448-669 tok/s en GSM8K según carga).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `yunsooJ/Qwen4-35B-A3B-SC117-GSQ-RCO-QB2` | 35B totales, ~3B activos | Hasta 1M | Apache 2.0 | Contenedor Tenstorrent p300x2 | Paquete de despliegue, no modelo nuevo; pesos GGUF IQ3_XXS + LoRA |
| `Qwen/Qwen4-35B-A3B` | 35B totales, ~3B activos | No disponible | No disponible | Hugging Face | Modelo base original del que deriva el paquete |
| `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF` | 35B totales, ~3B activos | No disponible | No disponible | Hugging Face (GGUF) | Variante "abliterated" cuantizada que se sirve dentro del contenedor |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` | 35B totales, ~3B activos | No disponible | No disponible | Hugging Face (GGUF) | Cuantización GGUF intermedia de la cadena de derivación |

No hay datos de benchmarks comparativos entre estas variantes en la información disponible, por lo que no es posible establecer diferencias de calidad entre ellas.

## Limitaciones y advertencias

- El paquete está atado a hardware Tenstorrent p300x2; no hay soporte documentado para GPU ni CPU, lo que limita su portabilidad.
- La variante es "abliterated", es decir, con los mecanismos de rechazo modificados; puede producir contenido sensible o inapropiado y requiere filtros externos en producción.
- La cuantización `IQ3_XXS` reduce la precisión de los pesos y puede degradar tareas de razonamiento o código frente al modelo en BF16/FP16.
- El modelo base es Qwen4-35B-A3B; los sesgos, riesgos de alucinación y limitaciones idiomáticas heredados no están documentados en este repositorio y deben consultarse en la model card original.
- Los idiomas soportados no se especifican; la presencia de una LoRA de corrección multilingüe sugiere problemas conocidos de multilingüismo en el modelo base, pero no se detalla su alcance.
- La licencia Apache 2.0 cubre el paquete, pero conviene verificar las licencias de los checkpoints upstream (`Qwen/Qwen4-35B-A3B`, LoRA de LPFchan, DFlash2 de RadixArk) antes de uso comercial.
- El contenedor no incluye los pesos: la primera ejecución requiere descargar varios checkpoints y convertirlos (~110 s), lo que implica dependencia de red y espacio en `/weight-cache`.
- El contexto de 1M con Batch=2 consume 4.039 de 4.080 MiB por canal, dejando un margen mínimo de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yunsooJ/Qwen4-35B-A3B-SC117-GSQ-RCO-QB2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Cuantización GGUF intermedia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Módulo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime base: https://github.com/changh95/Qwen4-35B-A3B-p300x2
- Tenstorrent tt-lab: https://github.com/tenstorrent/tt-lab
- Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Dequantizador llama.cpp: https://github.com/ggml-org/llama.cpp
