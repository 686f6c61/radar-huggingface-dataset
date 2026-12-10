# PHANES-AI/TouchWAM-DexJoCo-VA

## Resumen

TouchWAM DexJoCo VA es un checkpoint de tipo world-action model (WAM) desarrollado por PHANES-AI, especializado en manipulacion dexteromanual bimanual en simulacion. Se trata de un ajuste fino (post-training) del modelo fundacional TouchWAM-Pretrain sobre el conjunto de tareas del benchmark DexJoCo, con el objetivo de generar trayectorias de accion de efector final (end-effector) a partir de observaciones visuales y senales tactiles. El modelo combina un backbone de difusion de video (Wan2.2-TI2V-5B) con un Action DiT de 1024 dimensiones y una arquitectura de flujo tactil de 6 capas, todo ello integrado en un espacio unificado de accion/propiocepcion de 80 dimensiones.

El modelo resuelve el problema de la generacion de acciones motoras finas en entornos simulados con realimentacion tactil, un area donde los modelos puramente visuales suelen fallar en tareas que requieren precision de contacto (ensamblaje, pinza, etc.). Con 12.461 millones de parametros totales y un checkpoint de 23,26 GiB en safetensors, esta pensado para investigacion y evaluacion en el benchmark DexJoCo, no para despliegue directo en robot real sin adaptacion.

Es relevante ahora porque representa un paso hacia la unificacion de modalidades (video, tacto, accion) en un unico modelo generativo, una tendencia creciente en robotica de manipulacion. Su licencia Apache 2.0 facilita la reutilizacion en investigacion y desarrollo comercial con las debidas validaciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-system regional TouchWAM (Wan2.2-TI2V-5B video DiT + Action DiT 1024-d + flujo tactil de 6 capas, espacio unificado 80-D) |
| Parametros totales | 12.461.175.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bundle touchwam-checkpoint-dir-v1) |

## Arquitectura y entrenamiento

La arquitectura es un sistema dual que combina un modelo de difusion de video (Wan2.2-TI2V-5B) como backbone visual, un Action DiT de 1024 dimensiones para la generacion de acciones y un modulo de flujo tactil de 6 capas. Todo opera en un espacio unificado de accion y propiocepcion de 80 dimensiones, donde las acciones brutas de 50 dimensiones se mapean mediante normalizacion cuantilica por pasos. El contrato de accion es de tipo end-effector relativo con horizonte de 32 pasos.

El entrenamiento parte del modelo fundacional TouchWAM-Pretrain y se ajusta sobre demostraciones de simulacion de la fase 2 de DexJoCo, cubriendo 11 tareas de manipulacion dexteromanual (ensamblaje bimanual, hanoi, microondas, fotografia, desbloqueo de iPad, clic de raton, plegado de gafas, martillo, recogida de cubo, pinza y riego de planta). La modalidad de entrenamiento es video_action, con observaciones visuales y trayectorias de accion de efector final relativo. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de trayectorias de accion de efector final relativo con horizonte de 32 pasos en un espacio de 80 dimensiones.
- Manipulacion dexteromanual bimanual en simulacion (11 tareas de DexJoCo).
- Integracion de realimentacion tactil mediante un codificador tactil unificado congelado.
- Procesamiento de observaciones visuales a resolucion 384x320.
- Generacion condicionada por video (video_action) con backbone de difusion Wan2.2-TI2V-5B.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de lenguaje.
- Capacidades multilingues: no disponibles (el modelo no procesa lenguaje natural como tarea principal, aunque incluye un tokenizador UMT5-XXL).

## Casos de uso

- Evaluacion en el benchmark DexJoCo: el modelo se carga con `load_from_checkpoint_dir` y se ejecuta sobre las 11 tareas de simulacion para medir tasas de exito en manipulacion dexteromanual, siendo este su proposito principal declarado.
- Investigacion en world-action models: sirve como base para estudiar la fusion de modalidades video-tacto-accion en un unico modelo generativo, comparando con variantes del mismo checkpoint.
- Desarrollo de politicas de manipulacion bimanual: las trayectorias de efector final generadas pueden usarse como referencia para entrenar politicas mas ligeras o para inicializar modelos de control.
- Estudio de integracion tactil en robotica: el codificador tactil congelado y las estadisticas latentes permiten analizar como la informacion de contacto mejora tareas de precision como pinza o ensamblaje.
- Prototipado en simulacion antes de transferencia a robot real: el modelo permite iterar sobre contratos de accion y normalizacion en un entorno simulado antes de validar en hardware.
- Benchmarking de modelos de robotica: al estar disponible con licencia Apache 2.0, puede usarse como linea base en comparativas de modelos de accion visual para manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 23,26 GiB en safetensors; en precision completa requiere al menos 24 GB de VRAM, y mas con overhead de activaciones y VAE.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 4090, RTX 3090) para carga en precision reducida.
- Cabe en GPU consumer: si, en RTX 4090/3090 con 24 GB, aunque con margen ajustado; se recomienda cuantizacion o carga parcial si el pipeline lo permite.
- Opciones de despliegue: el modelo se carga mediante la libreria `touchwam` (`load_from_checkpoint_dir`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (world-action models con integracion tactil) en la informacion disponible.

## Limitaciones y advertencias

- Entrenado especificamente para el entorno de simulacion DexJoCo, con resolucion de camara 384x320 y contrato de accion de efector final relativo definido en `action_contract.json` y `normalization_stats.json`.
- No apto para despliegue zero-shot en robot real sin adaptacion y validacion de seguridad.
- Sesgos conocidos: no documentados, pero al entrenarse solo en 11 tareas simuladas, su generalizacion a otras tareas o entornos es limitada.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero puede generar trayectorias no validas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no se documentan; el modelo no es un modelo de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso en robot real requiere validacion de seguridad independiente.
- Caveat importante para produccion: el checkpoint es autocontenido para inferencia (no requiere descargar Wan2.2-TI2V-5B por separado), pero depende de la libreria `touchwam` y del contrato de accion exacto.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-DexJoCo-VA
- Coleccion de modelos TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Coleccion de datasets TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Codigo: https://github.com/PhanesAI/TouchWAM
- Pagina del proyecto: https://touchwam.phanes-ai.com/
- Paper: https://arxiv.org/abs/2612.09653
