# qyx12345/Dual-PiPER-Research

## Resumen

Dual-PiPER Research es un paquete de investigación publicado por el usuario qyx12345 en Hugging Face que recoge experimentos de inserción robótica con dos brazos PiPER en el simulador MuJoCo. No es un modelo de lenguaje ni una red neuronal generativa con pesos publicados, sino un archivo de código, escenas de simulación, activos de robot y resultados experimentales. El repositorio ocupa 0,2 GB e incluye una instantánea del paquete Python de MuJoCo 3.3.4 para validación.

El paquete se organiza en dos bloques: el release original de experimentos de inserción con dos PiPER (código de simulación, resultados estáticos, dinámicos y de predicción del compañero) y un núcleo más reciente de investigación sobre condicionamiento por rol ("role-conditioned"), con datos de estado, parámetros de política, entornos XML y una entrada unificada de entrenamiento, evaluación y bucle cerrado. La model card advierte explícitamente de que los resultados son de simulación, no de robot real.

Su relevancia es acotada: sirve como material reproducible para investigadores en manipulación bimanual y aprendizaje por imitación o predicción de compañero, no como un modelo desplegable en producción. No hay pipeline, licencia ni idiomas declarados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de simulación robótica y scripts de investigación; no se describe una arquitectura de red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código Python, XML de escenas MuJoCo y mallas del robot PiPER; tamano del repo 0,2 GB) |

## Arquitectura y entrenamiento

No se describe una arquitectura de modelo neuronal en la información disponible. El repositorio contiene scripts de simulación en MuJoCo para experimentos de inserción con dos brazos PiPER, escenas XML, mallas de los robots y resultados estáticos y dinámicos. El bloque más reciente, `core/role_conditioned`, expone datos de estado, parámetros de política, entornos XML y una interfaz unificada de entrenamiento, evaluación y bucle cerrado mediante `research.py` con subcomandos `verify`, `evaluate` y `closed-loop`.

El entrenamiento se realiza mediante entornos Conda separados (`environment-train.yml` y `environment-sim.yml`) y se apoya en MuJoCo 3.3.4. La model card indica que el núcleo se validó en un directorio nuevo de un mismo servidor, no en una máquina distinta, y que el ratio de éxito de la configuración de 8 segundos no equivale a generalización ante pausas no vistas ni a tasa de éxito completa de transporte. No se detallan volúmenes de datos, composición del dataset ni si hubo RLHF o DPO, porque no es un modelo de lenguaje.

## Capacidades

- Simulación de inserción estática y dinámica con dos brazos PiPER en MuJoCo.
- Predicción del compañero (partner prediction) evaluada en modo offline, no integrada aún en el bucle cerrado de inserción.
- Investigación de condicionamiento por rol con datos de estado, parámetros de política y entornos XML.
- Evaluación en CPU mediante `research.py evaluate --device cpu`.
- Ejecución de bucle cerrado con parámetros como `--leader 2 --seconds 8 --label first_run`.
- Reproducción de experimentos estáticos con `static_insertion.py --offset-mm 5`.
- No se declaran capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de inserción estática: ejecutar `static_insertion.py` con distintos desplazamientos en milímetros para comparar métricas frente a los resultados publicados en `EXPERIMENT_SUMMARY.md`.
- Estudio de inserción dinámica a baja velocidad: el paquete valida movimiento de la cavidad de ±1° a 0,25 Hz con retardos de observación de 0 ms y 300 ms, útil para analizar robustez frente a desfases sensoriales.
- Investigación de predicción del compañero: usar los resultados offline como línea base para desarrollar políticas que anticipen la trayectoria del otro brazo.
- Desarrollo de políticas condicionadas por rol: emplear `core/role_conditioned` como punto de partida para entrenar y evaluar políticas con roles diferenciados líder-seguidor.
- Validación de entornos de simulación: comprobar la carga de escenas y controladores en una instalación de MuJoCo distinta siguiendo `REPRODUCE.md`.
- Docencia y formación en robótica bimanual: el paquete incluye escenas, mallas y scripts autocontenidos que permiten montar prácticas de manipulación cooperativa sin robot físico.
- Integración en pipelines de investigación: usar `research.py` como entrada unificada para automatizar ciclos de verificación, evaluación y bucle cerrado en servidores de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas experimentales en `EXPERIMENT_SUMMARY.md` copiadas de resultados JSON, pero no se incluyen valores numéricos en la información proporcionada. Se advierte que el ratio de éxito de la configuración de 8 segundos no representa generalización ante pausas no vistas ni tasa completa de transporte.

## Requisitos de hardware

- No se especifican requisitos de VRAM porque no hay pesos de modelo neuronal; el paquete es código y activos de simulación de 0,2 GB.
- La evaluación del núcleo `role_conditioned` puede ejecutarse en CPU (`research.py evaluate --device cpu`).
- El bucle cerrado y las escenas MuJoCo requieren un entorno con MuJoCo 3.3.4; se incluye una instantánea vendorizada del paquete Python.
- Se recomienda Python 3.10 y entornos Conda separados para entrenamiento y simulación.
- No se dispone de datos de latencia ni throughput.
- No se indica GPU recomendada; la simulación MuJoCo puede ejecutarse en CPU, aunque el entrenamiento de políticas podría requerir GPU según la implementación no documentada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (paquetes de investigación en manipulación bimanual con PiPER en MuJoCo) ni datos de parámetros, contexto, rendimiento o licencia para establecer una comparación.

## Limitaciones y advertencias

- Los resultados son de simulación en MuJoCo, no de validación en robot real.
- La inserción estática asume agarre rígido ideal.
- La inserción dinámica solo está validada para movimiento de cavidad de ±1° a 0,25 Hz con retardos de observación de 0 ms y 300 ms.
- La predicción del compañero se evalúa offline y no está integrada en el bucle cerrado de inserción.
- El núcleo `role_conditioned` se validó en un directorio nuevo del mismo servidor, no en otra máquina; no equivale a una instalación verificada en un equipo distinto.
- El ratio de éxito de la configuración de 8 segundos no es generalización ante pausas no vistas ni tasa completa de transporte.
- Los scripts históricos de `experiments/latenttom_reproduction/` no garantizan ejecución directa.
- La licencia no está declarada en los metadatos de Hugging Face, por lo que el uso comercial queda sin clarificar; `THIRD_PARTY.md` recoge notas de dependencias y licencias.
- No hay pipeline, idiomas ni parámetros de modelo declarados; no debe tratarse como un modelo de lenguaje desplegable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qyx12345/Dual-PiPER-Research
- Instrucciones del núcleo role-conditioned: `core/role_conditioned/README.md` (ruta interna del repositorio)
- Resumen histórico de fases: `experiments/latenttom_reproduction/STAGE_SUMMARY_ROLE_CONDITIONED.md` (ruta interna del repositorio)
- Resumen de experimentos: `EXPERIMENT_SUMMARY.md` (ruta interna del repositorio)
- Guía de reproducción: `REPRODUCE.md` (ruta interna del repositorio)
- Notas de dependencias y licencias: `THIRD_PARTY.md` (ruta interna del repositorio)
- Lista de verificación de la publicación: `UPLOAD_CHECK.json` (ruta interna del repositorio)
