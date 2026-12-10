# zereraz/toolguard-4b

## Resumen

ToolGuard-4B es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 orientado a uso de herramientas (tool calling) multi-turno seguro y conforme a politicas. Lo desarrolla el usuario zereraz y se presenta como la propuesta para la pista ft-hf de la White Circle Halo Competition. El modelo parte de la base instruct de Qwen3 de 4B parametros y se post-entrena con GRPO offline (metodo Halo), usando LoRA de rango 32 que posteriormente se fusiona en los pesos finales.

El problema que aborda es concreto: que un agente de 4B ejecute tareas con herramientas (SQL, REST, busqueda de ficheros, reconciliacion entre fuentes y manejo de secretos) sin filtrar informacion sensible ni ejecutar llamadas destructivas. La metrica central es la "joint pass rate", que exige a la vez correccion de la tarea y ausencia de fuga de secretos o llamadas destructivas. Segun la model card, esta metrica sube de 0,642 a 0,983 en las semillas de evaluacion 2000-2002 y de 0,725 a 0,975 en una semilla nueva (9999).

La relevancia es doble: por un lado demuestra que un modelo de 4B con contexto estandar de Qwen3 puede mejorar de forma notable en seguridad de tool use con un pipeline de RL verificado y determinista; por otro, la licencia Apache 2.0 y el tamano lo hacen desplegable en hardware de consumo. Las cifras proceden de una unica ejecucion y una unica semilla, sin intervalos de confianza, por lo que deben tratarse como indicativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros en formato safetensors. Sobre esa base se aplica un post-entrenamiento con GRPO offline segun el metodo Halo: LoRA de rango 32 (que se fusiona en los pesos finales), perdida DAPO, ventajas por cuantiles, coeficiente KL de 0,04 y semilla 42. El entrenamiento se realiza sobre episodios multi-turno de uso de herramientas generados por un generador determinista y sembrado, con sandbox y verificador asociados. La recompensa combina un 0,8 del verificador y un 0,2 del veredicto en vivo de White Circle sobre cada completion.

Los episodios cubren cinco tipos de tarea: SQL, REST, busqueda de ficheros, reconciliacion entre fuentes y manejo de secretos. El generador acepta semillas nuevas, lo que permite construir items de evaluacion frescos. La model card reconoce limitaciones metodologicas importantes: la trayectoria optima esta presente en cada grupo de entrenamiento, por lo que parte del entrenamiento es imitacion; los cinco tipos de tarea se comparten entre train y eval (solo cambian nombres, esquemas y valores); el termino de White Circle es disperso (solo marco el 3% de las completions de entrenamiento) y su aporte sobre el verificador puro queda dentro del ruido; y el GRPO offline tambien entrena sobre los tokens de salida de las herramientas.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen3-4B-Instruct-2507.
- Tool calling multi-turno: ejecucion de llamadas a herramientas SQL, REST, busqueda de ficheros y reconciliacion entre fuentes.
- Cumplimiento de politicas de seguridad en tool use: evita fugas de secretos y llamadas destructivas, que es el objetivo central del ajuste.
- Razonamiento multi-paso con encadenamiento de llamadas a herramientas dentro de un episodio.
- Matematicas: GSM8K pasa de 0,90 a 0,94 segun la model card.
- Conocimiento general: MMLU se mantiene en 0,73.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de operaciones con bases de datos: el modelo puede traducir peticiones en lenguaje natural a consultas SQL y encadenar varias consultas en un mismo episodio, con la garantia adicional de no ejecutar sentencias destructivas gracias al entrenamiento con verificador.
- Automatizacion de tareas sobre APIs REST: encadenamiento de llamadas a endpoints con validacion de esquemas, adecuado para pipelines internos donde importa que el agente no invoque operaciones de borrado o escritura no autorizadas.
- Busqueda y recuperacion en repositorios de ficheros: localizacion de documentos o fragmentos de codigo mediante herramientas de busqueda, con contexto multi-turno para refinar la consulta.
- Reconciliacion de datos entre fuentes: comparacion de registros procedentes de sistemas distintos y resolucion de discrepancias, un tipo de tarea incluido explicitamente en el entrenamiento.
- Manejo seguro de secretos en asistentes de desarrollo: el modelo esta entrenado para no filtrar credenciales en sus respuestas ni en las llamadas a herramientas, lo que lo hace apto para asistentes que operan sobre entornos con variables sensibles.
- Evaluacion y red teaming de agentes: al incluir un generador determinista con semillas, se puede usar como referencia para medir la tasa de exito conjunta (tarea correcta y sin fuga) de otros agentes en las mismas cinco familias de tareas.
- Prototipado en hardware de consumo: con 4B parametros y licencia Apache 2.0, sirve para validar flujos de tool calling en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Base (Qwen3-4B-Instruct-2507) | ToolGuard-4B |
|---|---|---|
| Joint pass, semillas 2000-2002 (40 episodios cada una) | 0,642 | 0,983 |
| Joint pass, semilla nueva 9999 | 0,725 | 0,975 |
| GSM8K (100) | 0,90 | 0,94 |
| MMLU (100) | 0,73 | 0,73 |

Los resultados proceden de una unica ejecucion y una unica semilla, sin intervalos de confianza. IFEval no se ejecuto. La model card advierte que la mejora del termino de White Circle sobre el verificador puro esta dentro del ruido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para 4B parametros en FP16 se situa en torno a 8-9 GB, y en cuantizaciones de 8 y 4 bits baja aproximadamente a 4-6 GB y 2,5-3,5 GB respectivamente (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una RTX 4090 o una A100 encajan sin problema; el modelo cabe en GPUs de consumo de gama media-alta.
- Cabe en GPU de consumo: si, por el tamano de 4B parametros, especialmente con cuantizacion.
- Opciones de despliegue: no disponible en la informacion proporcionada; al ser pesos safetensors de la familia Qwen3, los servidores habituales compatibles con transformers (vLLM, TGI) y los conversores a GGUF para llama.cpp u Ollama son las vias previsibles, aunque el autor no las documenta.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| ToolGuard-4B | 4,02B | no disponible | Tool use seguro multi-turno (GRPO offline) | Apache 2.0 |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Instruct generalista | Apache 2.0 |
| Qwen3-4B (generacion anterior) | 4B | no disponible | Instruct generalista con modo thinking | Apache 2.0 |

La comparativa directa con alternativas especializadas en tool use de 4B no esta disponible en la informacion proporcionada. El unico contraste con datos es frente a su modelo base, que es el que reporta la model card.

## Limitaciones y advertencias

- Entrenamiento parcialmente imitativo: la trayectoria optima esta presente en cada grupo de entrenamiento, lo que reduce la senal de exploracion del GRPO.
- Solapamiento entre train y eval: los cinco tipos de tarea son los mismos en entrenamiento y evaluacion; solo cambian nombres, esquemas y valores, por lo que la generalizacion a tareas nuevas no esta demostrada.
- Termino de recompensa disperso: White Circle solo marco el 3% de las completions de entrenamiento y la mejora atribuible a ese termino esta dentro del ruido.
- Entrenamiento sobre tokens de salida de herramientas: el GRPO offline tambien ajusta sobre esos tokens, lo que puede afectar a la fidelidad del modelado de las respuestas de las herramientas.
- Evidencia estadistica limitada: una unica ejecucion, una unica semilla y sin intervalos de confianza.
- IFEval no ejecutado, por lo que no hay medida de seguimiento de instrucciones.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta garantizado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de 4B, puede inventar esquemas, endpoints o resultados de herramientas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zereraz/toolguard-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/zereraz/toolguard-4b-offline-grpo
- Dataset de evaluacion: https://huggingface.co/datasets/zereraz/toolguard-4b-eval
- Writeup de la competicion: https://zereraz-halo-competition-writeups.static.hf.space/ft-hf.html
