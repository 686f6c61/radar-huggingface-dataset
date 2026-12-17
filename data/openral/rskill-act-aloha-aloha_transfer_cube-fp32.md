# OpenRAL/rskill-act-aloha-aloha_transfer_cube-fp32

## Resumen

`rskill-act-aloha-aloha_transfer_cube-fp32` es un paquete de política robótica publicado por OpenRAL que envuelve el modelo ACT (Action Chunking Transformer) original de LeRobot, entrenado para la tarea de transferencia de cubo bimanual con robots ALOHA. ACT es un transformer encoder-decoder de aproximadamente 52 millones de parámetros que predice secuencias de acciones (chunks de longitud 100) a partir de una única cámara RGB cenital y del estado de las articulaciones, y que se utiliza en el simulador MuJoCo `gym-aloha` con dos brazos de 7 grados de libertad cada uno.

El paquete no redistribuye los pesos: actúa como manifiesto `rskill.yaml` que añade comprobación de capacidades, exposición de licencia, presupuestos de latencia e integración con el registro local de OpenRAL, apuntando al checkpoint upstream `lerobot/act_aloha_sim_transfer_cube_human`. Su relevancia radica en que estandariza el consumo de políticas VLA (vision-language-action) dentro del ecosistema OpenRAL, permitiendo reproducir benchmarks y ejecutar la política en simulación con un contrato de latencia declarado (25 ms por chunk en caliente).

El modelo se distribuye en fp32 para PyTorch, con soporte declarado para el embodiment ALOHA bimanual (Trossen) en simulación, y licencia MIT que permite uso comercial. Es una pieza de infraestructura más que un modelo fundacional: sirve como referencia reproducible para pipelines de manipulación bimanual de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ACT, Action Chunking Transformer) |
| Parametros totales | ~52 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada es observación + chunk de 100 acciones) |
| Tipos de cuantizacion | fp32 (bf16 autocast soportado en runtime, ~12 ms en RTX 4070 Laptop) |
| Idiomas soportados | en (etiqueta de idioma del paquete; no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, con buffers de normalización mean/std embebidos) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para manipulación bimanual de grano fino con hardware de bajo coste (Zhao et al., 2023, arXiv:2304.13705). El encoder procesa la observación visual (una única cámara RGB cenital de 640×480 en `float32`) junto con el estado de las articulaciones, y el decoder genera un chunk de 100 acciones de forma autorregresiva con conditioning sobre las observaciones. La predicción por chunks mitiga el error de compounding típico de políticas que predicen acción a acción.

El checkpoint está ajustado (fine-tuned) sobre el conjunto de demostraciones de transferencia de cubo bimanual de ALOHA en simulación (`gym-aloha`). No se dispone en la información proporcionada de detalles sobre número de tokens, composición del dataset, ni si hubo RLHF o DPO (no aplica en el sentido habitual para políticas robóticas). Una innovación operativa destacable del paquete es la gestión de los buffers de normalización mean/std: el checkpoint upstream es anterior a la migración de LeRobot a `PolicyProcessorPipeline`, por lo que dichos buffers viven dentro de `model.safetensors`, el `ACTPolicy` moderno los descarta al cargar y el adaptador de OpenRAL los reaplica (ver `tests/sim/test_aloha_bimanual_act_aloha.py`).

## Capacidades

- Generación de acciones robóticas bimanuales en chunks de longitud 100 para el embodiment ALOHA (2 × 7-DoF con pinzas paralelas).
- Manipulación de grano fino: transferencia de cubo entre brazos en simulación MuJoCo (`gym-aloha`).
- Procesamiento de una única entrada visual RGB cenital (640×480, `float32`); no usa vista de muñeca ni tercera persona.
- Ejecución en runtime PyTorch con presupuesto de latencia declarado de 25 ms por chunk en caliente.
- Integración con el registro local de OpenRAL mediante manifiesto `rskill.yaml` (comprobación de capacidades, licencia y latencia).
- No dispone de tool calling, function calling, razonamiento multi-paso textual ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas bimanuales en simulación: el paquete permite lanzar el protocolo completo de 50 episodios (`openral benchmark run --suite aloha --rskill act-aloha`) contra `gym-aloha` con dinámica de contacto real, sirviendo como línea base para comparar políticas VLA nuevas.
- Integración en pipelines de investigación VLA: al exponer un manifiesto estandarizado (`openral_core.RSkillManifest`) con `embodiment_tags`, `runtime`, `quantization.dtype` y `latency_budget`, se puede enchufar en matrices VLA × Robot × Sim (`docs/reference/vla_compatibility.md`) sin reescribir adaptadores.
- Prototipado de transferencia de cubo bimanual antes de probar en hardware: el modelo está ajustado al conjunto de demostraciones humanas de transferencia de cubo, por lo que es adecuado para validar la lógica de agarre y traspaso entre brazos en simulación antes de portar a un ALOHA físico.
- Benchmark de latencia en hardware de consumo: con un presupuesto de 25 ms por chunk en fp32 y ~12 ms con bf16 autocast en una RTX 4070 Laptop, sirve para medir el coste real de inferencia de ACT en GPUs de portátil y calibrar si un despliegue en robot cumple los requisitos de control.
- Generación de vídeos de referencia para documentación y demos: el paquete incluye clips de éxito y fallo (`aloha-cube_success.mp4`, `aloha-cube_fail.mp4`) que pueden usarse como material de validación cualitativa en artículos y demos del ecosistema OpenRAL.
- Base para fine-tuning en tareas bimanuales análogas: al ser un ACT de ~52 M parámetros con licencia MIT y pesos safetensors accesibles vía `hf://lerobot/act_aloha_sim_transfer_cube_human`, se puede partir de él para ajustar sobre nuevos conjuntos de demostraciones de manipulación bimanual.
- Test de regresión de normalización en pipelines LeRobot: el caso documentado de buffers mean/std que el `ACTPolicy` moderno descarta y el adaptador reaplica lo convierte en un caso de prueba útil para validar migraciones a `PolicyProcessorPipeline`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona el benchmark ALOHA bimanual cube-transfer (`gym-aloha`) y un protocolo de 50 episodios (`eval/aloha_transfer_cube.json`), pero no incluye cifras de tasa de éxito ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (`min_vram_gb: null` en el manifiesto). Con ~52 M parámetros en fp32, el peso de los parámetros ronda los 208 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican modelos concretos; la model card cita una RTX 4070 Laptop como referencia de latencia (~12 ms por chunk con bf16 autocast, 25 ms en caliente en fp32).
- Cabe en GPU consumer: sí, por tamaño de parámetros; no hay requisito de VRAM declarado.
- Opciones de despliegue: runtime PyTorch vía LeRobot `ACTPolicy` y el adaptador de OpenRAL; el paquete se ejecuta en el simulador `gym-aloha` (MuJoCo) mediante `openral benchmark scene` o `openral benchmark run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput estimados: 25 ms por chunk en caliente (fp32) y ~12 ms con bf16 autocast en RTX 4070 Laptop, según el manifiesto.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia contextual, el propio paquete apunta al checkpoint upstream `lerobot/act_aloha_sim_transfer_cube_human`, que es el mismo modelo sin el envoltorio de manifiesto de OpenRAL; no se dispone de cifras de rendimiento de alternativas como Diffusion Policy o VQ-BeT en esta información.

## Limitaciones y advertencias

- El paquete no copia los pesos: depende de `hf://lerobot/act_aloha_sim_transfer_cube_human`; si el repositorio upstream cambia o desaparece, el paquete deja de ser reproducible.
- Solo soporta el embodiment ALOHA bimanual (Trossen) en simulación `gym-aloha`; no hay evidencia en la información proporcionada de transferencia a hardware físico.
- Requiere una única cámara RGB cenital de 640×480 en `float32`; no usa vista de muñeca ni tercera persona, lo que limita la percepción a esa configuración.
- Dependencia crítica de los buffers de normalización mean/std: el `ACTPolicy` moderno de LeRobot los descarta al cargar y el adaptador de OpenRAL los reaplica; un uso fuera del adaptador puede producir acciones mal escaladas.
- Riesgo de alucinación en el sentido habitual no aplica (no es un modelo de lenguaje), pero sí existe riesgo de fallo de manipulación: la model card incluye explícitamente un clip de caso de fallo (`aloha-cube_fail.mp4`).
- Licencia MIT en los pesos upstream y Apache-2.0 en los archivos de envoltorio de OpenRAL; el manifiesto declara `is_commercial_use_allowed: true`, pero conviene verificar la compatibilidad de ambas licencias en despliegues comerciales.
- No se han publicado métricas de tasa de éxito ni de robustez en la información disponible, por lo que no se puede evaluar su rendimiento cuantitativo frente a alternativas.
- El paquete declara `inference: false` en los metadatos de Hugging Face, aunque el manifiesto describe un runtime PyTorch operativo vía OpenRAL; hay que usar la ruta de ejecución de OpenRAL, no la inferencia estándar de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-act-aloha-aloha_transfer_cube-fp32
- Checkpoint upstream: https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human
- Paper: https://arxiv.org/abs/2304.13705
- Repositorio OpenRAL: https://github.com/OpenRAL/openral
- Vídeo de éxito: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/aloha-cube_act_success/full.mp4
- Vídeo de fallo: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/aloha-cube_act_fail/full.mp4
- Catálogo de rSkills: https://openral.com/rskills
