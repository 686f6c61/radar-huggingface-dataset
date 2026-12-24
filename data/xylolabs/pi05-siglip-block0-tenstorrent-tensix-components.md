# Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components

## Resumen

`Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components` es un paquete de componentes de pesos extraidos de `lerobot/pi05_base`, el modelo de vision-lenguaje-accion (VLA) para robotica de LeRobot, preparados especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo completo, sino el primer bloque de vision SigLIP del backbone pi0.5, convertido a FP32 y empaquetado en formato safetensors para su carga en el stack `tt-metal` mediante TT-NN.

El proyecto corre a cargo de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent. Su relevancia radica en que permite desplegar la parte de percepcion visual de un VLA de robotica en aceleradores Tensix, un ecosistema abierto alternativo a GPU, y acompaña la publicacion de resultados de evaluacion en bucle cerrado sobre LIBERO con distintas precisiones de cuantizacion (BF16, `bfloat8_b` y `bfloat4_b`).

El repositorio ocupa unos 0,1 GB y contiene unicamente la carpeta `siglip-block0-fp32/`, con los pesos del primer bloque de vision en FP32 (0,06 GB) y un script `load_components.py` para iterar sobre los tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer SigLIP (primer bloque) integrado en un modelo VLA pi0.5 con backbone PaliGemma; en Tenstorrent se ejecuta sobre bloques TT-NN de 16 |
| Parametros totales | No disponible para este paquete; el modelo base `lerobot/pi05_base` tiene 3,35B segun la model card |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 en este paquete; el informe de evaluacion cubre BF16, `bfloat8_b` (RTN), `bfloat4_b` (RTN) y `bfloat4_b` (GPTQ) sobre bloque-16 BFP |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy; el loader usa `CODE_LICENSE`; el backbone hereda Apache 2.0 |
| Formato de pesos | Safetensors (FP32) |

## Arquitectura y entrenamiento

El paquete expone el primer bloque del encoder de vision SigLIP del modelo `lerobot/pi05_base`. Segun la model card, la geometria upstream es: dimension oculta 1152, 16 cabezas de atencion, MLP de 4304, activacion GELU con aproximacion tanh, LayerNorm con epsilon 1e-6 y QKV fusionado en orden Q-K-V. Los pesos se almacenan en FP32 y se consumen mediante `load_components.py`, que recorre los tensores de la etiqueta `vision_first_block`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Si se documenta que el modelo base `pi05_base` deriva de `google/paligemma-3b-pt-224` y que la evaluacion en bucle cerrado se realizo sobre `lerobot/pi05_libero_finetuned_v044` (3,35B, 452 lineales de transformer cuantizados), con 50 episodios MuJoCo emparejados por suite en tres suites LIBERO (150 por brazo).

La innovacion tecnica principal es la adaptacion de los pesos al grid BFP de bloque 16 nativo de TT-NN, con cuantizacion GPTQ y RTN evaluada para `bfloat8_b` y `bfloat4_b`.

## Capacidades

- Componente de vision: primer bloque SigLIP para extraccion de caracteristicas visuales dentro de un VLA pi0.5.
- Pensado para robotica: forma parte del pipeline de un modelo vision-lenguaje-accion que controla manipulators a partir de observaciones visuales.
- Ejecucion en NPU Tensix: compatible con Wormhole y Blackhole mediante el stack `tenstorrent/tt-metal` y TT-NN.
- Cuantizacion BFP: soporta precisiones `bfloat8_b` y `bfloat4_b` en el grid de bloque 16.
- Carga programatica: script `load_components.py` con `iter_component(folder, "vision_first_block")` para inspeccionar nombre, forma y dtype de cada tensor.
- No incluye, en este paquete, generacion de texto, tool calling, agentes ni capacidades multilingues mas alla del ingles declarado para el modelo base.

## Casos de uso

- Despliegue de percepcion robotica en NPU Tensix: usar los pesos del bloque SigLIP para alimentar el encoder visual de un pi0.5 en Wormhole o Blackhole, reduciendo la dependencia de GPU en el bucle de control.
- Investigacion en cuantizacion de VLA: comparar FP32 frente a `bfloat8_b` y `bfloat4_b` (RTN y GPTQ) en tareas LIBERO para medir el impacto en tasa de exito y en error de pose del efector final.
- Validacion de portabilidad de pesos: extraer y verificar la geometria (1152 ocultos, 16 cabezas, MLP 4304, QKV fusionado Q-K-V) antes de integrar el bloque en un grafo TT-NN propio.
- Benchmark de bucle cerrado en simulacion: reproducir la evaluacion con 50 episodios MuJoCo por suite (Spatial, Goal, LIBERO-10) para calibrar la perdida de precision en la politica final.
- Formacion y prototipado: servir como material didactico para entender la descomposicion en bloques de un encoder SigLIP y su empaquetado en safetensors.
- Integracion en pipelines de robotica de bajo consumo: emplear las variantes `bfloat4_b` cuando el presupuesto de memoria en la NPU sea ajustado, aceptando la caida documentada de tasa de exito (87,3 % con RTN frente a 95,3 % en BF16).

## Benchmarks y rendimiento

Resultados de evaluacion en bucle cerrado sobre LIBERO con el modelo afinado `lerobot/pi05_libero_finetuned_v044`, 50 episodios MuJoCo emparejados por suite y 150 por brazo:

| Precision | Spatial (50) | Goal (50) | LIBERO-10 (50) | Combinado (150) | OL Cos | OL nRMSE | Deriva EEF |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 94,0 % | 96,0 % | 96,0 % | 143/150 (95,3 %) | 1,0000 | 0,000 | 0,00 cm |
| `bfloat8_b` (RTN) | 96,0 % | 94,0 % | 94,0 % | 142/150 (94,7 %) | 0,9996 | 0,027 | 1,21 cm |
| `bfloat4_b` (GPTQ) | 94,0 % | 92,0 % | 92,0 % | 139/150 (92,7 %) | 0,9975 | 0,071 | 1,68 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 96,0 % | 96,0 % | 86,0 % | 139/150 (92,7 %) | 0,9979 | 0,067 | 2,91 cm |
| `bfloat4_b` (RTN) | 94,0 % | 84,0 % | 84,0 % | 131/150 (87,3 %) | 0,9956 | 0,095 | 3,15 cm |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible, ya que se trata de un paquete de componentes de un modelo de robotica.

## Requisitos de hardware

- VRAM/memoria: el paquete FP32 ocupa 0,06 GB en disco; el modelo base completo tiene 3,35B parametros, por lo que la inferencia del VLA completo requiere memoria segun precision (no disponible el desglose exacto en la informacion proporcionada).
- Aceleradores objetivo: NPU Tenstorrent Wormhole y Blackhole con el stack `tenstorrent/tt-metal` y TT-NN, con soporte para grid BFP de bloque 16.
- GPU consumer: no se documenta soporte GPU para este paquete concreto; los tensores son safetensors FP32 cargables con PyTorch, pero no se indican requisitos de VRAM en GPU.
- Opciones de despliegue: `tt-metal`/TT-NN en NPU Tensix; carga local mediante `hf download` y `load_components.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components` | bloque SigLIP del base de 3,35B | no disponible | Bloque vision SigLIP en FP32 para Tensix | Gemma (loader con `CODE_LICENSE`) | Hugging Face |
| `lerobot/pi05_base` | 3,35B | no disponible | VLA pi0.5 completo (PaliGemma + SigLIP) | no disponible en la informacion | Hugging Face |
| `lerobot/pi05_libero_finetuned_v044` | 3,35B | no disponible | pi0.5 afinado para LIBERO | no disponible en la informacion | Hugging Face |
| `google/paligemma-3b-pt-224` | no disponible | no disponible | Backbone VLM PaliGemma | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes mas alla de los resultados LIBERO de la model card.

## Limitaciones y advertencias

- El paquete contiene solo el primer bloque de vision SigLIP en FP32; no es un modelo autonomo ni puede ejecutar la politica completa por si solo.
- Requiere la geometria upstream exacta (oculto 1152, 16 cabezas, MLP 4304, GELU tanh, LayerNorm epsilon 1e-6, QKV fusionado en orden Q-K-V); cualquier desviacion rompe la carga.
- Licencia Gemma Terms of Use y Prohibited Use Policy: existen restricciones de uso comercial y de uso prohibido que deben revisarse antes de produccion.
- El modelo base declara solo ingles; no hay garantia multilingue.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible para este paquete.
- La cuantizacion `bfloat4_b` con RTN degrada la tasa de exito combinada al 87,3 % y eleva la deriva del efector final a 3,15 cm; `bfloat4_b` con GPTQ y la combinacion VLM `bfloat8_b` + Expert `bfloat4_b` quedan en 92,7 %.
- La evaluacion se limita a simulacion LIBERO con 150 episodios por brazo; no hay validacion en robot fisico documentada.
- Proyecto comunitario independiente: Tenstorrent no lo respalda ni patrocina, y las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- En la model card aparece una etiqueta de modelo base `quantized:lerobot/pi05_base`, pero este paquete concreto se distribuye en FP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components
- Modelo base pi0.5: https://huggingface.co/lerobot/pi05_base
- Modelo afinado LIBERO: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Backbone PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Paper: https://huggingface.co/papers/2504.16054 (arXiv:2504.16054)
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/pi05-base-tenstorrent-tensix/
- Repositorio Tenstorrent tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
