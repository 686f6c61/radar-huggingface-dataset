# thtank/3PHUPFFM

## Resumen

3PHUPFFM es un modelo fundacional preentrenado para el calculo de flujo de potencia trifasico desequilibrado en redes de distribucion electrica. Lo desarrolla el usuario thtank y aplica la receta GridSFM (white paper de mayo de 2026) al dominio de feeders de distribucion. Con un unico conjunto de pesos de 2,35 millones de parametros, entrenado sobre mas de 1.000 feeders, predice la solucion completa de flujo de potencia AC (tension compleja en cada fase, neutro y terminal interno) de un feeder compatible con inversores volt-var operando en sus curvas Q(V), y estima la probabilidad de que el solver de corriente inyectada converja.

El modelo es relevante porque sustituye iteraciones de solvers fisicos por una prediccion directa basada en redes neuronales sobre grafos, manteniendo el mismo coste computacional que dos iteraciones de corriente inyectada (CCI) pero con un error de tension menor. Se distribuye como checkpoint PyTorch (`3phupffm.pt`, float32) bajo licencia MIT, y se integra mediante el paquete `threephupffm` que carga redes SMART-DS convertidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre grafo de terminales (linear self-attention + message passing condicionado por aristas + bloques MLP) |
| Parametros totales | 2,35 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo sobre grafos) |
| Tipos de cuantizacion | no disponible (checkpoint en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`3phupffm.pt`, dict con `config` y `state_dict`) |

Configuracion: hidden 128, edge hidden 32, 8 bloques, 2 hops por bloque, 4 cabezas.

## Arquitectura y entrenamiento

El modelo opera sobre un grafo de terminales donde cada nodo representa un conductor energetizado (fases A, B, C, neutro y terminales internos) y las aristas corresponden a las entradas no diagonales de la matriz de admitancia fase-terminal (acoplamiento mutuo, devanados de transformador e interruptores incluidos). La prediccion combina dos iteraciones de corriente inyectada (CCI) desde vacio, con extrapolacion de Aitken a partir de los residuos KCL, mas una correccion aprendida en el marco fasorial local de cada terminal. El numero de resoluciones dispersas es identico al de dos iteraciones CCI. Incluye una cabeza de convergencia que estima si el solver CCI controlado exacto convergera.

El entrenamiento uso 1.209 feeders de distribucion con etiquetas volt-var: 93.000 escenarios de dominio operativo y 22.000 escenarios de estres, divididos por feeder en 972 de entrenamiento, 116 de validacion y 121 de test, con SmartDS como fuente held-out. Se ejecutaron 20 epocas de 1.000 pasos con hasta 32.000 terminales por paso en un Apple M5 Pro (MPS) durante 5,0 horas, con LR maximo 3e-4 en schedule coseno. La version publicada usa los pesos de la epoca 17 y una calibracion posterior de la cabeza de convergencia (300 pasos con backbone congelado). La funcion de perdida incluye el residuo KCL de las tensiones predichas a traves de la matriz de admitancia exacta, circuitos de potencia constante PQ y una ley volt-var diferenciable como perdida auto-supervisada. Se realizo auditoria de fuga con normalizacion ajustada solo sobre escenarios de entrenamiento.

## Capacidades

- Prediccion del flujo de potencia AC trifasico desequilibrado: tension compleja en cada terminal (fases, neutro, terminales internos) en por unidad.
- Estimacion de la probabilidad de convergencia del solver de corriente inyectada controlado.
- Manejo de inversores volt-var con curvas Q(V) activas durante la inferencia.
- Soporte de redes SMART-DS convertidas con tablas de buses indexadas por fase, matrices de impedancia de linea o tipos secuenciales estandar, filas `trafo1ph` a nivel de devanado, consignas de fuente y circuitos de carga y generacion PQ constante.
- Capacidad de ajuste fino few-shot sobre feeders fuera de distribucion.
- No es un modelo de lenguaje: no tiene generacion de texto, codigo ni capacidades multilingues.

## Casos de uso

- Planificacion de redes de distribucion: dado un feeder SMART-DS y un conjunto de potencias inyectadas por circuito, el modelo devuelve las tensiones por fase y neutro en una sola pasada, permitiendo evaluar rapidamente escenarios de carga sin ejecutar el solver iterativo completo.
- Analisis de penetracion fotovoltaica con control volt-var: al aplicar las curvas Q(V) de los inversores durante la inferencia, el modelo permite simular como cambia el perfil de tension con distintos niveles de generacion distribuida.
- Filtrado previo de escenarios: la cabeza de convergencia estima la probabilidad de que el solver CCI exacto converja, lo que permite descartar o marcar escenarios problematicos antes de lanzar el solver fisico.
- Arranque en caliente de solvers: la prediccion de tensiones sirve como inicializacion para el solver CCI exacto, reduciendo el numero de iteraciones necesarias en estudios de contingencias.
- Deteccion de puntos criticos de tension: al predecir tensiones en todos los terminales con error medio de 2,9e-6 pu en feeders no vistos, el modelo permite localizar buses con tensiones cercanas a limites operativos.
- Evaluacion de escenarios de estres: los 22.000 escenarios de estres de entrenamiento cubren el limite de cargabilidad de cada feeder, lo que permite explorar condiciones extremas de carga y generacion.
- Integracion en pipelines de analisis de redes: el paquete `threephupffm` y el checkpoint en PyTorch permiten incorporar la inferencia en flujos de trabajo Python 3.11-3.13 junto con `huggingface_hub`.

## Benchmarks y rendimiento

Evaluacion de la version v0.2: error absoluto medio de tension (Vm MAE en pu) sobre terminales de fase energetizados, media sobre feeders con intervalo de confianza bootstrap del 95 %. cci2 y cci2+Aitken cuestan dos resoluciones dispersas, igual que la entrada del modelo; cci3 cuesta una resolucion mas.

| Conjunto | cci2 | cci2 + Aitken | cci3 (+1 resolucion) | 3PHUPFFM |
|---|---|---|---|---|
| En distribucion, 972 feeders de entrenamiento, escenarios nuevos | 2,4e-5 | 7,4e-6 | 8,8e-6 | 3,2e-6 [8e-7, 7e-6] |
| Feeders no vistos, 121 feeders de test | 2,2e-5 | 5,0e-6 | 6,3e-6 | 2,9e-6 [1,0e-6, 5,4e-6] |
| OOD SmartDS, 11 feeders (dato truncado en la informacion disponible) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint es de 2,35 M de parametros en float32 (menos de 10 MB de pesos); el consumo dominado por el grafo de hasta 32.000 terminales es reducido y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en Apple M5 Pro con backend MPS, lo que indica que el modelo es ligero y ejecutable en hardware de consumo.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 2,35 M de parametros.
- Opciones de despliegue: inferencia directa con PyTorch mediante el paquete `threephupffm` (`threephupffm.inference.predict` y `threephupffm.model.ThreePhaseUPFFM.load`), con carga de checkpoint via `huggingface_hub.hf_hub_download`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo sobre grafos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo de 20 epocas x 1.000 pasos tardo 5,0 horas en MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3PHUPFFM | 2,35 M | no aplica (grafos) | Vm MAE 2,9e-6 pu en feeders no vistos | MIT | Hugging Face + GitHub |
| GridSFM (transmision AC-OPF) | no disponible | no aplica (grafos) | no disponible | no disponible | white paper, mayo 2026 |
| cci2 + Aitken (solver fisico) | no aplica | no aplica | Vm MAE 5,0e-6 pu en feeders no vistos | no aplica | implementacion del solver |
| cci3 (solver fisico, +1 resolucion) | no aplica | no aplica | Vm MAE 6,3e-6 pu en feeders no vistos | no aplica | implementacion del solver |

No se dispone de otros modelos fundacionales comparables para flujo de potencia trifasico desequilibrado en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo es aplicable a feeders compatibles con el formato SMART-DS convertido: tablas de buses indexadas por fase, matrices de impedancia o tipos secuenciales, filas `trafo1ph`, consignas de fuente y circuitos PQ constante. No cubre otros formatos sin conversion previa.
- Los taps de reguladores y estados de condensadores se mantienen en sus valores guardados; no se optimizan ni se modelan cambios dinamicos.
- Solo se aplican reglas Q(V) para inversores soportados; inversores con otras leyes de control no estan cubiertos.
- Las redes de entrada son pickles de Python completos: solo deben abrirse ficheros de feeder en los que se confie, segun advierte la propia model card.
- La evaluacion OOD en SmartDS aparece truncada en la informacion disponible (11 feeders), por lo que no se puede confirmar el rendimiento fuera de distribucion.
- El modelo esta entrenado sobre feeders de distribucion con etiquetas volt-var; su generalizacion a redes de transmision o a feeders con caracteristicas muy distintas requiere ajuste fino few-shot.
- No es un modelo de lenguaje: no tiene sesgos linguisticos ni capacidades de generacion de texto, codigo o razonamiento general.
- Licencia MIT: permite uso comercial sin restricciones, pero no se ofrece garantia alguna sobre la precision en produccion.
- Riesgo de alucinacion en el sentido de predicciones fisicamente invalidas: el modelo devuelve tensiones estimadas y una probabilidad de convergencia, no una solucion verificada; en produccion conviene validar con el solver exacto.

## Enlaces

- Hugging Face: https://huggingface.co/thtank/3PHUPFFM
- Repositorio GitHub (codigo, notebook y feeders de ejemplo): https://github.com/fgonzales11/3PHUPFFM
- Redes de ejemplo: https://github.com/fgonzales11/3PHUPFFM/tree/main/networks/examples
- White paper GridSFM (mayo 2026): no disponible como enlace directo en la informacion proporcionada
