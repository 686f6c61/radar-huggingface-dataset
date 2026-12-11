# prajwalkoneri-ml/adaption_code_tutor_instructions

## Resumen

adaption_code_tutor_instructions es un adaptador LoRA (PEFT) construido sobre el modelo base google/gemma-3-4b-pt. Lo desarrolla el usuario prajwalkoneri-ml mediante AutoScientist, la plataforma de entrenamiento de Adaption Labs, aplicando un ajuste supervisado (SFT) sobre un dataset de instrucciones orientado a la tutoria de codigo. No es un modelo completo, sino un conjunto de pesos de bajo rango que deben fusionarse con el modelo base Gemma 3 de 4.000 millones de parametros para su uso.

El objetivo del adaptador es especializar el modelo base en tareas de ensenanza y asistencia de programacion: explicar conceptos, resolver dudas de codigo y responder en formato instruccion-respuesta. El entrenamiento se realizo sobre 19.302 filas con un 40 % de contenido de codigo y un 14 % de tecnologia, complementado con dominios como educacion academica, matematicas y ciencia.

Es relevante como ejemplo de flujo de especializacion ligera: un adaptador de 0,3 GB que modifica el comportamiento de un modelo de 4B sin necesidad de reentrenar los pesos completos. Su publicacion es muy reciente (diciembre de 2026) y no cuenta aun con descargas ni validacion externa, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de google/gemma-3-4b-pt) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=32, alpha=64 y dropout=0 sobre los modulos k_proj, q_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Gemma 3 de 4B. El entrenamiento fue SFT en formato instruccion, con 3 epocas, learning rate 1e-5, scheduler coseno (0,5 ciclos), warmup ratio 0,05, weight decay 0,01, max_grad_norm 1 y train_on_inputs desactivado. El batch size se fijo en "max" segun la configuracion de AutoScientist.

Los datos de entrenamiento suman 19.302 filas con la siguiente distribucion por dominio: codigo 40 %, tecnologia 14 %, educacion academica 11 %, how-to 10 %, matematicas 5 %, ciencia 5 %, cultura 2 %, historia 2 %, medicina 2 %, gobernanza 2 %, empresa 2 % y escritura-edicion-comunicacion 2 %. No se documenta el numero de tokens ni si hubo etapas de RLHF o DPO; el pipeline declarado es exclusivamente SFT con LoRA.

## Capacidades

- Generacion de texto en formato instruccion-respuesta mediante la plantilla `### Instruction:` / `### Response:`.
- Tutoria de codigo: explicacion de conceptos de programacion y resolucion de dudas tecnicas, dado el peso del dominio code (40 %) y technology (14 %) en el entrenamiento.
- Razonamiento basico y respuesta a preguntas de matematicas y ciencia (5 % cada uno en el dataset).
- Respuestas de tipo how-to y divulgacion en educacion academica.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se documenta vision ni audio, aunque el modelo base Gemma 3 dispone de variantes multimodales; este adaptador se entrena sobre la variante de texto.

## Casos de uso

- Tutoria de programacion para principiantes: el adaptador responde a preguntas en formato instruccion explicando conceptos de codigo, aprovechando el 40 % de datos del dominio code para ofrecer explicaciones paso a paso.
- Asistente de dudas en cursos online: integrado en una plataforma educativa, responde consultas de alumnos sobre ejercicios de programacion y tecnologia en ingles.
- Generacion de material didactico: produce explicaciones y ejemplos de codigo para apuntes o guiones de clase, dado el peso de los dominios academic-education y how-to.
- Soporte tecnico de primer nivel: responde preguntas frecuentes sobre herramientas y conceptos tecnologicos antes de escalar a un humano, con la ventaja de ejecutarse sobre un modelo de 4B ligero.
- Prototipado rapido de asistentes especializados: sirve como base para experimentar con adaptadores LoRA y comparar el efecto de la especializacion frente al modelo base.
- Entornos con recursos limitados: al fusionarse con Gemma 3 4B, el modelo resultante puede desplegarse en una unica GPU de consumo, lo que permite ofrecer tutoria de codigo en infraestructura modesta.
- Investigacion sobre SFT y LoRA: util como referencia reproducible de hiperparametros (r=32, alpha=64, 3 epocas) y de la metodologia de AutoScientist para estudiar el ajuste de instrucciones.

## Benchmarks y rendimiento

El autor reporta una evaluacion sobre un conjunto de test retenido dentro de la distribucion y un conjunto de test de dominio mas amplio para medir generalizacion. El unico dato numerico publicado es la tasa de victoria frente al modelo base:

| Dominio | Win rate frente al modelo base |
|---|---|
| general | 65 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; debe fusionarse con google/gemma-3-4b-pt, cuyos pesos completos en precision bf16 rondan los 8 GB.
- VRAM estimada para inferencia: aproximadamente 8-9 GB en bf16 con el adaptador fusionado; en cuantizacion de 4 bits puede reducirse a unos 3-4 GB, aunque el autor no documenta cuantizaciones del adaptador.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para uso local en bf16.
- Cabe en GPU de consumo con 12 GB o mas en bf16; con cuantizacion de 4 bits puede caber en GPUs de 8 GB.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor con merge_and_unload), vLLM o TGI tras fusionar el adaptador, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| adaption_code_tutor_instructions | 4B (base) + LoRA r=32 | no disponible | other | safetensors (PEFT) | Adaptador SFT para tutoria de codigo, solo ingles |
| google/gemma-3-4b-pt | 4B | no disponible | Gemma Terms of Use | safetensors | Modelo base sin ajuste de instrucciones |
| Adaptadores LoRA genericos sobre Gemma 3 4B | 4B (base) | no disponible | segun autor | safetensors (PEFT) | Especializaciones por dominio; comparacion directa no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de tutoria de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Es un adaptador, no un modelo autonomo: requiere descargar y fusionar google/gemma-3-4b-pt, y hereda sus limitaciones y su licencia.
- La licencia figura como "other"; no se detallan los terminos, por lo que el uso comercial exige revisar las condiciones del modelo base (Gemma Terms of Use) y del adaptador.
- Riesgo de alucinacion inherente a un modelo de 4B ajustado con SFT: puede generar explicaciones de codigo plausibles pero incorrectas.
- El dataset de entrenamiento tiene solo 19.302 filas y 3 epocas, lo que puede provocar sobreajuste al formato instruccion y escasa generalizacion fuera del dominio.
- El prompt debe seguir el formato exacto `### Instruction:` / `### Response:`; el autor advierte que el modelo base no tiene plantilla de chat.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad ni de robustez en produccion.
- No se documentan sesgos, evaluaciones de seguridad ni filtros de contenido.
- El identificador del repositorio y las fechas de creacion (diciembre de 2026) deben verificarse antes de su uso en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/prajwalkoneri-ml/adaption_code_tutor_instructions
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai
