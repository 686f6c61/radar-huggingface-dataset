# pradeeppallikila/gemma4-e2b-libero-4suite-vla

## Resumen

Gemma 4 E2B Libero 4Suite VLA es un adaptador PEFT (LoRA más cabezas de acción) sobre el modelo base `google/gemma-4-E2B-it`, entrenado para control robótico de manipulación en el benchmark LIBERO. Lo desarrolla el usuario `pradeeppallikila` (equipo liderado por `@pradeepppc`) en el marco de la White Circle Halo Competition, usando el framework Halo 1.3.0 con SFT distribuido FSDP2 y GRPO online. El modelo resuelve el problema de convertir un VLM de propósito general, sin ningún preentrenamiento robótico, en un agente visomotor que predice chunks de acciones de 7 grados de libertad a partir de observaciones visuales y propiocepción.

La relevancia técnica está en que un único checkpoint unificado cubre las cuatro suites oficiales de LIBERO (Spatial, Object, Goal y Long), alcanzando un 85,0 % de media en 400 ensayos retenidos, frente al 76,5 % publicado de OpenVLA-7B, con un footprint de adaptador de solo 203 MB. Además, mantiene capacidad de VLM general mediante `disable_adapter()` (90 % en una prueba de QA de 20 prompts) y opera a 21,28 Hz de throughput en una B200 de Modal.

El repositorio ocupa 0,4 GB y contiene únicamente los pesos del adaptador LoRA (rank 32) y las cabezas de acción; requiere descargar el modelo base por separado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Gemma 4) con adaptador LoRA rank-32, MLP de propiocepción, 56 tokens bidireccionales de consulta de acción y cabezas de acción continuas (seis de 256 bins más cabeza binaria de gripper) |
| Parametros totales | No disponible (el adaptador ocupa 203 MB: 185 MB LoRA + 18 MB MLP de propiocepción) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | google/gemma-4-E2B-it |
| Pipeline | robotics |
| Libreria | peft |
| Tamano del repo | 0,4 GB |
| Dataset de entrenamiento | yifengzhu-hf/LIBERO-datasets |
| Acciones | Chunks de H=8 pasos × 7 DoF, decodificación no autorregresiva |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un VLM sin preentrenamiento robótico, y le añade un adaptador LoRA de rango 32 junto con un MLP de propiocepción (18 MB), 56 tokens bidireccionales de consulta de acción y cabezas de salida continuas: seis cabezas de 256 bins para las dimensiones continuas de la acción y una cabeza binaria para el gripper. La predicción se realiza en un único forward pass que emite un chunk de H=8 pasos y 7 DoF, sin decodificación autorregresiva de tokens, lo que explica el throughput de 21,28 Hz.

El entrenamiento se ejecuta con Halo 1.3.0 en dos etapas. La primera es un SFT distribuido con FSDP2 (`lora_r=32`, 5 épocas) sobre splits disjuntos de demostraciones (45 de entrenamiento y 5 de validación por tarea, con normalizador ajustado solo en train). La segunda es un GRPO online intercalado sobre las cuatro suites, con `--eval_holdout_trials=10`: se entrena sobre `init_states[10..49]` y se evalúa sobre `init_states[0..9]`. El cómputo se realizó en Modal (B200:4 y B200) y ablaciones previas en HuggingFace Jobs (H200).

## Capacidades

- Control robótico visomotor: predice chunks de acciones de 7 DoF (incluido gripper) a partir de imágenes y propiocepción.
- Cobertura unificada de cuatro suites LIBERO (Spatial, Object, Goal y Long) con un único checkpoint.
- Robustez ante perturbaciones de objetos no vistas de 1,5 cm en XY (67,5 % en 200 ensayos).
- Predicción no autorregresiva de chunks de acción con decodificación `local_exp` y ensamblado temporal.
- Conservación de capacidades VLM generales mediante `disable_adapter()` (90 % en QA de 20 prompts).
- Capacidad de desactivar el adaptador para recuperar el comportamiento del modelo base sin degradación (0,0 % de degradación reportada).
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni thinking mode en la información disponible.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo ejecuta tareas de alcance y colocación en las suites Spatial y Object con un 91 % y 87 % respectivamente, adecuado para bancos de pruebas de investigación en robótica de manipulación.
- Evaluación comparativa de VLAs: sirve como referencia unificada de cuatro suites para comparar contra OpenVLA-7B u otros modelos con el mismo evaluador oficial (`eval_libero.py`), sin necesidad de checkpoints separados por suite.
- Investigación en RL aplicado a robótica: el pipeline SFT + GRPO online documentado permite reproducir la mejora de +4,0 % de media sobre el SFT y analizar la transferencia entre suites.
- Prototipado de políticas visomotoras con presupuesto reducido: el adaptador de 203 MB sobre un base E2B permite iterar en GPUs de gama alta consumer o en instancias cloud B200/H200 sin reentrenar el VLM completo.
- Tareas de manipulación de horizonte largo: la suite Long (`libero_10`) resuelve 68 % de los ensayos, útil para estudiar planificación visomotora en secuencias extendidas.
- Evaluación de robustez: los ensayos con perturbaciones de 1,5 cm permiten medir la generalización ante variaciones de posición de objetos en entornos simulados.
- Despliegue en infraestructura cloud efímera: el comando `uvx modal run ...::eval_all_4_suites` reparte las cuatro suites en paralelo en B200 con ~41 minutos de reloj de pared.

## Benchmarks y rendimiento

Resultados sobre 400 ensayos retenidos oficiales de LIBERO (un checkpoint unificado):

| Modelo / etapa | Spatial | Object | Goal | Long (libero_10) | Media 4 suites | Total resueltos |
|---|---:|---:|---:|---:|---:|---:|
| Base `google/gemma-4-E2B-it` (zero-shot) | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0 / 80 |
| OpenVLA-7B (publicado, 970K demos) | 84,7 % | 88,4 % | 79,2 % | 53,7 % | 76,5 % | — |
| Etapa 1: Halo 1.3.0 FSDP2 SFT (5 épocas) | 90,0 % | 78,0 % | 90,0 % | 66,0 % | 81,0 % | 324 / 400 |
| Etapa 2: GRPO intercalado 4 suites (este repo) | 91,0 % | 87,0 % | 94,0 % | 68,0 % | 85,0 % | 340 / 400 |

Datos adicionales reportados:

| Metrica | Valor |
|---|---|
| Mejora de GRPO sobre SFT por suite | Spatial +1,0 %, Object +9,0 %, Goal +4,0 %, Long +2,0 % (media +4,0 %) |
| Tareas con ≥ 70 % (min 7/10) | 30/30 en Spatial, Object y Goal |
| Tareas al 100 % (10/10) | 17/40 |
| Tareas Long resueltas | 10/10 (rango 4/10 a 10/10) |
| Perturbaciones XY de 1,5 cm (200 ensayos) | 67,5 % (135/200): Spatial 66,0 %, Object 66,0 %, Goal 86,0 %, Long 52,0 % |
| QA general VLM (20 prompts) | 90,0 % (18/20) con `disable_adapter()`; 10,0 % (2/20) con LoRA activo |
| Throughput puro de forward | 21,28 Hz medio (Spatial 23,94 / Object 22,85 / Goal 22,66 / Long 15,68 Hz en 1× Modal B200) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 203 MB y el repo 0,4 GB, pero requiere cargar el modelo base `google/gemma-4-E2B-it` completo, cuyo tamaño en VRAM no se detalla en la información proporcionada.
- GPU utilizadas en entrenamiento y evaluación: Modal B200:4 (entrenamiento) y B200 individual (evaluación); ablaciones previas en HuggingFace Jobs H200.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: el autor proporciona el evaluador `projects/gemma4_vla/eval_libero.py` y el script `projects/gemma4_vla/modal_vla.py::eval_all_4_suites` para despliegue en Modal; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21,28 Hz de media en B200 (Spatial 23,94 Hz, Object 22,85 Hz, Goal 22,66 Hz, Long 15,68 Hz), con un único forward pass por chunk de H=8 × 7 DoF.
- Evaluación completa de las cuatro suites en paralelo: ~41 minutos de reloj de pared en Modal B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO 4-suite media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Libero 4Suite VLA (este) | No disponible (base E2B + LoRA rank-32, 203 MB adaptador) | No disponible | 85,0 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| OpenVLA-7B | 7B | No disponible | 76,5 % | No disponible en la información | Publicado |
| Base `google/gemma-4-E2B-it` zero-shot | No disponible | No disponible | 0,0 % | No disponible en la información | Hugging Face |

No se dispone de datos de otros VLAs comparables (por ejemplo, Octo, RT-2 o π0) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en el simulador LIBERO; no se documenta transferencia a robots reales ni a entornos fuera de distribución.
- Con el adaptador LoRA activo, la capacidad general de VLM cae al 10 % (2/20) en la prueba de QA; es necesario usar `disable_adapter()` para tareas de lenguaje general.
- El rendimiento cae en la suite Long (68 %) y ante perturbaciones de objetos no vistas (67,5 % global, 52 % en Long), lo que indica sensibilidad a variaciones de posición.
- No se documentan sesgos conocidos, riesgo de alucinación en el dominio robótico ni limitaciones idiomáticas (idiomas no disponibles).
- La licencia Apache 2.0 se declara para el adaptador; deben verificarse las condiciones del modelo base `google/gemma-4-E2B-it` para uso comercial.
- El checkpoint se distribuye solo como adaptador PEFT: es imprescindible descargar el modelo base y las dependencias del framework Halo para reproducir los resultados.
- Los resultados provienen de una competición concreta (White Circle Halo) y de un evaluador propio del autor; la comparación con OpenVLA-7B usa cifras publicadas, no una reevaluación con el mismo pipeline.
- No se especifican requisitos de VRAM ni compatibilidad con herramientas de inferencia estándar (vLLM, TGI), lo que complica el despliegue en producción fuera del entorno Modal documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pradeeppallikila/gemma4-e2b-libero-4suite-vla
- Space interactivo (writeup, heatmap de 40 tareas y vídeos de rollout): https://huggingface.co/spaces/pradeeppallikila/gemma4-e2b-libero-4suite-vla
- Código de entrenamiento y evaluación (fork público): https://github.com/pradeepppc/halo/tree/work
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset LIBERO: https://huggingface.co/datasets/yifengzhu-hf/LIBERO-datasets
- Repositorio LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- Framework White Circle Halo: https://github.com/whitecircle/halo
