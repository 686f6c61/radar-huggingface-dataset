# Renesas/GR00T

## Resumen

GR00T es un modelo fundacional de tipo vision-language-action (VLA) para robots humanoides desarrollado originalmente por NVIDIA. La version publicada por Renesas bajo el identificador `Renesas/GR00T` es una distribucion optimizada de `nvidia/GR00T-N1.7-3B` (checkpoint LIBERO, suite `libero_10`) preparada para ejecutarse sobre la plataforma embebida R-Car X5H de Renesas, en concreto sobre su NPU (NPX48K). El modelo recibe dos imagenes de camara, una instruccion en lenguaje natural y el estado del robot, y devuelve un chunk de 40 pasos de acciones motoras.

La relevancia de esta publicacion es la del despliegue en el borde: el vision encoder, el backbone de lenguaje (cuantizado W4A16, pesos de 4 bits y activaciones de 16 bits) y la action head se ejecutan integramente en la NPU del SoC, con un tiempo total medido de 324,3 ms por observacion. Esto convierte a GR00T en un candidato realista para control de robots en tiempo casi real sin depender de GPU externas ni de conectividad a la nube.

El repositorio incluye los pesos en formato GGUF (vision encoder, tabla de embeddings del backbone y action head) junto con un runner precompilado para aarch64 Linux, firmware de NPU y un episodio de prueba de LIBERO. La arquitectura subyacente combina un vision encoder tipo transformer con DeepStack, un backbone de lenguaje derivado de Qwen3-VL y una action head basada en bloques DiT con atencion cruzada sobre 156 tokens vision-language.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action): vision encoder transformer con DeepStack + backbone LLM Qwen3-VL + action head DiT con cross-attention |
| Parametros totales | 1.620.515.968 (segun safetensors); el modelo base se denomina N1.7-3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 en el backbone (4 bits pesos, 16 bits activaciones); vision encoder y action head en F16 |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; consultar terminos de NVIDIA y Renesas) |
| Formato de pesos | GGUF (tres ficheros: vision F16, LLM F16 para embeddings, action head F16) + secciones int4 del backbone empaquetadas |
| Tamano del repo | 7,1 GB |
| Pipeline | robotics |
| Hardware objetivo | Renesas R-Car X5H (b001, doble NPX48K), NPU0 o NPU1 |

## Arquitectura y entrenamiento

El modelo es un VLA compuesto por tres modulos que se ejecutan secuencialmente en la NPU. El vision encoder procesa las imagenes mediante patch embedding, 24 capas transformer y un mecanismo DeepStack que inyecta caracteristicas de las capas 5, 11 y 17 en el backbone de lenguaje. El backbone es un LLM derivado de Qwen3-VL con 16 capas transformer cuantizadas a W4A16 y con inyeccion DeepStack en las capas 0, 1 y 2. La action head emplea 16 bloques DiT con atencion cruzada y atencion propia, ejecutados en 4 pasos de difusion, y produce un chunk de 40 acciones a partir de 156 tokens vision-language.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint base, `nvidia/GR00T-N1.7-3B`, se distribuye con el sufijo LIBERO, lo que indica que esta ajustado sobre la suite de tareas manipulativas LIBERO; la variante publicada por Renesas corresponde a la suite `libero_10`. La innovacion tecnica destacable es la compilacion completa de los grafos (vision, backbone y action head) para la NPU del X5H, con pesos del backbone ya empaquetados en secciones int4 de aproximadamente 440 MB.

## Capacidades

- Control de robots humanoides mediante mapeo directo de observaciones visuales e instrucciones en lenguaje natural a acciones motoras.
- Generacion de chunks de accion de 40 pasos temporales por observacion, lo que reduce la frecuencia de inferencia necesaria.
- Procesamiento multimodal: dos imagenes de camara por observacion, mas el estado del robot como entrada adicional.
- Comprension de instrucciones en lenguaje natural para guiar la tarea (el backbone deriva de Qwen3-VL).
- Ejecucion integra en NPU embebida, sin GPU externa ni toolchain en la placa.
- Soporte de dos NPU (NPU0 y NPU1) seleccionables por argumento de linea de comandos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Manipulacion robotica en cadena de montaje: el modelo recibe imagenes de las camaras del brazo y una instruccion como "coloca la pieza en la bandeja" y devuelve 40 acciones consecutivas, adecuado para tareas repetitivas de pick-and-place con latencia de 324 ms por observacion.
- Robot humanoide de servicio en entornos controlados: la ventana de 40 pasos por chunk permite controlar el robot con una frecuencia de inferencia baja, lo que encaja con las limitaciones termicas y energeticas de un SoC embebido.
- Investigacion en VLA sobre hardware de bajo consumo: el runner precompilado y el episodio de prueba LIBERO permiten reproducir resultados sin infraestructura de GPU, util para validar tecnicas de cuantizacion o de compilacion para NPU.
- Prototipado de aplicaciones roboticas en el borde: al ejecutarse en la R-Car X5H, el modelo sirve para desarrollar productos donde no hay conectividad a la nube ni espacio para una GPU dedicada.
- Evaluacion comparativa de backends de inferencia: los desgloses por etapa (vision 75,4 ms, LLM 52,1 ms, action head 196,8 ms) permiten identificar cuellos de botella y optimizar cada modulo por separado.
- Formacion y demos de robotica: el instalador autocontenido y el episodio de prueba incluido facilitan montar una demostracion funcional en la propia placa sin compilar nada.

## Benchmarks y rendimiento

Los unicos datos publicados son los tiempos de inferencia medidos en la NPU del R-Car X5H, no resultados de calidad de tarea.

| Etapa | Tiempo en NPU |
|---|---|
| Vision encoder | 75,4 ms |
| Backbone LLM | 52,1 ms |
| Action head | 196,8 ms |
| Total por observacion | 324,3 ms |

Desglose del vision encoder: patch embedding 1,4 ms; 24 capas transformer 66,2 ms; DeepStack merger 5,7 ms; patch merger 1,7 ms; lectura 0,4 ms. Desglose del backbone: 16 capas W4A16 49,3 ms; inyeccion DeepStack 1,7 ms; preparacion de entrada 0,8 ms; norm final 0,2 ms; lectura 0,1 ms. Desglose de la action head: 128 bloques DiT 168,8 ms; adaptador VL 16,3 ms; K/V de atencion cruzada 7,0 ms; codificacion de estado y accion 3,2 ms; proyeccion de salida 1,3 ms.

No se han publicado resultados de benchmarks de calidad (tasa de exito en LIBERO u otras suites) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: placa Renesas R-Car X5H (b001, doble NPX48K) con acceso root. No es un modelo pensado para GPU de proposito general.
- VRAM estimada para inferencia: no aplica en el sentido convencional; el modelo se ejecuta en NPU. Los pesos ocupan 6,3 GB en GGUF mas aproximadamente 440 MB de secciones int4 del backbone.
- Espacio en disco: unos 0,5 GB para el paquete, 0,5 GB adicionales tras la instalacion y 6,3 GB para los ficheros GGUF.
- GPU recomendadas: no disponible; el runner esta compilado solo para aarch64 Linux sobre la NPU del X5H.
- Compatibilidad con GPU de consumo: no documentada. El modelo base de NVIDIA podria ejecutarse en GPU, pero esta distribucion concreta no incluye ese camino de ejecucion.
- Opciones de despliegue: runner propietario `groot-vla-q-runner` con scripts `setup_npu.sh` y `run_demo.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 324,3 ms por observacion en NPU1. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/GR00T (esta ficha) | 1.620.515.968 | no disponible | NPU R-Car X5H | other | Hugging Face, runner precompilado |
| nvidia/GR00T-N1.7-3B | no disponible (denominacion 3B) | no disponible | GPU NVIDIA | otra licencia de NVIDIA | Hugging Face |
| nvidia/GR00T-N1.7-LIBERO | no disponible | no disponible | GPU NVIDIA | otra licencia de NVIDIA | Hugging Face |

La comparativa con otros modelos VLA de la misma categoria (por ejemplo, variantes de OpenVLA o RT-2) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado a la suite `libero_10`; su generalizacion a otras tareas roboticas no esta documentada.
- La licencia es "other": es imprescindible revisar los terminos de NVIDIA (modelo base) y de Renesas (runner y firmware) antes de cualquier uso comercial.
- El runner esta precompilado exclusivamente para aarch64 Linux sobre la NPU del R-Car X5H; no hay soporte documentado para otras plataformas.
- El modelo requiere acceso root a la placa y la carga de firmware de NPU (14 ELFs por NPU), lo que anade complejidad operativa.
- Riesgo de alucinacion y de acciones incorrectas inherente a los modelos VLA: no se documentan mecanismos de salvaguarda ni limites de seguridad en el movimiento.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados.
- La longitud de contexto no esta publicada, lo que dificulta planificar instrucciones largas o conversaciones multi-turno.
- El rendimiento medido (324,3 ms por observacion) limita la frecuencia de control a aproximadamente 3 Hz, insuficiente para tareas que requieran reactividad alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Renesas/GR00T
- Repositorio oficial de NVIDIA Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint de referencia LIBERO: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Web de Renesas: https://www.renesas.com/
- Wikipedia de Renesas Electronics: https://en.wikipedia.org/wiki/Renesas_Electronics
