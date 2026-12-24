# Xylolabs/smolvla-base-Tensix-Components

## Resumen

SmolVLA-base-Tensix-Components es un paquete de componentes de inferencia derivados de `lerobot/smolvla_base`, un modelo de vision-lenguaje-accion (VLA) para robotica de manipulacion desarrollado en el ecosistema LeRobot de Hugging Face. El paquete lo publica Xylolabs, un proyecto comunitario no afiliado a Tenstorrent, y prepara los pesos seleccionados del modelo para ejecutarse sobre la arquitectura Tensix de los aceleradores Tenstorrent (Blackhole y Wormhole) mediante la libreria `tt-metal`.

El repositorio no contiene un modelo generativo autonomo, sino tensores parciales: el codificador de vision con su conector, un prefijo de texto de 16 capas, un experto de accion de 16 capas con proyecciones de accion y tiempo, y tensores de estado y ensamblado. Para reconstruir la politica completa sigue siendo necesario LeRobot, su tokenizador y su pipeline de preprocesado. El conjunto ocupa 0,81 GB en pesos FP32/BF16 dentro de un repo de 0,8 GB.

Es relevante porque el modelo original esta orientado a control robotico de bajo coste computacional (SmolVLA parte del backbone SmolVLM2), y esta conversion permite desplegarlo en hardware de inferencia no-GPU con niveles de precision alternativos (`bfloat8_b`, `bfloat4_b`). El autor publica ademas evaluaciones cerradas en LIBERO que cuantifican la perdida de exito al bajar de BF16 a 8 y 4 bits, un dato poco habitual en este tipo de conversiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLM2: codificador de vision + conector + transformer de texto y experto de accion con proyecciones de accion y tiempo |
| Parametros totales | no disponible (el repo declara 297 capas lineales en la arquitectura equivalente, sin recuento de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, BF16 de referencia; evaluados en hardware Tensix `bfloat8_b` (RTN), `bfloat4_b` (RTN) y `bfloat4_b` (GPTQ), y configuracion mixta VLM `bfloat8_b` + experto `bfloat4_b` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (coherente con SmolVLA y el backbone SmolVLM2) |
| Formato de pesos | safetensors en la carpeta `components-bf16/`, en FP32/BF16; tensores de bloque BFP de 16 para el formato nativo TT-NN `[in, out]` |

## Arquitectura y entrenamiento

SmolVLA es una politica VLA que combina un modelo de vision-lenguaje compacto con un experto de accion especializado. En esta conversion, Xylolabs separa los tensores en cuatro bloques funcionales: el codificador de vision junto con el conector multimodal, un prefijo de texto de 16 capas, un experto de accion de 16 capas con proyecciones de accion y tiempo, y los tensores de estado y ensamblado necesarios para componer la politica. La arquitectura equivalente al modelo evaluado tiene 297 capas lineales. Los archivos se distribuyen en `components-bf16/` en FP32 y BF16, preparados para el formato de bloque BFP de 16 bits que usa el stack TT-NN de Tenstorrent.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO en la informacion proporcionada. Lo que si documenta el autor es el proceso de cuantizacion: se comparan cuantizacion por redondeo al mas cercano (RTN) y GPTQ para el formato `bfloat4_b`, y se mide el efecto de combinar `bfloat8_b` en el VLM con `bfloat4_b` en el experto de accion. Las evaluaciones se hicieron sobre `lerobot/smolvla_libero` (commit `1611e7bf8e07`), un ajuste fino con arquitectura identica, en las cuatro suites de LIBERO con 50 episodios MuJoCo emparejados por suite (200 por brazo). Se menciona un ablation completo de 7 brazos y estudios de paridad open-loop en `BENCHMARKS.md`.

## Capacidades

- Generacion de acciones roboticas: produce comandos de efector final para tareas de manipulacion guiadas por instruccion en lenguaje natural.
- Percepcion visual multimodal: el codificador de vision y su conector permiten condicionar la accion en observaciones visuales del entorno.
- Condicionamiento por instruccion textual en ingles: el prefijo de texto procesa la orden de la tarea.
- Condicionamiento temporal y de estado: las proyecciones de accion y tiempo y los tensores de estado integran el estado del robot y la fase de la accion.
- Despliegue en aceleradores Tensix: ejecucion nativa en BFP de bloque 16 a traves de `tt-metal` y TT-NN.
- Precisiones cuantizadas: soporte de `bfloat8_b` y `bfloat4_b` (RTN y GPTQ) con degradacion medida.
- No disponible: tool calling, function calling, modo de razonamiento extendido, capacidades de audio, agentes multi-paso o uso como asistente conversacional. Este paquete no es un modelo de chat.

## Casos de uso

- Manipulacion robotica en laboratorio: es el caso de uso nativo. La politica toma observaciones visuales y una instruccion en ingles y emite acciones de efector final; el paquete permite ejecutarla sobre hardware Tensix en lugar de GPU.
- Investigacion en VLA con presupuesto de hardware reducido: al separar vision, prefijo de texto y experto de accion, cada bloque se puede sustituir o instrumentar por separado, lo que facilita estudios de ablacion por subsistema.
- Evaluacion de cuantizacion en robotica: los datos de LIBERO permiten comparar BF16 frente a `bfloat8_b` y `bfloat4_b` (RTN y GPTQ) con 200 episodios por configuracion, util para decidir el punto de operacion antes de un despliegue real.
- Despliegue en placas Tenstorrent Blackhole o Wormhole: el caso de uso de ingenieria es servir la politica en aceleradores de inferencia dedicados siguiendo la guia del Model Zoo de Xylolabs y `tenstorrent/tt-metal`.
- Prototipado de brazos robot en entornos simulados: LIBERO proporciona suites MuJoCo estandar (Spatial, Object, Goal, LIBERO-10) para validar la politica antes de trasladarla a hardware fisico.
- Integracion en pipelines LeRobot: la politica completa se ensambla con LeRobot, su tokenizador y su preprocesado, de modo que el paquete encaja en flujos de entrenamiento y evaluacion existentes del ecosistema.
- Referencia para conversion de politicas a BFP de bloque: los scripts de carga (`load_components.py`) y la organizacion de tensores sirven de plantilla para portar otras politicas LeRobot a Tensix.

## Benchmarks y rendimiento

Evaluacion cerrada en LIBERO sobre `lerobot/smolvla_libero`, 50 episodios MuJoCo emparejados por suite y 200 por brazo, en la cuadricula BFP de bloque 16 de TT-NN:

| Precision | Spatial | Object | Goal | LIBERO-10 | Combinado (200) | OL Cos | OL nRMSE | Deriva EEF |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 84,0 % | 90,0 % | 92,0 % | 80,0 % | 173/200 (86,5 %) | 1,0000 | 0,000 | 0,00 cm |
| `bfloat8_b` (RTN) | 82,0 % | 94,0 % | 86,0 % | 78,0 % | 170/200 (85,0 %) | 0,9997 | 0,026 | 2,35 cm |
| VLM `bfloat8_b` + experto `bfloat4_b` | 90,0 % | 86,0 % | 82,0 % | 76,0 % | 167/200 (83,5 %) | 0,9980 | 0,066 | 3,52 cm |
| `bfloat4_b` (GPTQ) | 78,0 % | 88,0 % | 80,0 % | 68,0 % | 157/200 (78,5 %) | 0,9915 | 0,130 | 4,16 cm |
| `bfloat4_b` (RTN) | 44,0 % | 76,0 % | 20,0 % | 36,0 % | 88/200 (44,0 %) | 0,9682 | 0,251 | 11,05 cm |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- Inferencia sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) con `tt-metal` y el formato de bloque BFP de 16 bits de TT-NN; es el destino para el que se preparan los tensores.
- VRAM estimada en GPU: no disponible en la informacion proporcionada. Como orientacion de tamano, el paquete de componentes ocupa 0,81 GB en FP32/BF16, pero la politica completa ensamblada con LeRobot necesita ademas tokenizador, preprocesado y estado de inferencia.
- GPU recomendadas: no disponible. El paquete no documenta ejecucion GPU; para la politica completa conviene consultar la ficha de `lerobot/smolvla_base`.
- Inferencia en GPU de consumo: no disponible; no hay datos que confirmen el encaje por tamano de memoria en tarjetas concretas.
- Opciones de despliegue: TT-NN sobre `tt-metal` para Tensix, con guia en el Model Zoo de Xylolabs y el repositorio `tenstorrent/tt-metal`. Para reconstruir y ejecutar la politica completa se requiere LeRobot. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una politica VLA.
- Latencia y throughput: no disponibles. Las metricas publicadas son de exito de tarea, deriva del efector final y paridad open-loop (coseno y nRMSE), no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA-base-Tensix-Components (este) | no disponible (297 capas lineales) | no disponible | LIBERO combinado: 86,5 % en BF16; 85,0 % `bfloat8_b`; 78,5 % `bfloat4_b` GPTQ | Apache 2.0 | Hugging Face, componentes para Tensix |
| `lerobot/smolvla_base` | no disponible | no disponible | Es el modelo base; el paquete deriva de el | Apache 2.0 | Hugging Face, completo para LeRobot |
| `lerobot/smolvla_libero` | identico al base (297 capas lineales) | no disponible | 173/200 (86,5 %) en BF16 en la evaluacion del autor | Apache 2.0 | Hugging Face, ajuste fino |
| VLA de mayor escala de la misma familia (SmolVLA original, arXiv:2506.01844) | no disponible | no disponible | Consultar el articulo | no disponible en la informacion proporcionada | arXiv |

No hay datos suficientes en la informacion proporcionada para comparar con alternativas de otros autores (por ejemplo, politicas VLA de mayor tamano) en parametros o rendimiento.

## Limitaciones y advertencias

- El repositorio contiene solo componentes parciales: sin LeRobot, su tokenizador y su preprocesado no hay politica ejecutable. No debe tratarse como un modelo listo para usar.
- Las cifras de LIBERO se midieron sobre `lerobot/smolvla_libero`, no sobre el checkpoint base; son un proxy de la arquitectura, no de este paquete en tareas arbitrarias.
- La cuantizacion a `bfloat4_b` con RTN degrada el exito combinado del 86,5 % al 44,0 % y multiplica la deriva del efector final de 0,00 cm a 11,05 cm. GPTQ a 4 bits reduce la perdida al 78,5 %, pero sigue siendo una caida de 8 puntos.
- La configuracion mixta `bfloat8_b` + experto `bfloat4_b` mantiene el 83,5 % pero con 3,52 cm de deriva, lo que puede ser inadmisible en tareas que exigen precision subcentimetrica.
- Solo se evalua en simulacion MuJoCo (LIBERO). No hay evidencia publicada de transferencia a hardware fisico en la informacion disponible.
- Idioma: las instrucciones solo estan soportadas en ingles.
- Sesgos y riesgo de alucinacion: la informacion disponible no documenta analisis de sesgos ni comportamiento fuera de distribucion; en una politica VLA las alucinaciones se manifiestan como acciones fisicamente invalidas, con riesgo material en robotica real.
- Licencia Apache 2.0, permisiva para uso comercial, sujeta a las condiciones de atribucion y al `NOTICE` sobre fuentes y al `CODE_LICENSE` del cargador.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- Advertencia practica: la instruccion de descarga de la model card hace referencia al repo `Xylolabs/smolvla-base-Tenstorrent-Tensix`, mientras que el identificador actual es `Xylolabs/smolvla-base-Tensix-Components`. Verificar el identificador antes de automatizar la descarga.
- Sin datos publicados de latencia, throughput ni requisitos de VRAM, la planificacion de capacidad debe medirse en el hardware destino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/smolvla-base-Tensix-Components
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Ajuste fino LIBERO usado en las evaluaciones: https://huggingface.co/lerobot/smolvla_libero
- Articulo de SmolVLA: https://arxiv.org/abs/2506.01844
- Guia en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/smolvla-base-tenstorrent-tensix/
- Stack de inferencia Tenstorrent: https://github.com/tenstorrent/tt-metal
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- LeRobot: https://github.com/huggingface/lerobot
