# saksornr/robot-artist-atelier

## Resumen

Robot Artist Atelier es un controlador de pintura robótica en tres modos publicado por el usuario saksornr, construido sobre el modelo congelado meta-models/Muse-Glimmer-30B (30 000 millones de parámetros). El sistema acepta texto, una imagen o una imagen acompañada de una instrucción de edición, y traduce esa entrada en trazos de pincel ejecutables por un brazo simulado UR5e, resolviendo y verificando las seis articulaciones mediante un solver cinemático.

El paquete no es un modelo de lenguaje al uso, sino un artefacto de investigación que combina un planificador de lenguaje (el Glimmer congelado), un compositor supervisado, un pincel neuronal y checkpoints de aprendizaje por refuerzo. La versión publicada es un release intermedio en el paso 550 de 1000 del entrenamiento RL, con checkpoints cada 25 pasos, estados del optimizador y registros de actualización.

Su relevancia es acotada: se trata de una entrega preliminar de una competición (White Circle Halo) con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y que funciona exclusivamente en simulación. Resulta útil como referencia técnica de integración de un LLM congelado con un bucle de RL y un pipeline de renderizado físico, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (Muse-Glimmer-30B) congelado, con red de política separada entrenada por RL sobre un compositor supervisado y un pincel neuronal |
| Parametros totales | 30 000 millones en el modelo base (Muse-Glimmer-30B); parámetros del controlador adicional no disponibles |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la configuración de referencia usa BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repo ocupa 0,2 GB e incluye checkpoints, estados del optimizador, JSON de vocabulario y scripts de descarga con sumas SHA256 |
| Pipeline | reinforcement-learning |
| Modos de entrada | texto, imagen, imagen + instrucción de edición |
| Entorno de referencia | 1 GPU H100 80 GB, BF16, 6 CPU, 96 GiB RAM; Halo Hopper 1.3.1, PyTorch 2.11.0+cu130, Transformers 5.26.0, Accelerate 1.11.0 |
| Estado del entrenamiento | paso 550 de 1000 (release intermedio) |

## Arquitectura y entrenamiento

El sistema mantiene Glimmer congelado y entrena una red de política independiente, de modo que el modelo de lenguaje actúa como planificador de lenguaje y el controlador aprende la ejecución motora. La pipeline consta de tres piezas: un planificador de lenguaje que genera instrucciones de pintura, un compositor supervisado que estructura la tarea y un pincel neuronal que produce las marcas de pincel. Cada marca simulada del UR5e mezcla rojo, amarillo, azul, blanco y negro, y un solver cinemático calcula y verifica los seis ángulos articulares.

El entrenamiento combina imitación y refuerzo. El compositor supervisado se reconstruye a partir de datos de imitación (dataset robot-artist-ur5e-v1) y de un generador sintético de lecciones; sobre esa base, el RL arranca desde el checkpoint supervisado y guarda un checkpoint cada 25 pasos. La validación completa prevé clasificar los pasos 250, 500, 750 y 1000 sobre 200 prompts con la media equitativamente ponderada entre modos, y el test compara el paso RL seleccionado, la política supervisada y la línea base congelada sobre 300 prompts retenidos. El autor advierte que la selección y las puntuaciones completas de held-out están pendientes, y que la recomendación por defecto es usar la política supervisada hasta que exista validación.

## Capacidades

- Generación de instrucciones de pintura a partir de texto libre, con un vocabulario de planificación limitado a cuatro objetos, 64 sujetos, nueve colores con nombre y 23 opciones de fondo.
- Edición de imagen condicionada: diez tratamientos de paleta y reflexión horizontal, aplicables sobre una imagen de entrada junto con una instrucción textual.
- Composición de trazos: cada marca mezcla cinco pigmentos (rojo, amarillo, azul, blanco y negro) y se resuelve mediante cinemática inversa verificada para las seis articulaciones del UR5e.
- Ejecución simulada con reproducción articular y recetas de trazos comprimidas, exportables a un `index.html` local.
- Flag `--actions-only` para guardar controles NumPy sin ejecutar el brazo simulado.
- Reanudación y reentrenamiento: checkpoints cada 25 pasos, estados del optimizador, registros de actualización y scripts para reconstruir el pincel y el compositor desde datos de imitación.
- No se documentan tool calling, function calling, razonamiento multi-paso genérico, capacidades multilingües, visión general, audio ni modo de pensamiento más allá de la plantilla de razonamiento de Halo.

## Casos de uso

- Investigación en robot-painting simulado: el paquete permite reproducir el pipeline completo (planificador congelado, compositor, pincel y RL) sobre un UR5e simulado, útil para estudiar cómo un LLM congelado se acopla a una política motora entrenada por refuerzo.
- Prototipado de controladores texto-a-trazo: con el modo texto se puede generar una escena descrita (por ejemplo, una ballena azul y un faro rojo sobre una costa al mediodía) y obtener los trazos y la reproducción articular para inspección visual.
- Edición de composiciones existentes: el modo imagen + instrucción permite aplicar reflexión horizontal y cambios de paleta (por ejemplo, a violeta y rosa) sobre una imagen de partida, adecuado para experimentar con edición condicionada en entornos de simulación.
- Reanudación de experimentos RL: los checkpoints cada 25 pasos y los estados del optimizador permiten retomar el entrenamiento desde el paso 550, comparar curvas de recompensa y validar la selección de paso sobre los 200 prompts previstos.
- Evaluación comparativa de políticas: el script de test confronta el paso RL seleccionado, la política supervisada y la línea base congelada sobre 300 prompts retenidos, lo que sirve para medir la ganancia real del RL frente a la imitación.
- Docencia y demostración de cinemática: la verificación de los seis ángulos articulares y la reproducción en `index.html` permiten ilustrar cinemática inversa y planificación de trayectorias en un brazo UR5e sin hardware físico.
- Integración en clústeres Slurm: los scripts `run.sh` con etapas pilot, learn, validate y test facilitan desplegar el flujo en infraestructura compartida con una GPU por etapa.

## Benchmarks y rendimiento

La model card incluye una tabla parcial de validación con seis ejemplos. Los datos disponibles son:

| Seis ejemplos de validación | Válidos | Recompensa media |
|---|---:|---:|
| Glimmer congelado, rejilla restringida | 0/6 | 0,0000 |
| Planificador y pincel supervisados | 6/6 | 0,6008 |
| Política RL (paso 550) | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni puntuaciones completas de held-out; el autor indica que la selección y las puntuaciones finales están pendientes.

## Requisitos de hardware

- Configuración de referencia: una GPU H100 de 80 GB en BF16, 6 CPU y 96 GiB de RAM de host.
- El modelo base tiene 30 000 millones de parámetros; en BF16 los pesos ocupan aproximadamente 60 GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización, y no se documentan recetas de cuantización.
- El repo descargable ocupa 0,2 GB, pero los pesos del modelo base y la plantilla de Halo se descargan por separado mediante `fetch.sh base`.
- Despliegue previsto mediante scripts propios (`run.sh`, `verify.py`, `fetch.sh`) y Slurm con `--gres=gpu:1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Se requiere PyArrow incluso para inferencia, ya que la CLI comparte el cargador de evaluación.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de robot-painting ni resultados frente a alternativas. Como referencia interna, la propia model card compara el sistema con la línea base Glimmer congelado con rejilla restringida (0/6 válidos, recompensa 0,0000) y con el planificador supervisado (6/6 válidos, recompensa 0,6008), pero no con modelos externos.

## Limitaciones y advertencias

- Release intermedio: solo se publican checkpoints hasta el paso 550 de 1000; la selección de paso y las puntuaciones completas de held-out están pendientes.
- Funciona exclusivamente en simulación; no se ha validado en un brazo UR5e físico.
- Vocabulario de planificación muy restringido (cuatro objetos, 64 sujetos, nueve colores, 23 fondos); el autor advierte que sujetos desconocidos y ediciones complejas pueden fallar.
- Recomendación por defecto de usar la política supervisada hasta que exista validación, lo que indica que el RL aún no está confirmado como mejora.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no disponibles; no hay evidencia de soporte multilingüe.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.
- Dependencia de acceso autenticado al modelo base meta-models/Muse-Glimmer-30B y de la plantilla de Halo alojada en un repositorio externo.
- Riesgo de alucinación del planificador de lenguaje no evaluado en la información disponible; no se documentan sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saksornr/robot-artist-atelier
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Colección del proyecto: https://huggingface.co/collections/saksornr/robot-artist-with-meta-muse-glimmer-6b1d4e5e09012bdd9f175c15
- Dataset de imitación: https://huggingface.co/datasets/saksornr/robot-artist-ur5e-v1
- Dataset RL: https://huggingface.co/datasets/saksornr/robot-artist-rl-v1
- Dataset de evaluación: https://huggingface.co/datasets/saksornr/robot-artist-eval-v1
- Plantilla de prompt de Halo: https://github.com/whitecircle/halo/blob/f46dfdbb0bd1217101ed308fd449485d0602d01e/jinja-templates/muse-glimmer/muse-glimmer-reasoning-effort.jinja
- Informe de comparación de seis tareas: reports/comparison/report.md (ruta relativa dentro del repo)
- Informe piloto del paso 25: reports/preview-25/report.md (ruta relativa dentro del repo)
- Vocabulario del planificador: weights/lessons/vocab.json (ruta relativa dentro del repo)
