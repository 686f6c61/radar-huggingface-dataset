# Xylolabs/pi05-SigLIP-Block0-Tensix-Components

## Resumen

`Xylolabs/pi05-SigLIP-Block0-Tensix-Components` es un paquete de componentes de pesos extraidos de `lerobot/pi05_base`, el modelo de robotica pi0.5 de LeRobot, preparados especificamente para su ejecucion en aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). En concreto, contiene unicamente los pesos en FP32 del primer bloque del codificador de vision SigLIP, listos para cargarse en el stack nativo TT-NN.

El paquete forma parte de un proyecto comunitario de Xylolabs orientado a portar el pipeline de inferencia de pi0.5 al hardware Tensix, con el objetivo de reducir el coste energetico y aumentar el rendimiento en tareas de robotica de brazos manipuladores. El repositorio completo ocupa aproximadamente 0,1 GB y la carpeta de pesos unos 0,06 GB, lo que refleja que se trata de un fragmento de un modelo mucho mayor (el pi0.5 completo ronda los 3,35B parametros).

Su relevancia radica en que demuestra una ruta practica para desplegar modelos de vision-lenguaje-accion (VLA) en silicio no-GPU, con evaluaciones cerradas de LIBERO publicadas por el autor en las que el modelo cuantizado en formatos BFP de Tenstorrent mantiene tasas de exito cercanas al BF16 (143/150 frente a 139/150 en configuraciones de 4 bits). Es, por tanto, un ejemplo de cuantizacion especifica de hardware aplicada a robotica, mas que un modelo autonomo listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque transformer de vision SigLIP (hidden 1152, 16 cabezas, MLP 4304, activacion GELU tanh, LayerNorm con eps 1e-6, QKV fusionado en orden Q-K-V) |
| Parametros totales | No disponible para el bloque; modelo base pi0.5: aproximadamente 3,35B (segun la model card para la variante fine-tuned de LIBERO) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 en este paquete; el proyecto evalua `bfloat8_b` (RTN), `bfloat4_b` (RTN y GPTQ) y configuraciones mixtas VLM/expert en formato BFP de Tenstorrent |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy (hereda terminos Apache 2.0 del backbone) |
| Formato de pesos | safetensors en carpeta `siglip-block0-fp32/` (FP32), con cargador `load_components.py` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de cero, sino un subconjunto de pesos del bloque 0 del codificador de vision SigLIP que forma parte de `lerobot/pi05_base`, un modelo de vision-lenguaje-accion (VLA) para control de robots manipuladores. La geometria del bloque (hidden 1152, 16 cabezas de atencion, MLP 4304, GELU tanh, LayerNorm eps 1e-6 y proyeccion QKV fusionada en orden Q-K-V) coincide con la del SigLIP empleado en el backbone de PaliGemma-3B, lo que permite al cargador reconstruir el bloque sin modificar la arquitectura original.

Los detalles de preentrenamiento y ajuste de pi0.5 no se documentan en esta ficha; la model card solo remite al paper arXiv:2504.16054 y a los repositorios base de LeRobot y PaliGemma. La innovacion tecnica atribuible a este repositorio es la preparacion de pesos en bloques compatibles con el grid BFP de Tenstorrent, junto con la evaluacion cerrada en LIBERO de distintas precisiones (BF16, `bfloat8_b`, `bfloat4_b` con RTN y GPTQ) sobre 150 episodios por configuracion en MuJoCo.

## Capacidades

- Extraccion de caracteristicas visuales de un bloque SigLIP concreto para integrarlo en un pipeline VLA completo.
- Carga directa en el stack TT-NN de Tenstorrent mediante el modulo `load_components.py`.
- Compatibilidad con cuantizacion BFP de Tenstorrent (8 y 4 bits) documentada por el autor.
- El modelo base pi0.5 permite planificacion motora y generacion de acciones para brazos robotica manipuladores (vision-lenguaje-accion).
- Soporte de evaluacion cerrada con entornos LIBERO (Spatial, Goal, LIBERO-10).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en este paquete de pesos.

## Casos de uso

- Integracion en pipelines de robotica VLA sobre NPU Tenstorrent: cargar el bloque SigLIP preparado en `siglip-block0-fp32/` como etapa de extraccion de caracteristicas dentro de un modelo pi0.5 completo que se ejecuta en Wormhole o Blackhole, reduciendo dependencia de GPU.
- Port a silicio no-GPU para laboratorios: servir de plantilla para preparar pesos de otros bloques o modelos de robotica en formato BFP y validar la fidelidad numerica frente a BF16.
- Evaluacion academica de cuantizacion en robotica: reproducir los resultados de LIBERO con `bfloat8_b` o `bfloat4_b` para estudiar el impacto de la precision en la tasa de exito (por ejemplo, 95,3% en BF16 frente a 92,7% en mixto VLM 8 bits + Expert 4 bits).
- Investigacion sobre compresion de modelos VLA: analizar trayectorias de deriva EEF (0,00 cm en BF16, 1,21 cm en `bfloat8_b`, 3,15 cm en `bfloat4_b` RTN) para calibrar margenes de seguridad en produccion.
- Desarrollo de controladores de robots en entornos simulados: usar LIBERO como banco de pruebas integrado con MuJoCo para prototipar politicas antes de desplegar en hardware real.
- Formacion de desarrolladores en stacks Tenstorrent: ejemplo didactico de como organizar pesos de un modelo grande por componentes y precision, con un cargador minimo en Python.

## Benchmarks y rendimiento

Evaluacion cerrada en LIBERO sobre `lerobot/pi05_libero_finetuned_v044` (3,35B, 452 lineas transformer cuantizadas), 50 episodios emparejados por suite y 150 por configuracion en MuJoCo, sobre grid BFP block-16 de TT-NN:

| Precision | Spatial (50) | Goal (50) | LIBERO-10 (50) | Combinado (150) | OL Cos | OL nRMSE | Deriva EEF |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 94,0% | 96,0% | 96,0% | 143/150 (95,3%) | 1,0000 | 0,000 | 0,00 cm |
| `bfloat8_b` (RTN) | 96,0% | 94,0% | 94,0% | 142/150 (94,7%) | 0,9996 | 0,027 | 1,21 cm |
| `bfloat4_b` (GPTQ) | 94,0% | 92,0% | 92,0% | 139/150 (92,7%) | 0,9975 | 0,071 | 1,68 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 96,0% | 96,0% | 86,0% | 139/150 (92,7%) | 0,9979 | 0,067 | 2,91 cm |
| `bfloat4_b` (RTN) | 94,0% | 84,0% | 84,0% | 131/150 (87,3%) | 0,9956 | 0,095 | 3,15 cm |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores corresponden unicamente a LIBERO.

## Requisitos de hardware

- Hardware objetivo: aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole), con el stack `tenstorrent/tt-metal` y TT-NN.
- VRAM/espacio: la carpeta de pesos ocupa aproximadamente 0,06 GB y el repositorio completo unos 0,1 GB.
- GPU consumer: no es aplicable al diseno original (pensado para Tensix); el cargador esta en Python y puede emplearse en CPU o GPU para inspeccionar tensores, pero la ejecucion optimizada depende del stack TT-NN.
- Opciones de despliegue: TT-NN sobre Wormhole/Blackhole; vLLM, llama.cpp, Ollama o TGI no estan documentados para este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/plataforma | Rendimiento en LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-SigLIP-Block0-Tensix-Components (este) | Bloque SigLIP; base pi0.5 ~3,35B | Tensix (Wormhole/Blackhole) | No aplica por si solo; la variante pi0.5 cuantizada alcanza 143/150 en BF16 y 139/150 en 4 bits GPTQ | Gemma Terms + Apache 2.0 heredado | Hugging Face, 40 descargas |
| lerobot/pi05_base | aproximadamente 3,35B (segun variante) | GPU/CPU via LeRobot | Base de referencia; resultados publicados en LIBERO | Apache 2.0 | Hugging Face |
| lerobot/pi05_libero_finetuned_v044 | 3,35B | GPU/CPU via LeRobot | Base de los resultados anteriores | Apache 2.0 | Hugging Face |
| google/paligemma-3b-pt-224 | aproximadamente 3B | GPU/CPU | No es un VLA, no evaluable en LIBERO | Gemma Terms | Hugging Face |

No se dispone de datos de comparativas frente a otros modelos VLA (por ejemplo, OpenVLA) en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio contiene solo el primer bloque visual SigLIP; no es un modelo autonomo y no puede usarse por si solo para inferencia de robotica.
- La licencia hereda Gemma Terms of Use y Prohibited Use Policy, con restricciones adicionales sobre el uso comercial frente a Apache 2.0 puro.
- El idioma oficial declarado es unicamente ingles; no hay evidencia de soporte multilingue.
- Las metricas LIBERO corresponden a simulacion con MuJoCo y no garantizan el rendimiento en robots reales.
- La cuantizacion a 4 bits (`bfloat4_b` RTN) degrada la tasa de exito un 8% absoluta respecto a BF16 y triplica la deriva EEF (3,15 cm frente a 0,00 cm), por lo que conviene validar cada configuracion en el caso de uso concreto.
- Proyecto comunitario de Xylolabs: no esta afiliado ni respaldado por Tenstorrent; las marcas Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- La fecha de creacion (2026-11-14) y la actualizacion reciente (2026-12-24) sugieren un trabajo en curso; conviene revisar la model card antes de integrarlo.
- No se publican benchmarks estandar de lenguaje o razonamiento, ni contextos largos, ni datos de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/pi05-SigLIP-Block0-Tensix-Components
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/pi05-base-tenstorrent-tensix/
- Repositorio Tenstorrent tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Variante fine-tuned evaluada: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Paper: https://huggingface.co/papers/2504.16054
- Backbone de referencia: https://huggingface.co/google/paligemma-3b-pt-224
- Repositorio del proyecto: https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix
