# Riasok/vlanext-libero-spatial-frozenvlm-ppo

## Resumen

VLANeXt LIBERO-Spatial PPO es un modelo de visión-lenguaje-acción (VLA) para robótica manipulativa, desarrollado por el usuario Riasok. Se trata de un ajuste fino mediante aprendizaje por refuerzo (PPO) del checkpoint SFT `Riasok/vlanext-libero-spatial-frozenvlm-sft`, entrenado sobre el benchmark LIBERO-Spatial. El modelo parte de un backbone Qwen3-VL-2B que permanece congelado durante el RL; solo se actualizan la cabeza de acción DiT, el proyector de acciones y las meta queries, un total de 612,4 millones de parámetros entrenables.

La relevancia de este checkpoint radica en que demuestra que el RL con PPO sobre un VLM congelado puede mejorar de forma medible la tasa de éxito en tareas de manipulación espacial: pasa de 0,960 de `success_once` en el punto de partida SFT a 0,984 en el checkpoint recomendado (paso 60). El modelo se distribuye en formato PyTorch (`.pt`) con pesos del actor y una cabeza de valor separada para el crítico, bajo licencia Apache 2.0.

La información disponible no especifica la longitud de contexto, los idiomas soportados ni los detalles del dataset de entrenamiento original; los datos se limitan a la configuración de RL y a los resultados de evaluación sobre LIBERO-Spatial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone Qwen3-VL-2B congelado + cabeza de acción DiT + proyector de acciones + meta queries; crítico MLP separado |
| Parametros totales | no disponible (612,4 M entrenables en cabeza y proyector) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); `config.json` heredado del SFT |

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre Qwen3-VL-2B como backbone de visión-lenguaje, que permanece completamente congelado durante el ajuste por refuerzo (verificado tensor a tensor contra el checkpoint SFT). Sobre él se sitúan una cabeza de acción basada en Diffusion Transformer (DiT) que predice chunks de 8 acciones, un proyector de acciones y un conjunto de meta queries. El entrenamiento RL actualiza únicamente estos componentes (612,4 M parámetros). El crítico es un MLP de valor independiente.

El ajuste se realizó con RLinf usando PPO actor-crítico con GAE (γ 0,99, λ 0,95), clipping 0,2 y recompensa y log-probabilidad a nivel de chunk. La exploración emplea ruido Flow-SDE (nivel 0,5) con 5 pasos de denoising y chunk de acción 4. Los rollouts usan 64 entornos × 8 épocas por paso con horizonte 240; la optimización usa lr de actor 5e-6, lr de valor 1e-4, batch global 2048, grad clip 1,0, 100 pasos y semilla 42. El entrenamiento se ejecutó en 4× H100 con FSDP sin sharding.

## Capacidades

- Control robótico de manipulación a partir de observaciones visuales e instrucciones en lenguaje natural (tareas de LIBERO-Spatial).
- Predicción de chunks de acciones (8 acciones por chunk en la cabeza; 4 usadas en evaluación).
- Razonamiento visuoespacial para localizar y manipular objetos en escenas de escritorio.
- Generación de acciones mediante muestreo ODE con 5 pasos de denoising.
- Soporte de inferencia con crítico separado (no necesario para despliegue).
- Capacidades de tool calling, agentes multi-paso, audio o thinking mode: no disponibles en la información proporcionada.

## Casos de uso

- Manipulación robótica en entornos simulados tipo LIBERO: el modelo ejecuta tareas espaciales (apilar, colocar, reorganizar objetos) con una tasa de éxito de 0,984 en `success_once`, adecuado para validar políticas antes de transferir a hardware real.
- Investigación en RL para VLA: sirve como referencia de que el PPO sobre un VLM congelado mejora el SFT, útil para reproducir experimentos con RLinf y comparar variantes de congelación.
- Evaluación comparativa de checkpoints: los ficheros de paso 60 y paso 100 permiten analizar la degradación de `success_at_end` (0,958 frente a 0,832) y estudiar el sobreajuste en RL.
- Generación de datos de demostración: la política entrenada puede generar rollouts exitosos en LIBERO-Spatial para aumentar datasets de imitación.
- Base para ajuste en dominios cercanos: al mantener el backbone congelado, el coste de reentrenar la cabeza para nuevas tareas espaciales es reducido (612,4 M parámetros).
- Despliegue en pipelines de simulación a gran escala: el muestreo ODE con 5 pasos y chunk de 4 permite throughput razonable en evaluación por lotes con 64 entornos en paralelo, como en el entrenamiento.

## Benchmarks y rendimiento

Evaluación retenida en LIBERO-Spatial: 500 episodios (10 tareas × 50 estados iniciales fijos ordenados), muestreo ODE, 5 pasos de denoising, chunk 4, horizonte 240, `ignore_terminations=True`.

| Checkpoint | success_once | success_at_end |
|---|---|---|
| SFT step 1000 | 0,932 | 0,910 |
| SFT step 2000 | 0,948 | 0,866 |
| SFT step 3000 | 0,952 | 0,926 |
| SFT final (5000, inicio RL) | 0,960 | 0,944 |
| PPO step 60 (recomendado) | 0,984 | 0,958 |
| PPO step 100 | 0,966 | 0,832 |

En rollouts de entrenamiento, `success_once` fue 0,959 en el paso 1, con pico en torno a 0,98 en los pasos 41-61 y 0,951 en el paso 100.

## Requisitos de hardware

- Entrenamiento RL: 4× H100 con FSDP sin sharding (configuración reportada por el autor).
- Inferencia: no se detalla VRAM; el repo pesa 22,0 GB, pero el backbone Qwen3-VL-2B congelado más la cabeza de 612,4 M sugiere que la inferencia puede caber en GPUs consumer de gama alta (p. ej. RTX 4090 de 24 GB) en precisión reducida, aunque no hay dato confirmado.
- GPUs recomendadas: H100 o A100 para entrenamiento; consumer de gama alta para evaluación puntual.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato `.pt` requiere carga con PyTorch y el código de RLinf/VLANeXt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO-Spatial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLANeXt LIBERO-Spatial PPO (este) | 612,4 M entrenables + Qwen3-VL-2B congelado | no disponible | 0,984 success_once / 0,958 success_at_end | Apache 2.0 | Hugging Face |
| VLANeXt LIBERO-Spatial SFT (base) | mismo backbone | no disponible | 0,960 / 0,944 | no disponible | Hugging Face |
| Otros VLA de la familia LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El modelo está entrenado específicamente en LIBERO-Spatial; su generalización a otras suites (LIBERO-Object, LIBERO-Goal, LIBERO-Long) o a entornos reales no está documentada.
- El checkpoint de paso 100 muestra un `success_at_end` de 0,832, muy inferior al de paso 60 (0,958), lo que indica degradación tras el pico; debe usarse el paso 60 en producción.
- El backbone Qwen3-VL-2B está congelado: el modelo no adquiere nuevas capacidades lingüísticas o visuales con el RL, solo ajusta la política de acción.
- Riesgo de sobreajuste a los 50 estados iniciales fijos de evaluación; los resultados pueden no reflejar robustez ante variaciones de escena.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-2B puede tener sus propias condiciones que deben verificarse por separado.
- El crítico (`value_head`) no es necesario para inferencia; su omisión debe gestionarse correctamente en el código de carga.
- Formato `.pt` propietario del proyecto: requiere el código de VLANeXt/RLinf, no es directamente compatible con runtimes estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riasok/vlanext-libero-spatial-frozenvlm-ppo
- Modelo base SFT: https://huggingface.co/Riasok/vlanext-libero-spatial-frozenvlm-sft
- Repositorio RLinf: https://github.com/RLinf/RLinf
