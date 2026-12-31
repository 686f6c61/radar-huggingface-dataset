# vok-sh/Qwen3.8-Flash-Next-GizStack

## Resumen
Qwen3.8-Flash-Next-GizStack (publicado también como Qwen3.8-Flash-Next-Vok) es una adaptación cuantizada del modelo multimodal Qwen3.8-Flash-Next de Qwen, derivada a su vez de la versión NVFP4 de NVIDIA, destinada a ejecutarse localmente con el motor Vok. El autor del repositorio es vok-sh, y el formato de pesos propietario de Vok impide cargarlo con transformers, vLLM, SGLang o llama.cpp.

Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 125.000 millones de parámetros totales y 6.000 millones activos por token, capaz de procesar texto e imágenes. Incorpora un borrador MTP integrado para decodificación especulativa y cuantización FP4 en expertos enrutados y capas lineales, además de n-gramas con hash en Q4_0.

Su relevancia radica en que permite ejecutar un modelo de 125B al alcance de una GPU de escritorio de 32 GB (con 96-128 GB de RAM mediante tiering automático) o de una GPU profesional de 96 GB en modo residente, con una velocidad medida de 237,4 tokens por segundo en una RTX PRO 6000 Blackwell. Está orientado a desarrolladores que buscan un stack local compatible con las API de OpenAI y Anthropic, con soporte de MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal texto+imagen, con borrador MTP para decodificación especulativa |
| Parametros totales | 125.000 millones (según la model card: "125 billion weights") |
| Parametros activos | 6.000 millones por token |
| Longitud de contexto | Hasta 65.536 tokens en los ejemplos de configuración (`--context 65536`); también soporta 32.768 |
| Tipos de cuantizacion | Vok FP4 en expertos enrutados y lineares; Q4_0 en n-gramas con hash; KV cache en Q8 o Q4 (`--kv 8` / `--kv 4`) |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja) y multilingüe |
| Licencia | Pesos: NVIDIA Open Model License + Qwen Community License 1.0; runtime Vok: Apache-2.0 |
| Formato de pesos | Safetensors con layout propietario de Vok (rama `fp4`); no cargable directamente en transformers, vLLM, SGLang ni llama.cpp |

Tamaño del repositorio: 103,3 GB (96,2 GiB), desglosado en 72,09 GB de modelo, 28,80 GB de n-gramas Q4_0, 1,51 GB de MTP y 898 MB de visión.

## Arquitectura y entrenamiento
El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos con 125.000 millones de parámetros totales y 6.000 millones activos por token. La versión GizStack sustituye la carga mediante Vok: los pesos se almacenan en FP4 para expertos enrutados y capas lineales, mientras que un módulo de n-gramas con hash cuantizado en Q4_0 (28,80 GB) complementa la decodificación especulativa. El borrador MTP integrado (1,51 GB) predice tokens futuros que el modelo verifica, habilito en modo residente de 96 GB (`--draft mtp`) y desactivable en modo tiered (`--drafts 0`).

El componente de visión se carga bajo demanda desde `visual.safetensors` (898 MB) y puede desactivarse con `--no-vision`. La conversión se realiza a partir de `nvidia/Qwen3.8-Flash-Next-NVFP4` y `Qwen/Qwen3.8-Flash-Next`. No se dispone de información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en inglés, chino, coreano y japonés, con soporte multilingüe adicional.
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`): descripción, respuesta a preguntas sobre imágenes y conversación visual.
- Decodificación especulativa mediante MTP integrado para acelerar la generación.
- Compatibilidad con API de OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y API nativa de Anthropic (`/v1/messages`).
- Soporte de MCP (Model Context Protocol) en el endpoint `/mcp`, habilitando tool calling y uso de herramientas externas.
- Integración con Claude Code mediante `vok connect claude`.
- Ejecución local con gestión de VRAM y liberación de memoria (`/v1/sleep`, `/v1/wake`).
- Modo tiered automático: GPU + RAM del sistema para ejecutar modelos que no caben enteros en VRAM.

## Casos de uso
- Asistente de código local con Claude Code: el modelo expone la API de Anthropic y permite conectarse a Claude Code mediante `vok connect claude`, ofreciendo generación de código y razonamiento multi-paso en local sin enviar datos a la nube.
- Procesamiento de documentos con imágenes: gracias a su capacidad visión-texto, puede responder preguntas sobre capturas, diagramas o documentos escaneados en flujos de extracción de información, con hasta 65.536 tokens de contexto.
- Atención al cliente multilingüe: soporta inglés, chino, coreano y japonés en conversaciones multi-turno, adecuado para entornos con usuarios de Asia Oriental y contexto largo.
- Integración de agentes con herramientas externas: el endpoint MCP permite conectar el modelo a servidores de herramientas, habilitando agentes que consultan APIs, bases de datos o ejecutan acciones.
- Servidores locales compatibles con OpenAI: cualquier cliente existente (SDKs, frameworks de agentes) puede apuntar a `http://127.0.0.1:8000/v1/chat/completions` sin cambios de código.
- Despliegue en estación de trabajo con GPU de 32 GB: mediante tiering automático entre GPU (RTX 5090) y 128 GB de RAM, se puede servir un modelo de 125B con 16 slots y contexto de 32K-64K.
- Generación de código en pipelines internos: la velocidad medida de 255,2 tokens/s en RTX PRO 6000 para código permite usarlo como backend de completado en herramientas de desarrollo locales.
- Razonamiento con ahorro de memoria: la liberación de VRAM (`/v1/sleep`) permite compartir una única GPU entre el modelo y otras cargas bajo demanda.

## Benchmarks y rendimiento

Datos de velocidad publicados por el autor en VokBench (un chat, generación de prosa y código):

| GPU | Un chat, prosa (tok/s) | Un chat, código (tok/s) | Fecha |
|---|---:|---:|---|
| RTX PRO 6000 Blackwell Server Edition | 237,4 | 255,2 | 2026-12-13 |
| RTX 5090 | 94,6 | (dato truncado en la información disponible) | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de velocidad.

## Requisitos de hardware
- VRAM: 96 GB para modo 100 % residente con MTP, o 32 GB de VRAM + 96-128 GB de RAM del sistema en modo tiered automático.
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition (96 GB, modo residente), RTX 5090 (32 GB, modo tiered), H100 y Strix Halo medidos por el equipo de Vok.
- GPUs reportadas por usuarios: RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800, RTX 5060 Ti, RTX 3080 Ti, RTX 3060, A10, DGX Spark y M4 Pro.
- Sin probar: RTX 5070/5070 Ti, RTX 4060/4070, RTX 3070/3080, RTX 20, GTX 16, GTX 10, A100, H200, B200, RX 9070, RX 7000, RX 6000, Instinct MI300X, Apple M1-M5.
- No soportado todavía: Intel Arc y Windows on ARM.
- Despliegue: exclusivamente mediante el runtime Vok (`vok >= 0.4.6`, Apache-2.0). No es compatible con vLLM, SGLang, llama.cpp ni transformers.
- Ajuste de memoria: reducir `--slots`, `--context` o `--kv`, o añadir `--drafts 0 --no-vision`.
- Throughput medido: 237,4 tok/s en prosa y 255,2 tok/s en código sobre RTX PRO 6000 Blackwell; 94,6 tok/s en prosa sobre RTX 5090.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato/ejecución | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GizStack | 125B | 6B | 65.536 | Safetensors Vok FP4, solo Vok | NVIDIA Open Model License + Qwen Community License 1.0 |
| Qwen/Qwen3.8-Flash-Next (base) | 125B (según model card) | 6B | no disponible en la información proporcionada | Pesos originales (no especificado) | Qwen Community License 1.0 |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | no disponible | NVFP4 | NVIDIA Open Model License |

No se dispone de información sobre modelos comparables de otros fabricantes en el mismo rango de tamaño y tarea. La diferencia clave de GizStack frente al base es su formato de cuantización FP4 y la integración con el runtime Vok para ejecución local.

## Limitaciones y advertencias
- Formato propietario: no es directamente cargable por transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y obliga a usar el runtime Vok.
- Licencia restrictiva: los pesos combinan NVIDIA Open Model License y Qwen Community License 1.0, con condiciones comerciales que deben revisarse antes de uso en producción.
- Idiomas: cobertura documentada en inglés, chino, coreano y japonés; el español no figura entre los idiomas soportados declarados.
- Modo tiered: requiere 32 GB de VRAM más 96-128 GB de RAM, y obliga a desactivar el borrador MTP (`--drafts 0`), reduciendo el rendimiento.
- Visión opcional: el componente visual se carga bajo demanda y en las configuraciones de ejemplo se desactiva con `--no-vision`; su impacto en VRAM adicional no está cuantificado.
- Riesgo de alucinación: propio de los modelos de lenguaje y no cuantificado en la información disponible.
- Rendimiento no medido en la mayoría de GPUs: solo se han publicado tasas de tokens por segundo para RTX PRO 6000 Blackwell y parcialmente RTX 5090.
- Cuantización FP4: puede degradar la precisión respecto a los pesos originales; no se han publicado benchmarks de calidad que lo cuantifiquen.
- Compatibilidad de hardware: Intel Arc, Windows on ARM y la mayoría de modelos RTX 20/30 y AMD no están testeados; las tarjetas RTX 20, GTX y RX 6000 son más lentas.

## Enlaces
- Hugging Face: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-GizStack
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base NVIDIA NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Repositorio del runtime Vok: https://github.com/vok-sh/vok
- Instalación de Vok: https://vok.sh/install
- Bonus de modelos: https://vok.sh/packages
- Documentación de formato de pesos: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- VokBench del modelo: https://bench.vok.sh/models/qwen3.8-flash-next
- Run de benchmark RTX PRO 6000 (prosa): https://bench.vok.sh/runs/run-01a26fae0624c2e98e29
- Run de benchmark RTX PRO 6000 (código): https://bench.vok.sh/runs/run-01a26fae0624e144a3fe
- Licencias de pesos: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-GizStack/blob/main/LICENSE
