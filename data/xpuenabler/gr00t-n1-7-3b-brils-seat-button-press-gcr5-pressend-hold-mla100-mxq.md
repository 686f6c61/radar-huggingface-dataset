# xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-mla100-mxq

## Resumen

GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-mla100-mxq es un artefacto de despliegue derivado del modelo fundacional de robótica GR00T N1.7 (3.000 millones de parametros) de NVIDIA, afinado por el usuario xpuenabler para una tarea concreta de manipulacion: pulsar y mantener un boton de asiento con una pinza GR5 sobre una plataforma BRILS. No es un modelo nuevo, sino una compilacion en formato MXQ de un checkpoint afinado (`checkpoint-10000/`), destinada al acelerador de inferencia Mobilint MLA100 (ARIES, target `aries-rb`).

El interes practico del repositorio es que documenta de forma reproducible el flujo de compilacion en GPU (RTX 3090) y la posterior verificacion en el servidor MLA100, incluyendo datos de calibracion, hashes SHA-256, tiempos de compilacion y picos de memoria. El estado declarado es "solo Parte 1": los cuatro bloques MXQ estan generados pero no verificados en hardware real (`verified: false`), por lo que el paquete no es directamente utilizable en produccion sin ejecutar la Parte 2 en el servidor NPU.

La relevancia es acotada pero clara: muestra como llevar una politica VLA (vision-language-action) de 3B a un NPU de borde mediante cuantizacion y compilacion, un paso habitualmente opaco en los repositorios de robótica. La distribucion se hace bajo la licencia NVIDIA Open Model License, con pesos en formato propietario MXQ y scripts auxiliares en Python y shell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) GR00T N1.7; bloques separados vision, language, encode y denoise_step |
| Parametros totales | 3B (segun nomenclatura del modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitudes de token de calibracion: 194/195) |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint; bits/options JSON incluidos en el repo), language con rotacion (`rotation.npy`) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | MXQ (4 ficheros), checkpoint base en safetensors + JSON |
| Tamano del repo | 22,1 GB (bundle Parte 1: 19,5 GB) |
| Libreria | mobilint (qbcompiler 1.4.1) |
| Hardware objetivo | Mobilint MLA100 (ARIES, target `aries-rb`) |
| Modelo base | xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold (revision `29910e9`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GR00T N1.7 de NVIDIA, una politica VLA que combina codificadores de vision, un backbone de lenguaje y un modulo de difusion para generar acciones continuas. En esta compilacion los componentes se exportan por separado: `vision` (418 MB), `language` (820 MB, con rotacion de pesos), `encode` (205 MB) y `denoise_step` (1.222 MB). El bloque `denoise_step` corresponde al modulo de difusion que refina las acciones, coherente con el esquema de GR00T.

El afinado se realizo sobre el dataset `geonmin-kim/brils-seat-button-press-gcr5-pressend-hold`, con instrucciones de texto y trayectorias de un robot con pinza GR5. La calibracion para la cuantizacion uso 320 fotogramas (5 instrucciones x 64, repartidos en el progreso de la trayectoria y episodios), pasados por la politica de referencia en GPU con el mismo grabador que `run_server.py --capture-dir`. Los recuentos de muestras por bloque (vision 640, language 320, encode 320, denoise_step 1.280) coinciden con los de la guia `xpu-vla-for-mla100`.

No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO. Como innovacion tecnica destacable, la model card reporta una verificacion de compatibilidad entre versiones de codigo: mismo fotograma y semilla a traves de dos versiones del codigo dan un coseno de accion minimo de 1,00000, MAE medio de 1,6e-04 rad y error absoluto maximo de 0,011 rad (2 de 320 muestras). Tambien se aplica un parche de compatibilidad (`processor_config.compat.json`) que elimina la clave `strict_action_padding_mask` sin modificar los pesos.

## Capacidades

- Generacion de acciones roboticas para una tarea especifica: pulsar y mantener un boton de asiento con pinza GR5 sobre plataforma BRILS.
- Entrada multimodal: observaciones de vision (imagenes) e instrucciones en lenguaje natural.
- Condicionamiento por instruccion textual (el dataset de calibracion contiene 5 instrucciones distintas).
- Inferencia en NPU Mobilint MLA100 mediante el runtime `mobilint` y los scripts de `xpu-vla-for-mla100`.
- Verificacion numerica de la cuantizacion: el repositorio incluye entradas de calibracion y salidas de referencia para comparar coseno por bloque (umbral >= 0,9).
- No se documentan capacidades de tool calling, agentes multi-paso, conversacion multi-turno, vision generalista ni audio.

## Casos de uso

- **Automatizacion de una celda de manipulacion concreta**: el modelo genera trayectorias de accion para la tarea de pulsar y mantener el boton del asiento con la pinza GR5. Es adecuado porque el checkpoint esta afinado especificamente sobre ese dataset y esa morfologia.
- **Despliegue en robotica de borde con NPU**: los cuatro bloques MXQ estan compilados para el MLA100 (`aries-rb`), lo que permite ejecutar la politica en un acelerador de bajo consumo en lugar de una GPU de servidor.
- **Validacion de pipelines de cuantizacion VLA**: el repositorio aporta hashes, tiempos de compilacion, picos de VRAM y recuentos de muestras de calibracion, lo que sirve como caso de referencia para comprobar que una cuantizacion MXQ preserva la accion (coseno por bloque >= 0,9).
- **Integracion en simulacion Isaac Sim**: la model card indica que el simulador asociado es Isaac Sim (los pasos LIBERO de la guia no aplican), por lo que encaja en un bucle de evaluacion sim-to-real antes de pasar al robot fisico.
- **Reproduccion de compilaciones en GPU consumer**: la Parte 1 se ejecuto integramente en una RTX 3090 (24 GB), con picos de 10.357 MiB (encode), 10.687 MiB (language), 18.791 MiB (denoise_step) y 23.823 MiB (vision), lo que permite reproducir el flujo sin hardware de datacenter.
- **Auditoria de artefactos de modelo**: los ficheros `.sha256`, el manifiesto y los informes de error de cuantizacion permiten verificar integridad y trazabilidad del checkpoint (`bf4fa5a18a0b2ae2...`) antes de desplegar.
- **Base para afinar variantes de la misma tarea**: al estar documentado el checkpoint de origen y la revision (`29910e9`), sirve como punto de partida para otros checkpoints de la misma familia (`-pressend`, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de rendimiento son de compilacion y de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Compilacion `encode` (RTX 3090) | 4m01s, pico 10.357/24.576 MiB |
| Compilacion `language` | 17m06s, pico 10.687/24.576 MiB |
| Compilacion `denoise_step` | 55m28s, pico 18.791/24.576 MiB |
| Compilacion `vision` | 20m35s, pico 23.823/24.576 MiB |
| Coseno de accion minimo (codigo antiguo vs. nuevo) | 1,00000 |
| MAE medio de accion | 1,6e-04 rad |
| Error absoluto maximo de accion | 0,011 rad |
| Muestras evaluadas | 2 de 320 |
| Umbral de verificacion por bloque | coseno >= 0,9 |

## Requisitos de hardware

- **Compilacion (Parte 1)**: GPU con al menos 24 GB de VRAM. El bloque `vision` alcanzo 23.823 MiB en una RTX 3090, por lo que es el cuello de botella; una GPU de 16 GB no es suficiente para ese bloque.
- **Inferencia**: hardware objetivo Mobilint MLA100 (ARIES, target `aries-rb`). No se proporcionan requisitos de VRAM para inferencia en GPU.
- **GPU recomendadas para compilar**: RTX 3090 (verificado); por encima de 24 GB (A100, H100, RTX 4090 de 24 GB) el margen es mayor, aunque no hay datos publicados de esas configuraciones.
- **Cabe en consumer GPU**: si, para la fase de compilacion, en RTX 3090 o superior con 24 GB.
- **Opciones de despliegue**: runtime `mobilint` sobre MLA100, con los scripts de `xpu-vla-for-mla100` (`check_npu.sh`, `setup_env.sh npu`, `part2_unpack.sh`, `setup_brils_hold_model.sh`, `part2_verify_brils.sh`, `part2_action_compare_brils.sh`, `part2_latency.sh`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles; la model card incluye un script `part2_latency.sh` para medirlos, pero no se publican resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-mla100-mxq | 3B | no disponible | VLA, boton de asiento con pinza GR5 | NVIDIA Open Model License | MXQ para MLA100; `verified: false` |
| GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold (base) | 3B | no disponible | VLA, misma tarea | NVIDIA Open Model License | Checkpoint safetensors/JSON, revision `29910e9` |
| GR00T N1.7-3B (fundacional NVIDIA) | 3B | no disponible | VLA generalista | NVIDIA Open Model License | Pesos originales de NVIDIA |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes entre si.

## Limitaciones y advertencias

- **Estado no verificado**: el manifiesto declara `verified: false` para los cuatro bloques MXQ. Es obligatorio ejecutar la Parte 2 en el servidor MLA100 (incluido `part2_verify_brils.sh`, que debe devolver `verified=True`) antes de usar los ficheros.
- **Tarea muy acotada**: el modelo esta afinado para una unica tarea (pulsar y mantener un boton de asiento con pinza GR5 sobre BRILS) y no se documenta generalizacion a otras tareas, objetos o morfologias.
- **Idiomas y contexto**: no disponibles; se desconoce el soporte multilingue y la ventana de contexto efectiva.
- **Riesgo de alucinacion**: no evaluado; al tratarse de una politica de accion, el fallo se manifiesta como trayectorias incorrectas y no como texto inventado.
- **Licencia**: NVIDIA Open Model License, con condiciones adicionales sobre el uso comercial; revisar el enlace de licencia antes de un despliegue productivo.
- **Dependencias de software**: los scripts asumen la guia `xpu-vla-for-mla100` y qbcompiler 1.4.1; el codigo GR00T incluido es mas antiguo que el usado en entrenamiento y requiere `processor_config.compat.json`.
- **Conflictos de ficheros**: si hay otro conjunto MXQ de la misma familia en el servidor, hay que mover `gr00t/logs/part1/` antes de desempaquetar, porque `part2_unpack.sh` escribe los logs de Parte 1 en esa ruta.
- **Pasos no aplicables**: los pasos LIBERO 2-4, 2-8 y 2-9 de la guia no aplican; el simulador de este modelo es Isaac Sim.
- **Sesgos**: no se documenta ningun analisis de sesgos.
- **Metrica de verificacion parcial**: la comparacion de acciones entre versiones de codigo solo cubre 2 de 320 muestras, por lo que no es una validacion estadisticamente completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold-mla100-mxq
- Modelo base: https://huggingface.co/xpuenabler/GR00T-N1.7-3B-brils-seat-button-press-gcr5-pressend-hold
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/brils-seat-button-press-gcr5-pressend-hold
- Guia de compilacion e inferencia (referenciada en la model card): `nota-github/xpu-vla-for-mla100` (Parte 1 y `docs/en/02_part2_inference.md`)
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
