# Xylolabs/smolvla-base-Tensix-Components

## Resumen

Xylolabs/smolvla-base-Tensix-Components es un paquete de componentes de inferencia extraidos de SmolVLA (lerobot/smolvla_base) y preparados para su ejecucion en hardware Tenstorrent Tensix mediante la pila de software tt-metal. El proyecto es una iniciativa comunitaria independiente de Xylolabs, no afiliada a Tenstorrent Inc., y su objetivo es facilitar el despliegue de una politica de robotica visual-lenguaje-accion (VLA) en aceleradores Tensix sin necesidad de reentrenar el modelo base.

SmolVLA es un modelo VLA que combina un backbone vision-lenguaje (derivado de SmolVLM2) con un experto de acciones de 16 capas, formando una arquitectura de 297 capas lineales. El paquete distribuido en este repositorio incluye el componente de vision mas conector, el prefijo de texto de 16 capas, el experto de acciones de 16 capas con proyecciones de accion y tiempo, y los tensores de estado y ensamblaje, todo empaquetado en bfloat16 y float32 dentro de la carpeta `components-bf16/`.

La relevancia actual reside en que permite ejecutar politicas de robotica en hardware alternativo a GPU, con evaluaciones cerradas en los cuatro suites de LIBERO y una ablation completa de 7 configuraciones de precision, incluyendo cuantizacion BFP (`bfloat8_b`, `bfloat4_b`) especifica de la arquitectura Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (backbone vision-lenguaje SmolVLM2 con prefijo de texto de 16 capas y experto de acciones de 16 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP32, `bfloat8_b` (RTN), `bfloat4_b` (GPTQ y RTN), configuracion mixta VLM `bfloat8_b` + Expert `bfloat4_b` |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (componentes, carpeta `components-bf16/`) |
| Tamano del repositorio | 0.8 GB |
| Libreria | PyTorch |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |
| Relacion con modelo base | cuantizado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA del proyecto LeRobot, descrita en arXiv:2506.01844. Combina un backbone de vision-lenguaje basado en SmolVLM2, un prefijo de texto de 16 capas y un experto de acciones de 16 capas con proyecciones de accion y tiempo. El paquete distribuido no contiene el modelo completo, sino los componentes de inferencia seleccionados y los tensores de estado y ensamblaje necesarios para reconstruir la politica junto con LeRobot, su tokenizador y el preprocesado correspondiente.

Este repositorio no ha sido reentrenado: es una cuantizacion y reempaquetado del modelo base `lerobot/smolvla_base` para la rejilla BFP (`[in, out]` block-16) de TT-NN en hardware Tenstorrent Tensix. Las evaluaciones de la model card se realizan sobre el fine-tune `lerobot/smolvla_libero` (commit `1611e7bf8e07`), que comparte la misma arquitectura de 297 capas lineales. No se dispone de informacion sobre los datos de entrenamiento originales de SmolVLA en la documentacion proporcionada.

## Capacidades

- Generacion de acciones en tareas de manipulacion robotica controladas desde observaciones visuales y texto.
- Politica visual-lenguaje-accion (VLA) de extremo a extremo, entrenada para entornos simulados tipo LIBERO.
- Ejecucion en hardware Tenstorrent Tensix mediante tt-metal y la rejilla TT-NN BFP.
- Cuantizacion especifica de la arquitectura Tensix: `bfloat8_b` y `bfloat4_b`, con soporte GPTQ.
- Evaluacion cerrada (*closed-loop*) en MuJoCo sobre los cuatro suites de LIBERO.
- Soporte de idioma: en.
- No disponible: tool calling, function calling, capacidades de agentes multi-paso, pensamiento extendido, vision generalista o audio.

## Casos de uso

- Investigacion en robotica simulada: evaluar policies VLA sobre LIBERO con una rejilla cerrada de 200 episodios pareados en MuJoCo para comparar precisiones (`bfloat8_b`, `bfloat4_b`, configuraciones mixtas).
- Despliegue en aceleradores Tenstorrent: sustituir GPU por hardware Tensix en laboratorios de robotica que necesiten ejecutar politicas VLA en local con el stack tt-metal.
- Ablation de precision: usar el conjunto de 7 configuraciones de cuantizacion para medir el impact de BFP en exactitud de tarea, deriva de efector final (EEF drift) y paridad open-loop.
- Prototipado de pipelines de robotica con LeRobot: reconstruir la politica completa importando los componentes en `components-bf16/` junto al tokenizador y preprocesado de LeRobot.
- Reproducibilidad en entornos sin acceso a GPU NVIDIA: permitir experimentos cerrados con politicas SmolVLA en hardware Tenstorrent documentando precision, semillas y episodios pareados.
- Integracion en brazos manipuladores con camara: aplicar la politica para tareas pick-and-place en los suites Spatial, Object, Goal y LIBERO-10 una vez validada la paridad open-loop.

## Benchmarks y rendimiento

Evaluacion cerrada en LIBERO sobre `lerobot/smolvla_libero` (commit `1611e7bf8e07`, 297 capas lineales), 50 episodios pareados MuJoCo por suite, 200 por configuracion, rejilla TT-NN BFP block-16:

| Precision | Spatial | Object | Goal | LIBERO-10 | Combined (200) | OL Cos | OL nRMSE | EEF drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 84.0% | 90.0% | 92.0% | 80.0% | 173/200 (86.5%) | 1.0000 | 0.000 | 0.00 cm |
| `bfloat8_b` (RTN) | 82.0% | 94.0% | 86.0% | 78.0% | 170/200 (85.0%) | 0.9997 | 0.026 | 2.35 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 90.0% | 86.0% | 82.0% | 76.0% | 167/200 (83.5%) | 0.9980 | 0.066 | 3.52 cm |
| `bfloat4_b` (GPTQ) | 78.0% | 88.0% | 80.0% | 68.0% | 157/200 (78.5%) | 0.9915 | 0.130 | 4.16 cm |
| `bfloat4_b` (RTN) | 44.0% | 76.0% | 20.0% | 36.0% | 88/200 (44.0%) | 0.9682 | 0.251 | 11.05 cm |

No se han publicado otros resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra cerrada; el repositorio ocupa 0.8 GB en disco con pesos en BF16 y FP32 y no contiene la politica completa.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole, Wormhole) con la pila tenstorrent/tt-metal y la rejilla TT-NN BFP block-16.
- Compatibilidad con GPU consumer: no disponible; este repositorio es un paquete especifico para Tensix, no para GPU.
- Despliegue: cargador `load_components.py` incluido en la carpeta `components-bf16/`, mas LeRobot para construir la politica completa con tokenizador y preprocesado.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Descarga: `hf download Xylolabs/smolvla-base-Tenorstorrent-Tensix --include "components-bf16/*"` (segun la model card, el identificador del repositorio en ese comando es el original del card; el repositorio actual es `Xylolabs/smolvla-base-Tensix-Components`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponible para Tensix |
|---|---|---|---|---|---|---|
| Xylolabs/smolvla-base-Tensix-Components | Componentes VLA (Tensix, cuantizado) | no disponible | no disponible | 86.5% combined BF16 (173/200) | Apache 2.0 | Si |
| lerobot/smolvla_base | Modelo VLA base | no disponible | no disponible | no disponible | Apache 2.0 | No (requiere conversion) |
| lerobot/smolvla_libero | Fine-tune LIBERO de SmolVLA | no disponible | no disponible | base de las evaluaciones anteriores | Apache 2.0 | No |

No se dispone de datos suficientes en la informacion proporcionada para comparar con policy VLA alternativas (por ejemplo, pi0, OpenVLA); se indica explicitamente como no disponible.

## Limitaciones y advertencias

- No es un modelo completo: solo contiene componentes de inferencia seleccionados; sin LeRobot, tokenizador y preprocesado no puede ejecutarse la politica.
- El rendimiento en LIBERO es especifico de `lerobot/smolvla_libero`; no se garantiza transferencia a tareas reales fuera de la simulacion MuJoCo.
- La cuantizacion `bfloat4_b` (RTN) muestra degradacion severa (88/200, 44.0% combined) y no es recomendable para tareas de control fino; se prefiere `bfloat8_b` o `bfloat4_b` GPTQ.
- La deriva de efector final (EEF drift) crece con la cuantizacion: 0.00 cm en BF16 frente a 11.05 cm en `bfloat4_b` RTN.
- Solo idioma ingles; no hay soporte multi-idioma documentado.
- Licencia Apache 2.0 heredada del modelo base y del backbone SmolVLM2; el uso comercial esta permitido siempre que se respeten atribuciones (ver `NOTICE` y `CODE_LICENSE`).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se han publicado sesgos conocidos ni tasas de alucinacion para este paquete en la informacion disponible.
- Riesgo de incompatibilidad de version con tt-metal: la rejilla TT-NN BFP block-16 y el cargador `load_components.py` estan ligados a versiones concretas del stack; verificar la version antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tensix-Components
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-tenstorrent-tensix/
- Stack tt-metal: https://github.com/tenstorrent/tt-metal
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Fine-tune LIBERO: https://huggingface.co/lerobot/smolvla_libero
- LeRobot: https://github.com/huggingface/lerobot
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio del cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: BENCHMARKS.md en el repositorio Hugging Face
