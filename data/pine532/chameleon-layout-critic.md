# Pine532/chameleon-layout-critic

## Resumen

Chameleon layout critic es un modelo lineal muy compacto (113 pesos, 16,8 KB) que puntúa maquetaciones de banners ya generadas y sirve para desempatar entre candidatos casi equivalentes producidos por el motor de redimensionado Chameleon. No es un modelo generativo: no crea, mueve ni edita elementos, solo ordena opciones existentes. Fue desarrollado por el equipo de hackathon Chameleon (Dev 3) el 26 de octubre de 2026 y se publica bajo licencia Apache-2.0.

Tecnicamente es una regresion logistica L2 antisimetrica sobre 113 caracteristicas de maquetacion, destilada a partir de los veredictos por pares de un modelo vision-lenguaje fuerte usado como juez. La inferencia se ejecuta unicamente con numpy, de forma offline, en torno a 2 ms por tarea, lo que lo hace trivial de desplegar en cualquier entorno Python.

Su relevancia es acotada pero concreta: demuestra que un clasificador lineal de 16,8 KB puede alinearse con las preferencias de un juez VLM en una tarea de diseno grafico y mejorar la seleccion del motor en unos +4,5 puntos de concordancia sobre disenos no vistos, cambiando 103 de 1.162 selecciones en las rejillas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica L2 antisimetrica sobre caracteristicas de maquetacion (modelo lineal) |
| Parametros totales | 113 pesos (16,8 KB en `critic.npz`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 113 caracteristicas numericas) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no procesa texto; opera sobre caracteristicas numericas) |
| Licencia | Apache-2.0 |
| Formato de pesos | NPZ (`critic.npz`, cargable con `allow_pickle=False`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica L2 antisimetrica sin termino independiente: `score(layout) = sum_k w_k * x_k / sd_k`. El critico prefiere la maquetacion B sobre la A cuando `score(B) - score(A) >= margin`, con un margen de 0,5 y una ventana de 0,06. La entrada son 113 numeros por finalista: 12 metricas del informe del motor (nueve metricas suaves, `rule_score`, `min_text_px` y `texts_below_floor`), 24 caracteristicas de queja (`c_*`) y 77 caracteristicas geometricas. Todo se calcula a partir del informe del motor y de los elementos de salida, sin renderizado ni fuentes.

El entrenamiento se hizo con scikit-learn sobre comparaciones por pares de maquetaciones del propio motor, juzgadas por un modelo vision-lenguaje fuerte en dos pasadas con las letras intercambiadas; una comparacion se considera decidida cuando ambos ordenes coinciden en un ganador no empatado. Se usaron 618 comparaciones decididas de 61 disenos (3 muestras de los organizadores, 18 sinteticos y 40 de retencion en 26 familias de plantillas), mas 284 comparaciones que el juez no pudo separar (etiqueta suave 0,5, peso 2) y 361 pares "seleccion del motor contra estiramiento uniforme" sin juzgar (etiqueta: gana la seleccion, peso 0,3). La destilacion de veredictos de un VLM a un modelo lineal es la innovacion principal.

## Capacidades

- Puntuacion de maquetaciones de banners ya generadas mediante una funcion lineal de 113 caracteristicas.
- Seleccion por pares: prefiere una maquetacion sobre otra cuando la diferencia de puntuacion supera el margen de 0,5.
- Desempate entre finalistas del motor dentro de una ventana de 0,06 respecto a la mejor puntuacion de reglas.
- Abtencion controlada: si falta el fichero, esta corrupto o aparece un nombre de caracteristica desconocido, decide la puntuacion de reglas del motor.
- Inferencia offline en numpy puro, en torno a 2 ms por tarea, sin dependencias de GPU ni de frameworks de deep learning.
- No genera, mueve ni edita elementos; no procesa texto ni imagenes directamente.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Desempate dentro del motor de redimensionado Chameleon: tras la seleccion basada en reglas, el critico compara los finalistas validos y cambia la eleccion solo si otro finalista supera el margen, mejorando la concordancia con el juez en unos +4,5 puntos.
- Filtrado de candidatos casi equivalentes en pipelines de generacion de banners: util cuando varias maquetaciones tienen puntuaciones de reglas muy proximas y se necesita un criterio de preferencia aprendido.
- Validacion de calidad en produccion de diseno automatizado: el critico puede puntuar la salida del motor antes de publicarla y marcar selecciones dudosas para revision.
- Prototipado rapido de criterios de diseno: al ser un modelo lineal con pesos interpretables por caracteristica, permite analizar que rasgos geometricos o de queja pesan mas en la preferencia.
- Integracion en entornos con recursos minimos: su tamano de 16,8 KB y su dependencia exclusiva de numpy permiten ejecutarlo en dispositivos embebidos o entornos sin GPU.
- Investigacion sobre destilacion de preferencias: sirve como caso de estudio de como destilar veredictos por pares de un VLM a un clasificador lineal pequeno con rendimiento cercano.
- Evaluacion comparativa de variantes del motor: los informes de seleccion cambiada (103 de 1.162) permiten medir el impacto de cambios en el selector de reglas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Concordancia con el juez sobre todas las comparaciones etiquetadas | +4,5 puntos sobre la seleccion del motor |
| Concordancia en comparaciones del motor actual | +3 puntos |
| Selecciones cambiadas en rejillas de evaluacion | 103 de 1.162 |
| Ronda adicional del juez sobre selecciones cambiadas (antigua contra critico, ambos ordenes) | 67 a 13 a favor del critico |
| Latencia de inferencia | aproximadamente 2 ms por tarea |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU con numpy.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; el coste dominante es el calculo de las 113 caracteristicas.
- Opciones de despliegue: Python con numpy y scikit-learn (solo para entrenamiento); se integra copiando `critic.npz` a `engine/models/critic.npz` y puede desactivarse con `CHAMELEON_CRITIC=0` o eliminando el fichero.
- Latencia y throughput: aproximadamente 2 ms por tarea segun la model card; el throughput depende del calculo de caracteristicas del motor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chameleon layout critic | Regresion logistica sobre caracteristicas | 113 pesos | no aplica | Apache-2.0 | Hugging Face |
| Juez VLM de referencia (no identificado) | Vision-lenguaje | no disponible | no disponible | no disponible | no disponible |
| Selector basado en reglas del motor Chameleon | Reglas heuristicas | no aplica | no aplica | no disponible | integrado en el motor |

No se dispone de datos publicos de modelos comparables de la misma categoria (criticos de maquetacion lineales) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo debe usarse para ordenar finalistas del motor; nunca se entreno para rechazar maquetaciones muy inferiores en la puntuacion de reglas y prefiere un estiramiento uniforme frente a la seleccion del motor en 1 o 2 de los 38 pares juzgados.
- No puntua una maquetacion en terminos absolutos; solo compara pares.
- Limitado al lenguaje de diseno de los banners estilo Solstice vistos en entrenamiento; no generaliza a otros estilos.
- No sustituye al scorer de los organizadores.
- Riesgo de sesgo hacia las preferencias del juez VLM usado para destilar, que no es un humano.
- El conjunto de entrenamiento es pequeno (618 comparaciones decididas de 61 disenos), lo que limita la robustez fuera de la distribucion.
- No procesa idiomas ni texto de forma nativa; las caracteristicas son numericas.
- Licencia Apache-2.0 confirmada por el equipo el 28 de octubre de 2026; los pesos derivan de disenos propios, tres muestras de los organizadores y veredictos de un modelo de terceros, sin incluir pesos de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pine532/chameleon-layout-critic
- Ficheros publicados: `critic.npz`, `critic_features.py`, `MODEL_CARD.md`, `critic_report.md`
- Documentacion interna citada: `docs/crello-gains-2026-10-26.md` seccion 2.5
- Repositorio del motor: no disponible
