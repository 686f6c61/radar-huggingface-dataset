# SeonghuJeon/fermata-pi05

## Resumen

Fermata pi0.5 es un conjunto de tres checkpoints de un modelo de visión-lenguaje-acción (VLA) para robótica, derivado de `lerobot/pi05_base` mediante fine-tuning. Lo desarrolla SeonghuJeon en el contexto de un trabajo de investigación sobre cómo las políticas robóticas deben gestionar los cambios de ritmo de un socio no controlado (un humano u otro robot que colabora en una tarea bimanual). El modelo base pi0.5 es un VLA construido sobre PaliGemma, y estos checkpoints lo adaptan al benchmark CollaParte, donde un brazo ejecuta la política y el otro reproduce una trayectoria grabada que puede pausarse o acelerarse en tiempo de test.

El problema que aborda es concreto: las políticas VLA que trabajan por trozos (chunked) tienden a fallar cuando el compañero se detiene o cambia de velocidad, porque siguen ejecutando movimientos planificados en lugar de esperar. El proyecto propone tres variantes de entrenamiento —Fermata-hold, Fermata-mask y Fermata-gate— para que el modelo mantenga la pose de espera de forma correcta. Se publican tres carpetas de pesos (`base-A20k`, `fermata-hold`, `fermata-mask`) entrenadas durante 20 000 pasos con horario WSD y semilla 42 sobre el corpus A de `SeonghuJeon/collaparte-corpora`.

La relevancia es de nicho pero clara: es material de investigación reproducible para quienes trabajan en manipulación bimanual y colaboración robot-humano, con pesos safetensors de solo inferencia (sin optimizador), configuración de normalización y selección de checkpoint. El repositorio ocupa 28,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de pi0.5, construida sobre PaliGemma (`google/paligemma-3b-pt-224`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | `other`, con `license_name: gemma`; sujeto a los Gemma Terms of Use y a la Prohibited Use Policy |
| Formato de pesos | safetensors (`model.safetensors`, solo pesos, sin optimizador); tokenizer PaliGemma no incluido |
| Tarea | Robótica (pipeline `robotics`), control bimanual |
| Modelo base | `lerobot/pi05_base` (revision `22c30e5b34f9e7ab738b1b34fc2fc5ecfe2d28f0`) |
| Pasos de entrenamiento | 20 000 (horario WSD, semilla 42) |
| Corpus de entrenamiento | Corpus A de `SeonghuJeon/collaparte-corpora` |
| Tamano del repositorio | 28,1 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/pi05_base`, el port a LeRobot de pi0.5, un VLA que combina un backbone de visión-lenguaje PaliGemma con una cabeza de acción que genera trayectorias en forma de chunks. Los pesos se inicializan desde la revisión fijada del modelo base y se adaptan al corpus A de CollaParte durante 20 000 pasos con horario de learning rate WSD y semilla 42. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica no está en la arquitectura sino en la receta de entrenamiento frente a desfases temporales. `fermata-hold` entrena con objetivos de pose mantenida durante las esperas del compañero, usando el fichero `timing_sidecar_A.json` para marcar esos intervalos. `fermata-mask` conserva los objetivos originales pero elimina de la máscara de pérdida las posiciones correspondientes a la espera. La tercera variante, Fermata-gate, no se publica como carpeta propia: reutiliza `base-A20k` junto con la compuerta binaria de detección de espera de `SeonghuJeon/fermata-gate`. Cada carpeta incluye `config.json`, `normalization.json` y `selection.json` además de los pesos.

## Capacidades

- Control robótico bimanual: genera acciones para un brazo mientras el otro es controlado por un socio no controlado que reproduce una trayectoria grabada.
- Gestión de esperas: las variantes Fermata mantienen la pose correcta cuando el compañero se detiene entre 1 y 16 segundos antes de su señal.
- Robustez ante cambios de velocidad: el benchmark evalúa al compañero a 0,5x y 1,5x de velocidad.
- Percepción visión-lenguaje: hereda del backbone PaliGemma la capacidad de procesar imágenes y texto como entrada para condicionar la acción.
- Detección de espera mediante compuerta binaria en la variante Fermata-gate.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, multilingüismo ni modos de pensamiento.

## Casos de uso

- Investigación en colaboración robot-humano: usar `fermata-hold` como referencia para estudiar cómo una política VLA reacciona cuando el operario pausa la tarea, comparando contra `base-A20k` como línea base limpia.
- Manipulación bimanual con compañero no controlado: desplegar cualquiera de los checkpoints en el benchmark CollaParte para reproducir los experimentos del paper sobre desfases temporales.
- Evaluación de recetas de entrenamiento: comparar `fermata-hold` y `fermata-mask` en el mismo corpus A para medir el efecto de modelar la pose mantenida frente a enmascarar la pérdida.
- Integración con detección de espera: combinar `base-A20k` con la compuerta de `fermata-gate` en pipelines donde se quiera una política sin reentrenar y un módulo externo que decida cuándo esperar.
- Reproducibilidad de papers: los ficheros `normalization.json` y `selection.json` permiten reconstruir exactamente el preprocesado y la selección de checkpoint usados en los experimentos.
- Prototipado en laboratorio con LeRobot: servir los pesos con `tools/serve.py pi05` del repositorio de código para probar políticas en un banco de pruebas físico o simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper *Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners* para las métricas, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 28,1 GB, lo que da una cota inferior aproximada para cargar los pesos en precisión de entrenamiento, pero no se especifica el tamaño real del modelo ni la precisión de los safetensors.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño efectivo del backbone PaliGemma y de la cabeza de acción, dato no publicado.
- Opciones de despliegue: el repositorio de código indica servir con `tools/serve.py pi05 <folder> <paligemma.model> <port>`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un VLA de robótica.
- Tokenizer: no se incluye; hay que descargarlo con `python tools/fetch_weights.py pi05 weights`, que verifica el hash del fichero `paligemma.model`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fermata pi0.5 (este) | lerobot/pi05_base | VLA bimanual con esperas | no disponible | Gemma Terms of Use | Pesos safetensors en HF |
| lerobot/pi05_base | pi0.5 / PaliGemma | VLA generalista | no disponible | Gemma | Pesos en HF |
| openpi pi0.5 | pi0.5 | VLA generalista | no disponible | según openpi | Pesos en openpi |

La comparación con alternativas de la misma categoría (por ejemplo, otras políticas VLA para manipulación bimanual) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son derivados del modelo base y están sujetos a los Gemma Terms of Use y a la Prohibited Use Policy, que deben transmitirse a terceros. No es una licencia permisiva para uso comercial sin revisión legal.
- El tokenizer PaliGemma no se distribuye en el repositorio; sin él los pesos no son utilizables directamente.
- El modelo está entrenado específicamente para el corpus A de CollaParte; su generalización a otras tareas bimanuales o a otros entornos no está documentada.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- Los pesos son de solo inferencia (sin estado del optimizador), por lo que no permiten reanudar el entrenamiento tal cual.
- El repositorio no registra descargas ni validación de la comunidad en el momento de la consulta; conviene tratar los resultados como material de investigación no auditado.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SeonghuJeon/fermata-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Corpus de entrenamiento: https://huggingface.co/SeonghuJeon/collaparte-corpora
- Compuerta de espera: https://huggingface.co/SeonghuJeon/fermata-gate
- Código (GitHub): https://github.com/worv-ai/collaparte
- Página del proyecto: https://worv-ai.github.io/collaparte/
- Términos de Gemma: https://ai.google.dev/gemma/terms
- PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
