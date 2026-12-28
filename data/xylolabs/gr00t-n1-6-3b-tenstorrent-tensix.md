# Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.6-3B-Tenstorrent-Tensix es una version cuantizada en formato BFP8 y BFP4 del modelo fundacional de robotica nvidia/GR00T-N1.6-3B, preparada por Xylolabs para su ejecucion sobre hardware Tenstorrent (arquitectura Tensix, chip Blackhole) mediante el runtime tensix-runner y TT-NN 0.83.0. El modelo combina un backbone VLM denominado Cosmos-Reason con una cabeza de accion ("action head") de 32 capas, configurando una arquitectura vision-language-action (VLA) orientada al control de robots manipuladores.

La relevancia de esta publicacion reside en que traslada un modelo de robotica de 3.000 millones de parametros al ecosistema Tenstorrent, un acelerador alternativo a GPU, y demuestra que la cuantizacion BFP8 preserva casi intacta la precision de la cabeza de accion (PCC de 0,999929 frente a BF16 en 40 fotogramas retenidos de LIBERO), a un coste de 6,57 GB de pesos y 171,87 ms por inferencia en un unico chip Blackhole p300c con 37 W de consumo.

El proyecto es una adaptacion comunitaria independiente, no afiliada a Tenstorrent, distribuida bajo la licencia NVIDIA original, y pensada para flujos de despliegue en robotica con requisitos de eficiencia energetica y disponibilidad de aceleradores no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): backbone VLM Cosmos-Reason mas cabeza de accion de 32 capas |
| Parametros totales | 3.000 millones (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (carpeta `bfp8/`) y BFP4 con OBS/GPTQ (carpeta `bfp4/`); pesos pre-calibrados en rejillas TT-NN |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (campo `license: other`, `license_name: nvidia-license`) |
| Formato de pesos | safetensors en BF16 con valores pre-calibrados a las rejillas BFP8/BFP4 de TT-NN y layout `[in, out]` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de nvidia/GR00T-N1.6-3B (revision upstream `d0814e7ecb19`), un modelo fundacional de robotica de tipo VLA que empareja un backbone de vision-lenguaje (Cosmos-Reason) con una cabeza de accion de 32 capas. No se ha publicado informacion en la model card sobre el dataset de entrenamiento, el numero de tokens, ni sobre el uso de RLHF o DPO en el modelo original.

La intervencion de Xylolabs se centra en la cuantizacion: los pesos se pre-calibran sobre las rejillas BFP8 y BFP4 nativas de TT-NN y se almacenan en safetensors BF16 con el layout `[in, out]` que exige TT-NN, de modo que la carga en hardware Tensix sea directa. Para la variante BFP4 se emplea cuantizacion OBS/GPTQ, que logra una precision significativamente superior a la cuantizacion RTN nativa `bfloat4_b` (VLM Cosine de 0,942682 frente a 0,815886 en la evaluacion sobre LIBERO). El paquete incluye el valor "TT-NN `[in, out]` Exact" como 471/471 en las variantes BFP4 y comparador, pero como "packed on load" en BFP8.

## Capacidades

- Generacion de acciones de control para robots manipuladores a partir de observaciones visuales y de lenguaje (pipeline `robotics`).
- Razonamiento visual y de lenguaje a traves del backbone VLM Cosmos-Reason.
- Ejecucion de tareas de manipulacion de objetos evaluadas en el entorno LIBERO-Spatial y LIBERO-10.
- Inferencia cerrada (closed-loop) en simulacion MuJoCo, con resultados de 98,0% en LIBERO-Spatial (100 episodios) y 96,0% en LIBERO-10 (50 episodios) en la variante GR00T-N1.7-LIBERO cuantizada de forma equivalente (la card aclara que los resultados de bucle abierto usan este checkpoint).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think), audio y otras modalidades adicionales: no disponible.

## Casos de uso

- Manipulacion robotica en entornos simulados: el modelo se emplea como politica VLA que recibe imagenes de camara e instrucciones de lenguaje y emite acciones motoras, validado en LIBERO-Spatial y LIBERO-10, lo que lo hace adecuado para prototipado y evaluacion de politicas antes del despliegue real.
- Despliegue en hardware Tenstorrent Blackhole: con 6,57 GB de pesos y 171,87 ms por inferencia a 37 W en un chip p300c, encaja en escenarios de robotica embebida con restricciones termicas y de consumo, como brazos manipuladores de laboratorio o estaciones de pick-and-place.
- Automatizacion de tareas de pick-and-place: la cabeza de accion de 32 capas permite generar trayectorias de agarre y colocacion a partir de instrucciones en lenguaje natural, aprovechando la precision del backbone para identificar objetos.
- Agentes roboticos en entornos controlados: integracion en bucles de control multi-paso donde el VLM interpreta la escena y la cabeza de accion cierra el lazo, por ejemplo para variaciones de posicion de objetos en cadenas de montaje.
- Investigacion en cuantizacion de modelos VLA: la publicacion sirve como referencia para medir el impacto de BFP8/BFP4 en cabezas de accion (PCC, Cosine, nRMSE) frente a BF16, con datos de LIBERO y comparador RTN.
- Evaluacion reproducible en simulacion: el repo incluye manifiesto, informe de cuantizacion y benchmarks, lo que facilita auditar el checkpoint antes de integrarlo en pipelines propios.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole p300c (180 W de limite, batch 1, `eid=0`, `seq_len_vl=96`, TT-NN 0.83.0, tensix-runner del 2026-12-20):

| Carpeta | Perfil | Modo | Mediana (ms) | Hz | W | Shape |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Xylolabs BFP8 `bfp8/` | safe | eager | 171,87 | 5,82 | 37,0 | `1x50x128` |
| Xylolabs BFP4 `bfp4/` | safe | eager | 208,98 | 4,79 | 36,0 | `1x50x128` |

Precision frente a BF16 (medida en NVIDIA H200, PyTorch 2.9.0+cu128, transformers 4.57.3, sobre 40 fotogramas retenidos de LIBERO):

| Build | Carpeta | Pesos (GB) | Action PCC | Action Cosine | Action nRMSE (/std) | Action MSE | VLM Cosine | VLM Rel-L2 | TT-NN `[in, out]` Exact |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 reference | - | - | 1,000000 | 1,000000 | 0,00000 | 0,000000 | 1,000000 | 0,00000 | - |
| Xylolabs 8-bit grid (TT-NN packed) | `bfp8/` | 6,57 | 0,999929 | 0,999929 | 0,01195 | 0,000136 | 0,994108 | 0,10629 | packed on load |
| Native `[in, out]` `bfloat4_b` RTN | comparator | - | 0,998966 | 0,998966 | 0,04547 | 0,001966 | 0,815886 | 0,60190 | `471/471` |
| Xylolabs 4-bit grid (OBS/GPTQ) | `bfp4/` | 6,57 | 0,999742 | 0,999742 | 0,02270 | 0,000490 | 0,942682 | 0,32197 | `471/471` |

Resultados de evaluacion en simulacion cerrada con la misma cuantizacion aplicada sobre GR00T-N1.7-LIBERO (100 episodios LIBERO-Spatial y 50 LIBERO-10, runs emparejados en MuJoCo): 98,0% y 96,0%, es decir 146/150 frente a 143/150 de BF16.

## Requisitos de hardware

- VRAM equivale a memoria del acelerador: el paquete ocupa 6,57 GB de pesos en BFP8 y BFP4, mas los buffers de activaciones y la cache de vision que gestione el runtime.
- GPU/accelerador objetivo: Tenstorrent Blackhole p300c; el modelo esta empaquetado para el runtime tensix-runner y TT-NN 0.83.0, no para GPU convencional.
- Compatibilidad con GPU de consumo: no available como ruta soportada; la precision de referencia se evaluo en una NVIDIA H200.
- Opciones de despliegue: tensix-runner sobre Blackhole (documentado en el run guide de Xylolabs); no hay instrucciones publicadas para vLLM, llamacpp, Ollama o TGI.
- Latencia y throughput: mediana de 171,87 ms (5,82 Hz) para BFP8 y 208,98 ms (4,79 Hz) para BFP4 en un unico chip p300c a 36-37 W medidos.
- Espacio en disco: repositorio de 13,1 GB; conviene descargar solo la carpeta necesaria mediante `--include 'bfp8/*'`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Hardware objetivo | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs GR00T-N1.6-3B-Tenstorrent-Tensix | 3.000 millones | safetensors BFP8/BFP4 TT-NN | Tenstorrent Blackhole, tensix-runner | NVIDIA License | Adaptacion comunitaria, 0 descargas, 0 likes |
| nvidia/GR00T-N1.6-3B | 3.000 millones | BF16 (upstream) | GPU CUDA | NVIDIA License | Modelo base upstream, revision `d0814e7ecb19` |
| GR00T-N1.7-LIBERO (misma cuantizacion) | no disponible | BFP8/BFP4 | Tenstorrent | NVIDIA License | Referencia de closed-loop: 98,0% LIBERO-Spatial y 96,0% LIBERO-10 frente a 143/150 BF16 |

No se dispone de datos comparativos frente a otros modelos VLA de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Problema conocido: fuera de LIBERO, la carpeta `bfp4/` presenta un error de accion entre 8 y 10 veces mayor que `bfp8/`. La recomendacion explicita del autor es usar `bfp8/`.
- El modelo es una cuantizacion de un modelo base; cualquier limitacion del upstream nvidia/GR00T-N1.6-3B (sesgos, alucinaciones del backbone VLM, cobertura fuera del dominio robotorico) se traslada.
- No se ha publicado informacion sobre idiomas soportados, contexto, datos de entrenamiento ni riesgos de alucinacion especificos; la evaluacion disponible se limita a 40 fotogramas de LIBERO y a simulacion MuJoCo.
- Licencia NVIDIA con condiciones; es responsabilidad del usuario revisar `LICENSE` antes de cualquier uso comercial o redistribucion.
- No es un proyecto oficial de Tenstorrent; los resultados de latencia y precision corresponden a una configuracion concreta (p300c, TT-NN 0.83.0, tensix-runner del 2026-12-20) y pueden variar con otras versiones o perfiles (`safe`, `eager`).
- La variante BFP4 cuesta un 21% mas de latencia que BFP8 en el hardware medido y ofrece menor precision VLM (Cosine 0,942682 frente a 0,994108), por lo que no aporta ventaja practica en esta configuracion.
- El modelo no ofrece rutas de despliegue en vLLM, llama.cpp, Ollama ni TGI; su uso requiere el runtime tensix-runner.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Revision upstream: https://huggingface.co/nvidia/GR00T-N1.6-3B/tree/d0814e7ecb19
- Run guide: https://modelzoo.xylolabs.com/m/gr00t-n1.6-3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia GR00T-N1.7-LIBERO: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Archivos de benchmark y cuantizacion del repo: `BENCHMARKS.md`, `quant_report.json`, `MANIFEST`, `LICENSE` (disponibles en la raiz del repositorio de Hugging Face)
