# thtank/3PHUPFFM

## Resumen

3PHUPFFM es un modelo fundacional preentrenado para el calculo de flujo de potencia AC trifasico desequilibrado en alimentadores de distribucion. Lo desarrolla el usuario thtank y se distribuye bajo licencia MIT en Hugging Face. Su proposito es sustituir o acelerar la resolucion numerica iterativa del flujo de potencia prediciendo directamente la solucion completa (tension compleja por fase, neutro y terminal interno) a partir de la topologia y las inyecciones del alimentador.

El modelo tiene un unico conjunto de pesos de 2,39 millones de parametros, preentrenado sobre aproximadamente 4.000 alimentadores. Emplea una arquitectura de red neuronal de grafos heterogenea (pipeline `graph-ml`) basada en la receta GridSFM, adaptada del ambito de transmision (AC-OPF) al de distribucion. Ademas de la solucion de tension, devuelve una probabilidad estimada de convergencia del solver de inyeccion de corriente.

La version v0.3 incopora como entrada las posiciones de tomas de reguladores y bancos de condensadores conmutados, y permite devolver el punto de operacion tras la actuacion de estos controles. Es relevante porque cubre flujo de potencia desequilibrado con inversores volt-var siguiendo sus curvas Q(V), un caso habitual en redes de distribucion con generacion fotovoltaica distribuida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos heterogenea (pipeline graph-ml, receta GridSFM) |
| Parametros totales | 2,39 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo sobre grafos, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible (checkpoint en float32) |
| Idiomas soportados | No disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `3phupffm.pt` (checkpoint con `{"config", "state_dict"}`) |

## Arquitectura y entrenamiento

3PHUPFFM aplica la receta GridSFM (white paper de mayo de 2026) al dominio de distribucion, trasladando el planteamiento de grafos heterogeneos de bus/rama/ciclo usado para AC-OPF en transmision al flujo de potencia AC trifasico desequilibrado. El unico conjunto de pesos (2,39M de parametros) se preentreno sobre aproximadamente 4.000 alimentadores, aprendiendo a mapear topologia y condiciones de inyeccion a la solucion compleja de tension por terminal de fase, neutro y terminal interno.

El modelo integra en inferencia las reglas Q(V) en servicio de inversores soportados, de modo que la potencia reactiva de los inversores controlados sigue la curva guardada. A partir de v0.3 acepta como entrada las posiciones de tomas de reguladores y bancos de condensadores conmutados, y la funcion `predict_settled` permite que los controles actuen sobre la red hasta alcanzar un estado donde se cumplen sus reglas. Cuando la probabilidad de convergencia predicha es inferior a 0,5, la prediccion no se utiliza y se ejecuta el bucle exacto de control (`threephupffm.physics.settle`). No se dispone de informacion sobre el numero total de tokens o instancias de entrenamiento ni sobre etapas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Prediccion de la solucion de flujo de potencia AC trifasico desequilibrado: tension compleja en cada fase, neutro y terminal interno, en pu.
- Estimacion de la probabilidad de convergencia del solver de flujo de potencia de inyeccion de corriente (`p_converge`).
- Integracion de inversores volt-var siguiendo curvas Q(V) durante la inferencia.
- Soporte (desde v0.3) de reguladores de toma monofasicos en estrella y bancos de condensadores conmutados como entradas y como controles que actuan en la red.
- Modelado de alimentadores con tronco trifasico, ramales monofasicos, transformadores de servicio bifasicos y cargas comerciales (segun el notebook de ejemplo).
- Capacidad de simular el estado estacionario tras la actuacion de controles (`predict_settled`) con validacion de reglas y cambio de estado.
- No dispone de capacidades linguisticas, de vision, de tool calling ni de agentes.

## Casos de uso

- Evaluacion rapida de flujo de potencia en alimentadores de distribucion: dado un alimentador con formato SMART-DS convertido, el modelo devuelve directamente las tensiones por fase sin iterar el solver, apropiado para barridos masivos de carga.
- Estudios de penetracion fotovoltaica con inversores volt-var: el modelo aplica las curvas Q(V) en inferencia, lo que permite evaluar el comportamiento de la red con generacion distribuida sin reconfigurar cada caso.
- Simulacion horaria anual: el notebook `smartds.ipynb` muestra una simulacion opcional de un ano con reguladores y bancos de condensadores actuando, util para analisis de estacionalidad.
- Ajuste de controles de tension: `predict_settled` permite partir de un estado de tomas y condensadores arbitrario y obtener el estado final que cumplen las reglas de control, util para planificacion de ajustes.
- Filtrado de casos que requieren solver exacto: el modelo devuelve `p_converge`; cuando es inferior a 0,5 se delega en el solver fisico, lo que permite un flujo hibrido en produccion.
- Analisis de alimentadores con topologia asimetrica: soporta tronco trifasico con ramales monofasicos y transformadores bifasicos, casos frecuentes en redes de distribucion reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,39M de parametros en float32 el checkpoint ocupa aproximadamente 10 MB, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se especifican; por tamano del modelo, cualquier GPU consumer moderna o CPU es suficiente.
- Cabe en GPU consumer: si, previsiblemente cualquier GPU consumer actual; no se dispone de datos concretos del autor.
- Opciones de despliegue: libreria Python `threephupffm` instalada desde GitHub (Python 3.11-3.13) junto con `huggingface_hub`; checkpoint cargado con `torch.load(..., weights_only=True)`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3PHUPFFM (v0.3.0) | 2,39M | No aplica (grafos) | No disponible | MIT | Hugging Face + GitHub + demo |
| GridSFM (transmision AC-OPF) | No disponible | No disponible | No disponible | No disponible | Referencia (white paper mayo 2026) |
| Alternativas de flujo de potencia GNN | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio restringido: solo cubre flujo de potencia AC trifasico desequilibrado en alimentadores de distribucion con redes en formato SMART-DS convertido; no es un modelo de proposito general.
- Requiere seguir el formato de entrada especifico (tablas de buses indexadas por fase, matrices de impedancia o tipos estandar de secuencia, filas `trafo1ph` a nivel de devanado, puntos de consigna de fuente y circuitos de carga y generacion a potencia constante PQ).
- Rechaza reguladores con compensacion de caida de linea (line-drop compensation).
- Limitacion de compatibilidad: el checkpoint v0.3.0 requiere la version 0.3.0 o superior del paquete `threephupffm`; la version 0.2 no puede cargarlo.
- Los pickles de red son pickles de Python completos: solo deben abrirse alimentadores de fuentes de confianza.
- Cuando `p_converge` es inferior a 0,5 la prediccion no se utiliza y se ejecuta el bucle exacto de control, por lo que el modelo no garantiza exactitud en todos los estados.
- Restricciones de licencia: licencia MIT, uso comercial permitido con atribucion segun los terminos de la licencia.
- No se han publicado datos de sesgos ni evaluaciones de robustez fuera de los alimentadores de preentrenamiento; se recomienda validar frente al solver exacto antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/thtank/3PHUPFFM
- Codigo, notebooks y alimentadores de ejemplo: https://github.com/fgonzales11/3PHUPFFM
- Demo en navegador: https://huggingface.co/spaces/thtank/3PhUPFFMDemo
- Notebook de inicio: https://github.com/fgonzales11/3PHUPFFM/blob/main/notebook/getting_started.ipynb
- Notebook SMART-DS: https://github.com/fgonzales11/3PHUPFFM/blob/main/notebook/smartds.ipynb
- Alimentadores de ejemplo: https://github.com/fgonzales11/3PHUPFFM/tree/main/networks/examples
- README del repositorio: https://github.com/fgonzales11/3PHUPFFM#readme
