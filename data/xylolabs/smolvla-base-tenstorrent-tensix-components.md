# Xylolabs/smolvla-base-Tenstorrent-Tensix-Components

## Resumen

SmolVLA para Tenstorrent Tensix es un paquete de componentes de inferencia extraidos de SmolVLA (`lerobot/smolvla_base`) y adaptados por Xylolabs para ejecutarse sobre la arquitectura Tensix de Tenstorrent. SmolVLA es un modelo de vision-lenguaje-accion (VLA) para robotica desarrollado por Hugging Face, disenado para controlar politicas de manipulacion a partir de observaciones visuales e instrucciones en lenguaje natural. El repositorio no contiene una politica completa lista para usar, sino un subconjunto de pesos en `components-bf16/` (vision mas conector, prefijo de texto de 16 capas, experto de accion de 16 capas con proyecciones de accion y tiempo, y tensores de estado y ensamblaje) en formatos FP32 y BF16, con un total de 0,81 GB.

La relevancia de esta publicacion radica en que traslada un modelo de robotica de codigo abierto al hardware de aceleracion de Tenstorrent, con una tabla de evaluacion en bucle cerrado sobre LIBERO que mide el impacto de distintos formatos de cuantizacion nativos (`bfloat8_b`, `bfloat4_b` con RTN y GPTQ) frente a BF16. Los resultados de esa evaluacion (por ejemplo, 86,5% combinado en BF16 frente a 78,5% en `bfloat4_b` con GPTQ y 44,0% en `bfloat4_b` con RTN) son el dato tecnico mas util para quien quiera desplegar la politica en esa plataforma. El proyecto es independiente y no esta afiliado a Tenstorrent Inc.

Se distribuye bajo licencia Apache 2.0, coincidiendo con la model card original de SmolVLA y con el backbone SmolVLM2. Solo se declara soporte de ingles (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA: backbone de vision-lenguaje SmolVLM2 con prefijo de texto de 16 capas y experto de accion de 16 capas (297 capas lineales en la arquitectura fine-tuned de referencia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, BF16; en la evaluacion del autor tambien `bfloat8_b` (RTN), `bfloat4_b` (RTN) y `bfloat4_b` (GPTQ) sobre la malla block-16 BFP de TT-NN |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `components-bf16/`, 0,81 GB) |

## Arquitectura y entrenamiento

El paquete deriva de `lerobot/smolvla_base`, un modelo de vision-lenguaje-accion en el que un backbone de vision-lenguaje SmolVLM2 actua como prefijo de contexto (16 capas en esta variante) y un experto de accion (otras 16 capas) genera las acciones del robot condicionadas por el estado y el tiempo. Las especificaciones de la arquitectura completa en el repositorio de referencia corresponden a 297 capas lineales. Los archivos publicados aqui separan el modelo en bloques: vision mas conector, prefijo de texto, experto de accion con proyecciones de accion y tiempo, y tensores de estado y ensamblaje. Construir la politica completa exige LeRobot, su tokenizador y el preprocesado asociado.

El autor documenta un proceso de cuantizacion orientado a la malla nativa de Tensix, con bloques de 16 y formatos BFP (`bfloat8_b`, `bfloat4_b`), evaluando RTN frente a GPTQ en el experto de accion. La cuantizacion a `bfloat4_b` con RTN destruye el rendimiento (44,0% combinado), mientras que con GPTQ se recupera hasta el 78,5%, y la combinacion VLM en `bfloat8_b` con experto en `bfloat4_b` alcanza el 83,5%. El repositorio remite al paper arXiv:2506.01844 para los detalles tecnicos del modelo original; en la informacion disponible no se detallan el numero de tokens de entrenamiento ni la composicion del dataset de SmolVLA.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales e instrucciones en lenguaje natural (politica VLA end-to-end).
- Evaluacion en bucle cerrado sobre los cuatro suites de LIBERO (Spatial, Object, Goal y LIBERO-10) en MuJoCo.
- Control de manipulacion con estado del efector final incluido (el propio autor mide deriva de EEF como metrica).
- Compatibilidad con la pila LeRobot (tokenizador y preprocesado) para ensamblar la politica completa.
- Inferencia preparada para el runtime TT-NN y `tt-metal` de Tenstorrent.
- Soporte de cuantizacion nativa block-16 BFP en la plataforma Tensix.
- No se declara soporte de tool calling, function calling ni capacidades de agente multi-paso.
- Idioma soportado: solo ingles.

## Casos de uso

- Investigacion en robotica con hardware Tenstorrent: cargar los componentes con `load_components.py` y ensamblar la politica con LeRobot para ejecutar tareas de manipulacion sobre Blackhole o Wormhole, aprovechando formatos BFP nativos de la malla Tensix.
- Evaluacion de cuantizacion en produccion robotica: reproducir la ablacion del autor para elegir el compromiso entre precision (`bfloat8_b`, `bfloat4_b`) y tasa de exito en LIBERO, usando las metricas de deriva de EEF y nRMSE en bucle abierto como criterios de aceptacion.
- Reproduccion de resultados de LIBERO: ejecutar los 200 episodios emparejados por brazo en MuJoCo para validar una politica antes de desplegarla en un entorno fisico.
- Control de brazo robotico en tareas de pick-and-place: la politica recibe imagenes e instruccion en ingles y emite acciones; su idoneidad se apoya en los resultados reportados en los suites Object y Spatial (90,0% y 84,0% en BF16).
- Integracion como componente en un pipeline mayor: al exponerse como bloques separados (vision, prefijo de texto, experto de accion), permite sustituir o cuantizar subsistemas de forma independiente dentro de una arquitectura VLA.
- Prototipado rapido en laboratorio: la descarga selectiva de `components-bf16/*` (0,81 GB) permite empezar a inspeccionar pesos y formas de tensor sin descargar el modelo completo.
- Benchmarking comparativo de plataformas: usar la politica como prueba de carga para medir latencia y paridad de inferencia entre el backend Tensix y GPU convencional mediante las metricas de paridad en bucle abierto (coseno y nRMSE).

## Benchmarks y rendimiento

Evaluacion en bucle cerrado sobre `lerobot/smolvla_libero` (arquitectura identica de 297 capas lineales), 50 episodios MuJoCo emparejados por suite, 200 por brazo, sobre la malla nativa TT-NN `[in, out]` block-16 BFP:

| Precision | Spatial | Object | Goal | LIBERO-10 | Combined (200) | OL Cos | OL nRMSE | EEF drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 84.0% | 90.0% | 92.0% | 80.0% | 173/200 (86.5%) | 1.0000 | 0.000 | 0.00 cm |
| `bfloat8_b` (RTN) | 82.0% | 94.0% | 86.0% | 78.0% | 170/200 (85.0%) | 0.9997 | 0.026 | 2.35 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 90.0% | 86.0% | 82.0% | 76.0% | 167/200 (83.5%) | 0.9980 | 0.066 | 3.52 cm |
| `bfloat4_b` (GPTQ) | 78.0% | 88.0% | 80.0% | 68.0% | 157/200 (78.5%) | 0.9915 | 0.130 | 4.16 cm |
| `bfloat4_b` (RTN) | 44.0% | 76.0% | 20.0% | 36.0% | 88/200 (44.0%) | 0.9682 | 0.251 | 11.05 cm |

El autor indica que la ablacion completa de 7 brazos y la paridad en bucle abierto por suite estan en `BENCHMARKS.md` del repositorio. No se han publicado en la informacion disponible resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) para este paquete.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix (Blackhole y Wormhole, segun las marcas mencionadas en la model card) usando el runtime TT-NN incluido en `tenstorrent/tt-metal`.
- Tamano en disco de los componentes publicados: 0,81 GB en la carpeta `components-bf16/`; el repo completo ocupa 0,8 GB.
- VRAM estimada para inferencia en GPU convencional: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles; el paquete esta orientado a Tenstorrent Tensix, no a CUDA.
- Encaje en GPU de consumo: no disponible para este paquete; para el modelo original de SmolVLA conviene consultar la model card de `lerobot/smolvla_base`.
- Opciones de despliegue: runtime TT-NN de `tt-metal`; ensamblaje de la politica completa con LeRobot. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; si se publican metricas de paridad en bucle abierto (coseno 1,0000 y nRMSE 0,000 en BF16) en `BENCHMARKS.md`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- | --- |
| Xylolabs/smolvla-base-Tenstorrent-Tensix | Componentes VLA para Tensix | no disponible | no disponible | 86,5% combinado LIBERO (200) en BF16 sobre `smolvla_libero` | Apache 2.0 | Hugging Face (54 descargas) |
| lerobot/smolvla_base | VLA base | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| lerobot/smolvla_libero | VLA fine-tuned para LIBERO | no disponible | no disponible | usado como referencia de evaluacion por el autor | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa numerica con otras alternativas de la misma categoria (por ejemplo, otros modelos VLA como OpenVLA o pi0).

## Limitaciones y advertencias

- El repositorio contiene componentes, no una politica completa: sin LeRobot, tokenizador y preprocesado no se puede ejecutar la inferencia de extremo a extremo.
- Solo se declara soporte de ingles; las instrucciones en otros idiomas no estan cubiertas.
- La evaluacion reportada se realizo sobre `lerobot/smolvla_libero`, no sobre `lerobot/smolvla_base`; los porcentajes de LIBERO no deben extrapolarse directamente al checkpoint base.
- Las tasas de exito en simulacion (MuJoCo) no garantizan transferencia a robots fisicos; se requiere validacion adicional antes de produccion.
- La cuantizacion agresiva tiene un coste claro: `bfloat4_b` con RTN cae al 44,0% combinado y multiplica la deriva del efector final hasta 11,05 cm; conviene usar GPTQ o mantener el VLM en `bfloat8_b`.
- Riesgo de sesgo y alucinacion: no hay informacion disponible en la model card sobre sesgos del backbone SmolVLM2 ni sobre comportamiento fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los archivos `LICENSE`, `NOTICE` y `CODE_LICENSE` del repositorio.
- Aviso de marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta dimensionar un despliegue en produccion sin medirlos en el hardware concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo de referencia para evaluacion: https://huggingface.co/lerobot/smolvla_libero
- Paper: https://arxiv.org/abs/2506.01844
- Runtime TT-Metal: https://github.com/tenstorrent/tt-metal
- Guia de Model Zoo del autor: https://modelzoo.xylolabs.com/m/smolvla-base-tenstorrent-tensix/
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- LeRobot: https://github.com/huggingface/lerobot
