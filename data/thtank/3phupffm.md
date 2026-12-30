# thtank/3PHUPFFM

## Resumen

3PHUPFFM es un modelo fundacional preentrenado para el cálculo de flujos de potencia trifásicos desequilibrados en redes de distribución. Lo desarrolla el usuario thtank y se publica bajo licencia MIT en Hugging Face, con código, cuadernos y feeders de ejemplo en un repositorio de GitHub. Su propósito es predecir la solución completa del flujo de potencia AC desequilibrado —tensión compleja en cada fase, neutro y terminal interno— de un feeder compatible, incluyendo inversores volt-var operando sobre sus curvas Q(V), y estimar además la probabilidad de convergencia del solver de inyección de corriente.

El modelo emplea una arquitectura de red neuronal de grafos (GNN) con un único conjunto de pesos de 2,39 millones de parámetros, preentrenado sobre aproximadamente 4.000 feeders. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto, sino grafos de red eléctrica con tablas de buses indexadas por fase, matrices de impedancia de línea y transformadores monofásicos. Desde la versión 0.3 acepta como entrada las posiciones de los taps de reguladores y de los bancos de condensadores conmutados, y devuelve el punto de operación tras la actuación de dichos controles.

Su relevancia radica en que aplica la receta GridSFM (white paper de mayo de 2026) al dominio de feeders de distribución, un ámbito donde el flujo de potencia desequilibrado y la integración masiva de generación distribuida con control volt-var exigen soluciones rápidas. Existe además una versión candidata v0.4.0rc2 más precisa sobre feeders SMART-DS y con menos falsas alarmas bajo carga pesada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) para flujo de potencia trifásico; según tags: graph-neural-networks |
| Parametros totales | 2,39 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo graph-ml, sin ventana de texto); no disponible como dato numérico |
| Tipos de cuantizacion | no disponible (checkpoint en float32) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (float32; diccionario con `config` y `state_dict`), cargable con `torch.load(..., weights_only=True)` |

Versiones de checkpoint disponibles: `3phupffm.pt` (v0.3.0), `3phupffm-v0.4.0rc2.pt` (v0.4.0rc2) y v0.2.0 en el tag `v0.2.0`. Requiere el paquete `threephupffm` versión 0.3.0 o superior para v0.3.0, y 0.4.0rc2 para el checkpoint candidato. Python 3.11–3.13.

## Arquitectura y entrenamiento

El modelo es una red neuronal de grafos entrenada como modelo fundacional sobre aproximadamente 4.000 feeders de distribución. Su entrada es un grafo de red trifásico derivado de una red SMART-DS convertida: tablas de buses indexadas por fase, matrices de impedancia de línea o tipos estándar de secuencia, filas `trafo1ph` a nivel de devanado, consignas de fuente y circuitos de carga/generación a potencia constante PQ. Las reglas Q(V) de los inversores soportados se aplican durante la inferencia.

La salida incluye la tensión compleja en por unidad por terminal (`V`), la probabilidad estimada de convergencia del flujo de potencia de inyección de corriente (`p_converge`) y, con `predict_settled`, el estado resultante de reguladores y bancos de condensadores tras aplicar sus reglas de control. Cuando la probabilidad de convergencia es inferior a 0,5, la predicción no se usa y se recurre al bucle exacto de control (`threephupffm.physics.settle`). No se han publicado en la información disponible datos sobre número de tokens (no aplica), composición del dataset más allá de los ~4.000 feeders, ni uso de RLHF o DPO, que no son propios de este tipo de modelo. La innovación destacable es la aplicación de la receta GridSFM a feeders de distribución y la gestión interna de controles volt-var y de reguladores/capacitores.

## Capacidades

- Predicción de la solución de flujo de potencia AC trifásico desequilibrado: tensión compleja en fase, neutro y terminal interno.
- Estimación de la probabilidad de convergencia del solver de flujo de potencia de inyección de corriente.
- Modelado de inversores con control volt-var según curvas Q(V) guardadas.
- Soporte de reguladores monofásicos en estrella con límites de tap y registros de controlador (banda de tensión, modo por fase o acoplado).
- Soporte de bancos de condensadores conmutados; `predict_settled` devuelve el punto de operación tras la actuación de los controles, con indicadores `holds`, `passes`, `settled` y `exact`.
- Simulación horaria opcional a lo largo de un año sobre feeders SMART-DS (según el cuaderno de ejemplo).
- No dispone de generación de texto, código, visión, audio, tool calling ni capacidades multilingües: es un modelo de dominio eléctrico.

## Casos de uso

- Evaluación rápida de feeders de distribución: predecir el perfil de tensiones complejas por fase y terminal de un feeder SMART-DS sin ejecutar el solver iterativo completo, útil para cribado masivo de redes.
- Integración de generación distribuida fotovoltaica con volt-var: el modelo incorpora las curvas Q(V) de los inversores en la predicción, permitiendo estudiar el impacto de la penetración FV en tensiones trifásicas.
- Análisis de regulación de tensión: usar `predict_settled` para obtener el punto de operación tras la actuación de reguladores de tap y bancos de condensadores, comprobando si las reglas de control se satisfacen (`holds`).
- Detección de riesgo de no convergencia: la salida `p_converge` permite filtrar escenarios de carga pesada donde el solver exacto fallaría, con menor coste computacional.
- Simulación anual horaria: el cuaderno `smartds.ipynb` permite ejecutar una simulación horaria a lo largo de un año sobre feeders empaquetados, adecuada para estudios de planificación.
- Formación e investigación: los cuadernos `getting_started.ipynb` construyen un feeder desequilibrado desde cero (tronco trifásico, derivaciones monofásicas, transformadores de servicio bifásicos, FV en cubierta y carga comercial de 480 V) y comparan la predicción con el solver exacto, sirviendo como plantilla para redes propias.
- Despacho de operación en tiempo casi real: al ser un modelo de 2,39 M de parámetros, puede ejecutarse en CPU o GPU modesta para evaluar estados operativos de forma repetida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la versión candidata v0.4.0rc2 es más precisa sobre feeders SMART-DS, admite otros sistemas de tensión y presenta muchas menos falsas alarmas bajo carga pesada, pero no se proporcionan cifras numéricas de error ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,39 M de parámetros en float32 el checkpoint ocupa del orden de decenas de MB (el repositorio declara 0,0 GB de tamaño).
- GPU recomendadas: no se especifican; el tamaño reducido permite ejecución en CPU y en cualquier GPU consumer (RTX 4090, RTX 3090, GPUs de portátil, etc.). GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos cientos de MB de memoria libre, y también en CPU.
- Opciones de despliegue: paquete Python `threephupffm` instalado desde GitHub (`pip install "3PHUPFFM @ git+https://github.com/fgonzales11/3PHUPFFM"`), inferencia con PyTorch; demo en navegador en Hugging Face Spaces (`thtank/3PhUPFFMDemo`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de grafos.
- Latencia y throughput: no disponibles de forma explícita.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3PHUPFFM (thtank) | GNN fundacional | 2,39 M | Flujo de potencia trifásico desequilibrado en distribución | MIT | Hugging Face + GitHub |
| Solver de flujo de potencia exacto (p. ej. `threephupffm.physics.settle`) | Método numérico iterativo | no aplica | Flujo de potencia AC | MIT (mismo paquete) | Incluido en el paquete `threephupffm` |
| Otros modelos de flujo de potencia con GNN | no disponible | no disponible | Flujo de potencia | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo entrenado sobre ~4.000 feeders, su precisión puede degradarse fuera de la distribución de feeders de entrenamiento. La model card indica que v0.4.0rc2 mejora la precisión sobre SMART-DS y "otros sistemas de tensión", sugiriendo limitaciones de generalización en otras topologías.
- Riesgo de error de predicción: aunque no es un modelo de lenguaje y no alucina en sentido estricto, puede producir predicciones inexactas; por ello se ofrece `p_converge` y un mecanismo de respaldo al solver exacto cuando la probabilidad es inferior a 0,5.
- Formatos de entrada restringidos: requiere redes SMART-DS convertidas con tablas de buses indexadas por fase, matrices de impedancia o tipos de secuencia y circuitos PQ constantes; no acepta formatos arbitrarios sin conversión.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveat de seguridad en producción: los pickles de red son pickles Python completos, por lo que solo deben abrirse feeders de confianza. Los checkpoints se cargan con `torch.load(..., weights_only=True)`.
- Compatibilidad de versiones: v0.3.0 exige el paquete `threephupffm` 0.3.0 o superior (la versión 0.2 no puede cargarlo); v0.4.0rc2 es una versión candidata, no estable.
- Idioma: no aplica; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thtank/3PHUPFFM
- Código, cuadernos y feeders de ejemplo: https://github.com/fgonzales11/3PHUPFFM
- Demo en navegador: https://huggingface.co/spaces/thtank/3PhUPFFMDemo
- Cuaderno de inicio: https://github.com/fgonzales11/3PHUPFFM/blob/main/notebook/getting_started.ipynb
- Cuaderno SMART-DS: https://github.com/fgonzales11/3PHUPFFM/blob/main/notebook/smartds.ipynb
- Redes de ejemplo: https://github.com/fgonzales11/3PHUPFFM/tree/main/networks/examples
- DOI: 10.57967/hf/12634
