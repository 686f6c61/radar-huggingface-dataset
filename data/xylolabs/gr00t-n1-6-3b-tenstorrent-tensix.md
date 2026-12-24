# Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.6-3B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo fundacional de robotica nvidia/GR00T-N1.6-3B, publicada por Xylolabs, para su ejecucion en aceleradores Tenstorrent Tensix (Blackhole y Wormhole). Se trata de un modelo de vision-lenguaje-accion (VLA) de 3.000 millones de parametros que combina un backbone de vision-lenguaje Cosmos-Reason con una cabeza de accion DiT de 32 capas basada en flow matching. La publicacion adapta por primera vez estos pesos a las grillas numericas nativas de TT-NN (BFP8 y BFP4), de modo que el modelo puede desplegarse sin conversion en el silicio de Tenstorrent.

El repositorio, de 13,1 GB, incluye dos carpetas de pesos (`bfp8/` y `bfp4/`, cada una de 6,57 GB) calibradas con OBS/GPTQ sobre la grilla `[in, out]` nativa de TT-NN. Las pruebas de precision sobre 40 fotogramas LIBERO retenidos, tomando BF16 como referencia, muestran para `bfp8/` una correlacion de Pearson (PCC) de 0,999929 en acciones y una similitud coseno de 0,994108 en el backbone VLM, mientras que `bfp4/` obtiene 0,999742 y 0,942682 respectivamente.

Su relevancia actual radica en que cubre un hueco en el ecosistema de robotica embebida: permite ejecutar un VLA de 3B en una sola chip Blackhole p300c (180 W) a 5,82 Hz en modo `bfp8/`, lo que reduce la dependencia de GPU NVIDIA para inferencia en bucle abierto de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone vision-lenguaje Cosmos-Reason + cabeza de accion DiT de 32 capas con flow matching |
| Parametros totales | ~3.000 millones (modelo base GR00T-N1.6-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en benchmark se usa `seq_len_vl=96`) |
| Tipos de cuantizacion | BFP8 y BFP4 (block floating point sobre grilla TT-NN `[in, out]`, calibracion OBS/GPTQ); pesos almacenados en BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (`nvidia-license`, `other`); ver `LICENSE` del repo |
| Formato de pesos | safetensors (BF16 con valores precalibrados a las grillas BFP8/BFP4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint nvidia/GR00T-N1.6-3B (revision `d0814e7ecb19`): un backbone de vision-lenguaje Cosmos-Reason que procesa las observaciones e instrucciones, seguido de una cabeza de accion DiT de 32 capas entrenada con flow matching para generar trayectorias de accion continuas. El bucle completo corresponde a un modelo VLA, cuyo objetivo es mapear imagenes de camara y texto de instruccion a comandos motores de robot.

La contribucion de Xylolabs no modifica la arquitectura, sino el proceso de cuantizacion. En lugar de cuantizar de forma generica, se calibra cada tensor sobre la grilla numerica nativa `[in, out]` de TT-NN mediante OBS/GPTQ, de modo que el resultado cargado en el dispositivo coincide bit a bit con el esperado por el kernel (`471/471` coincidencias exactas en la tabla de accuracy para `bfp4/`). La calibracion se realizo con BF16 como referencia y con la inferencia ejecutada en NVIDIA H200 (PyTorch 2.9.0+cu128, transformers 4.57.3). No se dispone de datos sobre tokens de entrenamiento ni sobre procesos de RLHF/DPO; son datos heredados del modelo base y no detallados en la informacion disponible.

## Capacidades

- Generacion de acciones roboticas: predice trayectorias de manipulacion de 50 pasos (`shape 1x50x128`) a partir de imagenes y texto.
- Percepcion vision-lenguaje: el backbone Cosmos-Reason interpreta observaciones visuales y consignas en lenguaje natural.
- Ejecucion de tareas de manipulacion LIBERO (Spatial y Long) con precision validada frente a BF16.
- Inferencia en hardware Tenstorrent: compatible con Blackhole p300c mediante `XylolabsInc/tensix-runner`.
- Dos modos de precision seleccionables (`bfp8/`, `bfp4/`) segun el equilibrio entre fidelidad y error de accion.
- Soporte de cuantizacion exacta sobre TT-NN: los pesos se cargan ya empaquetados y calibrados.
- Capacidades multilingues y de tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica en bucle abierto con fine-tuning ligero: `bfp8/` ofrece PCC de 0,999929 frente a BF16 en LIBERO, lo que permite adaptar el checkpoint a tareas de pick-and-place con perdida de precision despreciable en acciones.
- Despliegue en hardware de bajo consumo: una sola Blackhole p300c consume 37 W con `bfp8/` a 5,82 Hz, lo que encaja en brazos roboticos con espacio y potencia limitados en el propio end-effector o la base.
- Inferencia offline de politicas: con `bfp4/` a 4,79 Hz y 36 W, se puede ejecutar un VLA de 3B en plataformas sin GPU NVIDIA.
- Prototipado de tareas de ensamblaje en LIBERO: el modelo ha sido evaluado en LIBERO-Spatial y LIBERO-10 Long, por lo que es util como baseline para experimentos reproducibles con MuJoCo.
- Integracion en pipelines de robotica con Tenstorrent: al estar los pesos empaquetados para TT-NN, reducir la friccion de despliegue y evitar conversion en runtime.
- Evaluacion comparativa de esquemas de cuantizacion: la inclusion de `bfp8/` y `bfp4/` junto a una tabla de accuracy permite medir el coste-precision de distintas grillas BFP en un mismo modelo.
- Investigacion en cuantizacion de modelos VLA: los datos de LIBERO y el algoritmo OBS/GPTQ sobre grilla nativa sirven para estudiar hasta que punto BFP4 degrada el control motor.

## Benchmarks y rendimiento

Rendimiento en una Blackhole p300c (180 W, batch 1, `eid=0`, `seq_len_vl=96`, ttnn 0.83.0, tensix-runner de 2026-12-20):

| Carpeta | Perfil | Modo | Mediana (ms) | Hz | W | Shape |
|---|---|---|---:|---:|---:|---|
| `bfp8/` | safe | eager | 171,87 | 5,82 | 37,0 | `1x50x128` |
| `bfp4/` | safe | eager | 208,98 | 4,79 | 36,0 | `1x50x128` |

Precision sobre 40 fotogramas LIBERO, en NVIDIA H200, frente a BF16:

| Build | Carpeta | Pesos (GB) | Action PCC | Action Cosine | Action nRMSE | Action MSE | VLM Cosine | VLM Rel-L2 | TT-NN `[in, out]` Exact |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | - | - | 1,000000 | 1,000000 | 0,00000 | 0,000000 | 1,000000 | 0,00000 | - |
| Xylolabs 8-bit (TT-NN packed) | `bfp8/` | 6,57 | 0,999929 | 0,999929 | 0,01195 | 0,000136 | 0,994108 | 0,10629 | packed on load |
| `bfloat4_b` RTN nativo | comparador | - | 0,998966 | 0,998966 | 0,04547 | 0,001966 | 0,815886 | 0,60190 | 471/471 |
| Xylolabs 4-bit (OBS/GPTQ) | `bfp4/` | 6,57 | 0,999742 | 0,999742 | 0,02270 | 0,000490 | 0,942682 | 0,32197 | 471/471 |

Closed-loop de referencia (checkpoint hermano nvidia/GR00T-N1.7-LIBERO, MuJoCo, 100 episodios/arm en LIBERO-Spatial y 50 en LIBERO-10 Long):

| Metrica | OBS/GPTQ TT-NN | BF16 |
|---|---:|---:|
| LIBERO-Spatial | 98,0% | no disponible |
| LIBERO-10 Long | 96,0% | no disponible |
| Combined | 146/150 | 143/150 |

## Requisitos de hardware

- Inferencia en Tenstorrent: validada en una Blackhole p300c a 37 W (`bfp8/`) y 36 W (`bfp4/`), con 5,82 Hz y 4,79 Hz respectivamente.
- VRAM estimada en GPU: no disponible; el repo pesa 13,1 GB y cada carpeta cuantizada ocupa 6,57 GB en disco.
- GPU recomendadas: no disponibles; las mediciones de precision se han hecho en NVIDIA H200 con BF16 como referencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `XylolabsInc/tensix-runner` sobre Tenstorrent Blackhole (documentacion en modelzoo.xylolabs.com). No se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 171,87 ms/inferencia para `bfp8/` y 208,98 ms para `bfp4/` en Blackhole p300c; cualquier medicion fuera de Tenstorrent no esta documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| GR00T-N1.6-3B (BF16, NVIDIA) | ~3B | no disponible | referencia de precision (no disponible en datos brutos) | nvidia-license | Hugging Face nvidia/GR00T-N1.6-3B |
| GR00T-N1.6-3B-Tenstorrent-Tensix (`bfp8/`, este repo) | ~3B | no disponible | Action PCC 0,999929; VLM Cosine 0,994108 | nvidia-license | Hugging Face, repo comunitario |
| GR00T-N1.6-3B-Tenstorrent-Tensix (`bfp4/`, este repo) | ~3B | no disponible | Action PCC 0,999742; VLM Cosine 0,942682 | nvidia-license | Hugging Face, repo comunitario |
| GR00T-N1.7-LIBERO (usado en closed-loop) | no disponible | no disponible | 146/150 en combinado Spatial + Long | nvidia-license | Hugging Face nvidia/GR00T-N1.7-LIBERO |

## Limitaciones y advertencias

- Limitacion conocida: fuera de LIBERO, `bfp4/` presenta de 8 a 10 veces mas error de accion que `bfp8/`; el autor recomienda usar `bfp8/`.
- VLM Rel-L2 de `bfp8/` es 0,10629 y el de `bfp4/` 0,32197; el backbone VLM pierde mas precision que la cabeza de accion.
- Los pesos estan precalibrados para la grilla `[in, out]` nativa de TT-NN; su uso correcto depende de cargarlos con el runner y la version soportados, no con un stack estandar de PyTorch.
- El closed-loop se ha evaluado en el checkpoint hermano GR00T-N1.7-LIBERO, no en este 1.6-3B; los numeros de 98,0% y 96,0% no son atribuibles directamente a este repo.
- Sesgos: no disponibles.
- Riesgo de alucinacion en el backbone VLM: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia `nvidia-license`: conviene revisar `LICENSE` antes de uso comercial; el proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.
- Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; su uso en este repo es descriptivo.
- El repositorio tiene 0 descargas y 0 likes, y la ultima actualizacion es del 2026-12-23; no hay evidencia de adopcion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Revision upstream: https://huggingface.co/nvidia/GR00T-N1.6-3B/tree/d0814e7ecb19
- Checkpoint hermano: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gr00t-n1.6-3b-tenstorrent-tensix/
- Benchmark details: `BENCHMARKS.md` en el repositorio
- Quantization report: `quant_report.json` en el repositorio
- Manifest: `MANIFEST` en el repositorio
- Licencia: `LICENSE` en el repositorio
