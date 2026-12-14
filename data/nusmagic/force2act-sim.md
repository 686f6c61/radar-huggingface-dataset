# NUSMAGIC/Force2Act-Sim

## Resumen

Force2Act-Sim es un conjunto de políticas de control robótico entrenadas para cinco tareas simuladas de manipulación con contacto rico en fuerza, pertenecientes al benchmark Force2Act-Bench sobre el simulador Genesis. Lo desarrolla NUSMAGIC (MAGICLAB, Universidad Nacional de Singapur) y se distribuye bajo licencia MIT. El modelo resuelve el problema de generar acciones motoras a partir de señales de fuerza y propriocepción en entornos donde el contacto físico es crítico, un régimen donde las políticas puramente visuales suelen fallar.

El repositorio contiene seis modelos: una política global de fuerza por tarea (pesos EMA tras 60 épocas de entrenamiento) para `pivot_block`, `push_box`, `bottle_wiping`, `plug_insertion_round` y `plug_insertion_usb`, más un modelo unificado denominado Mixture of Force Experts (MoFE) que cubre las cinco tareas con un único conjunto de pesos. Cada carpeta incluye `model.safetensors` y `config.yaml`, y las configuraciones de política apuntan al modelo MoFE.

La relevancia actual del modelo radica en su enfoque de flow matching aplicado al control de fuerza y en la publicación de las leyes de contacto aprendidas por cada experto del MoFE (relaciones entre fuerza normal y fuerza tangencial o perpendicular), lo que aporta interpretabilidad a un dominio tradicionalmente opaco. El tamaño del repositorio es de 6,1 GB y no se han publicado datos sobre arquitectura interna, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control con flow matching; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoFE es una mezcla de expertos, pero no se publica el recuento) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; es una política de control) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.yaml` por carpeta |
| Libreria | force2act |
| Pipeline | robotics |
| Tamano del repositorio | 6,1 GB |
| Tareas cubiertas | pivot_block, push_box, bottle_wiping, plug_insertion_round, plug_insertion_usb, mofe (unificado) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna (número de capas, dimensión de los embeddings, tipo de backbone) en la información disponible. La model card indica que las políticas se entrenaron con flow matching, una técnica de modelado generativo que aprende un campo vectorial de transporte entre una distribución de ruido y la distribución de acciones, y que los pesos publicados corresponden a las medias móviles exponenciales (EMA) tras 60 épocas de entrenamiento. Se trata de políticas de fuerza globales por tarea, no de controladores específicos de instancia.

El componente más destacado es el Mixture of Force Experts (MoFE), un modelo único que cubre las cinco tareas mediante expertos especializados. La model card publica las leyes de contacto aprendidas por cada experto, expresadas como relaciones entre la fuerza normal y otras componentes de fuerza: empuje con 6,11 N constante, dos expertos de adherencia con relaciones lineales (5,80·F_t + 1,19 y 7,51·F_t + 1,97), tres expertos de deslizamiento con valores de 9,35 N, 5,99 N y 16,14 N, y un experto de inserción con 1,55·|F_⊥| + 7,73. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de robótica.

## Capacidades

- Control robótico de manipulación con contacto rico en fuerza en cinco tareas simuladas: pivote de bloques, empuje de cajas, limpieza de botellas e inserción de conectores redondos y USB.
- Generación de acciones motoras condicionadas por señales de fuerza y propriocepción mediante flow matching.
- Política unificada multi-tarea a través del Mixture of Force Experts, que permite un único modelo para las cinco tareas del benchmark.
- Leyes de contacto interpretables por experto, que relacionan fuerza normal con fuerza tangencial o perpendicular según el régimen de contacto (empuje, adherencia, deslizamiento, inserción).
- Integración con el benchmark Force2Act-Bench mediante la CLI `force2act-bench` y la clase `Force2ActAgent`.
- No dispone de capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Evaluación comparativa de políticas de fuerza: usar los cinco modelos por tarea como referencia base en Force2Act-Bench para medir el rendimiento de nuevas políticas con el mismo protocolo de 305 ensayos y las mismas tareas simuladas.
- Investigación en control de fuerza: analizar las leyes de contacto aprendidas por el MoFE para estudiar cómo un modelo de flow matching representa regímenes de empuje, adherencia, deslizamiento e inserción, y contrastarlas con modelos físicos analíticos.
- Desarrollo de políticas multi-tarea: partir del MoFE como inicialización o baseline cuando se quiera un único modelo que cubra varias tareas de manipulación, en lugar de mantener cinco políticas independientes.
- Prototipado de ensamblaje industrial simulado: emplear la política de `plug_insertion_usb` o `plug_insertion_round` para experimentar con tareas de inserción de precisión antes de trasladar el enfoque a un entorno real.
- Automatización de pruebas en simulación: integrar `force2act-bench` en pipelines de CI para detectar regresiones en políticas de control tras cambios en el simulador Genesis o en la configuración de las tareas.
- Docencia y formación en robótica: utilizar el repositorio como ejemplo reproducible de entrenamiento con flow matching y mezcla de expertos en un dominio de contacto rico, con pesos y configuraciones listos para ejecutar.
- Estudio de transferencia sim-a-real: emplear los modelos simulados como punto de partida conceptual para investigar qué señales de fuerza son transferibles a hardware físico, aunque el propio repositorio solo cubre simulación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Force2Act-Bench (protocolo completo de 305 ensayos):

| Tarea | Tasa de exito |
|---|---|
| Block pivoting (pivot_block) | 93,3% |
| Press-push box (push_box) | 100% |
| Bottle wiping (bottle_wiping) | 98,0% |
| Round plug (plug_insertion_round) | 96,0% |
| USB plug (plug_insertion_usb) | 76,0% |
| Media | 93,8% |

No se han publicado comparaciones con otras políticas en la información disponible, ni resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K), que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,1 GB e incluye seis modelos (cinco políticas por tarea más el MoFE), por lo que el peso individual de cada política es una fracción de ese total; no se publica el desglose.
- GPU recomendadas: no disponible. Al tratarse de políticas de control de pequeño tamaño relativo, es plausible que quepan en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la librería `force2act` (instalable con extras de benchmark desde el repositorio de GitHub), la CLI `force2act-bench` y la clase `Force2ActAgent.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otras políticas de manipulación con contacto rico en la información disponible. Como referencia de categoría, el modelo se sitúa en el ámbito de las políticas de robótica entrenadas en simulación (por ejemplo, enfoques de imitation learning o flow matching para control), pero no se dispone de datos de parámetros, contexto ni rendimiento de alternativas concretas para establecer una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Force2Act-Sim | no disponible | no aplica | 93,8% medio en Force2Act-Bench | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en simulación (Genesis) y no se ha validado en hardware físico; el propio nombre del repositorio (`-Sim`) lo indica.
- La tarea de inserción USB es la más débil del conjunto, con un 76,0% de éxito frente al 93,3-100% del resto, lo que limita su uso en escenarios de precisión sin supervisión.
- No se publican detalles de arquitectura, número de parámetros ni composición del dataset de entrenamiento, lo que dificulta la reproducibilidad y el análisis de sesgos.
- No hay información sobre sesgos, alucinación (concepto no aplicable a una política de control) ni robustez ante condiciones fuera de distribución.
- La licencia MIT permite uso comercial, pero al no haber validación fuera de simulación, cualquier despliegue real requiere evaluación propia y asunción de riesgo.
- El modelo depende del simulador Genesis y de la librería `force2act`; cambios en esas dependencias pueden alterar el comportamiento de las políticas.
- No se especifican requisitos de hardware ni latencias, por lo que la planificación de despliegue en producción carece de datos de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NUSMAGIC/Force2Act-Sim
- Repositorio de la librería Force2Act: https://github.com/MAGICLAB-NUS/Force2Act
- Perfil del autor en Hugging Face: https://huggingface.co/NUSMAGIC
