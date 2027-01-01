# Xylolabs/openpilot-NPU40

## Resumen

openpilot-NPU40 es un paquete de pesos compilados que contiene las partes de conduccion y monitorizacion del conductor de los modelos de conduccion de openpilot (comma.ai), versiones `v0.8.2` hasta Scarab `2026-12-14`. Lo publica Xylolabs y esta compilado especificamente para una tarjeta NPU por PCIe mediante `xylo-npu-compiler`, cargandose con `xylo-npu-runtime` v0.16.0 o superior.

El problema que resuelve es la ejecucion de los modelos de openpilot sobre hardware NPU de borde en lugar de GPUs convencionales, con cuantizacion W8A16 (pesos int8, activaciones de 16 bits). El repositorio ocupa 1.6 GB e incluye 27 ficheros `.n40pack` en `driving/` (20 modelos de conduccion) y 16 ficheros `.n40pack` en `dmonitoring/` (16 modelos de monitorizacion del conductor).

Es relevante porque permite desplegar la pila de percepcion y monitorizacion de openpilot en aceleradores dedicados con formato empaquetado `.n40pack`. La licencia es propietaria de Xylolabs para los ficheros compilados, mientras que los modelos originales de comma.ai estan bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de conduccion y monitorizacion del conductor de openpilot, compilados para NPU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones de 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Xylolabs Proprietary License 1.0 (ficheros compilados y textos); MIT (modelos originales commaai/openpilot) |
| Formato de pesos | `.n40pack` (formato empaquetado para NPU; 43 ficheros en total) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada de la arquitectura interna de los modelos originales de openpilot en la informacion proporcionada. Lo que si se indica es que los ficheros son la compilacion de dos conjuntos de modelos: 20 modelos de conduccion (`driving/`, 27 ficheros `.n40pack`) y 16 modelos de monitorizacion del conductor (`dmonitoring/`, 16 ficheros `.n40pack`), cubriendo versiones de openpilot desde `v0.8.2` hasta Scarab `2026-12-14`.

La innovacion tecnica destacable es el empaquetado y compilacion para una NPU por PCIe con `xylo-npu-compiler`, con precision W8A16 (pesos int8, activaciones de 16 bits) y un formato de empaquetado propio `.n40pack` cargado por `xylo-npu-runtime` v0.16.0 o superior. No se detalla informacion sobre dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO, ya que el entrenamiento corresponde a los modelos originales de comma.ai.

## Capacidades

- Percepcion y conduccion autonomizada mediante los 20 modelos de la carpeta `driving/`, heredera de la pila de openpilot.
- Monitorizacion del conductor mediante 16 modelos de la carpeta `dmonitoring/`, orientados a la deteccion del estado del conductor.
- Ejecucion en hardware NPU de borde a traves de PCIe con `xylo-npu-runtime`.
- Soporte de versiones historicamente sucesivas de openpilot: desde `v0.8.2` hasta Scarab `2026-12-14`.
- Inferencia con cuantizacion W8A16 (pesos en int8) para reducir requisitos de memoria y computo respecto a precision completa.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible; no son funciones descritas para este paquete.

## Casos de uso

- Despliegue de openpilot sobre hardware NPU dedicado: se utilizan los ficheros `.n40pack` de `driving/` con `xylo-npu-runtime` v0.16.0 o superior para ejecutar la pila de conduccion en una tarjeta NPU por PCIe, evitando depender de una GPU de proposito general.
- Monitorizacion del conductor en vehiculos: los 16 modelos de `dmonitoring/` permiten ejecutar la deteccion del estado del conductor en la misma NPU, compartiendo el runtime y el formato empaquetado.
- Integracion en plataformas embebidas de automocion: al estar los pesos cuantizados en W8A16 y empaquetados en `.n40pack`, encajan en cadenas de despliegue con menos memoria y computo que versiones en coma flotante.
- Evaluacion comparativa de versiones de openpilot: el paquete incluye modelos desde `v0.8.2` hasta Scarab `2026-12-14`, lo que permite probar distintas versiones sobre el mismo hardware NPU.
- Reproduccion de pipelines de investigacion en conduccion asistida: los modelos de conduccion permiten montar experimentos de percepcion y seguimiento de epoca en un entorno controlado con NPU.
- Validacion de cuantizacion W8A16 en produccion: permite medir el impacto de la cuantizacion int8 frente a los modelos originales de openpilot antes de pasar a despliegue final.
- Analisis de monitorizacion de cabina con hardware de bajo consumo: los modelos de `dmonitoring/` pueden ejecutarse en nodos de borde para pruebas de seguimiento de conductor sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware de destino: tarjeta NPU por PCIe compatible con el formato `.n40pack` y el driver `xylo-npu-runtime` v0.16.0 o superior.
- VRAM estimada: no disponible. El repositorio ocupa 1.6 GB en total, con pesos cuantizados en W8A16; la memoria en dispositivo dependera del modelo que se cargue simultaneamente.
- GPU recomendadas: no disponible; el paquete esta compilado para NPU, no para GPU.
- Encaje en GPU de consumo: no disponible; no hay informacion sobre ejecucion en GPUs de consumo.
- Opciones de despliegue: `xylo-npu-runtime` v0.16.0 o superior cargando los ficheros `.n40pack`; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| openpilot-NPU40 | no disponible | no disponible | `.n40pack` | Propietaria Xylolabs 1.0 (ficheros compilados) / MIT (upstream) | NPU por PCIe | Hugging Face (Xylolabs/openpilot-NPU40) |
| openpilot (comma.ai) | no disponible | no disponible | no disponible en esta informacion | MIT | no disponible | `github.com/commaai/openpilot` |

No se dispone de informacion suficiente para una comparativa tecnica detallada con modelos de la misma categoria; los datos de parametros, contexto y rendimiento del paquete NPU40 no se publican en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware especifico: los ficheros `.n40pack` solo se cargan con `xylo-npu-runtime` v0.16.0 o superior sobre una NPU por PCIe; no son ejecutables directamente en GPU o CPU con los formatos habituales (safetensors, GGUF).
- Licencia propietaria: los ficheros compilados y los textos estan bajo Xylolabs Proprietary License 1.0, por lo que el uso comercial de los mismos requiere revisar los terminos del fichero `LICENSE`.
- Licencia upstream: los modelos originales proceden de commaai/openpilot bajo MIT, con Copyright (c) 2018, Comma.ai, Inc.; las condiciones de uso dependen tambien de esa licencia original.
- Datos no disponibles: no hay informacion sobre sesgos, riesgo de alucinacion, contextos de idioma, parametros, contexto o benchmarks; no es posible evaluar rendimiento numerico.
- Uso en produccion: la ausencia de benchmarks publicados y de documentacion sobre el proceso de compilacion implica que cualquier despliegue real requiere validacion propia sobre la NPU objetivo.
- Ambito restringido: el paquete contiene modelos de conduccion y monitorizacion del conductor, no un modelo de proposito general; no se deben esperar capacidades de texto, codigo o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-NPU40
- Upstream openpilot: https://github.com/commaai/openpilot
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de referencia del empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Assets de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
