# Pablox0333/qwen3-4b-redactor-udec-d4

## Resumen

El modelo `Pablox0333/qwen3-4b-redactor-udec-d4` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen3-4B`, desarrollado por el usuario Pablox0333 en el contexto de un proyecto academico de la asignatura de IA Generativa de la Universidad de Concepcion. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador de aproximadamente 0,3 GB que se cargan sobre el modelo base mediante la libreria PEFT.

El adaptador esta especializado en una unica tarea: actuar como agente "Redactor" dentro de un sistema multi-agente de cuatro componentes (Enrutador, Recuperador, Redactor y Verificador) orientado a responder consultas sobre normativa academica de pregrado de la Facultad de Ingenieria de la Universidad de Concepcion. Los otros tres agentes mantienen los pesos originales de Qwen3-4B sin modificaciones, de modo que el adaptador solo interviene en la fase de redaccion de la respuesta final.

Su relevancia es acotada y de caracter demostrativo: ilustra un flujo RAG (retrieval-augmented generation) combinado con un ajuste fino ligero sobre un modelo de 4 mil millones de parametros, ejecutable en una GPU de consumo moderado (el entrenamiento se realizo en una Tesla T4 de 15,64 GB). El interes practico esta en el patron de entrenamiento (QLoRA con mascara de perdida solo sobre tokens del asistente) mas que en el rendimiento bruto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-4B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | Entrenado sobre base en 4-bit NF4 con doble cuantizacion; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | Espanol (`es`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre `Qwen/Qwen3-4B` cuantizado a 4 bits en formato NF4 con doble cuantizacion. Los hiperparametros declarados son rango `r=16`, `alpha=32`, `dropout=0.05` y se aplican a todos los modulos lineales del transformer: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El dataset consta de 180 pares de entrenamiento y 30 de validacion, separados sin fuga respecto a las 75 preguntas de evaluacion del deliverable anterior.

Una decision tecnica destacable es el enmascaramiento de la perdida: solo se calcula sobre los tokens generados por el asistente (`labels = -100` en el prompt de entrada), con la plantilla de chat configurada con `enable_thinking=False`. Esto evita que el modelo aprenda a reproducir el contexto recuperado y lo focaliza en la generacion de la respuesta. El entrenamiento se ejecuto en una Tesla T4 (15,64 GB de VRAM, computo en `float16`) durante 90 pasos y 3,0 epocas, con un tiempo total de 52,38 minutos. La perdida de validacion paso de 1,600629 a un minimo de 0,516354 en el paso 90.

## Capacidades

- Generacion de texto en espanol orientada a la redaccion de respuestas sobre normativa academica.
- Redaccion de respuestas finales a partir de contexto recuperado por el agente Recuperador (patron RAG).
- Integracion en un pipeline multi-agente de cuatro roles, actuando exclusivamente como agente Redactor.
- Generacion sin modo de razonamiento explicito (plantilla con `enable_thinking=False`).
- Capacidades heredadas del modelo base Qwen3-4B (comprension lectora, sintesis, seguimiento de instrucciones), aunque el ajuste fino esta acotado al dominio normativo.
- No se documenta soporte especifico de tool calling, function calling ni agentes autonomos mas alla del rol asignado en el sistema.

## Casos de uso

- Atencion a estudiantes sobre normativa academica: el adaptador redacta respuestas a consultas sobre reglamentos `RI-FI`, `RG` y `Calendario 2026` a partir del contexto que le pasa el agente Recuperador, manteniendo un tono administrativo consistente.
- Prototipo de sistema RAG multi-agente: sirve como pieza de referencia para construir arquitecturas con agentes especializados donde solo uno de ellos se ajusta con QLoRA y el resto reutiliza el modelo base.
- Demostracion docente de ajuste fino eficiente: el adaptador ilustra como entrenar en una Tesla T4 con 180 ejemplos y obtener un adaptador de 0,3 GB en menos de una hora, util para cursos de IA generativa.
- Generacion de borradores de respuestas administrativas: el modelo puede producir textos base que un revisor humano valida antes de su publicacion, reduciendo el tiempo de redaccion en consultas repetitivas.
- Evaluacion comparativa de estrategias de enmascaramiento de perdida: el repositorio documenta explicitamente el uso de `labels = -100` sobre el prompt, lo que lo convierte en un caso de estudio reproducible para experimentos de instruction tuning.
- Base para extensiones a otros dominios normativos: el mismo esquema (QLoRA sobre Qwen3-4B con mascara de perdida) puede reutilizarse para reglamentos de otras facultades o universidades cambiando el dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (`eval_loss` = 0,516354 en el paso 90), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia: al ser un adaptador sobre Qwen3-4B, los requisitos son los del modelo base. En 4-bit NF4 se estima un consumo en torno a 3-4 GB para los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: Tesla T4 (16 GB) es suficiente para el adaptador y el base en 4 bits, como demuestra el propio entrenamiento. Tambien valido en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM usando cuantizacion 4-bit; en `float16` completo se requieren aproximadamente 8-10 GB.
- Opciones de despliegue: `transformers` + `peft` (patron documentado en la model card), y potencialmente `vLLM` o `TGI` fusionando el adaptador con el modelo base. No se documenta compatibilidad con `llama.cpp` u `Ollama` para el adaptador en formato PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| Pablox0333/qwen3-4b-redactor-udec-d4 | Adaptador sobre 4B | No disponible | Apache 2.0 | Adaptador LoRA de dominio | Hugging Face |
| Qwen/Qwen3-4B | 4B | No disponible | Apache 2.0 | Modelo base generalista | Hugging Face |
| Adaptadores QLoRA de dominio genericos | Variable (sobre 1B-7B) | Heredado del base | Variable | Adaptador LoRA | Hugging Face |

La comparativa directa con otros adaptadores no es significativa sin benchmarks publicados; el modelo solo es comparable en terminos de licencia y tamano con su base Qwen3-4B, del que hereda capacidades generales pero al que anade especializacion en un dominio muy concreto.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para el rol de Redactor en un sistema multi-agente concreto; usarlo fuera de ese pipeline puede degradar la calidad respecto al modelo base.
- El dataset de entrenamiento es muy reducido (180 pares), lo que limita la generalizacion y aumenta el riesgo de sobreajuste al estilo y contenido de esos ejemplos.
- Riesgo de alucinacion en materia normativa: aunque el diseno RAG mitiga el problema, el modelo puede generar referencias a articulos o reglamentos inexistentes si el contexto recuperado es incompleto.
- Idioma limitado al espanol; no se documenta soporte multilingue.
- Ambito restringido a la normativa de pregrado de la Facultad de Ingenieria de la Universidad de Concepcion; no es transferible sin reentrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del contenido normativo generado.
- No se documentan sesgos especificos, aunque al heredar de Qwen3-4B puede reproducir los sesgos del modelo base.
- El adaptador se distribuye como pesos PEFT; requiere cargar el modelo base por separado, lo que anade complejidad de despliegue frente a un modelo fusionado.
- No hay informacion sobre el contexto maximo efectivo tras el ajuste ni sobre el rendimiento en conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pablox0333/qwen3-4b-redactor-udec-d4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de QLoRA (paper): https://arxiv.org/abs/2305.14314
- Documentacion de Qwen3: https://qwenlm.github.io/blog/qwen3/
