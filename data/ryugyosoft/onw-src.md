# ryugyosoft/onw-src

## Resumen

`ryugyosoft/onw-src` no es un modelo de lenguaje, sino un repositorio de código fuente auxiliar del ecosistema de aplicaciones "onw" del autor ryugyosoft. Contiene los scripts que no se distribuyen dentro de los binarios de las aplicaciones onw, onw-music y onw-image: creación de paquetes de modelos, conversión a NF4 y GPTQ, aplicación de REAP, generación de model cards, subida a Hugging Face, y el código fuente de la biblioteca `ink_cpu` (cálculo en CPU de Inkling).

El repositorio también incluye parches propios para `npu_compiler` y para el plugin NPU de OpenVINO (relacionado con la PR openvinotoolkit/openvino#39007 sobre compartición de pesos), junto con scripts de compilación y herramientas de prueba (`testkit`) para ejecutar tests de NPU monitorizando tiempo, memoria y bloqueos. El objetivo declarado es permitir a terceros reproducir el pipeline de empaquetado y conversión de modelos para NPU Intel, no ofrecer pesos entrenados.

La relevancia es acotada: sirve como material de referencia para quien quiera replicar el flujo de cuantización (NF4, GPTQ, int8/fp8) y despliegue en NPU Intel con OpenVINO. No hay información sobre arquitectura de modelo, parámetros, contexto ni datos de entrenamiento porque el repositorio no contiene un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de código, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4, GPTQ, int8, fp8 (según scripts de conversión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo genera paquetes; no distribuye pesos propios) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Su contenido es un conjunto de scripts de ingeniería organizados en carpetas: `onw-model-build` (creación, tarjetas y subida de modelos `*-onw`, `*-nf4-onw` y `*-onw-kit`), `onw-app-native` (fuente y build de `ink_cpu`, el cálculo en CPU de Inkling), `npu-compiler` (parches propios y scripts de build para el compilador NPU), `openvino-npu-plugin` (parche de compartición de pesos para el plugin NPU de OpenVINO), `onw-music` y `onw-image` (empaquetado y conversión de sus respectivos modelos), `onw-experiments` (benchmarks y mediciones) y `testkit` (ejecución de tests de NPU con vigilancia de tiempo, memoria y cuelgues).

El autor advierte que los scripts contienen rutas de su entorno personal (`%USERPROFILE%\r30`, `~/r30`) y nombres de máquina, por lo que deben adaptarse antes de usarse. Los parches a OpenVINO y `npu_compiler` mantienen la licencia Apache 2.0 de sus proyectos originales.

## Capacidades

- Reproducción del pipeline de creación de paquetes de modelos `*-onw`, `*-nf4-onw` y `*-onw-kit`.
- Conversión de modelos a NF4, GPTQ, int8 y fp8 mediante scripts incluidos.
- Aplicación de REAP (poda/mezcla de expertos) en el flujo de empaquetado.
- Generación automática de model cards y subida a Hugging Face.
- Compilación de `ink_cpu` (cálculo en CPU de Inkling) para Windows y Linux.
- Parcheo y compilación de `npu_compiler` y del plugin NPU de OpenVINO.
- Ejecución de tests de NPU con monitorización de tiempo, memoria y detección de bloqueos (`testkit`).
- Scripts de experimentación y benchmark para medir rendimiento en NPU Intel.
- No incluye capacidades de inferencia propias: no genera texto, código ni visión.

## Casos de uso

- Replicar el empaquetado de modelos para NPU Intel: usar `onw-model-build` para generar paquetes `*-onw` a partir de pesos base y verificar el resultado con `testkit` antes de publicarlos.
- Cuantización a NF4 o GPTQ en producción: los scripts de conversión permiten reducir el peso de modelos existentes y validar la pérdida de calidad con los benchmarks de `onw-experiments`.
- Despliegue en NPU con OpenVINO: aplicar el parche de compartición de pesos del plugin NPU para reducir el uso de memoria en modelos con pesos compartidos, útil en equipos con NPU de gama cliente.
- Integración de cálculo en CPU con `ink_cpu`: compilar la biblioteca `ink_cpu` y enlazarla en aplicaciones propias que necesiten ejecutar Inkling en CPU sin depender de los binarios de onw.
- Automatización de publicación de modelos: reutilizar los scripts de generación de model cards y subida para publicar variantes cuantizadas de forma consistente.
- Investigación de rendimiento en NPU: emplear `testkit` para ejecutar suites de tests con límites de tiempo y memoria, detectando cuelgues en compiladores o plugins NPU.
- Conversión de modelos de imagen y música: adaptar `onw-image` (int8/fp8) y `onw-music` (`pack_model`, `pack_xl`) para empaquetar modelos multimodales o de audio en formato compatible con NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de inferencia: el repositorio no contiene pesos. El consumo depende de los modelos que se empaqueten con los scripts.
- Para compilar y ejecutar los tests de NPU se requiere hardware Intel con NPU (el autor menciona equipos de prueba Panther Lake y Lunar Lake).
- Para compilar `ink_cpu` y los parches de OpenVINO se necesita un toolchain de C/C++ y las dependencias de OpenVINO correspondientes a la versión parcheada.
- Opciones de despliegue: los artefactos generados están orientados a OpenVINO y al runtime NPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen repositorios directamente comparables en la información proporcionada; los proyectos de referencia serían los propios repositorios de OpenVINO y `npu_compiler`, que este repo parchea, pero no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para inferencia, generación de texto, código ni visión.
- Los scripts contienen rutas absolutas y nombres de máquina del entorno del autor; requieren adaptación manual antes de ejecutarse.
- El propio autor indica que faltan piezas: scripts de tarjetas y subida de gpt-oss-20b y llm-jp-4.1-32b, build de OpenVINO para Linux (npukit), scripts de exportación y cuantización de Nemotron-Labs-Diffusion-3B, scripts perdidos en carpetas temporales y scripts presentes solo en máquinas de prueba Panther Lake / Lunar Lake.
- Dependencia de versiones concretas de OpenVINO y `npu_compiler`: los parches pueden no aplicar sobre otras versiones.
- Licencia Apache 2.0 permite uso comercial, pero los parches heredan también la licencia de los proyectos originales; conviene revisar los términos de OpenVINO y `npu_compiler` antes de redistribuir.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- No hay información sobre sesgos, alucinación o idiomas porque no hay modelo subyacente en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onw-src
- README en inglés: https://huggingface.co/ryugyosoft/onw-src/blob/main/README_en.md
- Aplicación onw: https://huggingface.co/ryugyosoft/onw
- Pull request de OpenVINO citada (compartición de pesos en plugin NPU): https://github.com/openvinotoolkit/openvino/pull/39007
- OpenVINO (proyecto base): https://github.com/openvinotoolkit/openvino
