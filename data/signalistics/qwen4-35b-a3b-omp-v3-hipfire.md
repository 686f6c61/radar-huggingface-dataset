# Signalistics/Qwen4-35B-A3B-omp-v3-hipfire

## Resumen

Qwen4-35B-A3B-omp-v3-hipfire es una build cuantizada del modelo Qwen4-35B-A3B de Qwen (Alibaba) fusionada con el LoRA `omp-v3` de wolfiesch, orientada a tareas de agentes y programación. La publica el usuario Signalistics en Hugging Face y utiliza el formato propietario de cuantización de Hipfire (`MQ4-XTS-RTN-SYM`) para GPUs AMD RDNA con arquitectura `gfx1201`, con el objetivo de ejecutar un modelo MoE de 35 000 millones de parámetros totales en una única GPU de 32 GB.

La build incorpora innovaciones destacables: los expertos enrutados se cuantizan de forma simétrica con RTN en VRAM (16,3 GiB), mientras que la tabla PLE (Position-wise Layer Embeddings, 128 shards Q8_0, 21,76 GB) reside en RAM del host y se lee por mmap. Además, integra el cabezal especulativo MTP `mtp-v3t-mask` y un borrador DFlash2 para decodificación especulativa, y admite visión mediante un sidecar F16 separado (333 tensores `model.visual.*`).

Su relevancia radica en que demuestra que un MoE de 35B con contexto de 192K puede caber en una GPU de consumo profesional AMD (Radeon AI PRO R9700) usando un formato de cuantización especializado y offloading selectivo de la tabla de embeddings a RAM, algo poco habitual en el ecosistema dominado por CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con MTP y borrador DFlash2 |
| Parametros totales | 35B (según nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | A3B (3B activos, según nombre del modelo base) |
| Longitud de contexto | 196 608 tokens (192K) con visión; 262 144 (256K) solo texto |
| Tipos de cuantizacion | MQ4-XTS-RTN-SYM (expertos enrutados), Q8F16 (atención/GDN/embeddings), MQ6G256V2 (`lm_head`), Q8_0 (PLE, 128 shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mq4-xts-rtn-sym` (Hipfire), `.mq4v2.hfq` (borrador DFlash2), `.hfq` (sidecar de visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) con 35B parámetros totales y 3B activos. Esta build es el resultado de fusionar el LoRA `omp-v3` (orientado a agentes y coding) sobre el modelo base y cuantizarlo con Hipfire. La cuantización aplica RTN simétrico a los expertos enrutados (16,3 GiB en VRAM), Q8F16 a las capas de atención, GDN y embeddings (2,8 GiB), MQ6G256V2 al `lm_head` y Q8_0 a los 128 shards de la tabla PLE.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La build añade decodificación especulativa con dos mecanismos: el cabezal MTP `mtp-v3t-mask` (31/31 tensores coincidentes integrados en el tronco) y un borrador DFlash2 separado (`qwen4-35b-a3b-dflash2.mq4v2.hfq`, 378,5 MiB). También se incluyen dos parches para Hipfire beta que habilitan visión MoE y tool calling con múltiples imágenes.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `xhigh`; `medium` no está soportado).
- Programación y tareas de agentes (el LoRA `omp-v3` está específicamente orientado a coding y agentes).
- Soporte de tool calling estilo OpenAI, con límite de 256 herramientas por petición en Hipfire.
- Sesiones multi-imagen (requiere aplicar los parches 0001 y 0002).
- Visión mediante sidecar F16 separado con 333 tensores `model.visual.*`.
- Decodificación especulativa nativa (MTP + DFlash2) para reducir latencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación autónomos: el modelo fusiona el LoRA `omp-v3` orientado a coding y agentes, y soporta tool calling estilo OpenAI, lo que permite integrarlo en bucles de agente que editan código, ejecutan comandos y verifican resultados con contexto de hasta 192K tokens.
- Atención al cliente automatizada: la ventana de 196 608 tokens permite gestionar conversaciones multi-turno muy largas con historial completo, y el soporte de tool calling facilita consultas a sistemas externos.
- Revisión de código asistida con capturas: gracias a la visión multi-imagen (con parches aplicados), el modelo puede inspeccionar capturas de pantalla de interfaces junto con el código fuente en una misma sesión.
- Análisis de documentos extensos: el contexto de 192K–256K tokens permite procesar informes, contratos o bases de código completas sin trocear, con decodificación especulativa que reduce la latencia en salidas largas.
- Despliegue en estaciones de trabajo AMD: el formato Hipfire está optimizado para GPUs RDNA `gfx1201` (Radeon AI PRO R9700), lo que permite ejecutar un MoE de 35B en local sin depender de CUDA.
- Generación de código en pipelines CI/CD: el tool calling y el contexto largo permiten integrarlo en flujos que leen logs, aplican cambios y ejecutan pruebas dentro de una única sesión.
- Investigación sobre cuantización MoE: la combinación de offloading de PLE a RAM y cuantización mixta (MQ4 para expertos, Q8 para atención) sirve como referencia para estudiar el equilibrio entre VRAM y calidad en modelos MoE.

## Benchmarks y rendimiento

La model card incluye una comparativa A/B sobre el conjunto `hard` de 12 tareas de `wolfiesch/omp-lora` (11 ejecutables sin Go, 1 repetición), con `omp/19.4.9`, Hipfire beta (`2e6d171c` + parches), DFlash2 en modo `auto` y `effort = "low"`, ejecutada en 1× AMD Radeon AI PRO R9700 (`gfx1201`). La tabla de resultados está truncada en la información proporcionada, por lo que no se dispone de los valores numéricos finales.

| Metrica | Stock Qwen4-35B-A3B | Qwen4-35B-A3B + omp-v3 | Delta |
|---|---|---|---|
| Suite `hard` (12 tareas, 11 ejecutables) | no disponible (tabla truncada) | no disponible (tabla truncada) | no disponible |

Para resultados de SWE-bench Verified (500 tareas) sobre `omp-v3`, la model card remite al repositorio `wolfiesch/omp-lora`. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: ~31,3 / 31,9 GiB en vivo en una GPU de 32 GB con contexto de 192K, visión y DFlash2 (16,3 GiB de expertos enrutados + 2,8 GiB de pesos no expertos + ~11,8 GiB de KV cache, visión, DFlash2 y runtime).
- RAM del sistema: 32 GB o más para la tabla PLE residente en host (21,76 GB Q8_0, 128 shards).
- GPU recomendada: AMD Radeon AI PRO R9700 (`gfx1201`), única GPU validada en la model card. No hay datos sobre otras GPU AMD o NVIDIA.
- Cabe en GPU de consumo: sí, en GPU de 32 GB; con `max_seq` más corto o sin visión, el requisito de VRAM disminuye. Solo texto permite `max_seq = 262144` (256K).
- Opciones de despliegue: Hipfire (`warpfront/hipfire` beta >= `2e6d171cbeb5`) con configuración `models.toml` y `dflash-drafts.conf`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa (MTP + DFlash2) está activada por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-omp-v3-hipfire | 35B totales / 3B activos | 192K (visión) / 256K (texto) | Suite `hard` truncada; SWE-bench en `wolfiesch/omp-lora` | Apache 2.0 | Hugging Face, formato Hipfire |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | Referencia A/B en la suite `hard` | Apache 2.0 (según build) | Hugging Face |
| wolfiesch/Qwen4-35B-A3B-omp-v3-lora | LoRA sobre Qwen4-35B-A3B | no disponible | SWE-bench Verified (500 tareas) en `wolfiesch/omp-lora` | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como todo LLM, requiere verificación en producción.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto máximo es 192K con visión y 256K solo texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del LoRA fusionado.
- El sidecar de visión `qwen4-35b-a3b-vision.hfq` debe mantenerse en un directorio `vision-sidecars/` separado pasado vía `HIPFIRE_VISION_SIDECAR`; si se coloca junto a archivos `.mq4*` en `models/`, Hipfire lo autodescubre y falla en el pre-warm.
- La visión con tool calling y sesiones multi-imagen requiere aplicar los parches `0001-qwen4-moe-vision.patch` y `0002-qwen4-vl-tools.patch` sobre Hipfire beta; sin ellos, el descubrimiento automático de sidecars falla.
- Hipfire rechaza data URIs `image/webp` con HTTP 400; con `oh-my-pi` hay que definir `OMP_NO_WEBP=1`.
- El nivel de razonamiento `medium` es rechazado por Qwen4; solo se aceptan `low`, `high` y `xhigh`.
- Límite de 256 herramientas por petición en Hipfire.
- Dependencia fuerte del ecosistema Hipfire y de GPU AMD `gfx1201`; no hay soporte documentado para CUDA ni para otros runtimes.
- La tabla de benchmarks de la model card está truncada, por lo que no se pueden confirmar las ganancias del LoRA `omp-v3` en la suite `hard`.

## Enlaces

- Hugging Face: https://huggingface.co/Signalistics/Qwen4-35B-A3B-omp-v3-hipfire
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA `omp-v3`: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Cabezal especulativo MTP: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Repositorio Hipfire: https://github.com/warpfront/hipfire
- Repositorio de build y notas: https://github.com/Signalistics/qwen4-35b-omp-hipfire
- Borrador DFlash2: https://huggingface.co/hipfire-models/qwen4-35b-a3b
- Suite de evaluación `omp-lora`: https://github.com/wolfiesch/omp-lora
