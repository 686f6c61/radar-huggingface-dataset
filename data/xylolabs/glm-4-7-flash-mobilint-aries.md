# Xylolabs/GLM-4.7-Flash-Mobilint-ARIES

## Resumen
GLM-4.7-Flash-Mobilint-ARIES es una distribución cuantizada en formato `.mxqpack` del modelo zai-org/GLM-4.7-Flash, empaquetada por Xylolabs (autor Jiyong Youn) específicamente para la NPU Mobilint ARIES (MLA100). El modelo base es una arquitectura MoE lite (`glm4_moe_lite`) orientada a generación de texto en inglés y chino, con capacidad de razonamiento interno mediante etiquetas think.

La relevancia de este paquete radica en que permite ejecutar un modelo MoE de gran tamaño en un entorno limitado de memoria: el artefacto ocupa 16,09 GB en disco, requiere 14,58 GiB de DRAM en la NPU y emplea cuantización de expertos a 4 bits, atención a 6 bits y activaciones a 16 bits, por debajo de 4,5 bits por peso. El runtime (`mblt-open-runtime` v0.8.0 o superior) y el driver abierto (`aries-open-driver` v0.2.0 o superior) están disponibles en Linux x86-64, lo que convierte a este paquete en una alternativa viable para despliegue en hardware NPU de bajo consumo (18,3 W durante la decodificación).

La licencia es MIT, igual que la del modelo base, lo que permite uso comercial sin restricciones de tipo copyleft, siempre respetando los avisos de marca de Mobilint, Inc.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `glm4_moe_lite`), derivado de GLM-4.7-Flash |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos a 4 bits, atención a 6 bits, activaciones a 16 bits; formato `.mxqpack` (menos de 4,5 bits por peso en el pack) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.mxqpack` (empaquetado para NPU Mobilint ARIES MLA100) |
| Modelo base | zai-org/GLM-4.7-Flash (commit `7dd20894a6`) |
| Tamaño del repositorio | 16,1 GB |
| Hardware objetivo | NPU Mobilint ARIES (MLA100) |
| Runtime necesario | `mblt-open-runtime` v0.8.0+ y `aries-open-driver` v0.2.0+ (Linux x86-64) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo subyacente es zai-org/GLM-4.7-Flash, clasificado en el model card como `glm4_moe_lite`, es decir, una variante de arquitectura Mixture-of-Experts con un número reducido de expertos activos por token. Xylolabs no reentrena el modelo: aplica un proceso de cuantización post-entrenamiento (el repositorio de referencia del autor se llama `tensix-bfp-gptq`, lo que apunta a GPTQ con representación de punto flotante tipo BFP) y empaqueta los pesos en el contenedor `.mxqpack` que consume el runtime de ARIES.

La cuantización es heterogénea por tipo de capa: expertos a 4 bits, proyecciones de atención a 6 bits y activaciones a 16 bits. No se incluye en el pack el drafter MTP (Multi-Token Prediction) del modelo original, porque el runner de ARIES decodifica sin decodificación especulativa. Tampoco se documentan en la información disponible detalles sobre composición del dataset de entrenamiento, tokens vistos ni si el modelo base empleó RLHF o DPO.

## Capacidades
- Generación de texto autorregresiva en inglés y chino.
- Modo de razonamiento opcional mediante etiquetas think: por defecto el runner responde de forma directa y `--thought-stub false` activa el modo de pensamiento.
- Adecuado para tareas de chat y respuesta a instrucciones de un solo turno con prompts cortos (el benchmark usa prompts de 128 tokens y 512 tokens generados).
- Soporte de cuantización agresiva (menos de 4,5 bits por peso) manteniendo coherencia con el original FP32, medida por divergencia KL.
- Ejecución en NPU con consumo eléctrico bajo (18,3 W en decodificación), apta para dispositivos conectados por USB4.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso
- Inferencia local en un dispositivo con NPU Mobilint ARIES: el pack está pensado para entornos limitados de memoria (14,58 GiB de DRAM en la NPU), por lo que encaja en estaciones de trabajo o dispositivos conectados por USB4 donde no es posible cargar el modelo original en FP16.
- Asistente de chat bilingüe inglés-chino en un edge device: el modelo responde instrucciones directas con baja latencia energética, útil en aplicaciones de escritorio o kiosko con alimentación reducida.
- Evaluación de cuantización para investigación: los datos de KL frente al FP32 original (0,0308 en WikiText-2 y 0,0386 en chat) permiten estudiar la degradación introducida por cuantizar expertos a 4 bits y atención a 6 bits.
- Prototipado de pipelines MoE en NPU: integrable vía `aries-rt pack-llm` con flags como `--chat`, `--max-tokens` y `--thought-stub`, útil para validar flujos de generación antes de portar a producción.
- Razonamiento ligero en modo think: activando el pensamiento interno con `--thought-stub false` se pueden resolver tareas que requieren varios pasos, dentro de los límites de memoria y velocidad del dispositivo.
- Despliegue de bajo consumo en campo: con 18,3 W en decodificación y un rendimiento de 8,96 tok/s, el caso típico es un asistente on-premise desconectado de la nube en entornos con restricciones de energía o conectividad.
- Reproducción de benchmarks de cuantización: el paquete incluye `BENCHMARKS.md`, CSV y MANIFEST para replicar las métricas KL y Top-1 sobre WikiText-2 y chat.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tamaño del pack | 16,09 GB |
| DRAM de la NPU | 14,58 GiB |
| KL vs FP32, WikiText-2 (246 tokens) | 0,0308 |
| KL vs FP32, chat (241 tokens) | 0,0386 |
| Top-1 WikiText-2 | 91,5 % |
| Top-1 chat | 90,9 % |
| Velocidad de decodificación | 8,96 tok/s |
| Tiempo hasta el primer token | 11,9 s |
| Consumo en decodificación | 18,3 W |

Condiciones del benchmark según el autor: 512 tokens generados tras un prompt de 128 tokens, tarjeta ARIES en un dock USB4, prompt leído token a token, consumo medido solo durante la decodificación. Las KL se calculan frente al original en FP32. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- NPU objetivo: Mobilint ARIES (MLA100), con al menos 14,58 GiB de DRAM libres para el pack.
- Almacenamiento: 16,09 GB para el archivo `.mxqpack` (el repositorio completo ocupa 16,1 GB).
- CPU/host: Linux x86-64; el runtime `mblt-open-runtime` v0.8.0+ y el driver `aries-open-driver` v0.2.0+ se instalan mediante script oficial.
- No se especifican GPUs concretas: el artefacto está empaquetado exclusivamente para la NPU ARIES y no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Conectividad: el benchmark reportado se realizó con la tarjeta en un dock USB4.
- Rendimiento observado: 8,96 tok/s en decodificación, 11,9 s hasta el primer token y 18,3 W de consumo en decodificación, con prompts de 128 tokens procesados token a token.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Hardware | Formato |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Mobilint-ARIES | MoE `glm4_moe_lite`, expertos 4-bit / atención 6-bit | no disponible | MIT | NPU Mobilint ARIES (MLA100) | `.mxqpack` |
| zai-org/GLM-4.7-Flash (original) | MoE `glm4_moe_lite` | no disponible | MIT | GPU de propósito general | Pesos originales (no especificado) |
| Otras alternativas MoE ligeras de 2026 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada con datos es frente al original FP32 de GLM-4.7-Flash, con las diferencias de KL y Top-1 ya recogidas en la sección de benchmarks. No se dispone de información sobre otros modelos cuantizados comparables.

## Limitaciones y advertencias
- El pack está diseñado exclusivamente para la NPU Mobilint ARIES (MLA100) con el runtime `mblt-open-runtime`; no es portable a GPUs convencionales ni a otros runtimes de inferencia.
- El drafter MTP del modelo original no está incluido: no se puede aplicar decodificación especulativa con este pack.
- La cuantización agresiva (expertos a 4 bits, atención a 6 bits) introduce divergencia respecto al FP32 original, medida por KL (0,0308 / 0,0386); en tareas sensibles a la precisión conviene validar la degradación.
- Rendimiento limitado: 8,96 tok/s en decodificación y 11,9 s hasta el primer token en las condiciones del benchmark. El prompt se procesa token a token, lo que penaliza prompts largos.
- Idiomas soportados únicamente inglés y chino.
- No se documenta longitud de contexto máxima soportada; los benchmarks solo cubren prompts de 128 tokens.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no deben asumirse.
- Riesgo de alucinación y sesgos: no se detalla el dataset de entrenamiento del modelo base ni su composición, por lo que no hay información sobre sesgos conocidos.
- Licencia MIT, permisiva para uso comercial, pero el propio autor aclara que el proyecto es comunitario e independiente y no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas de Mobilint, Inc.
- Requiere Linux x86-64 y versiones mínimas concretas de driver y runtime (`aries-open-driver` v0.2.0+, `mblt-open-runtime` v0.8.0+); versiones anteriores pueden no cargar el pack.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no hay validación comunitaria externa documentada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Mobilint-ARIES
- Modelo base GLM-4.7-Flash: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio del runtime `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio del driver `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Repositorio de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalación del runtime: https://raw.githubusercontent.com/XylolabsInc/mblt-open-runtime/v0.8.0/scripts/install.sh
- Documentos mencionados en la model card (en el repositorio del modelo): `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `UPSTREAM_MODEL_CARD.md`, `NOTICE`
- Repositorio de activos de marca: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/main/assets
