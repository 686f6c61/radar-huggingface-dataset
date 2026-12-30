# Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model es una distribución de despliegue (bundle) que permite ejecutar el modelo Qwen/Qwen2.5-14B-Instruct-1M sobre aceleradores Tenstorrent Blackhole `P150` mediante el stack de software de Xylolabs (tensix-runner, tensix-kernels y `tt-model` de Tenstorrent). No es un modelo afinado con pesos propios nuevos: empaqueta los pesos del modelo base en formato bfp4-packed (13,76 GB) junto con scripts de instalación, manifiesto y servidor HTTP compatible con la API de OpenAI.

El modelo base es Qwen2.5-14B-Instruct-1M, un transformer decoder-only de 14.000 millones de parámetros con ventana de contexto extendida a 1M de tokens, ajustado para instrucciones. La relevancia de esta ficha reside en que ofrece una vía de ejecución sobre hardware alternativo a GPU (Blackhole P150 de Tenstorrent) con cuantización bfp4, mediciones de rendimiento publicadas en QuietBox 2 y un flujo de despliegue reproducible mediante `tt-model`.

La ficha se ha creado el 21 de diciembre de 2026 y actualizado el 29 de diciembre de 2026. El bundle se publica bajo licencia Apache-2.0 tanto en scripts como en pesos (heredada del modelo base). No cuenta con descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ejecutado sobre TT-NN/ttnn 0.83.0 en Blackhole P150 |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens en el modelo base; `max_model_len = 4224` en el servidor de ejemplo |
| Tipos de cuantizacion | bfp4-packed (formato Tenstorrent); no se documentan otras cuantizaciones en el bundle |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (scripts y pesos) |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, 13.76 GB), cargados desde Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct-1M, un transformer decoder-only de 14B parámetros con RoPE y atención completa, ajustado para instrucciones y con extensión de contexto hasta 1M de tokens. La model card del bundle no detalla el pipeline de entrenamiento, la composición del dataset, el número de tokens, ni si hubo RLHF/DPO; esa información pertenece al modelo base y no se reproduce aquí.

La contribución específica de este bundle es la capa de ejecución: pesos empaquetados en bfp4-packed para el formato de datos de los Tensix cores de Blackhole, kernels compilados (tensix-kernels) y un runner (tensix-runner) que expone un servidor HTTP compatible con OpenAI. En el primer arranque se compilan kernels TT-NN por longitud de prompt en `.tt-cache`. El servidor está configurado como single-request (`max_num_seqs = 1`, `max_model_len = 4224`), por lo que no hay batching concurrente en la configuración publicada.

## Capacidades

- Generación de texto en modo instrucción (pipeline_tag: text-generation).
- Soporte de tool calling / function calling: el bundle incluye una comprobación `tt-model check --tools`; el changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de argumento y que los streams mantienen listas y ocultan stop strings.
- Capacidad de contexto extendida en el modelo base (hasta 1M tokens), sujeta al límite de `max_model_len` configurado en el servidor (4224 en el ejemplo publicado).
- API compatible con OpenAI para integración directa con clientes existentes.
- Ejecución sobre aceleradores Tenstorrent Blackhole P150 (1 chip) y P300 (2 chips según los perfiles medidos).
- No se documentan capacidades de visión, audio, ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Servicio de generación de texto en infraestructura Tenstorrent: desplegar Qwen2.5-14B-Instruct-1M en una QuietBox 2 o en un nodo P150 usando `tt-model serve`, aprovechando la API compatible con OpenAI para conectar clientes existentes sin reescritura.
- Inferencia en entornos con restricciones de acceso a GPU NVIDIA: usar Blackhole P150 como alternativa para cargas de generación de texto en instrucción con licencia Apache-2.0 y pesos cuantizados a bfp4.
- Automatización de tareas con llamadas a herramientas: aprovechar el soporte de tool calling verificado con `tt-model check --tools` para agentes sencillos que consulten APIs y devuelvan argumentos tipados correctamente.
- Evaluación de cuantización bfp4: comparar la divergencia KL y la precisión en respuestas frente al modelo base Qwen2.5-14B-Instruct-1M usando los datos publicados en el repositorio hermano Tenstorrent-Tensix.
- Prototipado de aplicaciones con contexto medio (hasta ~4K tokens en la configuración del servidor): resúmenes, extracción de datos y clasificación de texto con un solo request activo.
- Reproducción de rendimiento en QuietBox 2: usar los perfiles p150 y p300 publicados (TTFT, tokens/s, vatios, J/tok) como referencia para planificar capacidad y consumo en despliegues reales.
- Integración en pipelines con `tt-model` y agentes de programación: el quickstart permite a un agente de código ejecutar el bundle siguiendo las instrucciones de la model card.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 236.5 | 2,164.6 | 27.75 | 78.1 | 2.749 | 1 chip, bfp4-packed (d4096: 25.73) |
| p300 | 512 | 128 | 1 | 297.2 | 1,722.5 | 36.61 | - | - | 2 chips, bfp4-packed (d4096: 33.21) |

No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix para datos de divergencia KL y precisión de respuesta.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole P150 (1 chip) o P300 (2 chips). No se documenta soporte en GPU NVIDIA/AMD en esta ficha.
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11.
- Pesos: 13,76 GB en bfp4-packed.
- Software: `tt-model` (tenstorrent/tt-model-manager), SFPI 7.96.0 provisionado por `install.sh` si es necesario, `ttnn==0.83.0`.
- Hardware de referencia medido: QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- Latencia y throughput: ver tabla de rendimiento (TTFT 236,5 ms y 27,75 tok/s de generación en p150; TTFT 297,2 ms y 36,61 tok/s en p300, con ISL 512 y OSL 128).
- Opciones de despliegue: `tt-model pull --with-weights` y `tt-model serve --port 20000`; servidor HTTP compatible con OpenAI con `max_num_seqs = 1`.
- Consumo: 78,1 W y 2,749 J/tok en el perfil p150; no se reporta consumo del perfil p300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model | 14B | 1M (modelo base); 4224 en servidor de ejemplo | Apache-2.0 | Tenstorrent Blackhole P150/P300 via tt-model |
| Qwen/Qwen2.5-14B-Instruct-1M | 14B | 1M | Apache-2.0 | GPU (vLLM, TGI, etc.) |
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix | 14B | 1M | Apache-2.0 | Pesos bfp4-packed para stack Tenstorrent |
| Generico Qwen2.5-14B-Instruct (sin 1M) | 14B | 32K (según ficha de Qwen) | Apache-2.0 | GPU/CPU estándar |

El bundle comparte arquitectura y pesos con el modelo base; la diferencia está en el formato (bfp4-packed) y la pila de ejecución sobre Blackhole. No se dispone de comparativas de calidad frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Despliegue restringido a hardware Tenstorrent Blackhole (P150/P300) con Linux x86_64 y TT-KMD >= 2.11; no hay soporte documentado para GPU o CPU convencionales.
- El servidor publicado es single-request (`max_num_seqs = 1`), lo que limita el throughput concurrente.
- `max_model_len` por defecto en el servidor de ejemplo es 4224, muy inferior a los 1M tokens que soporta el modelo base; hay que ajustar la configuración para contextos largos.
- Cuantización bfp4: la reducción de precisión de los pesos implica posibles degradaciones en calidad frente al modelo en bf16/fp16; se referencia la evaluación KL en el repositorio hermano, no reproducida aquí.
- Primer arranque lento por compilación de kernels TT-NN por longitud de prompt en `.tt-cache`.
- No se documentan sesgos ni métricas de alucinación específicas del bundle; aplican los del modelo base Qwen2.5-14B-Instruct-1M.
- Idiomas soportados no disponibles en la información proporcionada; no asumir cobertura equivalente al modelo base sin verificar.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 permite uso comercial; mantener avisos de derechos de autor (LICENSE, NOTICE) de Jiyong Youn y Xylolabs Inc., y los del modelo base.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- XylolabsInc/tensix-runner: https://github.com/XylolabsInc/tensix-runner
- XylolabsInc/tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- XylolabsInc/tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
