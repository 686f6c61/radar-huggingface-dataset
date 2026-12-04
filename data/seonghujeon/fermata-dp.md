# SeonghuJeon/fermata-dp

## Resumen

Fermata Diffusion Policy es un conjunto de checkpoints de política de difusión para robótica bimanual, desarrollado por SeonghuJeon en el marco del benchmark CollaParte. El modelo aborda un problema concreto: las políticas de robot entrenadas con datos de un colaborador controlado fallan cuando ese colaborador es impredecible, por ejemplo cuando se detiene antes de una señal o cambia su velocidad. Fermata introduce tres variantes (hold, mask y gate) que enseñan al robot a esperar correctamente al compañero antes de actuar.

Técnicamente se trata de una Diffusion Policy basada en el código de RoboTwin (MIT, commit c3ddfa8), entrenada desde cero sin pesos preentrenados sobre el corpus A del repositorio collapse-corpora. El entrenamiento se realizó durante 20.000 pasos con batch de 128 y semilla 42, y solo se publican los pesos EMA. El repositorio ocupa 1,2 GB y contiene tres carpetas de checkpoints más sus ficheros de configuración y estadísticas.

La relevancia del modelo radica en su enfoque hacia la coordinación temporal en tareas colaborativas, un aspecto poco cubierto por las políticas de imitación estándar. Al liberarse bajo licencia Apache-2.0 y con el código disponible en GitHub, permite reproducir y extender los experimentos del benchmark CollaParte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (RoboTwin `policy/DP`), basada en transformer con encoder de texto T5 congelado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de observación de la política) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (las entradas de texto usan cachés T5 precalculadas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), con `config.json`, `statistics.json` y `task-prompts.json` por carpeta |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Diffusion Policy implementada en RoboTwin (`policy/DP`, licencia MIT, commit c3ddfa8). Se trata de una política de difusión que genera secuencias de acciones (chunks) condicionadas por observaciones y por instrucciones de texto. Las entradas de texto no se procesan en tiempo de inferencia con un modelo de lenguaje propio, sino que se utilizan las cachés T5 congeladas del repositorio de corpus, generadas con el encoder de texto de Wan2.2 TI2V-5B (Apache-2.0).

El entrenamiento se realizó desde cero, sin pesos preentrenados, sobre el corpus A de `SeonghuJeon/collaparte-corpora`, durante 20.000 pasos con batch de 128 y semilla 42. Solo se publican los pesos EMA, sin estado del optimizador. El benchmark CollaParte es bimanual: la política ego controla el brazo izquierdo mientras un compañero no controlado reproduce un movimiento grabado en el brazo derecho; en test, el compañero se detiene antes de su señal (1, 2, 8 o 16 segundos) o se mueve a 0,5x o 1,5x de velocidad. Las tres variantes de Fermata abordan este desfase temporal de forma distinta: Fermata-hold entrena con la pose mantenida durante las esperas, Fermata-mask elimina la salida de la pérdida y Fermata-gate congela la política sin cambios mientras una compuerta binaria detecta la espera.

## Capacidades

- Generación de acciones robóticas bimanuales mediante difusión, condicionadas por observaciones y por instrucciones de texto (cachés T5).
- Coordinación temporal con un compañero no controlado: espera activa ante pausas de 1, 2, 8 y 16 segundos y adaptación a velocidades de 0,5x y 1,5x.
- Tres modos de entrenamiento diferenciados: Fermata-hold (pose mantenida durante esperas), Fermata-mask (exclusión de la salida en la pérdida) y Fermata-gate (compuerta binaria de detección de espera).
- Política de imitación entrenada desde cero, sin dependencia de pesos preentrenados de terceros.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento; el alcance es exclusivamente robótico.

## Casos de uso

- Manipulación bimanual colaborativa en laboratorio: el modelo controla el brazo izquierdo mientras un compañero humano o script reproduce movimientos grabados, permitiendo estudiar la robustez ante pausas y cambios de ritmo.
- Evaluación de robustez temporal en benchmarks: se puede usar como referencia base (carpeta `base-A20k`) frente a las variantes Fermata para medir el impacto de las estrategias de espera.
- Investigación en políticas de difusión: los checkpoints permiten reproducir los experimentos del paper de CollaParte con semilla fija (42) y pasos conocidos (20.000).
- Desarrollo de sistemas de espera activa en robots: la variante Fermata-gate sirve como ejemplo de detección binaria de pausas integrada en una política existente sin reentrenar el modelo completo.
- Transferencia a tareas de ensamblaje cooperativo: el enfoque de pose mantenida (Fermata-hold) es aplicable a escenarios donde el robot debe sostener una pieza mientras el compañero se reposiciona.
- Docencia y divulgación: el repositorio compacto (1,2 GB) y la licencia permisiva facilitan su uso en cursos de robótica e imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (1,2 GB) sugiere que los pesos caben en GPUs de consumo, pero no se especifica el consumo real en inferencia.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, es plausible su ejecución en GPUs consumer (RTX 3090, RTX 4090), pero el autor no lo confirma.
- Cabe en GPU consumer: probablemente sí, aunque no está documentado.
- Opciones de despliegue: inferencia con PyTorch cargando los `.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fermata Diffusion Policy | Diffusion Policy (RoboTwin) | no disponible | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | no disponible | MIT (código) | Repositorio oficial |
| RoboTwin `policy/DP` | Diffusion Policy | no disponible | no disponible | MIT | GitHub |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción.
- Entrenado exclusivamente sobre el corpus A de CollaParte; no se documenta generalización a otras tareas, robots o entornos.
- Las entradas de texto dependen de cachés T5 precalculadas con Wan2.2 TI2V-5B; no se especifica el vocabulario ni los idiomas cubiertos.
- Solo se publican pesos EMA, sin estado del optimizador, lo que limita la reanudación exacta del entrenamiento.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser una política robótica, el riesgo principal es la ejecución de acciones incorrectas ante desfases temporales no vistos.
- La licencia Apache-2.0 permite uso comercial, pero el código upstream de RoboTwin/Diffusion Policy es MIT y las cachés T5 provienen de Wan2.2 (Apache-2.0); conviene revisar los términos de cada componente.
- No hay información sobre latencia, throughput ni requisitos mínimos de hardware, lo que dificulta planificar despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/SeonghuJeon/fermata-dp
- Código (GitHub): https://github.com/worv-ai/collaparte
- Página del proyecto: https://worv-ai.github.io/collaparte/
- Corpus de entrenamiento: https://huggingface.co/SeonghuJeon/collaparte-corpora
- Paper: *Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners* (referenciado en la model card, sin URL directa)
