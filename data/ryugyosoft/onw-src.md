# ryugyosoft/onw-src

## Resumen
`ryugyosoft/onw-src` es un repositorio de codigo fuente publicado en Hugging Face bajo licencia Apache 2.0, no un modelo de aprendizaje automatico entrenado. Lo mantiene el usuario `ryugyosoft` y agrupa el codigo auxiliar de la familia de aplicaciones "onw" (onw, onw-music, onw-image) orientadas a ejecucion en NPU de Intel mediante OpenVINO.

El contenido incluye scripts de construccion y empaquetado de modelos (cuantizacion NF4, GPTQ, REAP, generacion de model cards y subida a Hugging Face), el codigo fuente de librerias de calculo en CPU (`ink_cpu`, `hc_cpu`, `qsa_cpu`, `ffn_cpu`), parches propios para el compilador NPU (`npu_compiler`) y para el plugin NPU de OpenVINO (issue openvinotoolkit/openvino#39007), utilidades de test (`testkit`) y scripts de experimentacion y benchmarking.

Es relevante para desarrolladores que quieran reproducir el pipeline de conversion y despliegue de modelos en NPU de Intel (Lunar Lake, Panther Lake), o inspeccionar como se implementan operaciones como atencion dispersa, hiperconexiones y expertos en CPU. El repositorio se creo el 7 de diciembre de 2026 y se actualizo el 22 de diciembre de 2026; no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de codigo fuente, no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4, GPTQ, int8, fp8 (segun los scripts de empaquetado incluidos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (el repositorio contiene scripts, parches y librerias; los paquetes que genera usan formatos propios de onw y OpenVINO) |

## Arquitectura y entrenamiento
No hay un modelo entrenado en este repositorio, por lo que no existen datos de arquitectura, corpus de entrenamiento ni proceso de alineacion (RLHF/DPO) que reportar. El contenido es infraestructura de software: scripts en Python y codigo nativo (`.dll` / `.so`) que construyen, cuantizan y empaquetan los modelos de las aplicaciones onw.

Los componentes tecnicos destacables son los parches al compilador NPU y al plugin NPU de OpenVINO para soportar peso compartido (referencia a openvinotoolkit/openvino#39007), las librerias CPU para operaciones especificas de los modelos Qwen4 e Inkling (`qsa_cpu` para atencion dispersa, `hc_cpu` para hiperconexiones, `ink_cpu` para computo de Inkling y `ffn_cpu` para la version "Cascade-3" 3.18 que ejecuta en CPU los expertos asociados al prompt) y un kit de conversion/quantizacion para Nemotron-Labs-Diffusion-3B.

## Capacidades
- Generacion de paquetes de modelo para las aplicaciones onw, onw-music y onw-image.
- Cuantizacion en NF4, GPTQ, int8 y fp8 mediante scripts reproducibles.
- Empaquetado, generacion de model cards y subida automatica a Hugging Face.
- Compilacion de modelos para NPU de Intel a traves de `npu_compiler` con parches propios.
- Aplicacion de parches al plugin NPU de OpenVINO para compartir pesos entre operaciones.
- Librerias CPU nativas para atencion dispersa (`qsa_cpu`), hiperconexiones (`hc_cpu`), computo de Inkling (`ink_cpu`) y expertos en CPU para prompts (`ffn_cpu`).
- Kit de exportacion y cuantizacion para Nemotron-Labs-Diffusion-3B (`nemotron-diffusion`).
- Herramientas de test con monitorizacion de tiempo, memoria y bloqueos (`testkit`).
- Scripts de benchmark y experimentacion (`onw-experiments`).
- Entorno de compilacion de OpenVINO (npukit) para Linux (`linux-npukit`).

## Casos de uso
- Reproducir el pipeline de conversion de modelos a NPU de Intel: los scripts de `onw-model-build` documentan paso a paso como se genera cada paquete `*-onw`, `*-nf4-onw` y `*-onw-kit`, util para equipos que quieran portar modelos propios.
- Cuantizacion de modelos en formato NF4 o GPTQ: los scripts permiten aplicar estas tecnicas a modelos de la familia onw y comparar tamanos resultantes.
- Desarrollo de kernels CPU para LLM: `qsa_cpu` y `hc_cpu` sirven como referencia de implementacion de atencion dispersa e hiperconexiones fuera de la GPU.
- Compilacion personalizada de OpenVINO para NPU: los parches de `openvino-npu-plugin` y `npu-compiler` permiten reconstruir OpenVINO con soporte de peso compartido, util en despliegues donde el plugin oficial no cubre esa operacion.
- Test automatizado de aplicaciones NPU en CI: `testkit` monitoriza tiempo, memoria y cuelgues, adecuado para pipelines de validacion en maquinas con Lunar Lake o Panther Lake.
- Investigacion en inferencia hibrida CPU+NPU: el directorio `onw-experiments` agrupa scripts de benchmark que cuantifican el reparto de computo entre NPU y CPU para distintos modelos.
- Portabilidad a Linux: `linux-npukit` permite construir OpenVINO con parches propios en Linux, lo que facilita despliegues fuera de Windows.
- Reproduccion de entregables de investigacion: `recovered-scratch` y `nemotron-diffusion` sirven como base para reconstruir kits de conversion publicados en Hugging Face.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los scripts de `onw-experiments` y `testkit` miden tiempos y memoria, pero el repositorio no incluye resultados numericos.

## Requisitos de hardware
- El repositorio no contiene pesos de modelo; no consume VRAM por si mismo.
- Para ejecutar los scripts de empaquetado se necesita espacio en disco equivalente al tamano de los modelos que se vayan a convertir; no se indica cifra concreta en la informacion disponible.
- Hardware objetivo de los modelos resultantes: NPU de Intel Lunar Lake y Panther Lake (mencionados en `remote-lunarlake` y `remote-ptl`), con respaldo de calculo en CPU a traves de las librerias `*_cpu`.
- GPU dedicadas: no se indica soporte en CUDA, ROCm ni similares en la documentacion disponible.
- Despliegue: OpenVINO (y una build propia de npukit para Linux) es el runtime implicito; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. Este repositorio es un kit de codigo fuente, no un modelo, y no se identifican en la informacion proporcionada repositorios comparables de conversion para NPU de Intel.

## Limitaciones y advertencias
- Los scripts contienen rutas y nombres de maquina del entorno del autor (`%USERPROFILE%\r30`, `~/r30`, etc.); hay que editarlos antes de ejecutarlos en otra maquina.
- El estado del codigo es de trabajo, no empaquetado como libreria instalable; no se proporciona documentacion de API ni tests unitarios completos.
- Algunas partes de `recovered-scratch`, `nemotron-diffusion` y `linux-npukit` se reconstruyeron desde registros de trabajo tras perderse el original; segun la nota `RECOVERED_1207.md`, varios scripts pueden estar incompletos por falta de registros.
- Licencia Apache 2.0 favorable para uso comercial, siempre que se respeten las atribuciones correspondientes a OpenVINO y `npu_compiler`, cuyos parches conservan la licencia del proyecto original.
- El repositorio no ha sido descargado ni marcado con "me gusta" en el momento de la consulta; no hay evidencia publica de ejecucion independiente ni de validacion externa.
- Los parches a OpenVINO y `npu_compiler` pueden quedar obsoletos con nuevas versiones de esos proyectos.
- La documentacion original esta en japones; existe un `README_en.md` en ingles, pero no se garantiza que este actualizado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onw-src
- README en ingles referenciado en la model card: https://huggingface.co/ryugyosoft/onw-src/blob/main/README_en.md
- Repositorio onw (aplicacion principal): https://huggingface.co/ryugyosoft/onw
- Issue de OpenVINO referenciado por los parches: https://github.com/openvinotoolkit/openvino/issues/39007
- Proyecto OpenVINO: https://github.com/openvinotoolkit/openvino
