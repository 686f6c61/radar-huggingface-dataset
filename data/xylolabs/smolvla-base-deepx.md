# Xylolabs/SmolVLA-base-DEEPX

## Resumen

SmolVLA-base-DEEPX es una exportación del modelo vision-language-action (VLA) `lerobot/smolvla_base` de LeRobot a los graph DXNN propietarios de la NPU DEEPX DX-M1, publicada por Xylolabs. No se trata de un modelo nuevo: es una cuantización INT8 con GPTQ de las capas lineales del SmolVLA original, empaquetada para ejecutarse sobre el runtime abierto `dx-open-runtime` en hardware de borde.

El problema que resuelve es la ejecución de políticas robóticas VLA en aceleradores NPU de bajo consumo en lugar de GPUs. El paquete incluye 198 grafos INT8 GPTQ que ejecutan las capas lineales en la NPU, mientras que el host se encarga de la atención, las normalizaciones y el flow matching. El repositorio ocupa 0,7 GB y la ficha no declara el número de parámetros del modelo base.

Su relevancia radica en que permite desplegar SmolVLA —un modelo de robótica del ecosistema LeRobot— en placas DX-M1 M.2 con un consumo de memoria de host de 73 MiB en modo two-plane y 59 MiB en modo fast, con tiempos de 1,20 s y 1,00 s por chunk de 50 acciones respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de LeRobot; layout de ejecución dividido NPU/host con 198 grafos INT8 GPTQ para capas lineales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 GPTQ en las capas lineales; resto de operaciones en precisión del host |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN propietarios (library `dxrt`), con carpetas `pack/`, `graphs/` y `eval/` |

## Arquitectura y entrenamiento

El modelo base es `lerobot/smolvla_base` (revisión `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`), una política VLA de LeRobot que combina percepciones visuales y de lenguaje con acciones robóticas. Esta exportación no reentrena el modelo: cuantiza sus capas lineales a INT8 mediante GPTQ y las compila en 198 grafos DXNN para la NPU DX-M1. La atención, las normalizaciones y el bloque de flow matching permanecen en el host.

La ejecución se organiza en dos variantes documentadas. La variante two-plane, por defecto, mantiene la precisión de los chunks completos de 50 acciones mediante el fichero `pack/twoplane.txt`. La variante fast elimina ese fichero, reduce el tiempo por chunk de 1,20 s a 1,00 s y el pico de memoria del host de 73 MiB a 59 MiB, a costa de una degradación notable en la fidelidad de las acciones.

No se documentan en la ficha datos sobre el dataset de entrenamiento original, el número de tokens, ni si hubo etapas de RLHF o DPO para el modelo base.

## Capacidades

- Política vision-language-action para control robótico: genera chunks de 50 acciones a partir de observaciones y un prompt de tarea incluido en los ficheros `.obs`.
- Inferencia multimodal de visión y lenguaje, heredada de `lerobot/smolvla_base`.
- Ejecución en NPU DEEPX DX-M1 mediante `dx-open-runtime` y el formato de grafos DXNN.
- Evaluación integrada: el runtime `dx_open_vla` permite puntuar episodios (`--score model/eval --out out`) sobre 64 observaciones del entorno SO-100.
- Compatibilidad con el ecosistema LeRobot y el paquete de despliegue `dx-open-suite`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros modos especiales.

## Casos de uso

- Control de brazos robóticos SO-100 en entornos de borde: el checkpoint está validado sobre 64 observaciones SO-100 y genera chunks de 50 acciones en 1,20 s, adecuado para estaciones de robótica con presupuesto térmico limitado donde una GPU no es viable.
- Robótica autónoma embebida con NPU dedicada: al ejecutar las capas lineales en la NPU DX-M1 y dejar atención y flow matching en el host, se libera a la CPU principal y se mantiene un consumo de memoria de host de 59-73 MiB.
- Prototipado rápido de políticas VLA en placas M.2: el script de instalación de `dx-open-runtime` v0.7.4 y el runtime `dx_open_vla` permiten desplegar con dos comandos sobre Ubuntu 26.04 x86-64 sin recompilar grafos.
- Evaluación comparativa de cuantización: las métricas de acuerdo con PyTorch FP32 (nRMSE medio 0,023 en two-plane y 0,069 en fast) sirven para decidir si la variante fast es aceptable cuando el robot replanifica cada pocas acciones.
- Líneas de producción con brazos de bajo grado de libertad: el límite de tolerancia de 2° por articulación y 5 puntos en la pinza permite estimar si el modelo cumple los requisitos de precisión de la tarea antes de desplegarlo.
- Investigación en robótica de borde reproducible: el paquete incluye observaciones, prompts y un script de puntuación, lo que facilita reproducir los resultados publicados en un entorno controlado.

## Benchmarks y rendimiento

Las métricas publicadas son de acuerdo con PyTorch FP32 sobre 64 observaciones SO-100 (media de 48 chunks), con DX-M1 M.2 sobre PCIe Gen3 x4, host Ryzen 5 9600X, firmware 2.8.1 y runtime `v0.4.0`. El límite de aceptación es 2° por articulación y 5 puntos en la pinza. No es una medida de éxito en la tarea.

| Metrica | Two-plane (por defecto) | Fast |
|---|---:|---:|
| Dentro del límite en las 50 acciones | 57 de 64 | 32 de 64 |
| Dentro del límite en las primeras 15 / 5 acciones | 64 / 64 | 51 / 63 |
| Peor error | 4,4° (shoulder pan) | 21,7° (shoulder lift) |
| nRMSE medio de acción (unidades normalizadas) | 0,023 | 0,069 |
| Tiempo por chunk de 50 acciones | 1,20 s | 1,00 s |
| Memoria de host, pico | 73 MiB | 59 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador NPU DEEPX DX-M1 en formato M.2; los benchmarks se midieron sobre PCIe Gen3 x4.
- Host de referencia: Ryzen 5 9600X con Ubuntu 26.04 x86-64, AVX2 y FMA.
- Pico de memoria de host: 73 MiB en two-plane y 59 MiB en fast.
- No se indica si el modelo cabe en GPU de consumo; la exportación está pensada para ejecutarse con `dx-open-runtime`, no con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: instalación de `dx-open-runtime` v0.7.4 mediante `scripts/install.sh --prebuilt`, descarga del modelo con `huggingface-hub` y ejecución con `dx_open_vla --pack model/pack --graphs model/graphs --obs ... --out out`.
- Latencia: 1,20 s (two-plane) o 1,00 s (fast) por chunk de 50 acciones; no se publican tasas de throughput más allá de este dato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolVLA-base-DEEPX | no disponible | no disponible | Apache 2.0 | Hugging Face, `dxrt`, NPU DX-M1 | Exportación cuantizada INT8 GPTQ de `lerobot/smolvla_base`; 1,20 s por chunk de 50 acciones |
| `lerobot/smolvla_base` | no disponible | no disponible | Apache 2.0 | Hugging Face, PyTorch | Modelo base original sin cuantizar ni compilar para NPU; ejecución en GPU/CPU |
| Otras exportaciones VLA para NPU | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización INT8 GPTQ y la partición NPU/host introducen errores de hasta 4,4° por articulación en modo two-plane y de hasta 21,7° en modo fast, por encima del límite de 2° utilizado en la evaluación.
- El modo fast solo cumple el límite en 32 de 64 observaciones frente a 57 de 64 en two-plane; no es apto si el robot ejecuta el chunk completo sin replanificar.
- Las métricas publicadas miden acuerdo con PyTorch FP32, no tasa de éxito en tareas reales de manipulación.
- La exportación solo está validada para la NPU DX-M1 y el runtime `dx-open-runtime`; no hay soporte documentado para otras plataformas.
- Requiere un host x86-64 con AVX2 y FMA y Ubuntu 26.04; los grafos DXNN son binarios propietarios.
- No se documentan sesgos, cobertura idiomática ni composición del dataset del modelo base.
- El proyecto es comunitario y no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha empresa.
- Licencia Apache 2.0 con aviso adicional en `NOTICE` que debe revisarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación del runtime (v0.7.4): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Notas de benchmarks: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/NOTICE
