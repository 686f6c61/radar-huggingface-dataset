# parabol123654/odoo-coder-14b-lora

## Resumen

odoo-coder-14b-lora es un adaptador LoRA publicado por el usuario parabol123654 sobre el modelo base Qwen2.5-Coder-14B-Instruct. Su proposito es ensenar al modelo la sintaxis correcta segun la version de Odoo Community (14.0 a 20.0), cubriendo diferencias criticas como `attrs`/`states` frente a expresiones inline, `<tree>` frente a `<list>`, `kanban-box` frente a `card`, `name_get` frente a `_compute_display_name`, `group_operator` frente a `aggregator`, `_sql_constraints` frente a `models.Constraint`, `ir.model.access.csv` frente a `ir.access.csv` en 20.0, o `t-esc` frente a `t-out`.

El adaptador se entrena con QLoRA sobre la version cuantizada en NF4 del modelo base, con rango 16 y alpha 32, aplicado a las siete proyecciones de atencion y MLP. El conjunto de datos son 5.254 ejemplos sinteticos de chat en vietnamita e ingles, generados a partir de hechos extraidos del codigo fuente de Odoo Community y validados automaticamente con comprobadores de XML, Python y XPath, ademas de un escaneo de sintaxis prohibida por version.

Es relevante porque aborda un problema muy concreto del desarrollo sobre Odoo: la fragmentacion de sintaxis entre versiones, que provoca errores sutiles en modulos heredados. El adaptador pesa apenas 0,1 GB, se distribuye con licencia Apache-2.0 y existe una version GGUF Q4_K_M fusionada publicada por separado. No obstante, su ganancia desaparece cuando se integra dentro de un sistema RAG con recuperacion filtrada por version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-14B-Instruct |
| Parametros totales | 14B en el modelo base; el adaptador LoRA es de rango 16 sobre 7 proyecciones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador (heredada del modelo base Qwen2.5-Coder-14B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en QLoRA NF4; existe build GGUF Q4_K_M fusionado publicado aparte |
| Idiomas soportados | en, vi (segun metadatos y datos de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de 14.000 millones de parametros. El entrenamiento emplea QLoRA con cuantizacion NF4 del modelo base (version `unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit`), rango r=16, alpha=32, dropout 0,05 y adaptadores en las siete proyecciones de atencion y MLP. La programacion usa learning rate 1e-4 con decaimiento coseno, warmup del 3 %, batch efectivo de 16, longitud maxima de 1024 tokens y perdida solo sobre la completacion. El checkpoint publicado corresponde al paso 100 de 319 (aproximadamente 0,3 epocas, parada temprana con perdida de evaluacion de 0,030), entrenado en una unica RTX 5060 Ti de 16 GB en unos 20 minutos.

Los datos son 5.254 ejemplos sinteticos de chat en vietnamita e ingles que cubren siete versiones de Odoo. Cada ejemplo se genera a partir de hechos extraidos del codigo fuente de Odoo Community (nombres de modelos, campos, metodos y vistas estandar) y se autoverifica: la respuesta debe superar comprobadores de XML, Python y XPath, una comprobacion del fichero de accesos por version y un escaneo de sintaxis prohibida para esa version (por ejemplo, ausencia de `<tree>` en una respuesta para 18.0). No se usan textos de la documentacion de Odoo, ni codigo de Odoo Enterprise (se omiten modulos OEEL-1/OPL-1), ni codigo propietario. Los tipos de tarea incluyen herencia de vistas por XPath, sintaxis de vistas (invisible/readonly condicional, list, kanban, botones de estado), ORM (sobrescritura de metodos, display name, agregacion, restricciones, usuarios por grupo), derechos de acceso y reglas de registro, cron, acciones, QWeb, manifest y migracion de vistas entre versiones.

## Capacidades

- Generacion de codigo especifico de Odoo Community con sintaxis correcta por version (14.0 a 20.0).
- Herencia de vistas mediante XPath y parches de vistas con `position="before"`, `after`, `inside`, etc.
- Escritura de sintaxis de vistas: list, kanban, formulario, botones de estado, condiciones `invisible` y `readonly`.
- Desarrollo de ORM: sobrescritura de metodos, `_compute_display_name`, agregaciones, restricciones SQL, usuarios por grupo.
- Definicion de derechos de acceso y reglas de registro, incluido el cambio de nombre de fichero en 20.0 (`ir.access.csv`).
- Generacion de acciones, tareas cron, plantillas QWeb y manifiestos de modulo.
- Migracion de vistas y codigo entre versiones de Odoo.
- Conversacion multi-turno con plantilla de chat (rol system, user, assistant).
- Capacidades heredadas del modelo base Qwen2.5-Coder-14B-Instruct (generacion de texto, codigo general, matematicas), aunque el adaptador esta especializado y no las refuerza.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Migracion de modulos entre versiones de Odoo: dado un fragmento de vista o codigo de una version, el adaptador puede reescribirlo con la sintaxis de la version destino (por ejemplo, convertir `<tree>` a `<list>` al pasar a 17.0 o superior), lo que reduce el trabajo manual de actualizacion.
- Generacion de vistas heredadas por XPath: el modelo produce parches de herencia con el ancla y el campo nuevos correctamente colocados, tarea propensa a errores cuando se hace a mano y en la que el adaptador mejora respecto al base.
- Creacion de modulos nuevos para una version concreta: partiendo de una descripcion funcional, genera manifiesto, modelos ORM, vistas y fichero de accesos con la sintaxis correcta de esa version, util para prototipado rapido.
- Asistente de desarrollo en el IDE: integrado como autocompletado o chat contextual, ayuda a escribir modelos y vistas de Odoo sin consultar la documentacion de cada version, siempre indicando la version objetivo en el prompt de sistema.
- Revision de codigo de Odoo: el adaptador puede senalar sintaxis obsoleta o incorrecta para una version dada (por ejemplo, `attrs` en 18.0), actuando como comprobador semantico previo a la ejecucion de tests.
- Formacion y documentacion interna: generar ejemplos de codigo correcto por version para guias de equipo, ya que las respuestas son cortas y con formato de codigo mas hasta tres vinietas.
- Soporte en vietnamita e ingles: al haberse entrenado con preguntas en ambos idiomas, puede atender consultas de desarrollo de Odoo en esos idiomas, aunque no en castellano.

## Benchmarks y rendimiento

Los resultados publicados por el autor usan una evaluacion automatica de 0 a 1 con comprobadores de XML, Python y XPath y deteccion de sintaxis prohibida por version, con la misma cuantizacion Q4_K_M para ambos modelos y `--verify off`. Los modelos de evaluacion (sale.order, res.partner, account.move, etc., nueve en total) estan excluidos del entrenamiento.

| Conjunto | n | Qwen2.5-Coder-14B | + este LoRA |
|---|---:|---:|---:|
| Holdout 14.0 | 30 | 0,864 | 0,963 |
| Holdout 15.0 | 30 | 0,850 | 0,975 |
| Holdout 16.0 | 31 | 0,754 | 0,960 |
| Holdout 17.0 | 60 | 0,776 | 0,833 |
| Holdout 18.0 | 63 | 0,774 | 0,842 |
| Holdout 19.0 | 41 | 0,794 | 0,951 |
| Holdout 20.0 | 36 | 0,799 | 0,936 |
| Manual, tipos de tarea no vistos en entrenamiento | 49 | 0,867 | 0,891 |
| Total | 340 | 0,806 | 0,904 |

Dentro de un sistema RAG con recuperacion filtrada por version y prompt de reglas por version, el LoRA no aporta ganancia: 0,883 del base frente a 0,874 con LoRA sobre los mismos 340 elementos (manual: 0,912 frente a 0,898). El autor advierte que el holdout es mayoritariamente generado y comparte formas de pregunta con los datos de entrenamiento, por lo que sus ganancias son una cota superior; los 49 elementos manuales son la medida honesta de generalizacion.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Qwen2.5-Coder-14B-Instruct en precision completa requiere del orden de 28 GB en BF16/FP16 y unos 14 GB en cuantizacion de 8 bits.
- En cuantizacion de 4 bits (NF4 o GGUF Q4_K_M) el modelo fusionado cabe en GPUs de consumo con 16 GB de VRAM, como la RTX 5060 Ti usada en el entrenamiento o una RTX 4080/4090.
- Para inferencia en BF16 se recomienda una A100 40/80 GB, H100 o L40S; en una RTX 4090 de 24 GB cabe en 8 bits y en 4 bits con holgura.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, llama.cpp u Ollama con el build GGUF Q4_K_M publicado, y vLLM o TGI si se fusionan los pesos y se sirve en precision completa o cuantizada compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo de 0,3 epocas en una RTX 5060 Ti tardo unos 20 minutos, lo que da una idea del coste de ajuste, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| odoo-coder-14b-lora (este) | 14B base + LoRA r=16 | no disponible | Sintaxis Odoo 14.0-20.0 | Apache-2.0 | HF (adaptador y GGUF) |
| Qwen2.5-Coder-14B-Instruct | 14B | no disponible en esta ficha | Codigo general | Apache-2.0 | HF |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta ficha | Codigo general | Apache-2.0 | HF |
| Adaptadores LoRA especificos de dominio publicos | variable | variable | variable | variable | HF |

La comparacion directa con otros adaptadores de Odoo no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medida es de 0,806 a 0,904 en la evaluacion total del autor, con la salvedad de que la ganancia se anula en configuracion RAG.

## Limitaciones y advertencias

- Las respuestas son cortas y con formato de plantilla (codigo mas un maximo de tres vinietas), lo que limita su uso para explicaciones extensas.
- Modos de fallo observados: en ocasiones intercambia el ancla y el campo nuevo en bloques `<field name="…" position="before">`, o envuelve un parche de herencia en una raiz `<tree>`, especialmente cuando hay contexto recuperado largo en el prompt.
- Las ganancias en 17.0 y 18.0 son las mas pequenas, porque son las versiones mejor cubiertas por el modelo base.
- No sustituye la prueba del modulo en una instancia real de Odoo; la validacion automatica no garantiza correccion funcional.
- El holdout de evaluacion es mayoritariamente sintetico y comparte formas de pregunta con el entrenamiento, por lo que las cifras son una cota superior; la generalizacion real se mide mejor con los 49 elementos manuales (0,891).
- En un sistema RAG con recuperacion filtrada por version el adaptador no aporta mejora e incluso puede degradar ligeramente el resultado.
- Idiomas: solo ingles y vietnamita en los datos; no se garantiza calidad en castellano.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; puede inventar campos, metodos o nombres de fichero no existentes en la version solicitada.
- Licencia Apache-2.0 permite uso comercial, pero los datos derivan del codigo fuente de Odoo Community (LGPL-3) y no se redistribuyen ficheros fuente de Odoo; conviene revisar las obligaciones de LGPL-3 si se combina con codigo de Odoo.
- El autor no redistribuye codigo de Odoo Enterprise; no debe esperarse soporte para modulos OEEL-1/OPL-1.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/parabol123654/odoo-coder-14b-lora
- Build GGUF Q4_K_M fusionado: https://huggingface.co/parabol123654/odoo-coder-14b-GGUF
- Modelo base Qwen2.5-Coder-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct/blob/main/LICENSE
