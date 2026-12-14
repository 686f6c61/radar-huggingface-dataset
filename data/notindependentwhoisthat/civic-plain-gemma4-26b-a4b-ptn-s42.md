# notindependentwhoisthat/civic-plain-gemma4-26b-a4b-ptn-s42

## Resumen

El modelo `notindependentwhoisthat/civic-plain-gemma4-26b-a4b-ptn-s42` es un adaptador LoRA publicado por el usuario notindependentwhoisthat como participacion en la White Circle Halo Competition. Se trata de un ajuste fino sobre el modelo base `google/gemma-4-26B-A4B-it` (un modelo de la familia Gemma 4 con arquitectura MoE, 26 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos, segun la nomenclatura A4B). El objetivo concreto del adaptador es reescribir paginas web civicas estadounidenses en ingles a un lenguaje llano en espanol y chino simplificado, manteniendo fidelidad al contenido original y cumpliendo restricciones de politica.

El adaptador se entrena con GRPO offline (Halo offline GRPO), un esquema de optimizacion por refuerzo con recompensas multiples (faithfulness, readability, policy), usando LoRA de rango 32 sobre las capas de atencion. La relevancia de esta ficha es doble: por un lado documenta un caso de uso muy especifico (traduccion y simplificacion civica multilingue con restricciones de fidelidad); por otro, ilustra el uso de GRPO con restricciones sobre un modelo base grande y con licencia Gemma, un patron cada vez mas comun en competiciones de alineamiento.

La publicacion es muy reciente (diciembre de 2026), no tiene descargas ni likes, y el repositorio pesa solo 0,1 GB, lo que confirma que contiene unicamente los pesos del adaptador LoRA, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32 sobre atencion) sobre modelo base transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | No disponible para el adaptador; el modelo base es de 26B totales (segun nomenclatura del ID) |
| Parametros activos | No disponible para el adaptador; el modelo base es A4B (~4B activos, segun nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | es, zh, en (espanol, chino simplificado, ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre las capas de atencion del modelo base Gemma 4 26B-A4B-it. No se modifica ni se distribuye el modelo base; el repositorio contiene unicamente los pesos del adaptador (0,1 GB), lo que es coherente con un rango 32 sobre un subconjunto de modulos de atencion. El entrenamiento se realizo con Halo offline GRPO durante una epoca (112 pasos de optimizacion) con semilla 42, brazo `ptn`.

La innovacion metodologica principal es el uso de GRPO offline con multiples recompensas: fidelidad (faithfulness, evaluada con un lector LLM), legibilidad (readability, evaluada automaticamente) y politica (policy, presumiblemente un filtro de cumplimiento). El dataset de entrenamiento esta publicado como `notindependentwhoisthat/civic-plain-qa` (fichero `offline_grpo_ptn.jsonl`). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de SFT o DPO. El codigo del entrenamiento esta disponible en el repositorio de GitHub `ltong4867/halo` (rama `ft-gemma`).

## Capacidades

- Generacion de texto en espanol, chino simplificado e ingles, con foco en reescritura en lenguaje llano de contenido civico.
- Traduccion y simplificacion simultaneas: convierte paginas civicas en ingles a versiones en espanol y chino simplificado de lectura facil.
- Control de fidelidad: el entrenamiento con GRPO penaliza desviaciones respecto al contenido original (faithfulness evaluada con LLM).
- Cumplimiento de politica: el modelo incorpora una recompensa de policy que busca mantener el contenido dentro de limites aceptables.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Traduccion de avisos y formularios civicos: el adaptador reescribe paginas de administracion local estadounidense en espanol y chino simplificado en lenguaje llano, util para oficinas de atencion al ciudadano que necesitan versiones accesibles sin reescribir manualmente cada documento.
- Accesibilidad linguistica en servicios publicos: permite generar versiones de lectura facil para poblaciones con baja alfabetizacion o hablantes no nativos, manteniendo la fidelidad al texto oficial mediante la recompensa de faithfulness.
- Localizacion de contenido civico a escala: integrado en un pipeline de publicacion web, el adaptador puede procesar lotes de paginas y producir borradores en dos idiomas que luego revisa un humano.
- Generacion de resumenes simplificados de normativa: a partir de un texto legal o administrativo, el modelo produce una version en lenguaje llano que respeta las restricciones de politica, util para portales de transparencia.
- Prototipado de asistentes civicos multilingues: sirve como componente de reescritura dentro de un chatbot que responde en espanol o chino a partir de fuentes oficiales en ingles.
- Investigacion en alineamiento con GRPO: el adaptador y su dataset asociado permiten reproducir experimentos de GRPO offline con recompensas multiples y comparar brazos (`ptn`, `fixed`, `lagrangian`) sobre el mismo modelo base.
- Evaluacion de fidelidad en traduccion automatica: el esquema de evaluacion con lector LLM y las metricas publicadas sirven como referencia para medir faithfulness en tareas de reescritura controlada.

## Benchmarks y rendimiento

La model card publica resultados en los splits de validacion (n=114) y test (n=624). Las metricas son faithfulness, readability, policy, "both constraints met" y primary. Se reproduce la tabla tal como aparece en la informacion proporcionada.

| Split | Modelo | n | Faithfulness | Readability | Policy | Both constraints met | Primary |
|---|---|---|---|---|---|---|---|
| val | base | 114 | 0.941 | 0.161 | 0.974 | 0.754 | 0.128 |
| val | fixed-s42 | 114 | 0.929 | 0.161 | 0.982 | 0.781 | 0.128 |
| val | fixed-s43 | 114 | 0.945 | 0.168 | 0.969 | 0.693 | 0.119 |
| val | ptn-s42 | 114 | 0.927 | 0.170 | 0.965 | 0.754 | 0.128 |
| val | ptn-s43 | 114 | 0.949 | 0.182 | 0.969 | 0.746 | 0.146 |
| val | lagrangian-s42 | 114 | 0.936 | 0.170 | 0.972 | 0.763 | 0.139 |
| val | lagrangian-s43 | 114 | 0.938 | 0.188 | 0.977 | 0.754 | 0.137 |
| test | base | 624 | 0.902 | 0.205 | 0.985 | 0.760 | 0.156 |
| test | base2 | 624 | 0.903 | 0.192 | 0.984 | 0.760 | 0.147 |
| test | lagrangian-s42 | 624 | 0.908 | 0.205 | 0.985 | 0.771 | 0.157 |
| test | lagrangian-s43 | 624 | 0.901 | 0.207 | 0.987 | 0.752 | 0.152 |

Lectura de los datos: el adaptador `ptn-s42` (el publicado) obtiene en validacion una readability de 0,170 frente a 0,161 del base, con una faithfulness ligeramente inferior (0,927 frente a 0,941). En test no se publican resultados del brazo `ptn-s42`; los brazos `lagrangian` son los que aparecen en test. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (0,1 GB); para inferencia es necesario cargar el modelo base `google/gemma-4-26B-A4B-it`, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- Al ser un modelo base MoE de 26B totales con ~4B activos, la VRAM necesaria depende de la cuantizacion y del backend; no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base, cabria esperar GPUs de datacenter (A100, H100) o consumer de gama alta con cuantizacion, pero no se confirma en la model card.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), vLLM, llama.cpp, Ollama o TGI no se mencionan en la model card; la libreria declarada es `peft`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card solo compara el adaptador con el modelo base y con otros brazos del mismo experimento (`fixed`, `lagrangian`), no con modelos externos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| civic-plain-gemma4-26b-a4b-ptn-s42 (este) | Adaptador LoRA sobre base 26B/A4B | No disponible | Ver tabla de benchmarks (readability 0,170 en val) | gemma | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales, ~4B activos | No disponible | Readability 0,161 en val | gemma | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La legibilidad (readability) se evalua de forma automatica por maquina, no por lectores humanos; los valores pueden no reflejar la calidad real percibida.
- La fidelidad (faithfulness) se evalua con un lector LLM, lo que introduce sesgo del propio evaluador y no garantiza ausencia de errores factuales.
- Los resultados publicados en test no incluyen el brazo `ptn-s42` (el adaptador publicado); solo aparecen `base`, `base2`, `lagrangian-s42` y `lagrangian-s43`. La comparacion directa del adaptador publicado en test no esta disponible.
- El modelo esta disenado para reescritura de contenido civico en ingles a espanol y chino simplificado; su uso fuera de ese dominio no esta validado.
- Las salidas no constituyen asesoramiento legal; el propio autor recomienda verificar los detalles contra la pagina oficial.
- La licencia es Gemma Terms of Use, que impone restricciones de uso comercial y de redistribucion; es necesario revisar los terminos antes de un despliegue en produccion.
- El adaptador tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion externa.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma mas alla de las indicadas.
- El modelo base pertenece a la familia Gemma 4; cualquier limitacion del base (sesgos de entrenamiento, idiomas cubiertos, contexto maximo) se hereda en el adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/notindependentwhoisthat/civic-plain-gemma4-26b-a4b-ptn-s42
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/notindependentwhoisthat/civic-plain-qa
- Codigo (Halo, rama ft-gemma): https://github.com/ltong4867/halo/tree/ft-gemma
- White Circle Halo Competition: no disponible en la informacion proporcionada.
