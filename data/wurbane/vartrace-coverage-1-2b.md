# WUrbane/vartrace-coverage-1.2b

## Resumen

vartrace-coverage-1.2b es un repositorio de 16 modelos de 1.200 millones de parametros (1.208,1M no-embedding growth / 1.602,1M totales) publicados por WUrbane como artefactos de investigacion del benchmark RebindEval. El objetivo no es ofrecer un asistente generalista, sino comparar como divergen AdamW y Muon como optimizadores de fine-tuning en tareas de razonamiento simbolico con enlaces de variables (variable binding): problemas aritmeticos generados por reglas en los que hay que resolver el valor de una variable a partir de dependencias encadenadas.

Cada uno de los 16 checkpoints parte de un modelo preentrenado de 1.2B con AdamW o con Muon (96.000 millones de tokens de preentrenamiento) y se afina durante una epoca sobre la variante *coverage* de VarTrace, en la que tres cuartas partes de los eventos de entrenamiento usan asignaciones estables o permutadas y el cuarto restante usa asignaciones frescas que cubren o no pares rol-nombre presentes en los problemas de evaluacion Rebind. Esto permite medir si el modelo ejecuta el computo aprendido o si memoriza los nombres vistos en entrenamiento.

Su relevancia actual es metodologica: expone un protocolo reproducible de evaluacion de optimizadores en un regimen controlado, con 16 combinaciones (fuente AdamW/Muon × optimizador AdamW/Muon × nombres estables/permutados × pares cubiertos/no cubiertos), tres mundos de nombres distintos y registros de evaluacion publicados en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 32 capas, hidden size 1.536, MLP 6.144, 24 cabezas de atencion |
| Parametros totales | 1.602,1M (1,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; el ejemplo de la model card carga en float32) |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | `other`, con nombre `base-model-terms` (terminos del modelo base) |
| Formato de pesos | safetensors (libreria `transformers`); cada subcarpeta incluye `EXPORT.json` |

Datos adicionales relevantes: tamano del repositorio 102,5 GB, pipeline `text-generation`, 0 descargas y 0 likes en el momento de la consulta. Los modelos base son `OptimizerStudy/adamw_1.2b_4` (commit `573d75c184a5`) y `OptimizerStudy/muon_1.2b_4` (commit `4d7aac2618f2`).

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con decodificador de estilo Llama: 32 capas, dimension oculta de 1.536, intermedio MLP de 6.144 y 24 cabezas de atencion. Los checkpoints base se preentrenaron sobre 96.000 millones de tokens, uno con AdamW y otro con Muon, para aislar el efecto del optimizador en el preentrenamiento. Sobre cada uno de esos dos puntos de partida se aplica un fine-tune de una epoca con AdamW o con Muon, a tasas de aprendizaje distintas segun el modelo base y el optimizador empleado (3e-5, 3e-4, 3e-6 y 1e-4, respectivamente).

Los datos de fine-tuning provienen de VarTrace, variante *coverage*, un dataset sintetico de problemas de razonamiento generados por reglas en los que se declaran variables con asignaciones aritmeticas modulo 23 y se pregunta por el valor de una variable derivada. La variante *coverage* solo cambia los nombres que aparecen en el entrenamiento: el 75 % de los eventos usa asignaciones base estables o permutaciones que no colocan ningun nombre en un rol Rebind, y el 25 % restante usa asignaciones frescas que incluyen pares rol-nombre de los problemas de evaluacion (cobertura) o ninguno (sin cobertura). Se generan tres mundos con nombres distintos; este repositorio contiene el mundo 0.

La innovacion tecnica esta en el protocolo de evaluacion mas que en la arquitectura: RebindEval separa la evaluacion *Seen* (numeros nuevos) de la evaluacion *Rebind* (nombres de entrenamiento trasladados a roles que nunca ocuparon), de modo que un modelo que obtiene buenas puntuaciones en *Seen* pero cae en *Rebind* esta dependiendo de la memoria de nombres y no del algoritmo aprendido. El benchmark compara ademas la divergencia entre optimizadores, explicitamente refrendada en el titulo del paper *Same Fit, Different Bindings: Muon and AdamW Diverge on Variable Rebinding*.

## Capacidades

- Generacion de texto autoregresiva sobre prompts estructurados de razonamiento simbolico en ingles.
- Resolucion de problemas de asignacion de variables con aritmetica modular (modulo 23 en los ejemplos publicados), lo que equivale a un multi-step reasoning de unas pocas operaciones encadenadas.
- Seguimiento de instrucciones en formato de plantilla: declaracion de variables, pregunta y marca de solucion, con evaluacion sin ajuste de prompt.
- Capacidad de generalizar a numeros no vistos (*Seen*) y deja medir la transferencia a nombres nuevos en roles no vistos (*Rebind*).
- No dispone de tool calling, function calling, capacidades de agente, multimodalidad ni vision segun la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacity especial: ningun modo de razonamiento explicito (no hay etiquetas think ni formatos de pensamiento declarados) ni ventana de audio.

## Casos de uso

- Investigacion sobre optimizadores en fine-tuning: el repositorio permite reproducir la comparacion AdamW frente a Muon en un dominio acotado y controlado, con 16 checkpoints que barren fuente, optimizador, regimen de nombres y cobertura de pares.
- Evaluacion de memorizacion frente a ejecucion de algoritmos: ejecutando los problemas *Seen* y *Rebind* sobre cada subcarpeta se cuantifica si el modelo aprende la regla o recupera nombres de entrenamiento, un diagnostico directamente trasladable al estudio de copia y memorizacion en LLMs.
- Estudio de sensibilidad a la cobertura del conjunto de entrenamiento: comparar las subcarpetas `anchor_unc` con `anchor_cov` y `perm_unc` con `perm_cov` aisla el efecto de exponer el modelo a pares rol-nombre exactos frente a no hacerlo.
- Reproduccion de resultados academicos: los registros de evaluacion estan publicados en el dataset `WUrbane/rebindeval-results`, lo que permite contrastar puntuaciones sin necesidad de reentrenar.
- Pruebas de configuracion de inferencia en modelos de 1.2B: sirve como banco de pruebas en float32 con `transformers` para validar pipelines, plantillas y exportaciones sobre un modelo de tamano pequeno y prompt determinista.
- Analisis de sensibilidad a la tasa de aprendizaje: las cuatro tasas publicadas (3e-6, 3e-5, 3e-4 y 1e-4) permiten estudiar el impacto del learning rate en un dominio con metrica objetiva y unica (acierto exacto en la variable consultada).

No debe usarse como asistente conversacional ni para generacion de codigo o de texto abierto: el dominio de entrenamiento es sintetico y estrecho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza el paper (seccion *Same Fit, Different Bindings* y apendice *Coverage of Role-Name Pairs*) y el dataset de registros `WUrbane/rebindeval-results`, pero no se han incluido cifras concretas (MMLU, HumanEval, GSM8K ni medidas de RebindEval) en la informacion proporcionada, por lo que no se debe inferir ningun numero.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6,4 GB en float32 para 1.602,1M de parametros sin overhead de activaciones y KV cache; aproximadamente 3,2 GB en fp16/bf16 y entre 1,0 y 2,0 GB en cuantizaciones de 4-8 bits, si bien la model card solo documenta la carga en float32.
- GPU recomendadas: el modelo cabe con holgura en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4090 o superiores; tambien en A100 y H100 aunque estas quedan muy sobradas.
- Cabe en GPU de consumo: si, con 6 GB o mas en fp32 y con configuraciones de cuantizacion de 4-8 bits en tarjetas de 4 GB si el runtime lo soporta.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soportado y documentado, con carga por `subfolder` para seleccionar uno de los 16 checkpoints); vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible, y ademas el repo contiene 16 modelos completos en subcarpetas, no un unico punto de carga, lo que complica el despliegue convencional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WUrbane/vartrace-coverage-1.2b | 1,6B totales / 1.208,1M no-embedding | no disponible | no disponible (artefacto de benchmark) | base-model-terms | Repo de 16 checkpoints en subcarpetas |
| OptimizerStudy/adamw_1.2b_4 | misma arquitectura (modelo base 1.2B) | no disponible | preentrenado en 96B tokens | no disponible | HF como modelo base |
| OptimizerStudy/muon_1.2b_4 | misma arquitectura (modelo base 1.2B) | no disponible | preentrenado en 96B tokens | no disponible | HF como modelo base |
| Otros modelos 1.2B del benchmark RebindEval | misma arquitectura | no disponible | no disponible | coleccion RebindEval | Coleccion de 23 repositorios de WUrbane |

La comparacion natural es con sus propios modelos base y con las otras variantes del benchmark (coleccion `WUrbane/rebindeval-models`). No se han encontrado en la informacion proporcionada comparaciones con modelos generalistas de tamano similar.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo resuelve problemas sinteticos de asignacion de variables con aritmetica modular; la generacion de texto general, codigo, matematicas abiertas o dialogos multiespera no forman parte de su entrenamiento.
- Riesgo de memorizacion: el propio diseno del benchmark sugiere que parte de las mejoras pueden deberse a recordar pares rol-nombre y no a ejecutar el algoritmo; no debe extrapolarse su acierto a problemas con configuracion distinta.
- Riesgo de alucinacion relevante en prompts fuera de dominio: al ser un modelo pequeno ajustado sobre datos sinteticos, producira salidas plausible pero incorrecta en tareas genericas.
- Solo ingles declarado y nombrado en ingles; no hay garantia de comportamiento en otros idiomas.
- Licencia `other` con terminos del modelo base (`base-model-terms`): las condiciones exactas no estan detalladas en la informacion disponible y pueden imponer restricciones al uso comercial, por lo que es necesario revisar los terminos de los modelos de origen antes de cualquier despliegue.
- Carga practica: el repositorio pesa 102,5 GB y contiene 16 modelos completos; es necesario seleccionar una subcarpeta concreta y no se puede cargar como un unico checkpoint estandar.
- Contexto maximo no declarado: no se indica `max_position_embeddings`, por lo que no hay garantia documentada para prompts largos.
- Sin soporte declarado de tool calling, agentes ni multimodalidad; no se debe asumir.
- Metadatos pobres: 0 descargas, 0 likes y sin informacion de cuantizaciones oficiales reducen las garantias de mantenimiento o soporte por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/vartrace-coverage-1.2b
- Pagina del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Codigo en GitHub: https://github.com/WenbinWang12/RebindEval
- Coleccion de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset de registros de evaluacion: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_1.2b_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_1.2b_4
