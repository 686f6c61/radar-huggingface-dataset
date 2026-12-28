# Xylolabs/smolvla-base-Tenstorrent-Tensix

## Resumen

SmolVLA for Tenstorrent Tensix es un conjunto de componentes de inferencia extraidos de SmolVLA (`lerobot/smolvla_base`), preparados por Xylolabs para ejecutarse sobre la arquitectura Tensix de Tenstorrent. No es un modelo nuevo: es una distribucion de pesos y tensores auxiliares reorganizada en el directorio `components-bf16/` para encajar en la pila de software `tenstorrent/tt-metal` (TT-NN), con formatos FP32 y BF16 y un total de 0,81 GB de ficheros.

El paquete incluye la vision mas el conector, un prefijo de texto de 16 capas, un expert de accion de 16 capas con proyecciones de accion y tiempo, y los tensores de estado y ensamblaje necesarios para reconstruir la politica completa con LeRobot. El modelo esta pensado para robotica de manipulacion (pipeline `robotics`) y hereda la arquitectura SmolVLA: un backbone VLM SmolVLM2 acoplado a un experto de acciones para control continuo.

Su relevancia radica en que demuestra la cuantizacion de bajo bit en el formato nativo de Tensix (`bfloat8_b`, `bfloat4_b`), con evaluacion en bucle cerrado sobre LIBERO: de 173/200 episodios con BF16 se baja a 157/200 con `bfloat4_b` GPTQ, mientras que `bfloat4_b` con cuantizacion RTN colapsa a 88/200. Es un caso poco frecuente de datos publicados de cuantizacion agresiva en robotica embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica VLA SmolVLA: backbone VLM (SmolVLM2) + expert de accion; distribucion para Tenstorrent Tensix (TT-NN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, BF16, `bfloat8_b` (RTN), `bfloat4_b` (RTN y GPTQ), y mixta VLM `bfloat8_b` + expert `bfloat4_b` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en `components-bf16/` (0,81 GB), con `load_components.py` como cargador |
| Modelo base | `lerobot/smolvla_base` (relacion: quantized) |
| Tamano del repositorio | 0,8 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La arquitectura subyacente es SmolVLA, una vision-language-action policy que combina un backbone VLM pequeno (SmolVLM2) con un expert de accion transformador. Los componentes textuales y visuales tienen 16 capas cada uno en esta distribucion, con proyecciones separadas para la accion y el tiempo. Los datos de entrenamiento, el numero de tokens y la composicion del dataset no se detallan en la informacion proporcionada; el autor esta referenciado al paper arXiv:2506.01844 y a la model card original de `lerobot/smolvla_base`.

La innovacion tecnica de esta publicacion no es la arquitectura, sino la re-cuantizacion para el formato BFP de TT-NN (bloque de 16 con exponente compartido, `bfloat8_b`/`bfloat4_b`). Se evalua un abanico de precisiones: desde BF16 hasta `bfloat4_b` con GPTQ, pasando por cuantizacion mixta (VLM en 8 bits y expert en 4 bits). Para GPTQ se dispone de los pesos resultantes; las variantes RTN aparecen en la evaluacion comparativa.

## Capacidades

- Generacion de trayectorias de accion continuas en tareas de manipulacion robotica (control bucle cerrado).
- Percepcion visual: procesa imagenes del entorno y las combina con el prefijo de texto (instrucciones de tarea) y el estado del robot.
- Politica condicionada por instruccion en lenguaje natural (en ingles).
- Integracion con estados y tensor de ensamblaje para reconstruir la politica completa con LeRobot.
- Ejecucion sobre placas Tenstorrent (Tensix, Blackhole/Wormhole segun las marcas registradas citadas), con kernels TT-NN.
- No soporta tool calling, function calling, modo de razonamiento explicito («etiquetas think») ni capacidades de audio: es una politica robotica, no un modelo conversacional.
- Soporte multilingue: no; el idioma declarado es solo ingles.

## Casos de uso

- **Manipulacion en bucle cerrado en simulacion LIBERO**: el paquete permite reproducir evaluaciones de las cuatro suites (Spatial, Object, Goal, LIBERO-10) con la politica `lerobot/smolvla_libero`, comparando precisiones BFP contra BF16.
- **Investigacion en cuantizacion de politicas VLA**: el repositorio ofrece un estudio de 7-armas de ablacion y paridad en lazo abierto (`BENCHMARKS.md`), util para medir el impacto de `bfloat4_b` frente a `bfloat8_b` antes de desplegar.
- **Prototipado en hardware Tenstorrent**: desarrolladores con acceso a TT-metal pueden ejecutar una politica robotica completa sobre silicio Tensix usando los kernels nativos, sin portar capas manualmente.
- **Robotica de bajo presupuesto de memoria**: la reduccion a `bfloat8_b` (85,0% en combinado, EEF drift de 2,35 cm) frente a BF16 (86,5%, 0,00 cm) permite ajustar la precision segun el presupuesto de la placa.
- **Actividades de benchmark y paridad numerica**: la metrica de paridad en lazo abierto (OL Cos y OL nRMSE) sirve como test de regresion para integraciones de Tensix en robots reales.
- **Base para portes a otros aceleradores**: los componentes extraidos, en safetensors con FP32/BF16 y un cargador Python de referencia (`load_components.py`), son un punto de partida apto para validar portabilidad.

## Benchmarks y rendimiento

Resultados reconstruidos de la model card, medidos sobre `lerobot/smolvla_libero` (`1611e7bf8e07`, arquitectura identica de 297 lineales) en 50 episodios MuJoCo emparejados por suite (200 por brazo) sobre la rejilla BFP de bloque 16 de TT-NN:

| Precision | Spatial | Object | Goal | LIBERO-10 | Combinado (200) | OL Cos | OL nRMSE | Deriva EEF |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 84,0% | 90,0% | 92,0% | 80,0% | 173/200 (86,5%) | 1,0000 | 0,000 | 0,00 cm |
| `bfloat8_b` (RTN) | 82,0% | 94,0% | 86,0% | 78,0% | 170/200 (85,0%) | 0,9997 | 0,026 | 2,35 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 90,0% | 86,0% | 82,0% | 76,0% | 167/200 (83,5%) | 0,9980 | 0,066 | 3,52 cm |
| `bfloat4_b` (GPTQ) | 78,0% | 88,0% | 80,0% | 68,0% | 157/200 (78,5%) | 0,9915 | 0,130 | 4,16 cm |
| `bfloat4_b` (RTN) | 44,0% | 76,0% | 20,0% | 36,0% | 88/200 (44,0%) | 0,9682 | 0,251 | 11,05 cm |

## Requisitos de hardware

- **VRAM**: el repo ocupa 0,8 GB en total; `components-bf16/` pesa 0,81 GB. La memoria exacta de ejecucion no esta disponible en la informacion proporcionada.
- **GPU recomendadas**: el objetivo son aceleradores Tenstorrent Tensix (Blackhole/Wormhole, segun marcas registradas de Tenstorrent Inc. citadas en la card). No hay datos para GPU NVIDIA/AMD.
- **Compatibilidad con consumidor**: la card no confirma ejecucion en tarjetas de consumo; el despliegue esta orientado a TT-NN, no a CUDA.
- **Opciones de despliegue**: pila TT-metal/TT-NN mediante el Model Zoo de Xylolabs (`modelzoo.xylolabs.com`); carga de componentes con `load_components.py` y reconstruccion completa con LeRobot, su tokenizer y preprocesado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. La evaluacion publicada es de exito de tarea, no de rendimiento temporal.

## Comparativa con modelos similares

| Modelo | Tipo | Llama/parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/smolvla-base-Tenstorrent-Tensix | VLA para Tensix (componentes) | no disponible | no disponible | 86,5% combinado (BF16, sobre smolvla_libero) | Apache 2.0 | HF, 41 descargas |
| lerobot/smolvla_base | VLA SmolVLA original | no disponible | no disponible | referencia arquitectonica | Apache 2.0 | HF, ampliamente usado |
| lerobot/smolvla_libero | VLA SmolVLA fine-tuneado en LIBERO | identica arquitectura (297 lineales) | no disponible | base de la evaluacion | no disponible | HF |
| SmolVLM2 (backbone) | VLM pequeno | no disponible | no disponible | no aplica (vision-lenguaje) | Apache 2.0 | HF |

Los datos de parametros y contexto de los modelos comparados no estan disponibles en la informacion proporcionada; se muestran los campos relevantes que si se conocen.

## Limitaciones y advertencias

- **Deriva de control con baja precision**: `bfloat4_b` (RTN) cae a 44,0% de exito combinado con deriva EEF de 11,05 cm; no es apto para produccion.
- **Idioma**: solo ingles; instrucciones de tarea en otros idiomas no estan declaradas como soportadas.
- **Contexto y parametros no publicados**: no se puede estimar el presupuesto de atencion ni la huella exacta en ejecucion.
- **Dependencia de LeRobot**: los componentes aislados no forman una politica operativa sin tokenizer, preprocesado y ensamblaje de LeRobot.
- **Madurez**: 41 descargas y 1 like; proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc.
- **Marcas**: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; su uso aqui es descriptivo.
- **Trazabilidad de benchmarks**: los resultados LIBERO se midieron sobre `lerobot/smolvla_libero`, no sobre el propio paquete BF16, aunque la arquitectura sea identica.
- **Licencia**: Apache 2.0 compatible con uso comercial; el repo incluye `LICENSE`, `NOTICE` y `CODE_LICENSE` (cargador), que deben revisarse y respetarse.
- **Riesgo de alucinacion**: al ser un modelo de accion y no textual, el riesgo no es de alucinacion linguistica sino de trayectorias erroneas derivadas de errores de percepcion o cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tenstorrent-Tensix
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-tenstorrent-tensix/
- tenstorrent/tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- SmolVLA base: https://huggingface.co/lerobot/smolvla_base
- SmolVLA LIBERO: https://huggingface.co/lerobot/smolvla_libero
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- LeRobot: https://github.com/huggingface/lerobot
- Informe de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
