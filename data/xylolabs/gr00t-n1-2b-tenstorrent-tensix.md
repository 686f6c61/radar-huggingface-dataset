# Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix

## Resumen

GR00T-N1-2B-Tenstorrent-Tensix es una version cuantizada del modelo fundacional de robotica nvidia/GR00T-N1-2B (revision `fc879581ca32`), preparada por Xylolabs para ejecutarse sobre hardware Tenstorrent Blackhole mediante el runtime TT-NN (version 0.83.0) y el ejecutor tensor-runner. El modelo es un VLA (vision-language-action) de 2.000 millones de parametros que combina el backbone Eagle-2 con una cabeza de accion de 16 capas, y genera secuencias de acciones a partir de observaciones visuales, estado del robot e instrucciones en lenguaje natural.

La relevancia de esta publicacion es que traslada un modelo de robotica disenado para GPU NVIDIA a aceleradores Tensix con pesos precalibrados en rejillas BFP8 y BFP4. Xylolabs reporta cuantizaciones de 4 bits por elemento (4,38 GB por carpeta) con una correlacion de Pearson de 0,9989 (BFP8) y 0,9964 (BFP4) frente al modelo BF16 en 40 fotogramas de manipulacion held-out de LIBERO, y un rendimiento cerrado de 146/150 episodios con el modelo cuantizado frente a 143/150 en BF16 sobre LIBERO-Spatial y LIBERO-10.

El repositorio ocupa 8,8 GB porque contiene ambas variantes (BFP8 y BFP4) en safetensors, con el layout `[in, out]` que espera TT-NN. No es un modelo nuevo: la arquitectura, datos de entrenamiento y capacidades son los del GR00T-N1-2B original de NVIDIA, y la ficha no documenta el corpus de entrenamiento ni la longitud de contexto, que se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action): backbone Eagle-2 + cabeza de accion de 16 capas |
| Parametros totales | 2.000 millones (modelo base GR00T-N1-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 y BFP4 (rejillas Tenstorrent TT-NN, precalibradas); BFP4 generado con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License, nombre `nvidia-license`; solo investigacion y evaluacion, no uso comercial |
| Formato de pesos | safetensors (carpetas `bfp8/` y `bfp4/`, layout `[in, out]`) |

Datos adicionales del repositorio: peso por carpeta cuantizada de 4,38 GB; tamano total del repo 8,8 GB; pipeline declarado `robotics`; modelo base `nvidia/GR00T-N1-2B`.

## Arquitectura y entrenamiento

GR00T-N1-2B se estructura como un modelo de vision-lenguaje-accion con un backbone multimodal Eagle-2 que procesa imagenes (`pixel_values`) y texto tokenizado (`input_ids`) junto con la observacion de estado del robot (`state`), y una cabeza de accion de 16 capas que predice bloques de acciones condicionadas por un vector de ruido inicial (`init_noise`) y por un identificador de encarnacion (`eid`). El resultado son "action chunks", es decir, secuencias de acciones ejecutables en el robot, con soporte para distintas encarnaciones mediante el parametro `--eid`.

En esta reedicion no hay entrenamiento adicional: Xylolabs aplica una cuantizacion post-entrenamiento precalibrada sobre las rejillas numericas nativas de TT-NN. La version BFP8 usa una rejilla de 8 bits empaquetada al cargar en el dispositivo; la version BFP4 emplea una rejilla de 4 bits obtenida con cuantizacion por minimos cuadrados con correccion de errores al estilo GPTQ (OBS/GPTQ). La comparativa contra una cuantizacion RTN ingenua `bfloat4_b` en layout `[in, out]` muestra la ventaja del metodo OBS/GPTQ: frente a 0,9872 de correlacion Pearson en acciones para RTN, la rejilla BFP4 de Xylolabs alcanza 0,9964, y en el modulo de vision-lenguaje sube de 0,8341 a 0,9738. Tanto BFP8 como BFP4 son exactos en las 345 de 345 comprobaciones de layout `[in, out]` de TT-NN; BFP4 no requiere empaquetado en carga, mientras que BFP8 se empaqueta al cargar.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO al modelo original; corresponde consultar la model card de `nvidia/GR00T-N1-2B` para esos datos.

## Capacidades

- Generacion de acciones roboticas: produce bloques de accion a partir de observaciones visuales, estado propioceptivo e instrucciones, en formato de tensores (`actions.safetensors`).
- Condicionamiento multimodal: consume `pixel_values`, `input_ids`, `state` e `init_noise` en una misma inferencia (`observation.safetensors`).
- Soporte multi-encarnacion: el parametro `--eid` selecciona el identificador de cuerpo del robot, con al menos `eid=0` y `eid=1` documentados en el ejemplo de ejecucion.
- Compatibilidad con aceleradores Tenstorrent: pesos precalibrados para TT-NN 0.83.0 en Blackhole, con ejecucion mediante `tensix-runner`.
- Ejecucion en modo `eager` sobre p300c a 4,47 Hz (BFP8) y 4,54 Hz (BFP4) con lote 1.
- Capacidades de vision-lenguaje heredadas del backbone Eagle-2, verificadas por metricas de coseno y error relativo L2 del modulo VLM.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, modo de razonamiento ni multilingueismo.

## Casos de uso

- Manipulacion robotica en laboratorio con LIBERO: el modelo esta validado en tareas de manipulacion de LIBERO-Spatial y LIBERO-10, con 146/150 episodios correctos en evaluacion cerrada con la variante cuantizada, lo que lo hace adecuado para prototipos de investigacion en entornos simulados MuJoCo.
- Control de brazos manipuladores con camara: gracias al consumo conjunto de `pixel_values`, `state` e `input_ids`, se puede usar para generar acciones de agarre o apilamiento a partir de instrucciones en lenguaje natural, sin pipeline de percepcion separado.
- Despliegue sobre aceleradores Tenstorrent Blackhole: el caso de uso diferencial de esta ficha es ejecutar un VLA en hardware Tensix con 180 W de potencia nominal; las mediciones dan 33,0 W (BFP8) y 36,0 W (BFP4) a 4,47 y 4,54 Hz con lote 1, lo que reduce el consumo frente a GPU.
- Investigacion en cuantizacion de modelos VLA: las carpetas `bfp8/` y `bfp4/` y el `quant_report.json` permiten reproducir la comparativa frente a RTN `bfloat4_b` y medir el impacto de la cuantizacion en acciones y en el modulo de vision-lenguaje.
- Robotica de bajo consumo energetico en plataformas moviles: al operar en un p300c de 180 W con tan solo 33-36 W medidos, el modelo es apto para robots autonomos con restricciones termicas y de bateria.
- Evaluacion de politicas de accion por lotes offline: la entrada basada en ficheros safetensors (`observation.safetensors`, `actions.safetensors`) permite evaluar checkpoints y encarnaciones (`--eid`) en pipelines de validacion sin bucle de control en tiempo real.
- Integracion mediante agentes de codigo: la model card incluye un prompt listo para que un agente de programacion descargue los pesos y ejecute el flujo de inicio rapido, util para automatizar la puesta en marcha en un entorno de desarrollo.

## Benchmarks y rendimiento

Precision frente a BF16, medida en NVIDIA H200 (PyTorch `2.9.0+cu128`, `transformers 4.57.3`) sobre 40 fotogramas de manipulacion held-out de LIBERO:

| Build | Carpeta | Pesos (GB) | Action PCC | Action Cosine | Action nRMSE (/std) | Action MSE | VLM Cosine | VLM Rel-L2 | Exactitud layout TT-NN `[in, out]` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | - | - | 1,000000 | 1,000000 | 0,00000 | 0,000000 | 1,000000 | 0,00000 | - |
| Xylolabs 8 bits (empaquetado TT-NN) | `bfp8/` | 4,38 | 0,998891 | 0,998890 | 0,04711 | 0,001588 | 0,997141 | 0,07577 | empaquetado en carga |
| RTN nativo `bfloat4_b` `[in, out]` | comparador | - | 0,987171 | 0,987166 | 0,16012 | 0,018344 | 0,834097 | 0,59229 | 345/345 |
| Xylolabs 4 bits (OBS/GPTQ) | `bfp4/` | 4,38 | 0,996389 | 0,996390 | 0,08498 | 0,005167 | 0,973849 | 0,22727 | 345/345 |

Rendimiento en 1x Tenstorrent p300c (180 W, lote 1, modo `safe`, `eid=0`, TT-NN 0.83.0, tensor-runner del 2026-12-19):

| Carpeta | Modo | ms | Hz | W |
|---|---|---:|---:|---:|
| Xylolabs BFP8 `bfp8/` | eager | 223,62 | 4,47 | 33,0 |
| Xylolabs BFP4 `bfp4/` | eager | 220,19 | 4,54 | 36,0 |

Evaluacion en bucle cerrado (MuJoCo, GR00T-N1.7-LIBERO con la misma cuantizacion): 98,0 % en LIBERO-Spatial (100 episodios) y 96,0 % en LIBERO-10 (50 episodios), con un total de 146/150 frente a 143/150 en BF16.

## Requisitos de hardware

- VRAM/VRAM equivalente: cada carpeta cuantizada pesa 4,38 GB (`bfp8/` y `bfp4/`), por lo que hacen falta al menos esos 4,38 GB de memoria de acelerador para cargar los pesos, mas el espacio de activaciones y el buffer de observacion.
- GPU NVIDIA: la medicion de precision se realizo en una NVIDIA H200 con PyTorch 2.9.0+cu128 y transformers 4.57.3; no se publican cifras de latencia en GPU.
- Acelerador objetivo: 1x Tenstorrent Blackhole p300c, 180 W de potencia nominal, con TT-NN 0.83.0. No se documenta compatibilidad con Wormhole en esta model card.
- GPU de consumo: no disponible; la informacion proporcionada no indica si el modelo cuantizado cabe en tarjetas consumer (por ejemplo RTX 4090) ni si existe una ruta de ejecucion fuera de Tenstorrent.
- Opciones de despliegue: `tensix-runner` (version v0.4.0 en los enlaces de documentacion) sobre TT-NN; la descarga se hace con `hf download Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix --include 'bfp8/*' --local-dir .`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 223,62 ms y 4,47 Hz para BFP8; 220,19 ms y 4,54 Hz para BFP4, ambos en modo eager, lote 1, en un p300c.
- Consumo medido: 33,0 W con BFP8 y 36,0 W con BFP4 frente a los 180 W nominales del p300c.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Hardware | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Xylolabs GR00T-N1-2B-Tenstorrent-Tensix (BFP8) | 2.000 millones | BFP8 TT-NN | no disponible | NVIDIA License (solo investigacion) | Blackhole p300c | Action PCC 0,9989; 4,47 Hz; 33,0 W |
| Xylolabs GR00T-N1-2B-Tenstorrent-Tensix (BFP4) | 2.000 millones | BFP4 OBS/GPTQ | no disponible | NVIDIA License (solo investigacion) | Blackhole p300c | Action PCC 0,9964; 4,54 Hz; 36,0 W |
| nvidia/GR00T-N1-2B (BF16) | 2.000 millones | BF16 | no disponible | NVIDIA License | GPU NVIDIA | Referencia: Action PCC 1,0000; 143/150 en LIBERO cerrado |
| nvidia/GR00T-N1.7-LIBERO (cuantizado) | no disponible | misma cuantizacion que esta ficha | no disponible | no disponible | no disponible | 98,0 % LIBERO-Spatial; 96,0 % LIBERO-10; 146/150 total |

No se dispone de datos de otros modelos VLA de tamano comparable (por ejemplo de la familia Octo o RT-2) en la informacion proporcionada, por lo que no se incluyen en la comparativa.

## Limitaciones y advertencias

- Licencia restrictiva: NVIDIA License, explicitamente limitada a investigacion y evaluacion; no esta permitido el uso comercial.
- Modelo derivado: no es un modelo nuevo ni un fine-tuning de tareas; la arquitectura, los datos de entrenamiento y los sesgos son los de `nvidia/GR00T-N1-2B`.
- Precision reducida: frente a BF16, BFP4 pierde correlacion en acciones (0,9964 frente a 1,0000) y en el modulo de vision-lenguaje (0,9738 de coseno, 0,2273 de error relativo L2), por lo que para tareas sensibles conviene usar BFP8.
- Calibracion acotada: las metricas de precision se midieron sobre 40 fotogramas held-out de LIBERO; el comportamiento fuera de esa distribucion de manipulacion no esta validado.
- Rendimiento medido en un unico escenario: 1x p300c, lote 1, modo `safe`, `eid=0`, TT-NN 0.83.0 y tensor-runner del 2026-12-19; otros lotes, modos o versiones de software pueden variar.
- Dependencia fuerte de versiones: TT-NN 0.83.0 y `tensix-runner` v0.4.0; el layout `[in, out]` de TT-NN no coincide con el layout estandar de PyTorch, por lo que no es un checkpoint intercambiable sin conversion.
- Sin informacion de idiomas, longitud de contexto ni datos de sesgo: el riesgo de alucinacion y el comportamiento fuera de las instrucciones de entrenamiento no pueden evaluarse con la informacion disponible.
- Proyecto comunitario: la model card declara que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Sin feedback de la comunidad: 0 descargas y 0 likes en el momento de la consulta, y fecha de actualizacion de 2026-12-30, lo que indica un artefacto muy reciente y poco contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1-2B
- Revision upstream: https://huggingface.co/nvidia/GR00T-N1-2B/tree/fc879581ca32
- Referencia de bucle cerrado LIBERO: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gr00t-n1-2b-tenstorrent-tensix/
- Repositorio tensor-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de uso de tensor-runner (v0.4.0): https://github.com/XylolabsInc/tensix-runner/blob/v0.4.0/docs/usage.md#gr00t-action-chunks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark y cuantizacion (referenciados en la model card, sin URL directa): `BENCHMARKS.md`, `quant_report.json`, `MANIFEST`, `LICENSE`
