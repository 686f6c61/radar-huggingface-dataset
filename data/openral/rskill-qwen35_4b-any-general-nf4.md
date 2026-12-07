# OpenRAL/rskill-qwen35_4b-any-general-nf4

## Resumen

rskill-qwen35_4b-any-general-nf4 es un empaquetado como "rSkill" del modelo Qwen3.5-4B, un modelo fundacional nativamente multimodal (texto, imagen y vídeo) desarrollado por el equipo Qwen de Alibaba. El paquete lo publica OpenRAL, un ecosistema de componentes de percepción y razonamiento para robótica, y adapta el modelo base a la categoría `vlm` con rol `s2` (razonamiento lento, entre 0,2 y 1 Hz), pensado para comprensión de escena en robots pero sin control directo de actuadores.

El modelo resuelve el problema de dotar a un stack robótico de un componente de percepción capaz de responder preguntas en lenguaje natural sobre imágenes o vídeos de cámara en color: qué objetos hay en la mesa, si el gripper está despejado, dónde está un objeto respecto a otro o si una tarea de pick-and-place ha terminado. La variante publicada emplea cuantización NF4 de 4 bits mediante bitsandbytes, lo que reduce el peso residente a unos 3,3 GB y permite ejecutarla en GPUs de 8 GB junto al resto del stack.

La relevancia del modelo base Qwen3.5-4B reside en su arquitectura híbrida de atención (tres capas de Gated DeltaNet de atención lineal por cada capa de atención completa), que abarata el coste en secuencias largas como flujos de vídeo continuo, y en su rendimiento en benchmarks de vídeo pese a tener 4B parámetros. El paquete de OpenRAL añade la capa de integración (manifiesto, sidecar ZMQ, gating de cuantización), aunque la variante int4 requiere OpenRAL Pro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal Gated DeltaNet y atención completa en proporción 3:1; encoder visual compartido con Qwen3-VL |
| Parámetros totales | 4.539.265.536 (4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (extensible a 1M) |
| Tipos de cuantización | NF4 4-bit (bitsandbytes, double-quant, cómputo bf16); el modelo base admite fp32, fp16 y bf16 |
| Idiomas soportados | 201 idiomas según la model card; el paquete declara `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `quantization_config` bitsandbytes embebido (variante NF4); bf16 en el checkpoint upstream |

## Arquitectura y entrenamiento

Qwen3.5-4B es un modelo entrenado desde cero sobre tokens intercalados de texto, imagen y vídeo. Su pila de atención combina tres capas de Gated DeltaNet (atención lineal de coste O(n)) por cada capa de atención completa, lo que reduce el coste computacional en secuencias largas, algo crítico para procesar flujos de cámara de robot de forma continua. El encoder visual es el mismo que emplea Qwen3-VL e incorpora embedding temporal de parches, lo que habilita localización de eventos a nivel de segundo y soporte nativo de vídeo. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni si hubo fases de RLHF o DPO.

El paquete de OpenRAL no reentrena el modelo: lo envuelve en un manifiesto rSkill con rol `s2` y lo sirve mediante un sidecar (`tools/qwen_vlm_sidecar.py`) que arranca el modelo en su propio entorno virtual y expone un protocolo ZMQ REQ/REP con msgpack. La variante NF4 se construye con `tools/build_qwen_vlm_nf4_checkpoint.py`, que materializa el modelo upstream en bf16 de forma serializada y guarda los pesos cuantizados junto al procesador, verificando que el checkpoint recarga como 4-bit. La innovación destacable es la atención lineal híbrida, que permite manejar secuencias de vídeo largas con menor coste que un transformer de atención cuadrática completa.

## Capacidades

- Comprensión de escena a partir de imágenes RGB o fotogramas de vídeo más una consulta en lenguaje natural, devolviendo una respuesta de texto libre.
- Razonamiento espacial: posiciones relativas entre objetos, consultas del tipo "dónde está X".
- Localización de eventos a nivel de segundo en vídeo, gracias al embedding temporal de parches.
- Grounding espacial con resultados declarados de RefCOCO en torno a 80,6 de media.
- Soporte multilingüe amplio (201 idiomas según la model card del modelo base).
- Modo de razonamiento ("thinking") activable en el sidecar, según el ejemplo de preview.
- El paquete es embodiment-agnóstico y no emite acciones ni controla articulaciones de `ros2_control`.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Comprensión de escena en manipulación robótica: dado un fotograma de cámara, el modelo responde qué objetos hay sobre la mesa y en qué estado, útil como paso de percepción lenta antes de que una política rápida (S1) decida la acción.
- Verificación de finalización de tareas: consultas como "¿ha terminado la tarea de pick-and-place?" permiten cerrar bucles de control de alto nivel sin sensores adicionales.
- Detección de colisiones inminentes: preguntar si el gripper está despejado de obstáculos antes de ejecutar un movimiento, usando la imagen actual del efector.
- Descripción de relaciones espaciales: generar descripciones de posiciones relativas entre objetos para alimentar planificadores simbólicos o interfaces de usuario.
- Análisis de vídeo de operaciones: con contexto de 256K y soporte nativo de vídeo, procesar clips de una maniobra completa para localizar el instante en que ocurrió un evento.
- Asistencia en teleoperación: ofrecer al operador respuestas en lenguaje natural sobre lo que ve la cámara del robot, reduciendo la carga cognitiva.
- Investigación en robótica con restricciones de VRAM: la variante NF4 (3,3 GB residentes) permite ejecutar percepción y política en una GPU de 8 GB, útil en laboratorios con hardware consumer.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la comparativa de la model card frente a Qwen2.5-VL-7B:

| Benchmark | Qwen3.5-4B (este paquete) | Qwen2.5-VL-7B |
|---|---|---|
| VideoMME (con subtítulos) | 83,5 % | ~72 % |
| MLVU | 82,8 % | ~73 % |
| RefCOCO (media) | ~80,6 | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM en bf16: unos 9,3 GB de pesos, por lo que se recomienda una GPU de al menos 12 GB.
- VRAM en NF4: 2,5 GB declarados como mínimo y unos 3,3 GB medidos en residente, sin pico de carga en bf16.
- Cabe en GPU consumer de 8 GB en la variante NF4; en bf16 requiere 12 GB o más.
- GPUs recomendadas: RTX 4090, A100 o H100 para bf16; RTX 3060/4060 Ti de 8-16 GB o similares para NF4.
- Despliegue: runtime propio de OpenRAL mediante sidecar ZMQ (`tools/qwen_vlm_sidecar.py`) sobre PyTorch; la información no menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 3.000 ms en el manifiesto; en el ejemplo de preview se reportan unos 22 s para una consulta con thinking activado sobre un fotograma de 480×480.
- La variante int4/NF4 requiere OpenRAL Pro; la versión open source solo carga fp32, fp16 y bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vídeo (VideoMME) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (este paquete) | 4B | 256K (ext. 1M) | 83,5 % | Apache-2.0 | Hugging Face; NF4 vía OpenRAL Pro |
| Qwen2.5-VL-7B | 7B | no disponible | ~72 % | Apache-2.0 | Hugging Face |
| Qwen3-VL (encoder compartido) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar de forma directa con Qwen2.5-VL-7B, sobre el que el modelo base declara ventaja en todos los benchmarks de vídeo pese a tener 3B parámetros menos y ocupar bastante menos VRAM.

## Limitaciones y advertencias

- El paquete declara únicamente el idioma inglés, aunque el modelo base soporte 201 idiomas; el rendimiento real en castellano no está documentado.
- Es un componente de percepción: emite texto y nunca controla articulaciones, por lo que no debe usarse como política de control.
- La variante NF4 (int4) requiere OpenRAL Pro; el repositorio abierto solo carga pesos fp32, fp16 y bf16.
- La latencia con thinking activado puede ser alta (unos 22 s en el ejemplo de preview), incompatible con bucles de control rápidos.
- Riesgo de alucinación inherente a los modelos de lenguaje: las respuestas sobre la escena pueden ser plausibles pero incorrectas, y en robótica eso puede derivar en decisiones erróneas.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El modelo base tiene 4B parámetros; para tareas que exijan razonamiento complejo puede quedar por debajo de modelos mayores.
- El repositorio tiene muy poca tracción (67 descargas, 0 likes) y la fecha de actualización es reciente, por lo que la madurez del ecosistema de integración es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-qwen35_4b-any-general-nf4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
