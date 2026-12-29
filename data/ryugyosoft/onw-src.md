# ryugyosoft/onw-src

## Resumen

`ryugyosoft/onw-src` no es un modelo de lenguaje, sino el repositorio de código fuente complementario del ecosistema de aplicaciones **onw** (onw, onw-music, onw-image) desarrollado por el usuario `ryugyosoft`. Contiene los scripts que no se distribuyen dentro de las aplicaciones compiladas: la cadena de creación de paquetes de modelos (cuantización NF4, GPTQ, poda REAP, generación de model cards y subida), las librerías de cálculo en CPU (`ink_cpu`, `hc_cpu`, `qsa_cpu`, `ffn_cpu`) y los parches propios sobre el compilador NPU y el plugin NPU de OpenVINO.

El propósito del repositorio es la reproducibilidad y la auditoría del pipeline que produce los paquetes de modelos que se ejecutan sobre las NPU de Intel (Lunar Lake, Panther Lake). Incluye también herramientas de experimentación y benchmark, y scripts de conversión para modelos concretos como Qwen4, Inkling, LLM-jp 4.2 8B y Nemotron-Labs-Diffusion-3B.

Es relevante ahora porque documenta las modificaciones realizadas sobre OpenVINO y su compilador NPU (incluido un cambio de compartición de pesos referenciado como openvinotoolkit/openvino#39007) y porque publica bajo Apache 2.0 los scripts de cuantización (NF4, GPTQ INT4, REAP) usados en el ecosistema onw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de código fuente (scripts y librerías, no pesos de modelo) |
| Parametros totales | No disponible (repositorio sin pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Scripts para NF4, GPTQ INT4 y poda REAP; conversión int8/fp8 en onw-image |
| Idiomas soportados | No disponible (documentación en japonés e inglés; etiquetas de código sin declaración de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene scripts de construcción de paquetes, no pesos; los parches de OpenVINO y npu_compiler heredan Apache 2.0) |

## Arquitectura y entrenamiento

No es un modelo entrenado. El repositorio organiza el código en carpetas funcionales: `onw-model-build` (construcción, model cards y subida de paquetes `*-onw`, `*-nf4-onw` y `*-onw-kit` con directorios `release/relNNN`), `onw-app-native` (fuentes y scripts de compilación de `ink_cpu`, `hc_cpu`, `qsa_cpu`, `ffn_cpu`, más `llmjp42`, `gptq4bit` e `ink_dflash`), `npu-compiler` (parches y scripts de compilación de un compilador NPU propio), `openvino-npu-plugin` (parche de compartición de pesos), `onw-music`, `onw-image`, `onw-experiments`, `remote-lunarlake`, `remote-ptl`, `testkit`, `linux-npukit`, `nemotron-diffusion` y `recovered-scratch`.

Entre las innovaciones técnicas descritas en la model card destacan: la librería `ffn_cpu` para Cascade-3 (cálculo en CPU de los expertos activados por el prompt en la versión 3.18), `ink_dflash` (conversión del modelo borrador DFlash 2 de Inkling y su cálculo de referencia en PyTorch, versión 3.20), `llmjp42` (conversión de LLM-jp 4.2 8B con GPTQ INT4/NF4 y medición de KL, versión 3.21) y `gptq4bit` (sustitución de solo los pesos de paquetes INT4/NF4 ya publicados por pesos GPTQ, versión 3.21.1). Además, algunos contenidos de `recovered-scratch`, `nemotron-diffusion` y `linux-npukit` fueron reconstruidos a partir de registros de trabajo el 2026-12-07 (`RECOVERED_1207.md`), y algunos scripts quedaron incompletos por falta de registros.

## Capacidades

- Generación de paquetes de modelos listos para distribución: empaquetado, cuantización NF4, GPTQ, poda REAP, redacción de model cards y subida a Hugging Face.
- Cálculo en CPU de componentes de inferencia: `ink_cpu` (cálculo CPU de Inkling), `hc_cpu` (hiperconexiones de Qwen4), `qsa_cpu` (atención dispersa de Qwen4) y `ffn_cpu` (expertos de Cascade-3 en CPU).
- Compilación y ajuste de un compilador NPU propio (`npu_compiler`) y parcheado del plugin NPU de OpenVINO para ejecución en hardware NPU de Intel.
- Conversión y evaluación de modelos concretos: Qwen4, Inkling (incluido su modelo borrador DFlash 2), LLM-jp 4.2 8B y Nemotron-Labs-Diffusion-3B.
- Conversión y empaquetado para los dominios música (`onw-music`) e imagen (`onw-image`, con conversión int8/fp8).
- Herramientas de prueba para NPU que monitorizan tiempo, memoria y bloqueos (`testkit`).
- Scripts de experimentación, benchmark y medición (por ejemplo, medición de divergencia KL).
- No dispone de capacidades de lenguaje, visión ni tool calling propias, al no tratarse de un modelo.

## Casos de uso

- Reproducción del pipeline de cuantización: un equipo puede ejecutar `onw-model-build` y `gptq4bit` para regenerar paquetes INT4/NF4 con pesos GPTQ a partir de los pesos publicados, auditar el proceso y adaptarlo a otros modelos.
- Despliegue en NPU de Intel: los parches de `npu-compiler` y `openvino-npu-plugin` permiten reproducir la compilación con compartición de pesos y ejecutar inferencia sobre NPU en equipos Lunar Lake y Panther Lake.
- Estudio de compartición de pesos en OpenVINO: el parche correspondiente a openvinotoolkit/openvino#39007 y sus diffs de trabajo sirven como referencia para llevar el cambio a otras versiones o integrarlo upstream.
- Evaluación de cuantización con métricas de calidad: los scripts de `llmjp42` que miden KL entre el modelo original y el cuantizado permiten cuantificar la pérdida de calidad antes de publicar un paquete.
- Investigación de inferencia híbrida CPU/NPU: `ffn_cpu` y las librerías `ink_cpu`/`hc_cpu`/`qsa_cpu` permiten reproducir y perfilar un esquema en el que parte de los expertos se ejecuta en CPU y el resto en NPU.
- Integración en pipelines de CI para modelos locales: `testkit` y `onw-experiments` se pueden usar como base para pruebas automáticas con límites de tiempo, memoria y detección de bloqueos.
- Trabajo con modelos de difusión: `nemotron-diffusion` incluye el kit de exportación y cuantización de Nemotron-Labs-Diffusion-3B, útil para reproducir la versión publicada en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de modelo: el repositorio no contiene pesos. Los requisitos reales dependen de los modelos que se construyan o ejecuten.
- Hardware objetivo mencionado en la model card: NPU de Intel en plataformas Lunar Lake y Panther Lake, con tres máquinas de prueba citadas.
- Para conversión y empaquetado de modelos se requiere CPU con suficiente RAM y almacenamiento para los pesos de origen y destino; no se especifican cifras.
- Opciones de despliegue relacionadas: OpenVINO con plugin NPU (incluidos los parches de este repositorio) y el compilador NPU propio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Los scripts de benchmark existen (`onw-experiments`, `testkit`) pero no se publican resultados.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Plataforma objetivo | Disponibilidad |
|---|---|---|---|---|
| ryugyosoft/onw-src | Código fuente complementario del ecosistema onw | Apache 2.0 | NPU de Intel (Lunar Lake, Panther Lake), CPU, OpenVINO | Hugging Face, 0 descargas, 0 likes |
| OpenVINO (openvinotoolkit/openvino) | Framework de inferencia | Apache 2.0 | CPU, GPU y NPU de Intel | Upstream; este repositorio solo aporta parches |
| llm-compressor / GPTQ (upstream) | Herramientas de cuantización | Apache 2.0 (según proyecto) | GPU/CPU | Upstream; aquí se usan en los scripts de empaquetado |
| No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo: no debe esperarse inferencia, generación de texto ni pesos descargables en este repositorio.
- Los scripts contienen rutas y nombres de máquina del entorno del autor (`%USERPROFILE%\r30`, `~/r30` y similares), por lo que no funcionan sin adaptación.
- Partes de `recovered-scratch`, `nemotron-diffusion` y `linux-npukit` se reconstruyeron a partir de registros y algunas están incompletas (`RECOVERED_1207.md`).
- Los parches de `npu-compiler` y del plugin NPU de OpenVINO corresponden a versiones concretas y pueden no aplicar en versiones posteriores del proyecto original.
- La licencia Apache 2.0 permite uso comercial y modificación, pero los componentes parcheados (OpenVINO, npu_compiler) mantienen sus propias condiciones Apache 2.0 y sus avisos de atribución.
- No hay idiomas declarados ni documentación en castellano: README principal en japonés con versión en inglés (`README_en.md`).
- Sin datos de benchmarks ni de rendimiento publicados; no se puede evaluar calidad ni velocidad a partir de este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ryugyosoft/onw-src
- Repositorio onw (aplicación principal): https://huggingface.co/ryugyosoft/onw
- README en inglés: https://huggingface.co/ryugyosoft/onw-src/blob/main/README_en.md
- Nota de recuperación: https://huggingface.co/ryugyosoft/onw-src/blob/main/RECOVERED_1207.md
- Manifiesto de recuperación: https://huggingface.co/ryugyosoft/onw-src/blob/main/MANIFEST.tsv
- Cambio de OpenVINO referenciado: https://github.com/openvinotoolkit/openvino/pull/39007
