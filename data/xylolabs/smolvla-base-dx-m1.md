# Xylolabs/SmolVLA-base-DX-M1

## Resumen

SmolVLA-base-DX-M1 es el paquete de grafos DXNN preparado por Xylolabs para ejecutar el modelo vision-language-action `lerobot/smolvla_base` sobre la NPU de borde DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No es un modelo entrenado desde cero: es una cuantizacion y compilacion del checkpoint base de LeRobot orientada al despliegue en hardware de bajo consumo para robotica.

El paquete incluye 198 grafos INT8 GPTQ que ejecutan las capas lineales en la NPU, mientras que el host se encarga de la atencion, las normalizaciones y el flow matching. El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache 2.0, con libreria `dxrt` y pipeline `robotics`.

Su relevancia actual radica en que permite llevar un modelo VLA a robotica de borde (por ejemplo, brazos SO-100) sin GPU dedicada, con tiempos de unos 1,00-1,20 s por chunk de 50 acciones y un pico de memoria de host de 59-73 MiB en los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA de lerobot/smolvla_base); grafos DXNN INT8 con atencion, normas y flow matching en host |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 GPTQ (198 grafos para capas lineales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`.dxnn`), pack y ficheros de observacion `.obs`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `lerobot/smolvla_base`, un modelo vision-language-action de LeRobot para control robotico. El artefacto publicado no modifica el entrenamiento: cuantiza a INT8 con GPTQ las capas lineales y las compila en 198 grafos DXNN para ejecutarse en la NPU DEEPX DX-M1 a traves de `dx-open-runtime`. Las partes que permanecen en CPU son la atencion, las normalizaciones y el bucle de flow matching que genera las acciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO. Tampoco se detalla la dimension del modelo ni la arquitectura interna del VLA mas alla de su naturaleza vision-language-action. El autor distingue dos configuraciones de ejecucion: "two-plane" (por defecto) y "fast", que usan grafos distintos y `SHA256SUMS` propios; la variante fast elimina `pack/twoplane.txt`.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales y del prompt de tarea incluido en los ficheros `.obs`.
- Inferencia VLA en NPU de borde DEEPX DX-M1 mediante `dx-open-runtime` y la herramienta `dx_open_vla`.
- Ejecucion de chunks de hasta 50 acciones por inferencia (`n_action_steps` 50 por defecto).
- Evaluacion integrada con `dx_open_vla --score` sobre el conjunto de observaciones incluido.
- Soporte de dos modos de ejecucion: two-plane (mayor fidelidad respecto a FP32) y fast (menor latencia).
- No se documentan capacidades de tool calling, agentes multi-paso ni soporte multilingue.

## Casos de uso

- Control de brazos roboticos SO-100 en borde: el paquete incluye 64 observaciones de SO-100 y los grafos para DX-M1, lo que permite ejecutar el modelo en un robot de bajo coste sin GPU.
- Despliegue en NPU de bajo consumo: la cuantizacion INT8 GPTQ y la ejecucion en DX-M1 reducen el consumo frente a inferencia en GPU, con un pico de memoria de host de 59-73 MiB.
- Prototipado de politicas VLA en laboratorio: el flujo de quickstart con `hf download` y `dx_open_vla` permite validar el modelo sobre episodios de ejemplo antes de integrarlo en un robot real.
- Evaluacion comparativa de cuantizacion: el autor publica una comparativa frente a PyTorch FP32 (error angular por articulacion y nRMSE), lo que sirve para decidir entre la variante two-plane y la fast.
- Ejecucion en bucle abierto de chunks completos: con la variante two-plane se cumplen 57 de 64 chunks dentro del limite de 2 grados por articulacion, adecuada cuando el robot ejecuta el chunk entero.
- Replanificacion frecuente: la variante fast reduce el tiempo por chunk a 1,00 s, apropiada si el sistema replanifica cada pocas acciones.
- Integracion en pipelines de investigacion en robotica: al estar bajo Apache 2.0 y sobre `dx-open-runtime`, puede incorporarse a repositorios experimentales de LeRobot con hardware DEEPX.

## Benchmarks y rendimiento

Los datos publicados comparan la salida cuantizada con PyTorch FP32 (no son tasas de exito de tarea), sobre firmware 2.8.1, runtime v0.4.0, media de 48 chunks y 64 observaciones SO-100, con limite de 2 grados por articulacion y 5 puntos en la pinza.

| Metrica | Two-plane (por defecto) | Fast |
|---|---:|---:|
| Dentro del limite en las 50 acciones | 57 de 64 | 32 de 64 |
| Dentro del limite en las primeras 15 / 5 acciones | 64 / 64 | 51 / 63 |
| Peor error | 4,4 grados (shoulder pan) | 21,7 grados (shoulder lift) |
| nRMSE medio de accion (unidades normalizadas) | 0,023 | 0,069 |
| Tiempo por chunk de 50 acciones | 1,20 s | 1,00 s |
| Memoria de host, pico | 73 MiB | 59 MiB |

## Requisitos de hardware

- NPU DEEPX DX-M1 con firmware 2.8.1 como destino de los grafos INT8.
- Host Ubuntu 26.04 x86-64 con `dxm1-open` y soporte AVX2/FMA.
- Runtime `dx-open-runtime` v0.7.4 (instalacion mediante script `install.sh --prebuilt`).
- Espacio en disco: el repositorio ocupa 0,7 GB.
- Memoria de host: pico de 73 MiB en modo two-plane y 59 MiB en modo fast.
- No se especifican GPU recomendadas ni compatibilidad con CUDA, vLLM, llama.cpp, Ollama o TGI.
- Latencia: 1,20 s por chunk de 50 acciones (two-plane) y 1,00 s (fast).
- Gestion de dependencias con `uv` 0.14.0 y `huggingface-hub` para la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Rendimiento publicado |
|---|---|---|---|---|---|---|
| SmolVLA-base-DX-M1 (Xylolabs) | no disponible | no disponible | Grafos DXNN INT8 GPTQ | Apache 2.0 | NPU DEEPX DX-M1 | 57/64 chunks dentro de 2 grados (two-plane); 1,20 s por chunk |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | GPU/CPU generico | Referencia FP32 del autor; sin metricas propias en esta ficha |
| Otros VLA ejecutados en GPU | no disponible | no disponible | no disponible | no disponible | GPU dedicada | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoria mas alla del checkpoint base del que deriva.

## Limitaciones y advertencias

- Los benchmarks publicados miden acuerdo con PyTorch FP32, no exito de tarea en robot real.
- La variante fast degrada mucho la fidelidad: solo 32 de 64 chunks dentro del limite y un peor error de 21,7 grados, frente a 4,4 grados en two-plane.
- Dependencia fuerte de hardware y software: NPU DEEPX DX-M1, firmware 2.8.1, `dx-open-runtime` v0.7.4 y Ubuntu 26.04 x86-64 con AVX2/FMA. No es portable a GPU sin recompilar.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- No hay informacion sobre sesgos, alucinacion, idiomas ni contexto maximo del modelo subyacente.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse el fichero `NOTICE` y las condiciones de las dependencias del runtime.
- El autor recomienda usar two-plane si el robot ejecuta el chunk completo y fast solo si se replanifica cada pocas acciones.
- En el README aparecen etiquetas think dentro de un prompt de ejemplo, pero no se describe ningun modo de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DX-M1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento BENCHMARKS.md: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/resolve/main/BENCHMARKS.md
- Imagen comparativa: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/resolve/main/smolvla-dxm1-dark.png
