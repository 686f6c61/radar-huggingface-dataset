# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA es un adaptador LoRA de PEFT desarrollado por OpenInline que se aplica sobre el modelo base Qwen2.5-Coder-1.5B para especializarlo en tareas de fill-in-the-middle (FIM) sobre codigo Java. El adaptador pesa 7,5 MB en `adapter_model.safetensors` y permite activar o desactivar la finalizacion de codigo Java sin sustituir el modelo base, lo que facilita el despliegue en pipelines que ya sirven Qwen2.5-Coder-1.5B.

El modelo resuelve el problema de completar huecos en codigo Java a partir del contexto que rodea al cursor, usando el formato nativo FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`). Es relevante porque ofrece una especializacion ligera y de bajo coste computacional sobre un modelo de 1.5B parametros con licencia Apache 2.0, adecuada para asistentes de autocompletado en IDE o revisiones de codigo en entornos con recursos limitados.

La informacion disponible no incluye datos sobre arquitectura interna del adaptador mas alla de los parametros de entrenamiento LoRA, ni sobre el contexto maximo del modelo base, que se hereda de Qwen2.5-Coder-1.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-Coder-1.5B (transformer decoder-only, inferido del modelo base) |
| Parametros totales | No disponible (adaptador de 7,5 MB; el modelo base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible explicitamente; la evaluacion se realizo sobre base MLX 8-bit |
| Idiomas soportados | No disponible (orientado a codigo Java) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a las proyecciones query, key, value y output de los ultimos 12 bloques de atencion del modelo base Qwen2.5-Coder-1.5B congelado (snapshot `df3ce67c0e24480f20468b6ef2894622d69eb73b`). El entrenamiento se realizo en FP32 para los factores de baja dimension.

El entrenamiento corresponde a la variante J4-B: paso 160 de un calendario de 320 actualizaciones, con 10.000 ejemplos y 137.654 posiciones de token supervisadas (incluyendo el token de fin), semilla 702. El corpus proviene de extractos Java del dataset OpenInline-FIM, con seleccion de spans para identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo casos donde un literal null termina la condicion y otros donde debe continuar. Los objetivos se tomaron de los ficheros fuente. El repositorio de entrenamiento documenta los metodos de investigacion; el corpus publico por si solo no especifica la seleccion exacta ni el orden de actualizacion.

## Capacidades

- Generacion de codigo Java en modalidad fill-in-the-middle usando el formato nativo FIM de Qwen.
- Completado de huecos que requieren inferir identificadores, operandos de comparacion y literales booleanos a partir del contexto circundante.
- Edicion de codigo con preservacion del espacio en blanco inicial en la insercion.
- Funcionamiento con el tokenizador y el prompt FIM en bruto del modelo base, sin plantillas adicionales.
- Capacidad de ofrecer completados incluso cuando falta informacion requerida (el modelo ofrecio completado en los 72 prompts con informacion ausente), lo que exige revision humana.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Autocompletado en IDE para proyectos Java: el adaptador se integra sobre Qwen2.5-Coder-1.5B para sugerir la expresion faltante a partir del prefijo y el sufijo del cursor, con la ventaja de poder desactivar la especializacion sin cambiar de modelo base.
- Revision asistida de expresiones condicionales: util para completar operandos en comparaciones y condiciones con literales null, donde el adaptador mejora los aciertos exactos frente al base sin adaptar (232 a 243 en el panel de comparaciones).
- Generacion de literales booleanos en codigo existente: el adaptador se emplea para rellenar valores booleanos en condiciones y asignaciones, aunque la evaluacion muestra un ligero retroceso en este subconjunto (177 a 173 exactos), por lo que requiere revision.
- Asistente de codigo en entornos con recursos limitados: al ser un adaptador de 7,5 MB sobre un modelo de 1.5B, es adecuado para despliegues en GPU de consumo o incluso en CPU con cuantizacion, sirviendo completados de hasta 128 tokens.
- Pipeline de edicion automatica con verificacion posterior: el modelo se usa para proponer inserciones que luego pasan por compilacion y tests, dado que la model card recomienda revisar cada edicion y ejecutar las pruebas habituales.
- Evaluacion comparativa de adaptadores LoRA: el repositorio y sus paneles de evaluacion sirven como referencia metodologica para medir el efecto de una especializacion FIM sobre un modelo base de codigo.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion sobre paneles Java y diagnosticos de formato. Las cifras corresponden al adaptador sobre base MLX 8-bit con OpenInline 0.10.1, y no establecen tasas de error de produccion ni aceptacion de usuario.

| Metrica | Base MLX 8-bit | Adaptador sobre MLX 8-bit |
|---|---:|---:|
| Natural /210 | 66 | 78 |
| Short /225 | 172 | 195 |
| Source /779 | 434 | 482 |
| Evidence /144 | 39 | 23 |
| Total /959 | 504 | 536 |
| Intact offers /68 | 18 | 7 |
| Repeats /1,099 | 7 | 0 |
| Self-comparisons /1,099 | 7 | 3 |

En los dos paneles Java previamente usados, los aciertos exactos naturales pasaron de 474 a 546 de 1.482 y de 139 a 155 de 391 frente al modelo sin adaptar. El segundo panel incluyo 288 huecos de comparacion (232 a 243 exactos) y 224 literales booleanos (177 a 173 exactos). En 144 preguntas construidas que requieren evidencia del fichero circundante, los aciertos bajaron de 39 a 23. Las banderas de repeticion visible severa pasaron de 22 a 2 en 2.127 peticiones del primer panel y de 1 a 2 en 999 del segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen2.5-Coder-1.5B y de la cuantizacion empleada (la evaluacion uso base MLX 8-bit).
- GPU recomendadas: no disponibles de forma explicita; por el tamano del modelo base (1.5B) es plausible su ejecucion en GPU de consumo, aunque la informacion no lo confirma con cifras.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: PEFT con `transformers` (ejemplo oficial con `PeftModel` y `Qwen2ForCausalLM`), y base en formato MLX 8-bit segun la evaluacion. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA | Adaptador 7,5 MB sobre base 1.5B | No disponible | LoRA FIM para Java | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1.5B | No disponible en la informacion | Modelo de codigo general | Apache 2.0 | Hugging Face |
| Otros adaptadores FIM de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y al adaptador, ya que la informacion proporcionada no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Riesgo de alucinacion en completados: el modelo ofrecio completado en los 72 prompts donde faltaba informacion requerida, por lo que puede generar codigo plausible pero incorrecto.
- Retroceso en tareas de evidencia: en 144 preguntas construidas que exigen leer hechos del fichero circundante, los aciertos cayeron de 39 a 23 frente al base.
- Identificadores, literales booleanos y operandos de comparacion deben revisarse incluso cuando el resultado compila; en literales booleanos el adaptador empeoro ligeramente (177 a 173 exactos).
- Requiere preservar el espacio en blanco inicial en la insercion y suministrar codigo Java a ambos lados del cursor.
- La evaluacion se realizo sobre base MLX 8-bit con OpenInline 0.10.1; los resultados pueden variar en otros formatos o cuantizaciones.
- Licencia Apache 2.0 para el adaptador, pero los extractos de entrenamiento conservan sus terminos originales (4.301 filas Apache-2.0, 149 BSD-2-Clause, 123 BSD-3-Clause y 5.427 MIT); la licencia del modelo no relicencia el texto fuente upstream.
- No se documentan idiomas soportados ni longitud de contexto; el uso se orienta a Java.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Snapshot del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Snapshot del dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto para retirada de codigo privado: models@openinline.dev
