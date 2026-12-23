# Xylolabs/smolvla-base-Tenstorrent-Tensix-Components

## Resumen

`Xylolabs/smolvla-base-Tenstorrent-Tensix-Components` es un paquete de componentes de inferencia extraidos de SmolVLA (`lerobot/smolvla_base`), un modelo de vision-lenguaje-accion (VLA) orientado a robotica, preparados para ejecutarse sobre la arquitectura Tensix de Tenstorrent. No es un modelo completo autonomo: contiene un subconjunto seleccionado de tensores (vision mas conector, prefijo de texto de 16 capas, experto de accion de 16 capas con proyecciones de accion y tiempo, y tensores de estado y ensamblaje) empaquetados en `components-bf16/` en FP32 y BF16.

El interes practico reside en que permite llevar la politica SmolVLA a aceleradores Tenstorrent (Wormhole/Blackhole) mediante el stack TT-NN y `tt-metal`, con evaluaciones de bucle cerrado publicadas sobre las cuatro suites de LIBERO. El repositorio ocupa 0,8 GB y esta bajo licencia Apache 2.0, igual que el modelo base y el backbone SmolVLM2.

Es relevante ahora porque la inferencia de politicas VLA en hardware especializado es un cuello de botella para el despliegue real de robots, y este paquete documenta de forma cuantitativa el compromiso entre precision numerica (BF16 frente a formatos `bfloat8_b`/`bfloat4_b`) y tasa de exito en tareas de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLM2 (vision-lenguaje) con experto de accion; 297 capas lineales en total |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP32; evaluados tambien `bfloat8_b` (RTN) y `bfloat4_b` (RTN y GPTQ) en la grid BFP de TT-NN |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (componentes en `components-bf16/`, FP32/BF16) |

## Arquitectura y entrenamiento

El modelo base SmolVLA combina un backbone de vision-lenguaje SmolVLM2 con un experto de accion que genera comandos motores a partir de observaciones visuales y estado del robot. La variante publicada aqui no incluye el modelo completo, sino componentes de inferencia seleccionados: bloque de vision y conector, prefijo de texto de 16 capas, experto de accion de 16 capas con proyecciones de accion y de tiempo, y tensores auxiliares de estado y ensamblaje. La arquitectura completa consta de 297 capas lineales, segun la model card.

Los pesos se han preparado para la grid BFP nativa de TT-NN (`[in, out]` block-16), lo que permite ejecutar la politica en precision BF16 o en formatos de bloque de menor ancho (`bfloat8_b`, `bfloat4_b`) con y sin GPTQ. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Para reconstruir la politica completa es necesario LeRobot, su tokenizer y su pipeline de preprocesado.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales y estado del robot (pipeline `robotics`).
- Percepcion visual mediante el bloque de vision y conector de SmolVLM2.
- Procesamiento de instrucciones en lenguaje natural en ingles (prefijo de texto de 16 capas).
- Control de bucle cerrado en tareas de manipulacion, validado en las suites LIBERO (Spatial, Object, Goal, LIBERO-10).
- Inferencia en aceleradores Tenstorrent Tensix mediante TT-NN y `tt-metal`.
- Soporte de cuantizacion en bloque (`bfloat8_b`, `bfloat4_b`) con GPTQ y RTN para reducir huella de memoria.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explicito.

## Casos de uso

- Manipulacion robotica en bucle cerrado sobre LIBERO: el paquete permite reproducir las evaluaciones publicadas (200 episodios MuJoCo por brazo) y validar la paridad numerica frente a la referencia en GPU antes de desplegar en hardware Tenstorrent.
- Despliegue en aceleradores Tenstorrent Wormhole/Blackhole: los componentes en `components-bf16/` estan preparados para la grid BFP block-16 de TT-NN, de modo que un equipo con hardware Tensix puede ejecutar la politica sin recompilar los pesos desde cero.
- Investigacion sobre cuantizacion de politicas VLA: la tabla de ablacion de 7 brazos y los datos por suite permiten estudiar el impacto de `bfloat8_b` y `bfloat4_b` (RTN frente a GPTQ) en tasa de exito y deriva del efector final.
- Integracion en pipelines LeRobot: cargando los componentes con `load_components.py` y ensamblando la politica completa con LeRobot, tokenizer y preprocesado, se puede sustituir el backend de inferencia por TT-NN manteniendo la interfaz de la politica.
- Prototipado de robots de bajo coste: al reducir el ancho numerico a formatos de bloque se disminuye la huella de memoria del experto de accion, lo que facilita ejecutar la politica en dispositivos con presupuesto de memoria limitado.
- Validacion de paridad abierta (open-loop): las metricas OL Cos y OL nRMSE publicadas sirven como test de regresion para detectar degradaciones al portar la politica a nuevas versiones de `tt-metal` o a otras precisiones.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado sobre `lerobot/smolvla_libero` (`1611e7bf8e07`, misma arquitectura de 297 capas lineales), 50 episodios MuJoCo emparejados por suite, 200 por brazo, en la grid BFP block-16 nativa de TT-NN:

| Precision | Spatial | Object | Goal | LIBERO-10 | Combined (200) | OL Cos | OL nRMSE | EEF drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 84.0% | 90.0% | 92.0% | 80.0% | 173/200 (86.5%) | 1.0000 | 0.000 | 0.00 cm |
| `bfloat8_b` (RTN) | 82.0% | 94.0% | 86.0% | 78.0% | 170/200 (85.0%) | 0.9997 | 0.026 | 2.35 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 90.0% | 86.0% | 82.0% | 76.0% | 167/200 (83.5%) | 0.9980 | 0.066 | 3.52 cm |
| `bfloat4_b` (GPTQ) | 78.0% | 88.0% | 80.0% | 68.0% | 157/200 (78.5%) | 0.9915 | 0.130 | 4.16 cm |
| `bfloat4_b` (RTN) | 44.0% | 76.0% | 20.0% | 36.0% | 88/200 (44.0%) | 0.9682 | 0.251 | 11.05 cm |

La model card indica que la ablacion completa de 7 brazos y la paridad open-loop por suite estan en `BENCHMARKS.md`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio de componentes ocupa 0,81 GB en FP32/BF16, y la politica completa requiere ademas LeRobot, tokenizer y preprocesado.
- GPU recomendadas: no se especifican; el destino principal son aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN y `tt-metal`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: TT-NN / `tt-metal` en hardware Tenstorrent; carga de componentes con `load_components.py`; ensamblaje de la politica con LeRobot. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Xylolabs/smolvla-base-Tenstorrent-Tensix-Components` | Componentes VLA para Tensix | no disponible (297 capas lineales) | no disponible | 86,5% combinado en LIBERO (BF16) | apache-2.0 | Hugging Face, 23 descargas |
| `lerobot/smolvla_base` | VLA completo | no disponible | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |
| `lerobot/smolvla_libero` | VLA ajustado a LIBERO | no disponible (297 capas lineales) | no disponible | referencia usada en la evaluacion | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas fuera de la familia SmolVLA.

## Limitaciones y advertencias

- El repositorio no contiene un modelo ejecutable de extremo a extremo: son componentes seleccionados que requieren LeRobot, tokenizer y preprocesado para construir la politica completa.
- Solo se declara soporte de ingles (`en`); no hay evidencia de capacidades multilingues.
- La cuantizacion agresiva degrada gravemente el rendimiento: `bfloat4_b` con RTN cae al 44,0% combinado frente al 86,5% en BF16, con una deriva del efector final de 11,05 cm.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al tratarse de una politica de accion, los errores se manifiestan como acciones incorrectas mas que como texto.
- La evaluacion se limita a simulacion MuJoCo en LIBERO; no hay datos de transferencia a robot real.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La fecha de creacion del repositorio (2026-11-14) y la de actualizacion (2026-12-20) son posteriores a la fecha actual, lo que conviene verificar antes de citar el recurso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo ajustado a LIBERO: https://huggingface.co/lerobot/smolvla_libero
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
