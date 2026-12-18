# weights-zip/weights.zip_Qwen3.5-0.8_physics

## Resumen

`weights-zip_Qwen3.5-0.8B-Physics` es un checkpoint experimental de 0,8 mil millones de parametros construido sobre la arquitectura `qwen3_5`, publicado por el usuario `weights-zip` en Hugging Face. Su rasgo diferencial es que, segun la model card, no reutiliza ningun peso preentrenado de `Qwen3.5-0.8B`: el 99,9849% de los elementos de peso difieren del modelo base y el autor afirma haberlo generado desde cero en 70 minutos en una unica GPU de consumo mediante un proceso propietario de generacion de pesos.

El modelo esta especializado en fisica y matematicas estructuradas, concretamente en cinematica relativista (relatividad especial de Einstein) y aritmetica entera paso a paso. La model card reporta una precision del 87,5% (7/8) frente al 25,0% (2/8) del `Qwen3.5-0.8B` base en problemas ineditos de 1 cuerpo y 2 naves, con trazas de razonamiento que cierran de forma natural y latencias de 2 a 4 segundos por problema.

Es relevante ahora como ejemplo de una tendencia emergente: checkpoints hiperespecializados de bajo coste computacional que no aspiran a ser asistentes generalistas, sino a resolver una familia acotada de tareas con mucha mayor fiabilidad y velocidad que el modelo base del que derivan. Conviene tratarlo como una curiosidad tecnica y un banco de pruebas, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (transformer, segun tags del Hub) |
| Parametros totales | 873.438.784 (0,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de 16 bits segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (488 tensores, 1,75 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de identificarla como `qwen3_5` y de detallar el numero de tensores (488) y el tamano del fichero de pesos (1,75 GB en `.safetensors`). No se especifican numero de capas, dimensiones de atencion, tipo de atencion ni funcion de activacion. Tampoco se documenta el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

El punto tecnico destacable es la procedencia de los pesos. El autor afirma que el 99,9849% de los elementos de peso en 16 bits difieren del modelo base, que el 51,1965% de los 13.975.062.016 bits IEEE-754 en bruto son distintos (compatible con la distancia esperada de dos flujos de bits independientes, en torno al 50%) y que los espectros de valores singulares normalizados de las capas 0, 3, 11 y 23 presentan distancias L2 de 0,2516, 0,1737, 0,1783 y 0,2343, lo que descartaria permutaciones u rotaciones ortogonales de la matriz original. Estas afirmaciones son del autor y no han sido verificadas de forma independiente en la informacion disponible.

## Capacidades

- Generacion de texto con modo de razonamiento activable (`enable_thinking=True`), que produce trazas de pensamiento delimitadas por etiquetas think.
- Resolucion de problemas de relatividad especial: adicion relativista de velocidades, transformacion entre marcos de referencia y calculo de energia cinetica relativista.
- Aritmetica entera paso a paso y matematicas estructuradas de tipo procedimental.
- Formato de respuesta forzado mediante instrucciones del tipo "Answer with only the answer", sin explicacion adicional.
- Cierre natural de la traza de razonamiento: la model card reporta 100% de cierres naturales en los 8 problemas evaluados, con 123 a 240 tokens de pensamiento.
- Procesamiento de imagen y texto segun el tag `image-text-to-text` del Hub, aunque la model card no documenta ninguna capacidad multimodal concreta.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a un unico paso de razonamiento fisico.
- Capacidades multilingues: no disponibles; la model card solo muestra ejemplos en ingles.

## Casos de uso

- Verificacion automatica de ejercicios de relatividad especial en entornos docentes: el modelo resuelve problemas de energia cinetica relativista con precision reportada del 87,5% en 2 a 4 segundos, lo que permite corregir lotes grandes de enunciados en una GPU de consumo.
- Generacion de problemas resueltos para bancos de preguntas de fisica: dado un enunciado plantilla con velocidades y energias en reposo parametrizables, el modelo produce la respuesta entera y la traza de razonamiento intermedia, util para construir conjuntos de datos sinteticos etiquetados.
- Integracion como componente especialista dentro de un pipeline mayor: un modelo generalista clasifica la consulta y, si detecta fisica relativista, delega en este checkpoint, que responde en menos de 4 segundos frente a los mas de 100 segundos del modelo base agotando el presupuesto de pensamiento.
- Pruebas de regresion de infraestructura de inferencia: su tamano de 0,8 B y su tiempo de respuesta acotado lo convierten en un candidato comodo para validar despliegues con `transformers`, vLLM u Ollama antes de mover modelos de decenas de miles de millones de parametros.
- Investigacion sobre generacion de pesos desde cero: el checkpoint sirve como caso de estudio reproducible para medir distancias espectrales y de bits frente a un modelo base, con cifras concretas publicadas por el autor.
- Demostracion de razonamiento con presupuesto de tokens ajustado: permite comparar el comportamiento de un modelo que cierra la traza de pensamiento de forma natural frente a uno que agota el limite de 5.000 tokens sin terminar, en un escenario de laboratorio controlado.

## Benchmarks y rendimiento

Los unicos datos disponibles son los problemas ineditos de relatividad especial publicados en la model card, evaluados con `enable_thinking=True`, presupuesto de 5.000 tokens de pensamiento y `do_sample=False`.

| Problema | Respuesta correcta | `weights-zip_Qwen3.5-0.8B-Physics` | Base `Qwen3.5-0.8B` |
|---|---|---|---|
| 2 naves, 0,8c vs 0,6c, 60 GeV | 125 | 125 (PASS, 240 tokens, 4,0 s) | FAIL (5.000 tokens agotados, 110,6 s) |
| 2 naves, 0,5c vs 0,5c, 54 GeV | 36 | 36 (PASS, 146 tokens, 2,6 s) | FAIL (5.000 tokens agotados, 111,0 s) |
| 2 naves, 0,6c vs 0,6c, 40 GeV | 45 | 45 (PASS, 139 tokens, 2,3 s) | FAIL (5.000 tokens agotados, 107,0 s) |
| Ion pesado a 12/13c, 65 GeV | 104 | 104 (PASS, 123 tokens, 2,9 s) | FAIL (5.000 tokens agotados, 110,5 s) |
| Proton a 0,96c, 49 GeV | 126 | 126 (PASS, 185 tokens, 3,5 s) | FAIL (5.000 tokens agotados, 104,8 s) |
| 2 naves, 0,8c vs 0,6c, 36 GeV | 75 | 75 (PASS, 3,7 s) | FAIL (5.000 tokens agotados) |

Resumen agregado reportado por el autor: 87,5% (7/8) de precision y 100% (8/8) de cierres naturales de la traza de pensamiento, frente a 25,0% (2/8) y 0% de cierres naturales en el modelo base. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: en torno a 1,75 GB solo de pesos, mas la cache KV; con contexto corto cabe holgadamente en 4 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, alrededor de 0,5 GB. Los tipos de cuantizacion concretos no estan documentados en la informacion disponible.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente; el autor menciona haber realizado la generacion de pesos en una unica GPU de consumo, sin especificar el modelo.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama baja y media como RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: la model card proporciona un ejemplo con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`). El tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints gestionados. No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput reportados: 2,3 a 4,0 segundos por problema en los ejemplos de la model card, con trazas de 123 a 240 tokens de pensamiento, lo que implica una velocidad de generacion superior a 60 tokens por segundo segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en relatividad (8 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `weights-zip_Qwen3.5-0.8B-Physics` | 0,8 B | no disponible | 87,5% (7/8), cierre natural 100% | Apache 2.0 | Hugging Face, 163 descargas, 2 likes |
| `Qwen3.5-0.8B` (base) | 0,8 B | no disponible | 25,0% (2/8), cierre natural 0% | Apache 2.0 (segun el modelo base) | Hugging Face |
| Modelos generalistas de 0,5 a 1 B (p. ej. familias Llama, Gemma, Qwen de ese rango) | 0,5 a 1 B | 4.000 a 32.000 tokens segun modelo | no disponible | variables segun modelo | Hugging Face |

La comparativa con alternativas generalistas de la misma escala no puede cuantificarse porque la informacion disponible solo incluye mediciones frente al modelo base `Qwen3.5-0.8B`. Los datos de contexto, cuantizacion y capacidades generales de esos modelos alternativos no se han proporcionado.

## Limitaciones y advertencias

- Especializacion muy estrecha: la model card indica explicitamente que el checkpoint no incluye un corpus general de preentrenamiento web, ni chat abierto, ni codigo. Fuera de fisica relativista y aritmetica estructurada su utilidad es dudosa.
- El proceso de generacion de pesos es propietario y no verificable con la informacion disponible; las afirmaciones de procedencia desde cero (porcentajes de bits y distancias espectrales) provienen unicamente del autor.
- La evaluacion se limita a 8 problemas, un tamano de muestra muy pequeno que no permite extraer conclusiones estadisticas robustas.
- Riesgo de alucinacion en consultas fuera de dominio: al carecer de un corpus general, es esperable que produzca respuestas plausibles pero incorrectas en temas ajenos a la fisica relativista.
- Idiomas soportados no documentados; los ejemplos de la model card estan exclusivamente en ingles, por lo que el rendimiento en castellano es desconocido.
- Longitud de contexto no documentada, lo que impide planificar conversaciones multi-turno o documentos largos.
- Requiere activar el modo de razonamiento y anadir la instruccion "Answer with only the answer" para obtener los resultados reportados; sin esas condiciones el comportamiento no esta caracterizado.
- Aunque la licencia es Apache 2.0, la ausencia de documentacion sobre el origen de los datos de entrenamiento impide evaluar riesgos de cumplimiento en un entorno comercial regulado.
- El tag `image-text-to-text` del Hub sugiere capacidades multimodales no documentadas en la model card; no deben asumirse en produccion.
- Repositorio con muy poca traccion (163 descargas, 2 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento ni de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weights-zip/weights.zip_Qwen3.5-0.8_physics
- Sitio del autor: https://weights.zip
- No se han encontrado en la informacion proporcionada articulos, papers, repositorios de codigo ni demos adicionales.
