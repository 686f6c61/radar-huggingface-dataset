# X-Humanoid/Pelican-Unify-2.0

## Resumen

Pelican-Unify 2.0 es una política de visión-lenguaje-acción (VLA) para robótica de manipulación bimanual, desarrollada por X-Humanoid y publicada en Hugging Face con licencia Apache 2.0. El modelo controla dos brazos ARX X5 en el entorno de simulación RoboDojo: recibe una instrucción de tarea en lenguaje natural, tres vistas RGB, posiciones articulares y estados de efector final, y produce como salida 32 comandos absolutos de doble brazo que se ejecutan a 25 Hz.

Técnicamente, el repositorio distribuye pesos en formato Safetensors organizados en ocho shards indexados por modelo, junto con un directorio compartido de assets que incluye configuraciones, procesadores, tokenizadores y pesos VAE de Cosmos y Qwen. Se publican dos variantes: `RoboDojo/` (la política final entrenada) y `Base/` (el modelo padre previo al post-entrenamiento en RoboDojo). El tamaño total del repositorio es de 51,4 GB, aproximadamente 28,3 GiB por modelo con assets o 55,3 GiB para ambos.

La relevancia del modelo radica en que es una política VLA evaluada de forma reproducible en el benchmark RoboDojo Verified, con una puntuación verificada de 33,03 ± 0,38 y una tasa de éxito del 26,24 % ± 0,42 pp sobre 6.300 episodios. No obstante, la propia model card advierte de que la evaluación se realizó únicamente en simulación y que el despliegue en robot físico no ha sido validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de visión-lenguaje-acción (VLA) basada en componentes Cosmos y Qwen (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; idiomas concretos no especificados) |
| Licencia | Apache 2.0 (los componentes incluidos conservan sus propios términos: `assets/cosmos/LICENSE`, `assets/cosmos/NOTICE`, `assets/qwen/LICENSE`) |
| Formato de pesos | Safetensors (ocho shards indexados por modelo, con fichero de checksums y descripción de política) |

Datos adicionales: salida de 32 comandos absolutos de doble brazo a 25 Hz; entradas de tres vistas RGB, posiciones articulares y estados de efector final; tamaño del repositorio de 51,4 GB.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es una política de visión-lenguaje-acción que combina componentes de Cosmos y Qwen, con configuraciones, procesadores, tokenizadores y pesos VAE compartidos en el directorio `assets/`. No se especifica el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO.

Sí se describe el proceso de entrenamiento en dos etapas: existe un modelo padre (`Base/`) previo al post-entrenamiento en RoboDojo, y una política final (`RoboDojo/`) obtenida tras ese post-entrenamiento. La documentación del repositorio de código incluye guías de instalación en GPU, evaluación y post-entrenamiento. Se advierte de que reanudar una ejecución de optimizador interrumpida requiere el estado de entrenamiento original, ya que los ficheros del modelo contienen únicamente los pesos.

## Capacidades

- Control de manipulación bimanual: genera 32 comandos absolutos de doble brazo por predicción, ejecutables a 25 Hz.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante texto.
- Percepción visual multi-vista: procesa tres vistas RGB simultáneas.
- Integración de estado propioceptivo: consume posiciones articulares y estados de efector final.
- Política de visión-lenguaje-acción (VLA): combina percepción visual, comprensión de instrucciones y generación de acciones.
- Evaluación reproducible en simulación mediante el benchmark RoboDojo Verified (42 tareas, 50 episodios por tarea, tres semillas).
- Soporte de post-entrenamiento: se publica el modelo padre `Base/` para iniciar ajuste con optimizador y scheduler nuevos.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del contexto robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación reproducible de políticas VLA en simulación: usar `RoboDojo/` con los assets compartidos para reproducir la puntuación RoboDojo Verified (33,03 ± 0,38; 26,24 % de éxito) sobre las 42 tareas del benchmark, lo que permite comparar políticas bajo un protocolo común.
- Investigación en manipulación bimanual: emplear la política como línea base para estudiar el control coordinado de dos brazos ARX X5 a 25 Hz con entradas multi-vista y estado propioceptivo.
- Post-entrenamiento y ajuste fino: partir de `Base/` con optimizador y scheduler nuevos para adaptar la política a nuevas tareas o entornos antes de evaluar en RoboDojo.
- Desarrollo de pipelines de inferencia robótica: integrar `pelican.model.load` y `pelican.policy.Policy` en Python para cargar la política final junto con los assets y generar comandos de acción en bucle cerrado dentro del simulador.
- Verificación de integridad de pesos en producción: usar `pelican-verify` sobre `assets/` y sobre el directorio del modelo para validar checksums antes de desplegar la política en un entorno de evaluación.
- Estudio de transferencia sim-a-real: analizar el comportamiento de la política en simulación como paso previo a diseñar protocolos de validación en robot físico, dado que el despliegue físico no está validado.
- Benchmarking comparativo de políticas robóticas: utilizar los resultados por tarea publicados (`docs/results/README.md` y `results.json`) como referencia para comparar nuevas políticas con Pelican-Unify 2.0.

## Benchmarks y rendimiento

| Modelo | Verified score | Tasa de éxito | Episodios |
|---|---:|---:|---:|
| Pelican-Unify 2.0 policy (`RoboDojo/`) | 33,03 ± 0,38 | 26,24 % ± 0,42 pp | 6.300 |

Condiciones de evaluación: 42 tareas, 50 episodios por tarea para cada una de tres semillas; cinco dimensiones con peso igual; la incertidumbre es la desviación estándar entre semillas. El modelo padre (`Base/`) no tiene puntuación en esta release. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 28,3 GiB para un modelo con assets o 55,3 GiB para ambos (`Base/` y `RoboDojo/`).
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; la documentación del repositorio incluye una guía de instalación en GPU (`docs/installation.md`), pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete Python `pelican` (`pelican.model.load`, `pelican.policy.Policy`), descarga mediante `huggingface_hub.snapshot_download` y verificación con `pelican-verify`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la política ejecuta comandos a 25 Hz; no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card únicamente compara la política `RoboDojo/` con el modelo padre `Base/`, que no tiene puntuación publicada en esta release.

## Limitaciones y advertencias

- Evaluación exclusivamente en simulación: la model card indica explícitamente que el despliegue en robot físico no ha sido validado.
- Tasa de éxito moderada: 26,24 % ± 0,42 pp en RoboDojo Verified, lo que implica que la mayoría de los episodios evaluados no se completan con éxito.
- Dependencia de hardware específico: la política está diseñada para controlar dos brazos ARX X5 en RoboDojo; no se documenta su aplicabilidad a otras plataformas robóticas.
- Los ficheros del modelo contienen solo pesos: reanudar un entrenamiento interrumpido requiere el estado original del optimizador.
- Licencia de componentes: aunque el modelo se publica bajo Apache 2.0, los componentes incluidos (Cosmos y Qwen) conservan sus propios términos, que deben revisarse en `assets/cosmos/LICENSE`, `assets/cosmos/NOTICE` y `assets/qwen/LICENSE`.
- Acceso potencialmente restringido: la model card menciona que la página del modelo puede solicitar acceso, requiriendo inicio de sesión y aprobación previa para descargar los pesos.
- Idiomas soportados no especificados: no se detalla qué idiomas acepta para las instrucciones de tarea.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Número de descargas registrado: 0, lo que indica una release muy reciente sin adopción documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0
- Página del modelo de política: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Policy
- Resultados JSON: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Policy/blob/main/RoboDojo/results.json
- Repositorio de código: https://github.com/enjoy4/pelican-unify-2.0
- Guía de instalación en GPU: https://github.com/enjoy4/pelican-unify-2.0/blob/a514c3b6cac9e2d4c22be22e0fef7d5db8d16921/docs/installation.md
- Guía de evaluación: https://github.com/enjoy4/pelican-unify-2.0/blob/a514c3b6cac9e2d4c22be22e0fef7d5db8d16921/docs/evaluation.md
- Guía de post-entrenamiento: https://github.com/enjoy4/pelican-unify-2.0/blob/a514c3b6cac9e2d4c22be22e0fef7d5db8d16921/docs/training.md
- Resultados por tarea: https://github.com/enjoy4/pelican-unify-2.0/blob/a514c3b6cac9e2d4c22be22e0fef7d5db8d16921/docs/results/README.md
