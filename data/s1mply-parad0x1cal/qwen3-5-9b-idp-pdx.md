# s1mply-parad0x1cal/Qwen3.5-9B-IDP-PDX

## Resumen

Qwen3.5-9B-IDP-PDX es un contenedor `.pdx v2` derivado del modelo `Qwen/Qwen3.5-9B` del equipo Qwen (Alibaba Cloud), publicado por el usuario s1mply-parad0x1cal bajo licencia Apache 2.0. No se trata de un checkpoint convencional de Transformers, ni de un GGUF para llama.cpp, Ollama o LM Studio, ni de un formato compatible con vLLM: es una imagen de runtime estática y empaquetada para el motor propietario Paradox Engine v2, que requiere la herramienta `paradox-run` (versión 0.5.1 o superior) para ejecutarse.

El contenedor empaqueta el modelo base en una arena de GPU estática de 5.169.451.008 bytes (aproximadamente 4,81 GiB) y está diseñado para ejecutar una ventana de contexto de 32.768 tokens en GPUs NVIDIA (`sm_61` a `sm_120`) y AMD Wave32 (`gfx1030` a `gfx1201`). La model card reporta métricas de rendimiento y telemetría energética medidas sobre dos aceleradores concretos, una GTX 1070 FE y una RX 6900 XT, lo que lo sitúa en el nicho de despliegue de inferencia de bajo nivel sobre hardware de consumo.

Su relevancia es limitada y muy específica: no aporta pesos nuevos ni fine-tuning sustantivo, sino un formato de empaquetado alternativo con supuestas ventajas de velocidad en modo estocástico (`Hot K=6`) y control de consumo en reposo. Para cualquier uso fuera del ecosistema Paradox Engine, el modelo no es directamente utilizable, por lo que debe considerarse una variante de despliegue más que un modelo distinto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); empaquetado en contenedor `.pdx v2` de Paradox Engine |
| Parametros totales | 9B (según el nombre del modelo base; no se detalla desglose en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (el contenedor `.pdx` es un bundle propietario; no se especifican cuantizaciones GGUF/INT4/INT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pdx v2` (contenedor binario propietario); incluye `tokenizer.json` y `SHA256SUMS`; no es safetensors, GGUF ni un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen3.5-9B`, un transformer de 9.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba Cloud. La model card de este contenedor no describe la arquitectura interna del modelo base (número de capas, dimensiones ocultas, atención, etc.), ni los datos de entrenamiento, ni si hubo fases de RLHF o DPO. Toda esa información debe consultarse en la model card original de Qwen3.5-9B, que no forma parte de la información proporcionada.

La innovación técnica de este artefacto no está en el modelo, sino en el runtime: un contenedor `.pdx v2` que se presenta como una "arena estática" con captura de CUDA Graphs y un modo de decodificación estocástica denominado `Hot K=6` (con `T=0.6` y `top_p=0.95`), que según la model card multiplica el throughput respecto al modo codicioso (`K=0`). También incluye gestión de estados de potencia en GPUs NVIDIA (transiciones `P2 -> P5 -> P8` y consumo en reposo de 4,894 W medido con `nvmlDeviceGetTotalEnergyConsumption`). No se documentan detalles sobre el dataset de entrenamiento ni sobre técnicas de alineación.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5-9B; la model card no detalla capacidades específicas.
- Código y matemáticas: presumiblemente soportadas por el modelo base, aunque no se documentan explícitamente en esta ficha.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no se listan).
- Capacidades especiales: modo de decodificación estocástica `Hot K=6` con `T=0.6` y `top_p=0.95`; telemetría energética por token (`J/tok`); ejecución con contexto de 32.768 tokens en una arena estática de ~4,81 GiB.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Despliegue en hardware de consumo antiguo: el contenedor permite ejecutar un modelo de 9B con contexto de 32.768 tokens en una GTX 1070 FE (arquitectura Pascal, `sm_61`) dentro de una arena de ~5,17 GiB, lo que lo hace adecuado para estaciones de trabajo con GPUs de gama media-alta de generaciones anteriores.
- Inferencia de bajo consumo en reposo: el worker `paradox-run --serve --coexist` baja a 4,894 W en estado cargado-inactivo, lo que resulta útil en servidores que deben mantener el modelo residente sin disparar el consumo energético entre peticiones.
- Evaluación comparativa de runtimes: sirve para medir el rendimiento del motor Paradox Engine frente a llama.cpp o vLLM sobre el mismo modelo base, usando las métricas de `tok/s` y `J/tok` publicadas.
- Prototipado en GPUs AMD RDNA2/RDNA3: la compatibilidad con `gfx1030..gfx1201` (Wave32) permite desplegar el modelo en tarjetas como la RX 6900 XT, donde la model card reporta 215,14 tok/s en modo `Hot K=6`.
- Reproducción de benchmarks de eficiencia energética: la telemetría `J/tok` (1,9190 J/tok en GTX 1070 FE, 1,1562 J/tok en RX 6900 XT) permite construir comparativas de coste energético por token entre backends CUDA y HIP.
- Integración en pipelines con verificación de integridad: el repo incluye `SHA256SUMS` y un manifiesto `manifests/models.json` con revisión fijada, lo que facilita despliegues reproducibles en entornos con requisitos de auditoría.

## Benchmarks y rendimiento

La model card solo publica métricas de throughput y energía, no resultados de calidad (MMLU, HumanEval, GSM8K, etc.).

| Backend / objetivo | Contexto | Estocástico `K=0` | Estocástico `Hot K=6` (`T=0.6`, `top_p=0.95`) | Energía `Hot K=6` |
|---|---:|---:|---:|---:|
| GTX 1070 FE (`cuda/sm_61`) | 32.768 | 29,12 tok/s | 72,11 tok/s (2,477x) | 1,9190 J/tok (1,8578 J/tok greedy) |
| RX 6900 XT (`hip/gfx1030`) | 32.768 | 69,27 tok/s | 215,14 tok/s (3,106x) | 1,1562 J/tok (1,1175 J/tok greedy) |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: arena estática de 5.169.451.008 bytes (~4,81 GiB); la model card menciona 5,17 GiB en el worker CUDA residente.
- GPUs soportadas: NVIDIA `sm_61` a `sm_120` (Pascal a Blackwell) y AMD Wave32 `gfx1030` a `gfx1201` (RDNA2 a RDNA4).
- GPUs verificadas en la model card: GTX 1070 FE (CUDA) y RX 6900 XT (HIP).
- Cabe en GPU de consumo: sí, al menos en GTX 1070 FE y RX 6900 XT según las mediciones publicadas.
- Opciones de despliegue: exclusivamente `paradox-run` (>= 0.5.1) con `paradox-probe` (v0.2.1) para verificación y calificación; no es compatible con vLLM, llama.cpp, Ollama, LM Studio ni Transformers.
- Latencia y throughput: 72,11 tok/s en GTX 1070 FE y 215,14 tok/s en RX 6900 XT en modo `Hot K=6`; 29,12 y 69,27 tok/s respectivamente en modo codicioso.
- Consumo en reposo: 4,894 W en GTX 1070 FE con driver NVIDIA 580.196.07, medido durante 180 s con `nvmlDeviceGetTotalEnergyConsumption`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-IDP-PDX | 9B | 32.768 | `.pdx v2` (Paradox Engine) | Apache 2.0 | Solo con `paradox-run` |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | safetensors (Transformers) | Apache 2.0 | Hugging Face, vLLM, TGI |
| Otros contenedores `.pdx` del mismo autor | no disponible | no disponible | `.pdx v2` | Apache 2.0 | Solo con `paradox-run` |

La comparativa con alternativas de la misma categoría (mismo tamaño o misma tarea) no está disponible en la información proporcionada más allá del propio modelo base.

## Limitaciones y advertencias

- Formato propietario: el contenedor `.pdx v2` no es compatible con el ecosistema estándar (Transformers, vLLM, llama.cpp, Ollama, LM Studio); requiere `paradox-run` >= 0.5.1.
- Licencia: Apache 2.0 heredada del modelo base, con obligaciones de atribución recogidas en `LICENSE` y `NOTICE`; el uso comercial del contenedor está permitido siempre que se respeten esas condiciones.
- Idiomas: no se especifican, por lo que no se puede garantizar cobertura multilingüe.
- Sesgos y alucinaciones: no documentados en la model card; deben asumirse los del modelo base Qwen3.5-9B.
- Sin benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar la degradación (si la hay) respecto al modelo base.
- Métricas limitadas a dos GPUs: las cifras de throughput y energía solo están verificadas en GTX 1070 FE y RX 6900 XT; el rendimiento en otras arquitecturas (Ada, Blackwell, RDNA4) no está cuantificado.
- Madurez del proyecto: el repo tiene 0 descargas y 0 likes, y la librería `paradox-engine` no es un estándar de la industria, lo que implica riesgo de mantenimiento y soporte.
- Advertencia de seguridad: la model card incluye un aviso explícito de que el contenedor no es un GGUF ni un checkpoint de Transformers; intentar cargarlo con herramientas estándar fallará.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Qwen3.5-9B-IDP-PDX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Paradox Engine (referenciado en la model card, ruta `docs/power-tuning.md`): no disponible como URL directa en la información proporcionada.
