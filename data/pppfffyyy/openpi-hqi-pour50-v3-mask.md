# PPPFFFYYY/openpi-hqi-pour50-v3-mask

## Resumen

`openpi-hqi-pour50-v3-mask` es un checkpoint de política visomotora (VLA) derivado de π0.5 (OpenPI), desarrollado por el usuario PPPFFFYYY, para la tarea robótica de vertido de zumo de naranja con dos brazos en espacio articular. El modelo se ha entrenado sobre `hqi_pour50`, un conjunto de 50 episodios de demostraciones bimanuales, durante 20 000 pasos, y se distribuye como pesos de despliegue (~6,0 GB) junto con parches incrementales de código sobre el repositorio `openpi_hqi_pour`.

La aportación principal de esta versión (V3) es la inyección de máscaras de segmentación (DINO+SAM) en tres puntos de la red: en la entrada del codificador visual SigLIP (Alpha-SigLIP), en la salida mediante Area-Pool FiLM y directamente en el experto de acciones mediante adaRMS. Todas las modificaciones son incrementales y compatibles hacia atrás con los checkpoints `pi05_hqi_pour50`, `pi05_hqi_pour50_mask` y `pi05_hqi_pour50_controlvla`.

El interés práctico reside en que el autor reporta una mejora de 4–8× en la sensibilidad del modelo a perturbaciones de máscara (probes contrafactuales `swap`, `shift` y `zero`) respecto a la versión V2, lo que indica que la política aprende a depender de la identidad y posición de los objetos segmentados en lugar de atajos de color RGB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π0.5 (OpenPI): codificador visual SigLIP + modelo de lenguaje PaliGemma + experto de acciones con adaRMS |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos de checkpoint en formato nativo JAX/Orbax; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (modelo centrado en instrucciones en inglés: "pour the orange juice from the pitcher into the glass cup") |
| Licencia | no disponible |
| Formato de pesos | Checkpoint JAX/Orbax (~6,0 GB) con `_CHECKPOINT_METADATA`, `assets/hqi_pour50/norm_stats.json` y directorio `params/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de OpenPI: un codificador visual SigLIP procesa las imágenes de cámara (excluyendo las cámaras de muñeca para la inyección de máscara), un modelo PaliGemma actúa como backbone de lenguaje y un experto de acciones de 18 capas recibe condicionamiento mediante adaRMS. Sobre esta base, la versión V3 añade tres mecanismos de inyección de máscara, todos en `float32` y con inicialización a cero: (1) un `mask_prompt_stem` con convolución 14×14 de stride 14 que inyecta la máscara (canal R + canal de fondo) directamente en la entrada de SigLIP, antes de añadir los embeddings posicionales; (2) un `mask_prompt_film` que aplica modulación FiLM con pooling de área 14×14 exacto sobre la salida de SigLIP; y (3) un `mask_prompt_adarms` que extrae codificaciones posicionales sinusoidales de coordenadas subpíxel `(cx, cy)` de cada slot, junto con área y validez, y las inyecta mediante un MLP de 2 capas en el condicionamiento adaRMS del experto de acciones. Las cámaras de muñeca quedan aisladas al 100 % de la inyección de máscara, y las máscaras ausentes o todo-cero devuelven estrictamente 0, con degradación suave a RGB puro.

El entrenamiento se realizó con 2 GPU A100-80GB, batch size 48, 20 000 pasos y una duración de 12 h 46 min. Se emplean aumentos no redundantes en GPU durante el entrenamiento: un 20 % de muestras con RGB cenital neutralizado (`0.0`) manteniendo la máscara, un 25 % con ruido uniforme mezclado (`alpha ~ U(0.10, 0.55)`), un 45 % de copy-paste de distractores no solapados con `mask=0`, un 65 % de aleatorización HSV por slot con preservación de textura, un 30 % de HSV ligero en fondo, jitter de tono de muñeca de 0.15, un 15 % de dropout de detección por slot y un 15 % de pérdida de cámaras de muñeca. El optimizador usa multiplicadores de learning rate por ruta: 20× para `mask_prompt` y 0.3× para `PaliGemma/img`, sin estado adicional (compatible con FSDP y Orbax). Se monitorizan `mask_grad_norm`, `mask_param_norm` y `mask_adarms_norm`, y cada 2000 pasos se ejecuta un probe contrafactual con ruido fijo.

## Capacidades

- Control robótico bimanual en espacio articular para la tarea de vertido de líquido (`pour the orange juice from the pitcher into the glass cup`).
- Política visomotora condicionada por instrucción textual en inglés y por observaciones RGB de varias cámaras (cenital y de muñeca).
- Inyección de máscaras de segmentación por objeto (slots `("pitcher", "cup")`) generadas externamente con DINO+SAM.
- Sensibilidad aprendida a identidad y posición de objetos segmentados: los probes contrafactuales reportan `swap = 0.25×–0.34×`, `shift = 0.24×–0.26×` y `zero = 0.13×–0.27×` (frente a `0.04×–0.09×` en V2).
- Compatibilidad hacia atrás con los checkpoints `pi05_hqi_pour50`, `pi05_hqi_pour50_mask` y `pi05_hqi_pour50_controlvla` (11 tests unitarios en CPU JAX).
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso ni visión generalista fuera del bucle de control robótico.

## Casos de uso

- Despliegue en robot real para la tarea de vertido: el modelo genera acciones articulares bimanuales a partir de RGB y máscaras DINO+SAM, integrándose en el bucle `RealRobot` sin modificar las interfaces de hardware existentes.
- Evaluación de generalización con distractores: el autor recomienda probar con vasos o jarras de distinto color y material, objetos similares adicionales en la mesa y cambios de iluminación, escenario donde la inyección de máscara V3 debería diferenciarse de los baselines.
- Reentrenamiento para nuevas tareas: copiando la configuración `pi05_hqi_pour50_v3_mask` en `src/openpi/training/config.py` y cambiando `repo_id`, `mask_root`, `mask_object_names` y `num_mask_slots`, se puede reutilizar la arquitectura con datos nuevos.
- Validación offline antes de hardware: el script `rollout_hqi_pour.py` con `--robot replay` permite verificar carga de pesos, IoU de máscara = 1.0 y MAE del brazo derecho sobre episodios grabados.
- Investigación en condicionamiento por máscara en políticas visomotoras: los probes contrafactuales cada 2000 pasos y las métricas `mask_grad_norm` / `mask_param_norm` / `mask_adarms_norm` permiten estudiar cuánto depende la política de la segmentación frente a RGB.
- Integración en pipelines de entrenamiento OpenPI: los parches son incrementales y compatibles con FSDP y Orbax, lo que permite reutilizar el código en configuraciones `pour25` y `pour100` ya incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento reportados por el autor son métricas de entrenamiento y de probes internos:

| Metrica | Valor |
|---|---|
| `train_loss` (inicio → fin) | 0.2845 → 0.0192 |
| `clean_loss` (tres vistas limpias) | 0.0148–0.0165 |
| Probe `swap` (V3) | 0.25×–0.34× |
| Probe `shift` (V3) | 0.24×–0.26× |
| Probe `zero` (V3) | 0.13×–0.27× |
| Probe `swap`/`shift`/`zero` (V2, referencia) | 0.04×–0.09× |
| Entrenamiento | 20 000 pasos, 2× A100-80GB, bs=48, 12 h 46 min |

## Requisitos de hardware

- Entrenamiento reportado: 2 GPU NVIDIA A100-80GB, batch size 48, 20 000 pasos en 12 h 46 min.
- Inferencia: el tamaño del checkpoint es de ~6,0 GB; el autor no publica requisitos de VRAM para inferencia ni latencias o throughput medidos.
- Opciones de despliegue: el flujo documentado es JAX/OpenPI con el script `rollout_hqi_pour.py` sobre `RealRobot` o `replay`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM de texto estándar sino una política VLA).
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Carga de pesos: se recomienda ejecutar primero el modo `--robot replay` y después `--robot real --start-pose dataset`; el entorno usa `.venv` con `transformers@b6fb4ec` y `HF_HUB_OFFLINE=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openpi-hqi-pour50-v3-mask` | no disponible | no disponible | probe swap 0.25×–0.34×, shift 0.24×–0.26×, zero 0.13×–0.27× | no disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_hqi_pour50` (baseline sin máscara) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |
| `pi05_hqi_pour50_mask` (versión V2) | no disponible | no disponible | probe 0.04×–0.09× | no disponible | referenciado en la model card |
| `pi05_hqi_pour50_controlvla` | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |

No se proporcionan datos de parámetros, contexto ni licencia de los modelos comparados; la única comparación cuantitativa disponible es la de los probes internos frente a V2.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido sin consultar al autor.
- El modelo está entrenado específicamente sobre 50 episodios de una única tarea (vertido de zumo con dos brazos); no se ha validado su generalización fuera de esa distribución salvo la recomendación del autor de realizar pruebas de generalización.
- El rendimiento en el mundo real no está publicado: los únicos números son pérdidas de entrenamiento y probes internos, no tasas de éxito en robot.
- Requiere un pipeline externo de DINO+SAM para generar las máscaras; los parámetros, umbrales (0.2), orden de slots y `size_slots` deben coincidir exactamente con los del entrenamiento.
- La instrucción textual está fijada en inglés y el modelo no se ha evaluado en otros idiomas.
- Riesgo de sobreajuste a las condiciones de la escena de entrenamiento (colores, iluminación, posiciones); el autor recomienda explícitamente pruebas con distractores y cambios de color o material.
- No se publican cuantizaciones ni formatos alternativos, por lo que el despliegue en hardware distinto de GPU NVIDIA con JAX no está documentado.
- El repo tiene 0 descargas y 0 likes, y no hay información sobre validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PPPFFFYYY/openpi-hqi-pour50-v3-mask
- Repositorio OpenPI (referenciado en la model card, sin URL explícita): `openpi` / `openpi_hqi_pour`
- Script de despliegue referenciado: `rollout_hqi_pour.py` (no incluido en el repo)
- Configuración de entrenamiento referenciada: `src/openpi/training/config.py` y `train_hqi_pour.sh`
