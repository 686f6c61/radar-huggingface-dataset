# Publicsharingset/GLM-5.4-EXL3-Hybrid-Caldera

## Resumen

GLM-5.4-EXL3-Hybrid-Caldera es un paquete de cuantizacion mixta en formato EXL3 del modelo GLM-5.4 de Z.AI (Zhipu AI), preparado por el usuario Publicsharingset para su uso con el motor de inferencia Caldera. No contiene pesos: el repositorio ocupa 104 MB y su script `download.sh` descarga aproximadamente 479 GB desde tres repositorios publicos. La particularidad es la asignacion de tasas de bits por experto: los 19.200 expertos del modelo se cuantizan a aproximadamente 3 bits por peso (bpw) los mas activos y entre 1,5 y 2,5 bpw los menos usados, con la eleccion fijada en los ficheros `model.basalt` y `calibrated.rank`.

El modelo base es `zai-org/GLM-5.4-BF16`, una arquitectura de mezcla de expertos (MoE) de Z.AI. La ficha oficial de parametros, contexto y benchmarks de GLM-5.4 no esta disponible en la informacion proporcionada; el dato objetivo que si aparece es la existencia de 19.200 expertos, consistente con una arquitectura MoE de gran escala. La relevancia de este paquete es practica: permite ejecutar GLM-5.4 cuantizado en un entorno con una GPU Blackwell de 96 GB y tres Ampere de 24 GB, algo inviable con los pesos en BF16.

Es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 29 de diciembre de 2026. Su utilidad esta ligada a Caldera: no es un GGUF generico ni un safetensors estandar, y el motor verifica tamanos y cabeceras al cargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base GLM-5.4; 19.200 expertos segun la model card |
| Parametros totales | No disponible (el repo no contiene pesos; el modelo base es `zai-org/GLM-5.4-BF16`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 de tasa mixta: ~3 bpw en expertos activos y 1,5-2,5 bpw en expertos poco usados; el paquete se apoya en dos packs (3,08 bpw y 2,25 bpw) |
| Idiomas soportados | No disponibles |
| Licencia | `other`, con nombre `glm-5.4` (archivos LICENSE y NOTICE en el repositorio) |
| Formato de pesos | EXL3 con ficheros propietarios de Caldera (`model.basalt`, `calibrated.rank`); descarga de ~479 GB en `target/base`, `target/exl3`, `target/low` y `draft` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en la arquitectura del modelo base: es una reempaquetacion cuantizada de GLM-5.4 en BF16. La innovacion esta en la cuantizacion: en lugar de aplicar una tasa uniforme, se asigna a cada uno de los 19.200 expertos una tasa de 3 bpw o de 1,5 a 2,5 bpw segun su nivel de activacion, con el reparto fijado en `model.basalt` y `calibrated.rank`. El resultado combina dos packs publicos, uno de 3,08 bpw (thepiratelab/GLM-5.4-EXL3-3.08bpw) y otro de 2,25 bpw (Xylolabs/GLM-5.4-EXL3-2.25bpw).

El despliegue usa decodificacion especulativa con un modelo draft, `Inferact/GLM-5.4-DFlash2`, descargado junto con los pesos. La model card indica que el modelo tiene modo de razonamiento (etiquetas think) y recomienda dejarlo activado para tareas de codigo, porque desactivado puede generar codigo defectuoso. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo think (etiquetas think), recomendado permanecer activado para codigo.
- Generacion de codigo, con la advertencia explicita de que el modo sin razonamiento degrada la calidad.
- Ejecucion de un modelo MoE de gran escala en hardware heterogeneo (Blackwell + Ampere) gracias a la cuantizacion EXL3 por experto.
- Decodificacion especulativa mediante el draft model DFlash2 incluido en la descarga.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de GLM-5.4 en laboratorios con hardware mixto: sirve para ejecutar el modelo en una maquina con una Blackwell de 96 GB y tres Ampere de 24 GB, configuracion no soportada por los pesos BF16 y no cubierta por otros formatos cuantizados.
- Desarrollo asistido de codigo con razonamiento activado: la model card indica que el modelo es adecuado para codigo siempre que se mantenga el modo think; el draft model acelera la generacion autoregresiva.
- Evaluacion comparativa de cuantizaciones: permite medir el impacto de tasas mixtas (3 bpw frente a 1,5-2,5 bpw) frente a los packs uniformes de 3,08 y 2,25 bpw sobre el mismo modelo base.
- Servidor local de API con Caldera: el comando `scripts/caldera-run serve glm-54-exl3-hybrid` expone el modelo como servicio sin infraestructura en la nube.
- Investigacion sobre cuantizacion por experto en MoE: los ficheros `model.basalt` y `calibrated.rank` documentan la asignacion de tasas y sirven como referencia para estudiar politicas de cuantizacion sensible a la activacion.
- Reproducibilidad de despliegues offline: al fijar versiones exactas de los pesos (el motor verifica tamanos y cabeceras), permite replicar un entorno de inferencia controlado en centros de datos con disco amplio (480 GB libres).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- GPU: una tarjeta Blackwell de 96 GB (sm_120) y tres Ampere de 24 GB (sm_86). La model card advierte de que en la version actual el modelo no arranca solo con tarjetas Blackwell.
- RAM: alrededor de 190 GiB que el motor pueda fijar, lo que implica 256 GB o mas en total.
- Disco: 480 GB libres para los pesos descargados (~479 GB).
- CPU y sistema: Linux x86-64 con AVX2 y FMA.
- Orden de GPU: la Blackwell debe ir primera en `CALDERA_GPUS` (orden de bus PCI), por ejemplo `CALDERA_GPUS=0,1,2,3 scripts/caldera-run serve glm-54-exl3-hybrid`.
- Motor de despliegue: exclusivamente Caldera (https://github.com/operantboog/caldera). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de descarga | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.4-EXL3-Hybrid-Caldera | EXL3 tasa mixta (Caldera) | ~479 GB (104 MB de repo) | 1x 96 GB Blackwell + 3x 24 GB Ampere, 256 GB RAM | other (glm-5.4) | Solo funciona con Caldera; incluye draft DFlash2 |
| thepiratelab/GLM-5.4-EXL3-3.08bpw | EXL3 3,08 bpw | No disponible | No disponible | No disponible | Pack uniforme usado como fuente |
| Xylolabs/GLM-5.4-EXL3-2.25bpw | EXL3 2,25 bpw | No disponible | No disponible | No disponible | Pack uniforme usado como fuente |
| zai-org/GLM-5.4-BF16 | BF16 | No disponible | No disponible | glm-5.4 | Modelo base sin cuantizar |

No se dispone de datos de rendimiento de ninguna de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin ejecutar `download.sh` (~479 GB) no es utilizable.
- Dependencia estricta de Caldera; no se indica compatibilidad con otros motores de inferencia.
- Arranque limitado a la combinacion de hardware descrita; no funciona solo con tarjetas Blackwell en la version actual.
- Con el modo de razonamiento desactivado el modelo puede generar codigo defectuoso, segun el autor.
- No se deben sustituir ficheros de los packs: el motor comprueba tamanos y cabeceras al cargar.
- Licencia `other` con nombre `glm-5.4`: hay que revisar LICENSE y NOTICE antes de cualquier uso comercial; las condiciones no estan detalladas en la informacion disponible.
- Riesgo de alucinacion, sesgos, idiomas soportados y limites de contexto: no disponibles.
- Repositorio sin descargas ni likes y con ultima actualizacion inmediata a la creacion; no hay evidencia de validacion comunitaria.
- El rendimiento de la cuantizacion mixta frente a los packs uniformes no esta medido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Publicsharingset/GLM-5.4-EXL3-Hybrid-Caldera
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Motor Caldera: https://github.com/operantboog/caldera
- Pack 3,08 bpw: https://huggingface.co/thepiratelab/GLM-5.4-EXL3-3.08bpw
- Pack 2,25 bpw: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw
- Draft model: https://huggingface.co/Inferact/GLM-5.4-DFlash2
