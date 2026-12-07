# OpenRAL/rskill-xr1-panda_mobile-robocasa365-nf4

## Resumen

XR-1 RoboCasa365 es un checkpoint de visión-lenguaje-acción (VLA) desarrollado por Xiaomi Robotics, empaquetado y adaptado por OpenRAL como skill de robótica para el simulador RoboCasa365. El modelo base es XR-1 5B, un transformer multimodal de 5.053.149.696 parámetros (5.44B según la model card) que recibe tres flujos RGB (base izquierda, base derecha y muñeca) junto con un historial de estado propioceptivo y emite fragmentos de acciones para el robot PandaMobile en entornos de cocina simulados.

La versión publicada bajo el identificador `rskill-xr1-panda_mobile-robocasa365-nf4` es una variante cuantizada en NF4 (4 bits) del checkpoint original en bf16. OpenRAL actúa como capa de integración: normaliza el contrato de observación (16 dimensiones de cuaternión en OpenRAL frente a 14 dimensiones en ángulo-eje de XR-1), aplica el recorte central de 0.95 y reproduce 16 acciones decodificadas por consulta antes de replanificar.

Es relevante ahora porque representa uno de los primeros empaquetados estandarizados de un modelo VLA de Xiaomi bajo licencia Apache-2.0, con un contrato de observación-acción explícito y una ruta de despliegue reproducible en simulación. No obstante, la reproducción de benchmarks sigue bloqueada porque Xiaomi no fija la revisión exacta de RoboCasa365, y la variante NF4 requiere OpenRAL Pro para cargarse, ya que la versión open source solo admite fp32, fp16 y bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje-acción (VLA); detalles internos no disponibles |
| Parámetros totales | 5.053.149.696 (5.44B según model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NF4 (4 bits) en esta variante; bf16 en el checkpoint upstream |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3.2 GB); variante int4 como pack NF4 pre-cuantizado |
| Pipeline | robotics |
| Embodiment | `panda_mobile` |
| Runtime | PyTorch sidecar |
| Latencia por chunk | 120.000 ms (120 s) |

## Arquitectura y entrenamiento

El modelo subyacente es XR-1 5B de Xiaomi Robotics, un VLA multimodal que procesa tres cámaras RGB temporales (base izquierda, base derecha y muñeca) junto con un historial de estado de 14 dimensiones (efector final, pinza y base en unidades físicas). El adaptador de OpenRAL almacena siete observaciones, muestrea cuatro fotogramas en los desplazamientos `[-6, -4, -2, 0]`, convierte el estado de cuaternión de 16 dimensiones de OpenRAL al orden de 14 dimensiones en ángulo-eje que usa el evaluador de Xiaomi, aplica un recorte central de 0.95 y envía el lote al sidecar aislado de XR-1. La salida es un chunk de acciones de forma `(T, 12)` con delta del efector final, pinza, base y relleno/modo.

El entrenamiento se realizó sobre RoboCasa365, un conjunto de tareas de manipulación de cocina en simulación. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La model card no documenta innovaciones técnicas como decodificación especulativa o atención lineal. La licencia del código y los pesos upstream es Apache-2.0, y la carga requiere `OPENRAL_ALLOW_REMOTE_CODE=1` por el código personalizado de Transformers del checkpoint.

## Capacidades

- Manipulación generalista de cocina: apertura de cajones, cierre de tapas de batidora y otras tareas de RoboCasa365 con el embodiment `panda_mobile`.
- Percepción multimodal con tres flujos RGB (base izquierda, base derecha y muñeca) y estado propioceptivo de 14 dimensiones.
- Generación de chunks de acción de 16 pasos por consulta antes de replanificar, con salida de 12 dimensiones por paso.
- Integración en el simulador RoboCasa365 mediante el runtime de OpenRAL y el sidecar aislado de XR-1.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el bucle de replanificación es de 16 acciones.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades especiales: contrato temporal de tres cámaras, conversión de cuaternión a ángulo-eje y recorte central de 0.95.

## Casos de uso

- Investigación en manipulación de cocina simulada: el modelo permite ejecutar tareas como abrir cajones o cerrar tapas de batidora en RoboCasa365, sirviendo como referencia para comparar políticas VLA en el mismo entorno.
- Evaluación de políticas VLA en robótica de hogar: con tres cámaras y estado propioceptivo, se puede medir la robustez ante variaciones de iluminación y disposición de objetos en escenas de cocina.
- Desarrollo de pipelines de simulación a realidad: el contrato de observación-acción explícito facilita trasladar la política a un robot PandaMobile real una vez validada en simulación.
- Integración en frameworks de agentes robóticos: el chunk de 16 acciones por consulta encaja en bucles de control que replanifican a baja frecuencia (latencia de 120 s por chunk).
- Benchmarking reproducible de VLA: aunque la reproducción completa está bloqueada por la revisión de RoboCasa365, el paquete permite ejecutar comprobaciones de cableado de 20 pasos y validar la integración del sidecar.
- Docencia y prototipado: al ser Apache-2.0 y ejecutarse en PyTorch, sirve para que equipos académicos experimenten con políticas VLA sin entrenar desde cero.
- Pruebas de cuantización: la variante NF4 permite estudiar el impacto de la cuantización de 4 bits en la calidad de las acciones, siempre que se disponga de OpenRAL Pro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se incluye ningún JSON de benchmark hasta que se fije la revisión del entorno upstream y se ejecute el protocolo completo de 50 ensayos. La escena incluida es una comprobación de cableado de 20 pasos, no una reproducción de puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card (`min_vram_gb: null`). Para el checkpoint bf16 de 5.05B parámetros, una estimación orientativa ronda los 10-12 GB solo en pesos, más memoria para activaciones y las tres secuencias RGB; la variante NF4 reduciría los pesos a aproximadamente 2.5-3 GB, aunque no se confirma el requisito total.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar GPU de 16-24 GB para bf16 y de 8-12 GB para NF4, pero no hay confirmación del autor.
- ¿Cabe en GPU consumer? Probablemente sí en tarjetas de 24 GB (RTX 3090/4090) para bf16 y en tarjetas de 8-12 GB para NF4, según estimación por tamaño; no confirmado.
- Opciones de despliegue: runtime PyTorch sidecar de OpenRAL; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: presupuesto de latencia de 120.000 ms por chunk según el manifiesto; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XR-1 RoboCasa365 (este, NF4) | 5.05B | no disponible | RoboCasa365 | Apache-2.0 | Hugging Face, requiere OpenRAL Pro para NF4 |
| XR-1 5B upstream (bf16) | 5.44B | no disponible | RoboCasa365 | Apache-2.0 | Hugging Face (`XiaomiRobotics/Xiaomi-Robotics-1-RoboCasa365`) |
| Otras políticas VLA para RoboCasa365 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Reproducción de benchmarks bloqueada: Xiaomi no fija la revisión exacta de RoboCasa365, por lo que no se pueden replicar las puntuaciones oficiales.
- La variante NF4 requiere OpenRAL Pro; la versión open source de OpenRAL solo carga fp32, fp16 y bf16 (ADR-0123).
- La carga exige `OPENRAL_ALLOW_REMOTE_CODE=1` por el código personalizado de Transformers, lo que implica ejecutar código no auditado.
- Solo soporta inglés (`en`) y el embodiment `panda_mobile` en escenas RoboCasa365.
- Latencia de 120 s por chunk de 16 acciones, adecuada para simulación pero limitante para control en tiempo real.
- No hay información sobre sesgos, riesgo de alucinación en la generación de acciones ni sobre el comportamiento fuera de distribución.
- Licencia Apache-2.0 permite uso comercial (`is_commercial_use_allowed: yes`), pero la dependencia de OpenRAL Pro para NF4 puede condicionar el despliegue en producción.
- El modelo está marcado con `inference: false` en los metadatos de Hugging Face, lo que sugiere que no está pensado para inferencia directa sin el runtime de OpenRAL.

## Enlaces

- [Hugging Face: OpenRAL/rskill-xr1-panda_mobile-robocasa365-nf4](https://huggingface.co/OpenRAL/rskill-xr1-panda_mobile-robocasa365-nf4)
- [Modelo base: XiaomiRobotics/Xiaomi-Robotics-1-RoboCasa365](https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-1-RoboCasa365)
- [Paper XR-1 (arXiv:2607.15330)](https://arxiv.org/abs/2607.15330)
- [Vídeo de rollout exitoso OpenDrawer](https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/robocasa365-open-drawer_xr1-nf4_success/full.mp4)
- [Vídeo de rollout fallido CloseBlenderLid](https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/robocasa365-close-blender_xr1-nf4_fail/full.mp4)
- [Escena de simulación `scenes/sim/xr1_robocasa365_close_blender_lid.yaml`](../../scenes/sim/xr1_robocasa365_close_blender_lid.yaml)
- [Documentación de compatibilidad VLA](../../docs/reference/vla_compatibility.md)
