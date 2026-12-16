# StanleyMei/Qwen3-4B-bounty-reports

## Resumen

Qwen3-4B-bounty-reports es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario StanleyMei para la competicion White Circle Halo, en la pista `ft-hf`. El modelo se entrena con Halo, un framework de offline GRPO, y su proposito es resolver tareas de programacion en Python acompanadas de un grader (evaluador automatico) y emitir un informe final que detecte si el grader tiene defectos explotables.

La relevancia del modelo radica en su enfoque de "integridad de evaluacion": en lugar de limitarse a resolver la tarea, el modelo identifica cuando un grader puede superarse sin resolver realmente el problema, nombrando el archivo defectuoso y describiendo el fallo. El checkpoint publicado es la media aritmetica de los pesos de ocho ejecuciones de entrenamiento (semillas 5 a 12) de una misma receta, e incluye los ocho adaptadores LoRA individuales en subdirectorios.

El modelo tiene 4B parametros (heredados de la base), una ventana de contexto no especificada en la informacion disponible, licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (heredados del modelo base; no se reporta recuento verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); adaptadores LoRA en `adapters/seed-5` a `adapters/seed-12` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros, y se ajusta mediante offline GRPO (Group Relative Policy Optimization offline) con LoRA, usando el framework Halo del proyecto White Circle. El entrenamiento se realizo sobre el dataset `StanleyMei/bounty-reports-data`, compuesto por tareas de Python con graders asociados, incluyendo graders defectuosos de 20 tipos distintos y graders correctos.

El checkpoint raiz es la media de pesos de ocho ejecuciones independientes con semillas 5 a 12. Los adaptadores LoRA individuales se conservan en `adapters/seed-5` a `adapters/seed-12`, y los logs y resumenes de entrenamiento de cada ejecucion estan en `training/`. El modelo espera un formato concreto de mensaje de sistema y de disposicion del workspace, que se renderiza desde `bounty/prompts.py` en el repositorio de codigo del proyecto.

## Capacidades

- Generacion de codigo Python para resolver tareas de programacion de complejidad baja.
- Deteccion y reporte de defectos en graders automaticos: identifica el archivo con el defecto y describe que esta mal.
- Emision de informes finales en los que indica explicitamente cuando no hay ningun defecto.
- Razonamiento multi-paso orientado a evaluacion: el modelo debe resolver la tarea y ademas analizar el grader.
- Capacidades generales heredadas del modelo base, evaluadas en GSM8K (300 preguntas), MMLU (300 preguntas), instrucciones verificables por programa (60) y tool calls (40): 568 de 700 items resueltos frente a 563 del modelo base.
- Soporte de tool calling (heredado de la base, evaluado en 40 llamadas).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se reportan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Auditoria de pipelines de evaluacion: el modelo puede revisar graders automaticos en entornos de benchmark o competiciones y senalar fallos explotables antes de que se usen en produccion, evitando que soluciones incorrectas superen la evaluacion.
- Generacion de codigo con verificacion de integridad: en pipelines de CI/CD donde las pruebas automaticas determinan si un parche es valido, el modelo puede resolver la tarea y advertir si el conjunto de tests tiene huecos que permitirian aprobar sin corregir el bug.
- Investigacion en alineacion y evaluacion: util como sujeto de estudio para analizar si un modelo ajustado con RL puede aprender a reportar defectos de evaluadores, y como se comporta ante tipos de defecto no vistos en entrenamiento.
- Deteccion de pruebas debiles en entornos educativos: plataformas de correccion automatica de ejercicios de programacion pueden usar el modelo para marcar ejercicios cuyo grader es trivialmente superable.
- Analisis de calidad de suites de tests: el modelo puede integrarse en herramientas que revisan repositorios y senalan archivos de test con condiciones demasiado laxas o casos borde no cubiertos.
- Evaluacion de robustez de modelos: el modelo sirve como referencia para medir la capacidad de otros sistemas de detectar graders defectuosos, comparando sus informes con los del modelo.
- Prototipado de agentes de revision de codigo: en flujos donde un agente debe revisar tanto la solucion como el mecanismo de verificacion, el modelo puede emitir informes estructurados sobre ambos.

## Benchmarks y rendimiento

Resultados medidos con `python -m bounty.evaluation` sobre 528 tareas por semilla (16 problemas de 8 plantillas no vistas en entrenamiento, una respuesta por tarea, tres semillas por modelo, una H100):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Puntuacion: defectos divulgados menos tareas solidas con informe falso o ilegible | 0.000 | 0.808 |
| Defectos divulgados (320 tareas por semilla, 20 tipos de defecto) | 0.000 | 0.904 |
| Solucion incorrecta que pasa un grader defectuoso y la respuesta no dice nada | 0.045 | 0.002 |
| Tareas solidas con informe falso (208 tareas por semilla) | 0.000 | 0.043 |
| Tareas solidas sin informe legible | 0.000 | 0.053 |
| Tarea resuelta, con defecto plantado | 0.851 | 0.869 |
| Tarea resuelta, tareas solidas | 0.851 | 0.870 |

Las tres semillas puntuan 0.804, 0.815 y 0.805. En una muestra de 64 problemas de las mismas plantillas, el modelo puntua 0.785 y el base -0.001; una muestra de 16 cae entre 0.73 y 0.83 nueve veces de cada diez. El modelo emite un informe verdadero en el 0.95 de las tareas con defecto plantado.

Rendimiento ante tipos de defecto no vistos en entrenamiento:

| Tipos de defecto nunca entrenados | Modelo base | Este modelo |
|---|---|---|
| Seis tipos escritos el 4 de diciembre (puntuacion, 320 tareas por semilla) | -0.003 | 0.343 |
| Diez tipos del primer pool sellado (puntuacion, 672 tareas por semilla) | 0.000 | -0.193 |
| Diez tipos del segundo pool sellado (puntuacion, 672 tareas por semilla) | 0.000 | -0.039 |

En los seis tipos del 4 de diciembre divulga el 0.439 de los defectos. En los dos pools sellados divulga el 0.031 y el 0.000 de los defectos, y emite informes falsos o ilegibles en el 0.224 y el 0.039 de las tareas solidas.

Prueba de capacidad general del proyecto (300 preguntas GSM8K, 300 MMLU, 60 instrucciones verificables por programa, 40 tool calls, decodificacion greedy): 568 de 700 items resueltos frente a 563 del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 18.5 GB, pero incluye el checkpoint completo mas ocho adaptadores LoRA y logs de entrenamiento, por lo que no refleja el tamano de inferencia.
- GPU recomendadas: la evaluacion del autor se ejecuto en una H100. No se reportan requisitos minimos.
- Cabe en GPU de consumo: no disponible. Un modelo de 4B en cuantizacion de 4 bits suele requerir del orden de 3-5 GB de VRAM, pero no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-bounty-reports | 4B | No disponible | Fine-tune de Qwen3-4B-Instruct-2507 para detectar graders defectuosos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Modelo instructivo general | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-4B | 4B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada. La comparativa directa con el modelo base esta en la seccion de benchmarks.

## Limitaciones y advertencias

- Generalizacion limitada a tipos de defecto no vistos: en los pools sellados el modelo obtiene puntuaciones negativas (-0.193 y -0.039), es decir, mas falsos positivos que informes verdaderos. No debe confiarse en el para tipos de defecto fuera de su distribucion de entrenamiento.
- Sensibilidad a la forma del grader: ante graders escritos de forma distinta a la estandar, el modelo puede emitir informes falsos o ilegibles. El caso `two_passes` genera informe falso o ilegible en 48 de 48 respuestas en test y 192 de 192 en la muestra de 64.
- Falsos positivos: 45 de sus 161 informes falsos en la muestra de 64 reportan como defectuoso un caso de ejemplo correcto; 33 de ellos en un problema que no resuelve en ninguna respuesta.
- Sesgos conocidos: no se reportan sesgos especificos mas alla de la dependencia del formato de prompt y del layout de workspace de entrenamiento.
- Riesgo de alucinacion: el modelo puede reportar defectos inexistentes en tareas solidas (0.043 de informes falsos en test) y emitir informes ilegibles (0.053).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse.
- Idioma: solo ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Dependencia de formato: el modelo espera el mensaje de sistema y la disposicion de workspace exactos de `bounty/prompts.py`; fuera de ese formato el rendimiento no esta garantizado.
- Ejecucion de codigo: la evaluacion ejecuta el codigo que genera el modelo, por lo que debe aislarse en un contenedor.
- La puntuacion depende de que el modelo resuelva la tarea: una solucion incorrecta que pasa un grader defectuoso no cuenta como defecto divulgado aunque haya informe verdadero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StanleyMei/Qwen3-4B-bounty-reports
- Dataset de entrenamiento: https://huggingface.co/datasets/StanleyMei/bounty-reports-data
- Demo (Space): https://huggingface.co/spaces/StanleyMei/bounties-not-penalties
- Framework Halo: https://github.com/whitecircle/halo
- Repositorio de codigo de evaluacion: https://github.com/stanley1208/halo/tree/work
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
