# Xylolabs/smolvla-base-Tenstorrent-Tensix

## Resumen

SmolVLA para Tenstorrent Tensix es un paquete de componentes de inferencia extraidos de SmolVLA (`lerobot/smolvla_base`), un modelo de vision-lenguaje-accion (VLA) orientado a robotica, preparado por Xylolabs para ejecutarse sobre la arquitectura Tensix de Tenstorrent mediante el stack TT-NN. El modelo original lo desarrolla LeRobot (Hugging Face) y esta pensado para generar trayectorias de accion a partir de observaciones visuales e instrucciones en lenguaje natural.

Este repositorio no contiene un modelo completo ejecutable de forma autonoma: distribuye los componentes seleccionados de inferencia (vision mas conector, prefijo de texto de 16 capas, experto de accion de 16 capas con proyecciones de accion y tiempo, y tensores de estado y ensamblaje) en formatos FP32/BF16 dentro de la carpeta `components-bf16/`. El paquete pesa 0,81 GB y depende de LeRobot, su tokenizador y su preprocesado para construir la politica completa.

Su relevancia actual radica en que facilita el despliegue de politicas roboticas VLA sobre aceleradores Tensix (Wormhole, Blackhole) con precisiones bajas nativas (`bfloat8_b`, `bfloat4_b`) y demuestra, con evaluacion cerrada en los cuatro suites de LIBERO, que la cuantizacion de bloques BFP de Tenstorrent mantiene la tasa de exito del BF16 dentro de margenes medidos (86,5 % frente a 85,0 % en `bfloat8_b` RTN, y 78,5 % con `bfloat4_b` GPTQ).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (backbone SmolVLM2) con experto de accion: prefijo de texto de 16 capas y experto de accion de 16 capas; 297 capas lineales en la politica completa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP32, `bfloat8_b` (RTN), `bfloat4_b` (GPTQ y RTN), y configuracion mixta VLM `bfloat8_b` + experto `bfloat4_b` |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (componentes de modelo, `components-bf16/`, 0,81 GB), con cargador `load_components.py` |

## Arquitectura y entrenamiento

La politica sigue el diseno de SmolVLA: un modulo de vision mas conector, un prefijo de texto de 16 capas y un experto de accion de 16 capas con proyecciones de accion y tiempo, mas tensores de estado y ensamblaje. El backbone de lenguaje y vision es SmolVLM2. Los datos de entrenamiento del modelo original no se detallan en la informacion disponible; la model card solo cita que el modelo deriva de `lerobot/smolvla_base` y que la evaluacion se hizo sobre el checkpoint afinado `lerobot/smolvla_libero` (revision `1611e7bf8e07`), con arquitectura identica de 297 capas lineales.

La innovacion tecnica del paquete es el uso de la grilla BFP de bloques de 16 (`[in, out]`, block-16) nativa de TT-NN de Tenstorrent para ejecutar la politica en precisiones sub-BF16. Se publica una ablacion de 7 variantes de subsistema con paridad en lazo abierto por suite, que mide cuatro metricas: similitud coseno en lazo abierto (OL Cos), nRMSE en lazo abierto (OL nRMSE), desviacion del efector final (EEF drift) y tasa de exito en LIBERO. Con `bfloat4_b` (GPTQ) se conserva OL Cos de 0,9915 y nRMSE de 0,130, mientras que la misma precision con RTN cae a 44,0 % de exito combinado y 11,05 cm de deriva.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales y contexto de estado, en bucle cerrado sobre entornos de manipulacion.
- Comprension de instrucciones en lenguaje natural en ingles combinada con percepcion visual (vision-lenguaje-accion).
- Codificacion de un prefijo de texto de 16 capas y un experto de accion de 16 capas, con proyecciones separadas de accion y tiempo.
- Inferencia a precisiones nativas de Tensix: BF16, `bfloat8_b` y `bfloat4_b`, incluida la mezcla VLM en 8 bits y experto en 4 bits.
- Ejecucion sobre el stack TT-NN (`tenstorrent/tt-metal`) y carga mediante un loader Python (`load_components.py`).
- No se documentan capacidades de tool calling, agentes, vision general fuera del contexto de politica robotica, audio ni modo de razonamiento explicitos.

## Casos de uso

- Manipulacion robotica en simulacion (LIBERO): el modelo genera acciones para tareas de los suites Spatial, Object, Goal y LIBERO-10, con tasas de exito medidas de 84,0 %, 90,0 %, 92,0 % y 80,0 % en BF16 sobre 200 episodios emparejados.
- Despliegue en hardware Tenstorrent (Wormhole, Blackhole): los componentes estan preparados para la grilla BFP de bloques de 16 de TT-NN, lo que permite ejecutar la politica sin portar manualmente los pesos a otro runtime.
- Investigacion en cuantizacion de modelos VLA: la ablacion de 7 brazos y las metricas OL Cos, OL nRMSE y EEF drift sirven para comparar estrategias de cuantizacion (RTN frente a GPTQ, 8 bits frente a 4 bits) en lazos cerrados de robotica.
- Prototipado de pilas de control para brazos manipuladores: la politica consume observaciones e instrucciones y produce trayectorias de efector final, utilizable como bloque de una pila mayor basada en LeRobot.
- Evaluacion reproducible de politicas roboticas en CI: al publicarse scripts de carga y una carpeta de componentes, se puede versionar el checkpoint y comparar tasas de exito entre revisiones con los mismos 50 episodios emparejados por suite.
- Estudio de precision mixta VLM 8 bits mas experto 4 bits: esta variante reduce el coste de memoria del experto con una perdida de 3 puntos porcentuales de exito combinado (83,5 % frente a 86,5 %), lo que resulta util cuando el presupuesto de memoria es limitado.

## Benchmarks y rendimiento

Evaluacion en lazo cerrado sobre `lerobot/smolvla_libero` (50 episodios emparejados de MuJoCo por suite, 200 por brazo) en la grilla BFP block-16 nativa de TT-NN:

| Precision | Spatial | Object | Goal | LIBERO-10 | Combined (200) | OL Cos | OL nRMSE | EEF drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 84,0 % | 90,0 % | 92,0 % | 80,0 % | 173/200 (86,5 %) | 1,0000 | 0,000 | 0,00 cm |
| `bfloat8_b` (RTN) | 82,0 % | 94,0 % | 86,0 % | 78,0 % | 170/200 (85,0 %) | 0,9997 | 0,026 | 2,35 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 90,0 % | 86,0 % | 82,0 % | 76,0 % | 167/200 (83,5 %) | 0,9980 | 0,066 | 3,52 cm |
| `bfloat4_b` (GPTQ) | 78,0 % | 88,0 % | 80,0 % | 68,0 % | 157/200 (78,5 %) | 0,9915 | 0,130 | 4,16 cm |
| `bfloat4_b` (RTN) | 44,0 % | 76,0 % | 20,0 % | 36,0 % | 88/200 (44,0 %) | 0,9682 | 0,251 | 11,05 cm |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K, ya que no corresponde a la tarea del modelo.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN de `tenstorrent/tt-metal`. No se indican requisitos para GPU convencionales en la informacion disponible.
- VRAM estimada: no disponible; el repositorio ocupa 0,81 GB en disco para los componentes en FP32/BF16, y las variantes `bfloat8_b` y `bfloat4_b` reducen el espacio respecto al BF16.
- GPU recomendadas: no disponibles; el paquete no esta preparado para CUDA.
- Cabe en consumer GPU: no disponible; el formato BFP de bloques de 16 es especifico de Tensix.
- Opciones de despliegue: descarga con `hf download` (patron `components-bf16/*`) y carga con `load_components.py`; la construccion de la politica completa requiere LeRobot, su tokenizador y el preprocesado correspondiente. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/smolvla-base-Tenstorrent-Tensix | no disponible (297 capas lineales, componentes de 0,81 GB) | no disponible | 86,5 % combinado en LIBERO-10 (BF16), 85,0 % en `bfloat8_b` | Apache 2.0 | Hugging Face, 24 descargas, 1 like |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| lerobot/smolvla_libero | identica arquitectura de 297 capas lineales | no disponible | referencia de la evaluacion cerrada del paquete | no disponible | Hugging Face (checkpoint afinado) |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo componentes seleccionados de inferencia; no es una politica completa y requiere LeRobot, su tokenizador y el preprocesado para funcionar.
- Los pesos estan preparados para la grilla BFP de bloques de 16 de TT-NN y para hardware Tensix; no hay rutas de despliegue documentadas para CUDA u otros aceleradores.
- El entrenamiento, los datos utilizados y las capacidades fuera de robotica no estan documentados; no se puede asumir comportamiento generalista de VLM.
- El unico idioma soportado es el ingles, lo que limita instrucciones en castellano u otros idiomas.
- La cuantizacion agresiva tiene coste medido: `bfloat4_b` con RTN cae al 44,0 % de exito combinado y produce 11,05 cm de deriva del efector final, frente a 0,00 cm en BF16. En produccion conviene evitar RTN en 4 bits.
- Las tasas de exito se han medido en simulacion MuJoCo (LIBERO) con 50 episodios por suite; no hay evidencia publicada de transferencia a robots reales.
- La licencia es Apache 2.0, pero el uso de marcas de Tenstorrent esta restringido: el proyecto es comunitario y no esta afiliado ni respaldado por Tenstorrent Inc.
- No se han publicado resultados de benchmarks de tareas generales de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Checkpoint afinado para LIBERO: https://huggingface.co/lerobot/smolvla_libero
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-tenstorrent-tensix/
- Stack TT-NN: https://github.com/tenstorrent/tt-metal
- Repositorio de los assets y el cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
- LeRobot: https://github.com/huggingface/lerobot
- Paper de SmolVLA: https://arxiv.org/abs/2506.01844
