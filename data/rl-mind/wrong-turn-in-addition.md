# RL-MIND/Wrong-Turn-in-Addition

## Resumen

"A Wrong Turn in Addition" es un repositorio de investigación publicado en Hugging Face por el usuario RL-MIND que acompaña al artículo científico "A Wrong Turn in Addition: Generation, Routing, and Correction of Arithmetic Errors in LLMs" (ICLR 2027). No se trata de un modelo de lenguaje con pesos publicados, sino de un paquete de código, datos y metodología para estudiar cómo los LLM cometen errores aritméticos elementales en sumas de varios operandos y cómo esos errores se propagan de forma autorregresiva.

El trabajo descompone los errores de suma en tres fases (generación, enrutamiento de relectura y compatibilidad posterior) mediante contrafactuales de acarreo que preservan los dígitos y experimentos de intervención causal. Propone además un método de corrección guiado por mecanismos internos, sin entrenamiento, que mejora la precisión de respuesta exacta y supera a la mayoría de las líneas base que requieren entrenamiento.

El modelo de referencia utilizado en los experimentos es Qwen3-4B-Instruct-2507, sobre el que se ejecutan los scripts de generación, experimentos causales y corrección. El repositorio tiene un tamaño de 0.0 GB, lo que indica que no incluye pesos de modelo, solo código, datos y figuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de investigación; el modelo evaluado es Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible (repo de código; modelo de referencia: Qwen3-4B-Instruct-2507, ~4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo no contiene pesos; requiere checkpoint local de Qwen3-4B-Instruct-2507) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia: es un marco experimental que analiza el comportamiento de un LLM existente (Qwen3-4B-Instruct-2507) en tareas de suma de tres enteros de diez dígitos con resultado de once dígitos. La metodología se basa en la construcción de casos emparejados A/B/C: el caso A contiene naturalmente un dígito adyacente erróneo, el caso B presenta el dígito correcto y el caso C utiliza una pregunta contrafactual de acarreo donde el mismo dígito de A pasa a ser correcto.

Los contrafactuales modifican únicamente dígitos de operandos de menor significancia, preservan la suma bruta objetivo y todos los dígitos de respuesta no objetivo, y cambian el acarreo entrante en una unidad. El conjunto de datos incluido (`num3len10-100000-plus-91113.pkl`) contiene 91.113 preguntas candidatas; la configuración por defecto emplea posiciones objetivo 0, 1, 3, 6 y 9, con 200 fuentes por cohorte/posición/transición de acarreo, lo que da 7.200 fuentes emparejadas y 21.600 filas A/B/C. La posición 1 es el experimento principal.

El análisis causal incluye intervenciones de acarreo, escaneos de componentes y cabezas de atención, sustituciones de aristas objetivo y de Q/K/V, y mediciones posteriores de margen y entropía. La innovación destacada es la constatación de que propagación de error y representación de error coexisten: el modelo puede continuar por una ruta errónea mientras los estados posteriores siguen siendo sensibles a si el dígito releído es aritméticamente compatible con su contexto.

## Capacidades

- Generación de respuestas codiciosas naturales sobre preguntas de suma de varios operandos.
- Construcción automática de casos emparejados A/B/C con contrafactuales de acarreo que preservan dígitos.
- Intervenciones causales sobre componentes, cabezas de atención y proyecciones Q/K/V.
- Medición de señales internas: margen de next-token, entropía y geometría de representaciones.
- Corrección guiada por mecanismos sin entrenamiento (`route`, `entropy_only`, `dual_stream`, `next_state`, entre otros).
- Líneas base de corrección que requieren entrenamiento (`re_prompting`, `steering`, `target_state`).
- Generación de figuras y resultados experimentales reproducibles.
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Investigación sobre fiabilidad aritmética en LLM: el repositorio permite reproducir el análisis de cómo un error local de acarreo se convierte en una trayectoria autorregresiva persistente, usando los casos emparejados A/B/C y las intervenciones causales incluidas.
- Auditoría de mecanismos internos de atención: los scripts de `experiment.py` ejecutan escaneos de componentes y cabezas, sustituciones de Q/K/V y mediciones de margen y entropía, útiles para estudiar qué circuitos internos sostienen la relectura de dígitos.
- Desarrollo de métodos de corrección sin entrenamiento: `correction.py` implementa `route`, `entropy_only`, `dual_stream` y `next_state`, que pueden evaluarse frente a líneas base con entrenamiento sobre un conjunto de preguntas de test propio.
- Evaluación comparativa de modelos en aritmética elemental: el pipeline de generación (`generate.py`) puede apuntarse a distintos checkpoints locales mediante `--model-path`, permitiendo comparar la tasa de errores de acarreo entre modelos.
- Análisis de representaciones y geometría latente: las mediciones de entropía y geometría de representaciones documentadas en el artículo permiten estudiar señales de compatibilidad retardada en los estados posteriores del modelo.
- Reproducibilidad de resultados de investigación: el repositorio incluye datos brutos, configuración (`config.json`, `sampling.py`) y scripts de trazado (`plot.py`) para regenerar las figuras del artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio menciona que el método de corrección guiado por mecanismos "mejora sustancialmente la precisión de respuesta exacta y supera a la mayoría de las líneas base que requieren entrenamiento", pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; depende del modelo de referencia Qwen3-4B-Instruct-2507 (aproximadamente 8 GB en fp16 para un modelo de ~4B, estimación orientativa no confirmada en la documentación).
- GPU recomendadas: no disponible. El repositorio requiere un entorno PyTorch compatible con CUDA y acepta `--gpus` con IDs como `0` o `0,1`.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el modelo de referencia de ~4B es compatible con GPU de consumo de gama alta en cuantización adecuada, pero el repositorio no lo documenta.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el código usa PyTorch con CUDA y scripts propios (`generate.py`, `experiment.py`, `correction.py`).
- Latencia y throughput: no disponibles. El repositorio expone `--generation-batch-size` (por defecto 1) y `--source-batch-size` para controlar el procesamiento por lotes.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos publicados, sino un marco de investigación; no se identifican alternativas comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo (tamaño 0.0 GB): es código, datos y figuras; requiere descargar por separado Qwen3-4B-Instruct-2507 u otro checkpoint local.
- Los experimentos están diseñados específicamente para sumas de tres enteros de diez dígitos con resultado de once dígitos; la generalización a otras tareas aritméticas no está documentada.
- Los resultados de corrección se describen cualitativamente ("mejora sustancialmente"), sin cifras verificables en la información disponible.
- El artículo está marcado como ICLR 2027, lo que indica que la revisión por pares puede no haber concluido; los resultados deben tratarse como preliminares.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe.
- La licencia MIT permite uso comercial del código y los datos, pero el uso del modelo de referencia Qwen3-4B-Instruct-2507 queda sujeto a su propia licencia.
- El repositorio no documenta riesgos de alucinación ni caveats de producción más allá del fenómeno de propagación de errores aritméticos que estudia.

## Enlaces

- Hugging Face: https://huggingface.co/RL-MIND/Wrong-Turn-in-Addition
- Artículo: "A Wrong Turn in Addition: Generation, Routing, and Correction of Arithmetic Errors in LLMs" (ICLR 2027), referencia en la model card; no se proporciona URL directa en la información disponible.
- Modelo de referencia: Qwen3-4B-Instruct-2507 (checkpoint local requerido; no se proporciona URL en la información disponible).
