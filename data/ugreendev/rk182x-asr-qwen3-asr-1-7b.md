# UGREENDEV/RK182X-ASR-Qwen3-ASR-1.7B

## Resumen

UGREENDEV/RK182X-ASR-Qwen3-ASR-1.7B es un repositorio de artefactos de despliegue en formato GGUF/RKNN derivados del modelo de reconocimiento automatico de voz Qwen3-ASR-1.7B, originalmente desarrollado por el equipo Qwen. El repositorio lo publica el usuario UGREENDEV y su proposito no es ofrecer un modelo nuevo, sino proporcionar configuraciones listas para ejecutar el ASR sobre los NPU de la familia Rockchip RK1828 con el runtime RKNN v1.2.0.

El paquete incluye dos variantes: una offline, con encoder de audio en fp16 y modelo de lenguaje cuantizado en w4a16 con KVCache int4, y otra online (streaming) con un encoder_online adicional en fp16. Ambas comparten la arquitectura de lenguaje con 8192 tokens de contexto y usan 4 nucleos NPU para el encoder y 4 para el LLM. El repositorio ocupa 5,5 GB e incluye sumas SHA-256 para verificar la integridad antes del despliegue.

Es relevante porque permite llevar un modelo ASR de 1,7B parametros a hardware embebido Rockchip RK1828 con cuantizacion agresiva (pesos 4 bits, activaciones 16 bits, KV cache 4 bits) y soporte tanto de transcripcion por lotes como de reconocimiento en streaming, algo poco habitual en el ecosistema de modelos ASR abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + LLM (derivado de Qwen3-ASR-1.7B); configuracion RKNN para NPU RK1828 |
| Parametros totales | 1,7 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (LLM) |
| Tipos de cuantizacion | Encoder: fp16; LLM: w4a16; KVCache: int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / RKNN (artefactos de despliegue para RKNN Runtime v1.2.0) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B sigue una arquitectura encoder-decoder de reconocimiento automatico de voz: un encoder de audio que procesa la senal y un LLM (basado en la familia Qwen3, con tokenizer Qwen3-0.6B) que genera la transcripcion. En este repositorio los pesos se han convertido a artefactos RKNN para ejecutarse sobre NPU RK1828, con el encoder en fp16 y el LLM en cuantizacion w4a16 (pesos de 4 bits, activaciones de 16 bits), y KVCache en int4.

La variante offline procesa el audio completo en una pasada, mientras que la variante online incorpora un encoder_online adicional para reconocimiento en streaming. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card solo documenta la conversion y el despliegue, no el entrenamiento del modelo base.

## Capacidades

- Reconocimiento automatico de voz (ASR) en modo offline (transcripcion de audio completo).
- Reconocimiento en streaming (variante online con encoder_online).
- Contexto de 8192 tokens en el LLM, util para audios largos o prompts de contexto.
- Ejecucion sobre NPU Rockchip RK1828 con runtime RKNN v1.2.0.
- Cuantizacion w4a16 con KVCache int4 para reducir huella de memoria.
- Verificacion de integridad mediante SHA-256 incluida en el repositorio.
- Soporte de descarga selectiva por configuracion via `hf download` y `snapshot_download`.
- No se documentan capacidades de tool calling, agentes, vision ni multilingueismo en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones en dispositivos embebidos: la variante offline permite procesar grabaciones completas en un NPU RK1828 con 8k tokens de contexto, adecuada para actas y notas de voz sin depender de la nube.
- Subtitulado en tiempo real en hardware local: la variante online con encoder_online esta pensada para streaming, lo que permite generar subtitulos conforme llega el audio en dispositivos con RK1828.
- Asistentes de voz en electrodomesticos o dispositivos IoT: el bajo consumo del NPU y la cuantizacion w4a16 hacen viable integrar ASR en productos de consumo con recursos limitados.
- Dictado por voz en aplicaciones de escritorio o moviles con SoC Rockchip: el modelo se ejecuta localmente sobre el NPU, evitando enviar audio a servidores externos por privacidad.
- Pipelines de transcripcion por lotes en edge: con la configuracion offline y 4 nucleos NPU para encoder y 4 para LLM se pueden procesar colas de audios en un dispositivo dedicado.
- Sistemas de atencion al cliente en kioscos: la transcripcion local con contexto de 8k tokens permite capturar consultas largas y alimentar un LLM posterior sin salir del dispositivo.
- Analisis de llamadas o grabaciones en entornos con requisitos de soberania de datos: al ejecutarse en hardware local con licencia Apache 2.0, se evita la dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el repo ocupa 5,5 GB e incluye dos configuraciones (offline y online). Con LLM en w4a16 y KVCache int4, la huella en memoria del LLM es reducida, pero el encoder en fp16 y los artefactos de despliegue anaden peso.
- GPU recomendadas: no aplica; el modelo esta orientado a NPU Rockchip RK1828 con RKNN Runtime v1.2.0.
- Compatibilidad con GPU consumer: no disponible; no se documenta ejecucion en CUDA/ROCm.
- Opciones de despliegue: RKNN Runtime v1.2.0 sobre chips RK1828; descarga via `hf download` o `snapshot_download`; verificacion con `sha256sum -c SHA256SUMS`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-ASR-Qwen3-ASR-1.7B | 1,7B | 8192 | Apache 2.0 | Hugging Face (692 descargas) | Artefactos RKNN para NPU RK1828, offline y online |
| Qwen/Qwen3-ASR-1.7B | 1,7B | no disponible | Apache 2.0 | Hugging Face (modelo base) | Modelo ASR original de Qwen; este repo es un derivado convertido |
| Otros ASR open source (p. ej. Whisper) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta restringido a chips Rockchip RK1828 con RKNN Runtime v1.2.0; no es portable a GPU o CPU sin reconversion.
- Los artefactos son derivados convertidos del modelo base Qwen3-ASR-1.7B; los terminos de copyright y licencia upstream siguen aplicando.
- No se documentan idiomas soportados ni sesgos conocidos en la model card.
- Riesgo de alucinacion en transcripciones con audio ruidoso o fuera de dominio: no se aportan metricas de WER.
- La cuantizacion w4a16 y KVCache int4 pueden degradar la precision respecto al modelo base en fp16/bf16.
- Es obligatorio usar archivos de la misma configuracion y verificar SHA-256 antes del despliegue.
- No se documentan capacidades de tool calling, agentes ni vision.
- El pipeline no esta definido en la ficha de Hugging Face, lo que puede complicar la integracion automatica con librerias estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-ASR-Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
