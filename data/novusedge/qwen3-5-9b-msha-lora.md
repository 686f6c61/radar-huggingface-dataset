# NovusEdge/Qwen3.5-9B-msha-LoRA

## Resumen

Qwen3.5-9B-msha-LoRA es un adaptador LoRA (PEFT) desarrollado por NovusEdge que especializa el modelo base Qwen3.5-9B en la codificacion automatica de partes de accidente minero segun el esquema de la Mine Safety and Health Administration (MSHA) de Estados Unidos. El modelo recibe la narrativa en lenguaje natural de un accidente, lesion o enfermedad ocurrida en una mina y devuelve un unico objeto JSON con seis codigos MSHA normalizados, lo que elimina la necesidad de un codificador humano en tareas de clasificacion normativa repetitiva.

El adaptador resuelve un problema muy concreto de extraccion de informacion estructurada: mapear texto libre y ruidoso a un vocabulario cerrado de codigos oficiales (35 tipos de accidente, 94 fuentes de lesion, 30 naturalezas, 42 partes del cuerpo, 69 actividades y 11 grados de lesion). Frente al modelo base con prompting exhaustivo de todos los codigos permitidos, el LoRA mejora la precision media por campo del 47,9 % al 73,0 % y el acierto exacto de registro del 1,6 % al 23,0 % sobre las mismas 500 filas de test.

Se trata de un adaptador pequeno (repo de 0,1 GB) sobre un modelo de 9B parametros, entrenado en 42 minutos sobre una unica NVIDIA A100-SXM4-40GB. Su relevancia radica en que demuestra que el ajuste fino ligero sobre un modelo generalista puede superar ampliamente al prompting con listas de codigos en tareas de codificacion regulatoria de dominio cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B; el modelo base usa la clase `AutoModelForImageTextToText` |
| Parametros totales | no disponible (adaptador; el base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con Unsloth sobre el modelo base Qwen3.5-9B, un transformer de 9.000 millones de parametros. El adaptador modifica las capas del modelo base para especializarlo en una tarea de extraccion de informacion con salida JSON estructurada de seis campos. Se entreno con el modo de razonamiento (thinking) desactivado y con un unico system prompt de una linea que no incluye la lista de codigos: el adaptador aprende el vocabulario de codigos durante el entrenamiento, lo que reduce drasticamente la longitud del prompt en inferencia frente al enfoque de prompting exhaustivo.

El conjunto de datos de entrenamiento son partes de accidente de la MSHA (Accident Injuries 2010-2025). El entrenamiento completo duro 42 minutos en una NVIDIA A100-SXM4-40GB. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo con decodificacion greedy, thinking desactivado y sobre un test set de 1.991 filas (con una comparacion base vs. LoRA sobre las primeras 500 filas). Una innovacion practica destacable es el tratamiento de valores raros: los codigos vistos en menos de 20 filas de entrenamiento se mapean a `Other`, y cuando el tipo de accidente es `44` (sin lesion) los campos de fuente, naturaleza, parte del cuerpo y actividad se rellenan con `none`.

## Capacidades

- Extraccion de informacion estructurada: convierte narrativas de accidentes mineros en un objeto JSON con seis codigos MSHA.
- Codificacion normativa cerrada: maneja vocabularios de 35, 94, 30, 42, 69 y 11 valores para los seis campos respectivamente.
- Salida JSON estricta: en la evaluacion, el 0,0 % de las respuestas fueron JSON invalido.
- Restriccion al vocabulario permitido: el 0,0 % de los codigos emitidos quedaron fuera de la lista permitida (frente al 0,9 % del modelo base).
- Generacion de texto en ingles: hereda las capacidades generales del base Qwen3.5-9B, aunque el adaptador esta especializado.
- Razonamiento desactivado por diseno: el adaptador se entreno y evaluo con thinking off, por lo que no se recomienda activar el modo de razonamiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio especificas del adaptador.

## Casos de uso

- Codificacion automatica de partes de accidente en minas: el modelo lee la narrativa libre de un parte MSHA y devuelve los seis codigos oficiales listos para insertar en la base de datos regulatoria, sustituyendo la codificacion manual.
- Triaje y pre-rellenado en sistemas de gestion de seguridad: integrar el adaptador en el flujo de alta de un incidente para proponer los codigos al inspector, que solo revisa y confirma, reduciendo el tiempo por parte.
- Analisis estadistico de siniestralidad: procesar lotes historicos de narrativas (2010-2025) para generar variables codificadas consistentes y alimentar estudios epidemiologicos o dashboards de seguridad minera.
- Auditoria de codificaciones existentes: pasar narrativas ya codificadas por el modelo y comparar con los codigos registrados para detectar discrepancias o errores de clasificacion.
- Normalizacion de datos multi-fuente: unificar partes de distintas minas o epocas que llegan en formatos y redacciones heterogeneas hacia un esquema MSHA comun.
- Extraccion de informacion en pipelines ETL: usar el modelo como paso de extraccion dentro de un pipeline que parsea el JSON resultante y valida cada codigo contra la lista permitida antes de persistir.
- Investigacion sobre ajuste fino ligero: servir como referencia reproducible (codigo en `NovusEdge/finetune-lifeboat`) para adaptar modelos generalistas a dominios regulatorios con LoRA y presupuesto de una sola GPU A100.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el test set de MSHA Accident Injuries 2010-2025.

Comparacion base vs. LoRA sobre las mismas 500 filas de test:

| Campo | Codigo mayoritario de train | Modelo base | LoRA |
|---|---|---|---|
| accident_type | 8,4 % | 38,4 % | 76,4 % |
| injury_source | 9,8 % | 30,8 % | 69,6 % |
| nature_injury | 29,6 % | 68,2 % | 78,6 % |
| injured_body_part | 17,2 % | 69,8 % | 81,8 % |
| activity | 19,6 % | 43,0 % | 69,0 % |
| degree_injury | 34,2 % | 37,0 % | 62,6 % |
| Media de campos | 19,8 % | 47,9 % | 73,0 % |
| Registro exacto | 0,0 % | 1,6 % | 23,0 % |
| Codigos fuera de lista | n/a | 0,9 % | 0,0 % |
| Respuestas JSON invalidas | n/a | 0,0 % | 0,0 % |

LoRA sobre el test set completo (1.991 filas):

| Campo | Codigo mayoritario de train | LoRA | Macro-F1 LoRA |
|---|---|---|---|
| accident_type | 8,8 % | 75,7 % | 0,631 |
| injury_source | 12,2 % | 70,7 % | 0,605 |
| nature_injury | 28,1 % | 77,5 % | 0,605 |
| injured_body_part | 17,1 % | 82,0 % | 0,623 |
| activity | 19,7 % | 70,0 % | 0,437 |
| degree_injury | 33,2 % | 63,5 % | 0,610 |
| Registro exacto | 0,0 % | 24,1 % | no disponible |
| Media de campos | no disponible | 73,2 % | no disponible |

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA sobre un modelo de 9B, la inferencia requiere cargar el base completo; en bfloat16 se estima en torno a 18-20 GB de VRAM, aunque no se publica una cifra oficial.
- GPU recomendadas: el autor entreno en una NVIDIA A100-SXM4-40GB; para inferencia son adecuadas A100, H100 o L40S por holgura de memoria.
- GPU de consumo: un base de 9B en bfloat16 no cabe en GPUs de 8-12 GB; con cuantizacion de 4 bits podria caber en una RTX 4090 (24 GB) o similar, aunque no se documenta soporte de cuantizacion para este adaptador.
- Opciones de despliegue: transformers + peft (metodo documentado con `AutoModelForImageTextToText` y `PeftModel`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El entrenamiento completo tardo 42 minutos en una A100-40GB, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-msha-LoRA | adaptador sobre 9B | no disponible | Codificacion MSHA | apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | Proposito general | no disponible | Hugging Face |
| Codigo mayoritario de train (baseline trivial) | n/a | n/a | Codificacion MSHA | n/a | n/a |

El modelo base Qwen3.5-9B, con prompting exhaustivo de todos los codigos permitidos, obtiene un 47,9 % de precision media por campo y un 1,6 % de registro exacto, frente al 73,0 % y 23,0 % del adaptador. El baseline trivial de responder siempre el codigo mas frecuente de entrenamiento alcanza un 19,8 % de media de campos y un 0,0 % de registro exacto. No se dispone de informacion sobre otros adaptadores especializados comparables.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador solo esta entrenado para codificar narrativas MSHA en ingles; su uso fuera de ese dominio degrada la calidad y no debe tratarse como un modelo generalista.
- Idioma: solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinacion de codigos: aunque en evaluacion el 0,0 % de codigos quedaron fuera de la lista, el autor advierte que es posible y recomienda validar cada codigo contra la lista permitida antes de usarlo.
- Registro exacto bajo: solo el 24,1 % de los registros completos son correctos en todas las filas, por lo que requiere revision humana en flujos criticos.
- Campo `activity` con peor rendimiento: macro-F1 de 0,437, muy por debajo del resto de campos.
- Carga incorrecta silenciosa: si se carga el base con `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText`, PEFT avisa de claves faltantes y el adaptador no tiene efecto; es un error facil de cometer en produccion.
- Modo de razonamiento: debe usarse con thinking desactivado y con el system prompt exacto de entrenamiento; activar thinking o cambiar el prompt puede alterar los resultados.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B, no detallada en la informacion disponible.
- Datos no verificados: los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/NovusEdge/Qwen3.5-9B-msha-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo de entrenamiento y evaluacion: https://github.com/NovusEdge/finetune-lifeboat (carpeta `verticals/`)
