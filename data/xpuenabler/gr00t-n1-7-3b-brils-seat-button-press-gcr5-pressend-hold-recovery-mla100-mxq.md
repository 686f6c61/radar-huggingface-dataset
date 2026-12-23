# xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery-mla100-mxq

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery-mla100-mxq es un paquete de pesos cuantizados en formato MXQ del modelo GR00T N1.7 de 3.000 millones de parametros, afinado para una tarea robótica muy concreta: pulsar un botón de asiento en un escenario BRILS y gestionar la recuperación tras mantener pulsado (press-end hold recovery). Lo publica el usuario xpuenabler y deriva del checkpoint `checkpoint-10000` del repositorio base `xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery` (revisión `0dbaf58`).

El interés de esta ficha no está en el modelo de lenguaje subyacente, sino en el proceso de despliegue: los pesos se han compilado con `qbcompiler 1.4.1` para el acelerador Mobilint MLA100 (ARIES, target `aries-rb`) siguiendo la guía `nota-github/xpu-vla-for-mla100`. El repositorio ocupa 22,1 GB e incluye cuatro bloques MXQ (vision, language, encode y denoise_step), scripts de verificación y registros de compilación.

Es relevante como ejemplo de flujo de trabajo para llevar un modelo de visión-lenguaje-acción (VLA) a hardware NPU propietario, pero debe tratarse con cautela: el propio autor indica que solo se ha completado la Parte 1 (compilación en GPU RTX 3090) y que los artefactos **no están verificados en un MLA100** (`verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GR00T N1.7; bloques separados vision, language, encode y denoise_step) |
| Parametros totales | 3B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint, compilado con qbcompiler 1.4.1); niveles de bits no disponibles |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiqueta `license: other`) |
| Formato de pesos | MXQ (4 ficheros: vision 418 MB, language 820 MB, encode 205 MB, denoise_step 1.222 MB); checkpoint base en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. Por el nombre y la estructura de bloques MXQ se deduce que se trata de un modelo de visión-lenguaje-acción (VLA) con un codificador visual (`vision`), un tronco de lenguaje (`language`), un codificador (`encode`) y un módulo de paso de denoising (`denoise_step`), lo que es coherente con los modelos de difusión de acciones de la familia GR00T. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles.

Sí se documenta el proceso de compilación: cada bloque se compiló por separado en una RTX 3090 con 24.576 MiB de VRAM, con picos de 10.357 MiB (encode, 4m04s), 10.707 MiB (language, 17m22s), 18.933 MiB (denoise_step, 54m59s) y 23.823 MiB (vision, 21m03s). El bloque `language` usa rotación de pesos (`rotation.npy`). La calibración se realizó con 320 fotogramas del dataset `geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery` (revisión `8e35691`), distribuidos en 5 instrucciones × 64 muestras a lo largo del progreso de la trayectoria y de los episodios, con longitudes de token de 194/195.

## Capacidades

- Control robótico de visión-lenguaje-acción: genera acciones a partir de observaciones visuales e instrucciones en lenguaje natural.
- Tarea específica de pulsación de botón de asiento en el escenario BRILS, con gestión de recuperación tras mantener pulsado.
- Codificación visual de observaciones (bloque `vision`).
- Procesamiento de instrucciones en lenguaje (bloque `language`).
- Generación de acciones mediante paso de denoising (bloque `denoise_step`).
- Inferencia en NPU Mobilint MLA100 (previa verificación en servidor, paso 2-6 de la guía).
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modo de razonamiento.

## Casos de uso

- Automatización de pulsación de botones en entornos de simulación robótica: el modelo recibe observaciones visuales e instrucciones y emite acciones de control para pulsar un botón de asiento, con recuperación cuando la pulsación se mantiene. Es adecuado porque está afinado específicamente para esa tarea y ese escenario (BRILS).
- Despliegue en hardware NPU de baja potencia: los cuatro bloques MXQ suman unos 2,7 GB, lo que permite ejecutar el modelo en un acelerador MLA100 en lugar de una GPU de datacenter. Útil para validar cadenas de compilación y despliegue en edge.
- Validación de pipelines de cuantización: el repositorio incluye informes de error de cuantización, manifiesto y scripts de verificación (coseno mínimo ≥ 0,9 por bloque), lo que permite auditar la pérdida de precisión introducida por MXQ antes de pasar a producción.
- Investigación en robótica de manipulación: sirve como punto de partida para afinar GR00T N1.7 en tareas de press-and-hold con recuperación, reutilizando el dataset de calibración y los scripts de captura.
- Benchmarking de latencia en NPU: el script `part2_latency.sh` permite medir latencia de inferencia en MLA100 y compararla con la política de referencia en CPU/GPU.
- Integración en pipelines de CI para modelos compilados: los scripts de verificación (`part2_verify_brils.sh`, `part2_action_compare_brils.sh`) comparan la salida de la política en CPU con la de la NPU, lo que encaja en un control de calidad automatizado de artefactos compilados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son los tiempos de compilación en RTX 3090 (encode 4m04s, language 17m22s, denoise_step 54m59s, vision 21m03s) y los picos de VRAM asociados. No hay métricas de precisión, latencia de inferencia ni throughput en MLA100.

## Requisitos de hardware

- Compilación (Parte 1): GPU con al menos 24 GB de VRAM; el autor usó una RTX 3090 (pico de 23.823 MiB en el bloque `vision`).
- Inferencia: acelerador Mobilint MLA100 (ARIES, target `aries-rb`); no se documenta VRAM ni memoria necesaria en el NPU.
- Tamaño de artefactos MXQ: aproximadamente 2,7 GB descomprimidos (418 + 820 + 205 + 1.222 MB); el bundle tar completo ocupa 19,5 GB.
- Despliegue: scripts propios de `xpu-vla-for-mla100` (Parte 2), con `check_npu.sh`, `setup_env.sh npu`, `part2_unpack.sh`, `setup_brils_recovery_model.sh`, `part2_verify_brils.sh`, `part2_action_compare_brils.sh` y `part2_latency.sh`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato MXQ es propietario de Mobilint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Este modelo (GR00T-N1.7-3B brils… mla100-mxq) | 3B | no disponible | MXQ (Mobilint) | nvidia-open-model-license | Compilado, no verificado en MLA100 |
| xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery | 3B | no disponible | safetensors (checkpoint-10000) | nvidia-open-model-license | Modelo base afinado |
| GR00T N1.7-3B (base de NVIDIA) | 3B | no disponible | safetensors | nvidia-open-model-license | Modelo generalista de robótica |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Estado no verificado: el manifiesto marca `verified: false`; los artefactos solo cubren la Parte 1 (compilación en GPU) y deben verificarse en un servidor MLA100 antes de cualquier uso.
- Requiere ejecutar la Parte 2 de la guía (`docs/en/02_part2_inference.md`) y los scripts `brils` específicos; los pasos LIBERO 2-4, 2-8 y 2-9 no aplican porque el simulador es Isaac Sim.
- El código GR00T incluido es más antiguo que el usado en el entrenamiento y rechaza la clave de procesador `strict_action_padding_mask`; se aplica `processor_config.compat.json` como parche.
- Riesgo de colisión de logs si hay otro conjunto MXQ `brils` en el mismo servidor: hay que mover `gr00t/logs/part1/` antes de descomprimir.
- La licencia `nvidia-open-model-license` impone condiciones de uso comercial que deben revisarse antes de producción; no es una licencia open source permisiva.
- Modelo altamente especializado en una única tarea (pulsación de botón de asiento en BRILS); no es un modelo de propósito general y no se documentan capacidades de lenguaje, código ni matemáticas.
- No se documentan sesgos, idiomas soportados ni límites de contexto; no hay datos para evaluar alucinación en el sentido habitual de un LLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su funcionamiento.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery-mla100-mxq
- Modelo base: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-recovery
- Dataset de calibración: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend-hold-recovery
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Guía de despliegue citada: `nota-github/xpu-vla-for-mla100` (repositorio de GitHub, sin URL completa en la información proporcionada)
