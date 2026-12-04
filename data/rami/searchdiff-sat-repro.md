# Rami/searchdiff-sat-repro

## Resumen

SearchDiff SAT reproduction es un artefacto de reproduccion independiente del experimento de satisfacibilidad booleana (3-SAT) descrito en el articulo "Search-Augmented Masked Diffusion Models for Constrained Generation" (arXiv:2602.02727, tabla 10). El autor, Rami, reconstruye desde cero el pipeline completo —generador de formulas, oraculo exhaustivo, tokenizador, modelo de difusion enmascarada y muestreadores— porque el repositorio original del articulo no contenia codigo, datos ni checkpoints de la tarea simbolica. No es un modelo de proposito general, sino un banco de pruebas reproducible de 6,09 millones de parametros entrenado especificamente para resolver 3-SAT aleatorio con 7 variables y 45 clausulas.

La relevancia del artefacto es metodologica: el autor demuestra que la cifra de 76,0 % de precision SAT del articulo original es inalcanzable sobre un cohorte irrestricto de formulas, ya que solo el 25,4 % de las formulas aleatorias de 45 clausulas y 7 variables son satisfacibles (verificado con un oraculo exhaustivo sobre 128 asignaciones). Por tanto, el denominador del articulo debe de ser un subconjunto filtrado de formulas satisfacibles no declarado. El autor reporta ambas metricas (todas las formulas y solo satisfacibles) y anade controles que aislán cuanto del rendimiento proviene de la busqueda frente al modelo aprendido.

El modelo emplea una arquitectura transformer bidireccional estilo GPT-2 con difusion absorbente tipo MDLM y un schedule lineal, entrenado sobre pares FORMULA[SEP]ASSIGNMENT. Se distribuye bajo licencia Apache 2.0 junto con el checkpoint `mdm_sat.pt` y un dataset de inventarios etiquetados por oraculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional estilo GPT-2 con difusion enmascarada absorbente (MDLM, schedule lineal) |
| Parametros totales | 6,09 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (formato FORMULA[SEP]ASSIGNMENT; formulas de 7 variables y 45 clausulas) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, `mdm_sat.pt`) |
| Idiomas soportados | no disponible (dominio simbolico, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`mdm_sat.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer bidireccional de 6,09 M de parametros con atencion completa (sin mascara causal), entrenado con un objetivo de difusion enmascarada absorbente al estilo MDLM y un schedule de ruido lineal. La entrada combina una formula 3-SAT serializada y una asignacion de verdad separadas por un token [SEP]; el modelo aprende a denoising sobre tokens enmascarados de la asignacion. El entrenamiento usa 20 000 formulas de entrenamiento y 1 000 de validacion, todas satisfacibles y etiquetadas por oraculo exhaustivo, generadas con semilla fija por `gen_data.py` y publicadas como dataset `Rami/searchdiff-sat-inventory`.

La innovacion del trabajo no esta en el modelo sino en el procedimiento de evaluacion y en los controles. El autor implementa cuatro muestreadores: decodificacion vanilla, refinamiento de ultimo paso, SearchDiff (busqueda con propuestas guiadas por el modelo, refinamiento local basado en clausulas y CSS) y dos controles —busqueda con propuestas aleatorias y escalada de colina sin modelo con presupuesto de evaluador equiparable—. Ademas incluye un verificador independiente de parseo y comprobacion que cuenta como fallo las salidas invalidas, incompletas o de longitud incorrecta. No se reporta RLHF ni DPO; el entrenamiento es puramente supervisado sobre datos generados por oraculo.

## Capacidades

- Resolucion de 3-SAT aleatorio con 7 variables y 45 clausulas mediante denoising iterativo y busqueda aumentada.
- Generacion de asignaciones booleanas en formato serializado FORMULA[SEP]ASSIGNMENT.
- Refinamiento local guiado por clausulas durante el muestreo (SearchDiff).
- Evaluacion reproducible con oraculo exhaustivo y verificador independiente de validez.
- Control experimental: busqueda con propuestas aleatorias y escalada de colina sin modelo para aislar el efecto del aprendizaje.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues; es un modelo de dominio estrictamente simbolico.

## Casos de uso

- Reproduccion de resultados cientificos: sirve para verificar de forma independiente la tabla 10 de arXiv:2602.02727 y detectar discrepancias en el denominador de las metricas reportadas.
- Auditoria de metodologia en articulos de difusion enmascarada: el codigo de `sample_eval.py` permite comparar decodificacion vanilla, refinamiento de ultimo paso y busqueda aumentada bajo un mismo protocolo.
- Estudio de asignacion de presupuesto de computo: los barridos de T (1/5/10/15/20) y K (1/8/32/128) cuantifican cuanto del rendimiento proviene de la busqueda frente al modelo.
- Docencia e investigacion en satisfacibilidad booleana: el generador con semilla y el oraculo exhaustivo permiten construir cohortes etiquetadas y medir techos de satisfacibilidad.
- Desarrollo de metodos de busqueda aumentada: el control de propuestas aleatorias (77,7 % SAT-only) frente a propuestas guiadas (85,1 %) sirve de linea base para nuevos esquemas de propuesta.
- Pruebas de verificadores de salida: el verificador independiente que penaliza salidas invalidas es reutilizable para evaluar otros generadores simbolicos.
- Reproduccion de bajo coste: con 6,09 M de parametros el entrenamiento y la evaluacion caben en una unica GPU consumer, lo que facilita replicas con multiples semillas.

## Benchmarks y rendimiento

Resultados sobre 512 formulas de test (cohorte SAT-only = 130), T=20, verificados de forma independiente:

| Metodo (T=20) | Todas las formulas % | Solo SAT % | Articulo (tabla 10) |
|---|---|---|---|
| MDM vanilla | 1,24 ± 0,40 | 4,9 ± 1,6 | 9,6 |
| Refinamiento de ultimo paso | 1,75 ± 0,56 | 6,9 ± 2,3 | 11,4 |
| SearchDiff (K=32) | 21,6 ± 0,7 | 85,1 ± 2,8 | 76,0 |
| Escalada de colina sin modelo (presupuesto equiparable) | 11,5 ± 0,8 | 45,1 ± 2,9 | — |
| SearchDiff con propuestas aleatorias | 19,7 | 77,7 | — |

Barrido de T (SearchDiff, solo SAT %): 81,5 / 76,2 / 82,3 / 82,3 / 85,1 para T = 1/5/10/15/20. Barrido de K a T=20: 43,1 / 60,8 / 85,1 / 96,9 % para K = 1/8/32/128 (K=128 alcanza 24,6 % sobre todas las formulas, frente al techo de satisfacibilidad del 25,4 %).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint de 6,09 M de parametros en fp32; no se dispone de cifras de cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien CPU para inferencia y evaluacion.
- Cabe holgadamente en GPU consumer y en entornos sin GPU para la fase de evaluacion con oraculo.
- Opciones de despliegue: scripts Python propios (`train_mdm.py`, `sample_eval.py`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste dominante es el numero de llamadas al evaluador (~46 llamadas a T=1 frente a las de T=20).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SearchDiff SAT reproduction (este) | 6,09 M | no disponible | 3-SAT 7 var / 45 clausulas | Apache 2.0 | Hugging Face (checkpoint y dataset) |
| Repositorio original Tahuubinh/searchdiff | no disponible | no disponible | 3-SAT (articulo) | no disponible | GitHub, sin codigo ni checkpoints de la tarea simbolica |
| MDM vanilla (linea base del propio trabajo) | 6,09 M | no disponible | 3-SAT | Apache 2.0 (en este repo) | Incluido en el artefacto |

No se dispone de modelos comparables de proposito general en la misma categoria; la comparacion relevante es frente al artefacto original del articulo y a las lineas base internas.

## Limitaciones y advertencias

- El modelo solo opera en el dominio 3-SAT con 7 variables y 45 clausulas; no generaliza a lenguaje natural ni a otras tareas.
- El techo de satisfacibilidad del cohorte irrestricto es del 25,4 %, por lo que cualquier metrica superior a esa cifra implica un denominador filtrado no declarado.
- La mayor parte de la ganancia de SearchDiff proviene del computo de busqueda: con propuestas aleatorias se alcanza el 77,7 % SAT-only frente al 85,1 % guiado, y T=1 ya iguala a T=20.
- El checkpoint y el dataset se publican como reproduccion, no como modelo listo para produccion; no hay garantias de robustez fuera del generador con semilla fija.
- El autor no reproduce los activos originales (no habia codigo, datos ni checkpoints en el repositorio del articulo en el commit fijado), de modo que las diferencias con la tabla 10 pueden deberse tanto al denominador como a detalles de implementacion no especificados.
- Licencia Apache 2.0 permite uso comercial, pero el valor del artefacto es experimental y de auditoria, no de despliegue.
- No se documentan sesgos sociales por el caracter simbolico del dominio; el riesgo principal es de interpretacion erronea de metricas sin especificar el cohorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rami/searchdiff-sat-repro
- Dataset de inventarios: https://huggingface.co/datasets/Rami/searchdiff-sat-inventory
- Articulo: https://arxiv.org/abs/2602.02727
- Repositorio original del articulo: https://github.com/Tahuubinh/searchdiff (commit 7a31e92)
- Herramienta de reproduccion: https://hf.co/chat?mode=ml-intern
