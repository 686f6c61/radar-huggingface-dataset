# Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model

## Resumen

Muse-Glimmer-1.5-30B-Strata-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo de texto meta-models/Muse-Glimmer-1.5-30B (30B parametros densos, 52 capas) sobre aceleradores Tenstorrent Blackhole P300x2 en configuracion de 4 chips. No se trata de un nuevo modelo de pesos: el repositorio no almacena copias de los pesos y estos se cargan desde el repositorio upstream (revision `4bc2b4050e6e`). Lo que aporta el repositorio son scripts y configuracion para servir el modelo mediante el stack tt-strata, tensix-runner y tensix-kernels sobre `ttnn==0.83.0`.

El interes tecnico reside en la implementacion Strata `S3_K`, un MLP SwiGLU de "expertos virtuales" con cuantizacion `bfloat8_b` y atencion GQA con proyeccion de puerta en TP4, distribuida en paralelo de tensor y de expertos (TP4+EP4) sobre los cuatro chips. El paquete esta pensado para entornos de inferencia en hardware Tenstorrent, no para GPU convencionales, y se distribuye con scripts bajo Apache-2.0 mientras los pesos siguen la Muse Community License Agreement del modelo base.

Es relevante ahora porque demuestra la portabilidad de un decoder denso de 30B a hardware no-GPU con un consumo medido de 160,5 W y un almacen cuantizado de aproximadamente 19,7 GiB en NVMe, aunque en estado de preview y con rendimiento limitado (2,8 tok/s en generacion, un solo usuario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso de 52 capas con MLP SwiGLU Strata `S3_K` (expertos virtuales) y atencion GQA con proyeccion de puerta en TP4 |
| Parametros totales | 30B (segun nombre y model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | `bfloat8_b` en el MLP (expertos cuantizados, 8,05 GiB); no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Scripts y configuracion: Apache-2.0. Pesos: Muse Community License Agreement (upstream) |
| Formato de pesos | Pesos cargados desde el repositorio upstream de meta-models/Muse-Glimmer-1.5-30B; almacen local Strata `S3_K` (~19,7 GiB en NVMe) |

## Arquitectura y entrenamiento

El modelo base es un decoder de texto denso de 30B parametros con 52 capas. La implementacion de Xylolabs sustituye o adapta el MLP por un modulo Strata `S3_K` de expertos virtuales con activacion SwiGLU, cuantizado en `bfloat8_b`, y ejecuta la atencion GQA con proyeccion de puerta en paralelo de tensor de grado 4 (TP4). El despliegue combina TP4 con paralelo de expertos EP4 sobre cuatro chips Blackhole en un anillo 1x4, con 6,12 GiB por chip.

No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento; la contribucion del repositorio es de inferencia y despliegue (kernels Tensix, runtime tt-strata, gestion de almacen cuantizado y servicio via tt-model-manager). El stack requiere `ttnn==0.83.0`, TT-KMD >= 2.11 y, si la toolchain del host difiere, instala SFPI 7.96.0 en el entorno virtual.

## Capacidades

- Generacion de texto autoregresiva en modo decoder-only, con decodificacion greedy verificada (7/7 comprobaciones de prompt en el benchmark publicado).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Muse-Glimmer-1.5-30B, no evaluadas en este paquete (el autor indica que no se han ejecutado suites de tareas downstream).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el servicio esta limitado a `max_num_seqs: 1`.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documenta modo thinking, vision ni audio; el modelo es solo texto.
- Decodificacion especulativa (MTP): desactivada en el benchmark publicado ("plain decode, MTP off").

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: el paquete permite levantar un decoder de 30B sobre cuatro chips Blackhole con `tt-model pull` y `tt-model serve`, util para medir TTFT, throughput y consumo en un entorno reproducible antes de comprometer infraestructura.
- Prototipado de inferencia de bajo consumo: con 160,5 W medidos en el perfil p300x2 y un almacen cuantizado de 19,7 GiB, encaja en escenarios donde la eficiencia energetica prima sobre la latencia, como bancos de pruebas o entornos embebidos de servidor.
- Generacion de texto por lotes pequenos sin requisitos de interactividad: a 2,8 tok/s en generacion, es adecuado para tareas offline (resumenes, clasificacion, generacion de borradores) donde no se necesita respuesta en tiempo real.
- Validacion de pipelines de cuantizacion `bfloat8_b`: el repositorio sirve para comprobar la fidelidad de la cuantizacion del MLP frente al modelo upstream en tareas de generacion controladas.
- Integracion en infraestructura con tt-model-manager: el flujo `tt-model pull/serve/check/stop` permite automatizar el ciclo de vida del servicio en un cluster con Blackhole y puerto 20000.
- Investigacion sobre paralelismo TP4+EP4 en acceleradores no-GPU: los scripts y kernels publicados (tt-strata, tensix-runner, tensix-kernels) sirven como referencia para portar otros modelos densos a la misma topologia.
- Base para fine-tuning o evaluacion comparativa: al cargar los pesos upstream, puede usarse como punto de partida para experimentos que necesiten un decoder de 30B ejecutandose en hardware Tenstorrent.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (TT-QuietBox 2, 4x Blackhole p300c, anillo 1x4, 180 W/chip, batch 1, decodificacion plana con MTP desactivado, ttnn 0.83.0, suma hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill (pp) | Generacion (tg) | Consumo | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 3,06 s | 167,2 tok/s | 2,8 tok/s | 160,5 W | 60,67 | 4 chips TP4+EP4 Strata S3_K (6,12 GiB/chip) |

Comprobaciones greedy de prompt: 7/7 correctas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: 6,12 GiB por chip en la configuracion TP4+EP4; 4 chips Blackhole en anillo 1x4 (2x p300c, 128 GB GDDR6 en total segun la model card).
- GPU recomendadas: no aplica; el paquete esta disenado exclusivamente para Tenstorrent Blackhole P300x2 / TT-QuietBox 2. No se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no; requiere hardware Tenstorrent.
- Almacenamiento: ~19,7 GiB en NVMe para el almacen local Strata `S3_K` (8,05 GiB de expertos MLP cuantizados), salvo que se pase `--store`.
- Sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, tt-model-manager; SFPI 7.96.0 se instala en el venv si la toolchain del host difiere.
- Opciones de despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 3,06 s con ISL 512; prefill de 167,2 tok/s; generacion de 2,8 tok/s con OSL 128 y un usuario; 60,67 J/tok; 160,5 W de consumo agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Strata-tt-model (Xylolabs) | 30B densos | 4.096 | 4x Blackhole P300x2 | 2,8 tok/s tg, 167,2 tok/s pp, 160,5 W | Apache-2.0 (scripts) + Muse Community License (pesos) | Hugging Face, preview |
| meta-models/Muse-Glimmer-1.5-30B (upstream) | 30B densos | No disponible | GPU generica (no especificado) | No disponible | Muse Community License Agreement | Hugging Face |
| Alternativas de 30B en GPU (p. ej. familias abiertas de 27B-32B) | ~27B-32B | No disponible | GPU | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks ni de comparativas oficiales con otros modelos en la informacion proporcionada; la unica comparacion posible es con el propio modelo base, del que este repositorio es un port de inferencia.

## Limitaciones y advertencias

- Requiere obligatoriamente 4 chips Blackhole en anillo 1x4 (2x p300c, 128 GB GDDR6) para el servicio TP4+EP4 por defecto; no funciona en otras configuraciones sin adaptacion.
- El primer arranque empaqueta el almacen local Strata `S3_K` (~19,7 GiB en NVMe), lo que anade tiempo y espacio en disco.
- Solo texto, un unico usuario (`max_num_seqs: 1`) y contexto de 4.096 tokens: no apto para cargas concurrentes ni conversaciones largas.
- Estado de preview: el puerto es preliminar y no se han ejecutado suites completas de tareas downstream, por lo que la calidad del modelo en tareas reales no esta validada en este paquete.
- Rendimiento de generacion bajo (2,8 tok/s), inadecuado para aplicaciones interactivas en tiempo real.
- Licencia de pesos restrictiva: los pesos se rigen por la Muse Community License Agreement y su USAGE_POLICY.md, con posibles restricciones de uso comercial que deben revisarse antes de produccion; solo los scripts y la configuracion son Apache-2.0.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de 30B sin evaluacion publicada en este paquete, deben asumirse los riesgos habituales de un decoder de texto.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencias de version estricta: `ttnn==0.83.0`, TT-KMD >= 2.11 y SFPI 7.96.0; incompatibilidades de toolchain pueden impedir el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/37b151158566ab7ec5abe5b4cbe5f3ba6178b80d
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/c8c51c386f0ecc502a1105d4c5311db225e69774
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/fbc29ef6ad18b1bbc89cb3a51f976b248697f061
- tensix-bfp-gptq (assets del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md: referenciado en la model card del repositorio (ruta relativa no enlazada)
- LICENSE y USAGE_POLICY.md: referenciados en la model card del repositorio (ruta relativa no enlazada)
