# neoneo2345/gemma4-e2b-robot-omni-v6-mlx4bit

## Resumen

Gemma4-E2B-Robot-Omni-V6 (MLX 4-bit) es un ajuste fino del modelo base `mlx-community/gemma-4-e2b-it-4bit` (derivado de `google/gemma-4-e2b-it`) creado por el usuario neoneo2345. El modelo se presenta como un "cerebro" de control de movimiento en espacio de tareas de 10 grados de libertad (10-DoF) para robots encarnados (embodied AI), operable tanto en terreno terrestre como en cubiertas de barco con balanceo dinámico.

El ajuste se realizó sobre un conjunto de datos sintético de 8.000 ejemplos que combina condiciones terrestres (pendientes, agua, baja fricción, terreno irregular, carga) y marítimas (estados de mar Douglas 0-5, cubiertas inclinadas, suelos resbaladizos). El resultado se fusionó en un único paquete de 2,5 GB sin adaptadores LoRA, con una huella de pico de 2,75 GB, orientado a despliegue 100 % offline en hardware de Apple (MLX) y otros dispositivos de borde (edge AI).

Su relevancia radica en la propuesta de arquitectura de tres capas: este modelo actúa como planificador de movimiento a ~1 Hz que emite JSON estructurado con 10 campos, que después pasan por un sistema de guardrails determinista ("Neo Agent") y un controlador de cuerpo completo a 500 Hz (IK/WBC/Unitree SDK2). La salida es estrictamente JSON con un esquema validado (90/90 casos válidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), cuantizado a 4 bits para MLX |
| Parametros totales | No disponible (el autor no declara el número exacto; repo de 2,6 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | zh, en |
| Licencia | Gemma (términos de Google) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e2b-it` en su variante ya cuantizada y adaptada a MLX (4 bits) publicada por `mlx-community`. Sobre esa base se realizó un fine-tuning de dominio utilizando un dataset combinado de 8.000事例 (land all-terrain + dynamic rolling deck) y posteriormente se fusionaron los pesos (fuse), de modo que el resultado es un único modelo standalone sin LoRA ejecutable directamente con `mlx_lm`.

La innovación principal es el protocolo de entrada/salida: dos esquemas diferenciados (modo terrestre y modo marítimo) seleccionables mediante system prompt, cada uno con 10 campos numéricos de salida en JSON. Para el modo terrestre: `torso_yaw_deg`, `foot_yaw_deg`, `torso_pitch_deg`, `arm_swing_L_deg`, `arm_swing_R_deg`, `step_len_cm`, `toe_pitch_deg`, `finger_grip_pct`, `com_drop_cm`, `knee_lift_cm`. Para el modo marítimo: `torso_roll_comp_deg`, `torso_pitch_comp_deg`, `stance_width_cm`, `com_drop_cm`, `step_len_cm`, `knee_lift_cm`, `arm_roll_L_deg`, `arm_roll_R_deg`, `ankle_roll_deg`, `safety_mode` (0/1/2).

No se mencionan técnicas de RLHF/DPO adicionales ni detalles de composición del dataset más allá del número total de ejemplos y los rangos de condiciones físicas cubiertas.

## Capacidades

- Generación de comandos JSON estructurados para control de robots en espacio de tareas (10-DoF).
- Modo de control terrestre: cobertura de pendientes de -15° a +18°, vadeo de agua (10-25 cm), fricción baja (μ=0,25), terreno irregular (rugosidad 0,4-1,0), carga de 0-3 kg y sensores con ruido decimal continuo.
- Modo marítimo: estados de mar Douglas 0-5 (balanceo ±22°, cabeceo ±8°, velocidad angular de balanceo), suelos resbaladizos (μ=0,22), umbrales de puerta estanca de 20 cm y modo de seguridad anti-caída al mar (`safety_mode`).
- Salida JSON con esquema validado (100 % de validez en los 90 casos de prueba del autor).
- Soporte conversacional multi-turno (pipeline `text-generation`).
- Capacidad multilingüe limitada a chino e inglés (según la model card).
- No se documenta soporte explícito de tool calling, function calling ni de visión/audio.

## Casos de uso

- Control de locomoción de robots humanoides en terreno terrestre: el modelo recibe el estado del terreno y las consignas de velocidad/yaw y emite los 10 campos de control para un controlador de cuerpo completo a 500 Hz; es adecuado porque su salida es JSON estricto y con límites articulares definidos por el propio schema.
- Robótica marítima en cubiertas de barco: en estados de mar hasta Douglas 5 el modelo emite compensaciones activas de balanceo/cabeceo y `safety_mode`; encaja en entornos donde el controlador clásico se degrada por la plataforma móvil.
- Agente de borde 100 % offline con MLX: el paquete de 2,5 GB y pico de 2,75 GB cabe en Apple Silicon (probado en M5 Pro a 116,4 tok/s), lo que permite desplegar sin conexión en robots o embarcaciones.
- Integración con地狱/guardrails deterministas: el modelo se diseña como capa intermedia alimentada por un sistema de reglas ("Neo Agent") que valida límites de velocidad, timeout de 2 s y redlines de seguridad antes de pasar al controlador de bajo nivel.
- Simulación y entrenamiento en MuJoCo 4.2.0: el modelo puede usarse como política de alto nivel dentro de un bucle de simulación física para validar trayectorias antes de desplegar en hardware.
- Investigación en embodied AI y comparación de ajustes: ofrece un caso reproducible de fine-tuning vertical (control robótico) con evaluación de "alignment tax" frente a benchmarks generales (ARC, GSM8K), útil para estudiar el equilibrio entre especialización y retención de capacidades.

## Benchmarks y rendimiento

Según los datos reportados por el autor en la model card (plataforma Apple M5 Pro, 48 GB de memoria unificada, `mlx_lm`, MuJoCo 4.2.0):

| Benchmark | Gemma 4 E2B (4-bit) base | Omni-V6 standalone | Diferencia |
|---|---|---|---|
| Tasa de no caída terrestre (40 casos no vistos) | 14/40 (35,0 %) | 40/40 (100,0 %) | +65,0 % |
| MAE terrestre (40 casos) | 13,31 | 1,08 (RMSE 2,84, R² 0,9574) | precisión 12,3× |
| Tasa de no vuelco marítimo 0-5 (30 casos) | 2/30 (6,7 %) | 25/30 (83,3 %); 30/30 con redline Neo | +76,6 % a +93,3 % |
| MAE marítimo (30 casos) | 11,87 | 1,45 (RMSE 2,96, R² 0,9420) | precisión 8,2× |
| MuJoCo 12 escenarios terrestres | 9/12 caídas (RMS 68,82°) | 0/12 caídas (RMS 1,56°, máx. 5,15°) | 100 % supervivencia |
| MuJoCo 8 escenarios marítimos (incl. ola de 22°) | 2/8 vuelcos (179,7°) | 0/8 vuelcos (RMS 1,78°, máx. 5,48°) | 100 % supervivencia |
| MuJoCo 20 escenarios totales | 9/20 (45,0 %) | 20/20 (100,0 %) | +55,0 % |
| AI2 ARC-Easy (200 ejemplos) | 83,5 % (167/200) | 79,5 % (159/200) | -4,0 % (95,2 % retención) |
| AI2 ARC-Challenge (200 ejemplos) | 68,5 % (137/200) | 65,0 % (130/200) | -3,5 % (94,9 % retención) |
| GSM8K CoT (100 ejemplos) | 78,0 % (78/100) | 73,0 % (73/100) | -5,0 % (93,6 % retención) |

Rendimiento en inferencia (Apple M5 Pro): 2,5 GB de tamaño en disco, 2,75 GB de pico de memoria, carga en frío 1,12 s, throughput de decodificación 116,4 tok/s, latencia de control P50/P95/P99 de 1.109,4/1.150,4/1.172,1 ms (frecuencia de bucle 0,90 Hz), validez de JSON 90/90.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 2,75 GB según el autor (modelo de 2,5 GB en 4 bits).
- GPU recomendadas: Apple Silicon con soporte MLX; los datos de rendimiento se midieron en Apple M5 Pro con 48 GB de memoria unificada.
- Compatibilidad con GPU de consumo: cabe en Apple Silicon (M1 o superior, con al menos ~4 GB de memoria libre). No se indica compatibilidad con CUDA/RTX 4090 ni con GPU NVIDIA, ya que los pesos están en formato MLX.
- Opciones de despliegue: `mlx_lm.server` (servidor compatible con API OpenAI), `mlx_lm` en Python, `mlx_lm.load` para uso offline. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 116,4 tok/s de decodificación; latencia de ciclo de control ~1,1 s (P50 1.109 ms, P99 1.172 ms); carga en frío 1,12 s en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma4-E2B-Robot-Omni-V6 (MLX 4-bit) | no disponible (2,5 GB en 4 bits) | no disponible | Control robótico 10-DoF terrestre y marítimo | Gemma | MLX safetensors |
| Gemma 4 E2B IT 4-bit (mlx-community) | no disponible | no disponible | Modelo general de texto (base) | Gemma | MLX safetensors |
| google/gemma-4-e2b-it | no disponible | no disponible | Modelo general multimodal/texto | Gemma | safetensors |

No se dispone de datos comparativos de otros fine-tunings específicos de control robótico de tamaño equivalente; el autor compara únicamente frente al modelo base de la misma arquitectura.

## Limitaciones y advertencias

- Especialización muy estrecha: la salida está restringida a un JSON de 10 campos numéricos con un schema fijo; fuera de ese protocolo el comportamiento puede degradarse.
- Recaída de capacidades generales (alignment tax): ARC-Easy -4,0 %, ARC-Challenge -3,5 %, GSM8K -5,0 % frente al base 4-bit.
- Multilingüismo limitado a chino e inglés; no se documenta soporte de castellano.
- Riesgo de alucinación en valores numéricos fuera de rango si el prompt no respeta el schema o si el input difiere de las distribuciones del dataset de entrenamiento (condiciones físicas extremas no cubiertas).
- Sin guardrails propios: el fabricante explícitamente recomienda validación con un sistema determinista ("Neo Agent") que imponga límites de velocidad, timeout de 2 s y redlines anti-caída al mar; el modelo no los garantiza por sí mismo.
- Licencia Gemma: restricciones específicas de Google para uso comercial y de redistribución; revisar los términos antes de producción.
- Formato MLX: no es directamente portable a CUDA/NVIDIA ni a stacks estándar tipo GGUF/vLLM/llama.cpp sin conversión adicional.
- El repositorio no tiene descargas ni "likes" (0/0) en el momento de la consulta y está recién creado (2027-01-01); la madurez y validación comunitaria son muy bajas.
- Los benchmarks reportados son auto-informados por el autor sobre datasets propios ("自建 MuJoCo"); no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neoneo2345/gemma4-e2b-robot-omni-v6-mlx4bit
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Modelo original de Google: google/gemma-4-e2b-it (referencia mencionada en la model card, sin URL directa en el extracto)
- No se han incluido papers, blogs ni repositorios adicionales en la información disponible.
