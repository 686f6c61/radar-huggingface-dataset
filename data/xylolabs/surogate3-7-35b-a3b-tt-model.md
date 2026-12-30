# Xylolabs/Surogate3.7-35B-A3B-tt-model

## Resumen

Surogate3.7-35B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo MoE surogate/Surogate3.7-35B-A3B sobre aceleradores Tenstorrent Blackhole (`P150`, 1 chip) mediante tensix-runner y tensix-kernels, sobre `ttnn==0.83.0`. No es un modelo nuevo: es un artefacto de distribucion (scripts, manifiesto y configuracion) que expone el modelo base como servidor HTTP compatible con OpenAI.

El modelo base es un Mixture of Experts de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos, segun indica el nombre `35B-A3B`. Los pesos se cargan en formato `bfp4-packed` (21,66 GB) desde el repositorio Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix, con commit fijado `3a7d3cd56da0`. Su relevancia ahora radica en la disponibilidad de una ruta de inferencia sobre hardware Blackhole, alternativa a GPUs NVIDIA, con metricas publicadas de TTFT, throughput y consumo por token.

La ficha cubre tanto el bundle de despliegue como las caracteristicas conocidas del modelo base. Se indica "no disponible" en todo dato que la informacion proporcionada no recoge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), backbone transformer; detalles de capas y atencion no disponibles |
| Parametros totales | ~35.000 millones (segun nombre `35B` del modelo base; cifra exacta no disponible) |
| Parametros activos | ~3.000 millones (segun nombre `A3B` del modelo base; cifra exacta no disponible) |
| Longitud de contexto | `max_model_len = 4224` en el servidor OpenAI del bundle (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | `bfp4-packed` (Block Floating Point 4 bits, 21,66 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos del modelo base) y Apache-2.0 para scripts y manifiesto del bundle |
| Formato de pesos | `bfp4-packed` (layout especifico de Tenstorrent, no safetensors/GGUF estandar) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts con aproximadamente 35B parametros totales y 3B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso equivalente. El bundle de Xylolabs no modifica los pesos: implementa los kernels de atencion, proyecciones y routing MoE sobre Tensix, con cache local de pesos MoE empaquetada en `bfp4-packed`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset, proceso de alineacion (RLHF/DPO) ni innovaciones del modelo base. El bundle si documenta detalles de despliegue: compilacion de kernels TT-NN por longitud de prompt en el primer arranque, reempaquetado de caches MoE locales, servidor HTTP con `max_num_seqs = 1` y `max_model_len = 4224`. El modo de razonamiento (etiquetas think) esta desactivado por defecto y se activa con `"chat_template_kwargs": {"enable_thinking": true}`.

## Capacidades

- Generacion de texto autoregresiva via servidor HTTP compatible con OpenAI.
- Tool calling / function calling: validado con `tt-model check --tools`; el changelog indica que se conservan los tipos de argumentos en las llamadas a herramientas.
- Modo de razonamiento opcional con etiquetas think, desactivado por defecto.
- Streaming de respuestas, con manejo de listas y ocultacion de cadenas de parada (segun changelog del 2026-12-30).
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles.
- Agentes multi-paso: soportados a nivel de API (tool calling), con una sola secuencia concurrente (`max_num_seqs = 1`).

## Casos de uso

- Servidor de pruebas sobre hardware Tenstorrent: desplegar un MoE de 35B en un chip Blackhole `P150` con `tt-model serve` y exponer un endpoint compatible con OpenAI para integrarlo en clientes existentes sin cambios de codigo.
- Evaluacion de cuantizacion bfp4: comparar calidad y latencia del formato `bfp4-packed` frente a otras precisiones usando los datos de divergencia KL y acierto publicados en el repositorio de pesos.
- Prototipado de agentes con tool calling: el bundle verifica llamadas a funciones con tipos de argumento conservados, adecuado para validar flujos de agente en hardware de bajo consumo.
- Investigacion en eficiencia energetica: las metricas publicadas incluyen vatios por token (0,759 J/tok en `P150`), utiles para estudios de coste operativo en inferencia.
- Benchmarking multi-chip: comparar `p150` (1 chip), `p300` (2 chips) y `p300x2` (4 chips) con las cifras de TTFT y throughput proporcionadas.
- Entornos aislados o edge con Blackhole: despliegue local con `tt-model pull --with-weights` y dependencias fijadas (TT-KMD >= 2.11, SFPI 7.96.0), sin necesidad de GPU NVIDIA.

## Benchmarks y rendimiento

Rendimiento del bundle en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`), con ISL 512 y OSL 128, 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 265,1 | 1.931,6 | 67,18 | 60,6 | 0,759 |
| p300 | 2 | 208,1 | 2.460,8 | 86,60 | 102,9 | 1,073 |
| p300x2 | 4 | 179,8 | 2.847,5 | 95,21 | 187,1 | 1,742 |

Los valores `d4096` reportados son 66,80 (`p150`), 85,11 (`p300`) y 93,24 (`p300x2`) tok/s en `tg`.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card remite a Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix para datos de divergencia KL y exactitud de answer-check.

## Requisitos de hardware

- Acelerador: Blackhole `P150` (1 chip) como minimo; perfiles `p300` (2 chips) y `p300x2` (4 chips) documentados.
- Memoria de pesos: 21,66 GB en `bfp4-packed` (`bfp4-packed/` del repositorio de pesos). Presupuesto de memoria del dispositivo no disponible.
- Sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por `install.sh`), `ttnn==0.83.0`.
- VRAM en GPU consumer: no aplica; el bundle esta disenado para Blackhole, no para CUDA.
- Despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), servidor HTTP compatible con OpenAI en el puerto indicado (20000 en el ejemplo).
- Concurrencia: `max_num_seqs = 1` y `max_model_len = 4224`; el primer arranque compila kernels TT-NN por longitud de prompt.
- Latencia y throughput: ver tabla de benchmarks (TTFT 179,8-265,1 ms; `tg` 67,18-95,21 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Surogate3.7-35B-A3B-tt-model | ~35B totales, ~3B activos | 4224 (servidor del bundle) | 67,18-95,21 tok/s `tg` en Blackhole (1-4 chips) | Apache-2.0 | Hugging Face, via tt-model-manager |
| surogate/Surogate3.7-35B-A3B | ~35B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix | ~35B totales, ~3B activos | no disponible | no disponible en la informacion | Apache-2.0 (no especificado) | Hugging Face (pesos `bfp4-packed`) |

No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; el repositorio de pesos menciona metricas de answer-check y divergencia KL, pero no se incluyen en esta ficha.
- Idiomas: no disponibles; la card no declara idiomas soportados.
- Contexto limitado a 4224 tokens en el servidor del bundle, inferior al que suelen ofrecer modelos de su tamano.
- Concurrencia de una sola secuencia (`max_num_seqs = 1`): no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Compilacion de kernels TT-NN por longitud de prompt en el primer arranque: los tiempos de arranque inicial pueden ser elevados.
- Dependencia de versiones concretas: TT-KMD >= 2.11, SFPI 7.96.0, `ttnn==0.83.0` y commits fijados en `install.sh`; actualizaciones pueden requerir recompilacion.
- Formato `bfp4-packed` especifico de Tenstorrent: no es portable a otros backends sin conversion.
- Proyecto independiente de la comunidad: no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache-2.0 en pesos y scripts, pero se recomienda revisar `LICENSE` y `NOTICE` del bundle para condiciones concretas de redistribucion.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-tt-model
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Pesos en formato Tenstorrent: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
