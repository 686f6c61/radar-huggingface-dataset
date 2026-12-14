# SynastriaNetworks/U2-Preview-FP8

## Resumen

U2-Preview-FP8 es un ajuste fino del modelo Qwen4-35B-A3B, desarrollado por SynastrIA Networks (Osasco, Brasil) y publicado en formato FP8. Se trata de un modelo orientado especificamente a tareas de agente de codigo en portugues: el autor lo describe como un modelo "para trabajar" dentro de harnesses de agentes, no como un chatbot generalista. El entrenamiento se realizo mediante fine-tuning con LoRA (publicado ya fusionado con los pesos base) sobre la arquitectura Mixture-of-Experts del modelo original, con aproximadamente 35B de parametros totales y 3B activos.

La propuesta de valor del modelo es estilistica y de idioma: segun la model card, en una prueba interna a ciegas con 40 pares de respuestas, el U2 Preview fue preferido en 28 ocasiones (70%) frente al modelo base, con respuestas mas concisas (229 caracteres de media frente a 406), sin anglicismos (0 frente a 3), sin guiones largos (1 frente a 19) y con menos negritas (4 frente a 12). El autor es explicito al senalar que esta preferencia no implica mayor correccion del codigo: en la lectura de las 28 tareas de codigo, el U2 Preview acerto 26 y el Qwen4 base 27.

Es relevante ahora por su caracter de preview y por su enfoque vertical: cuantizacion FP8 sobre un MoE de 35B, licencia no declarada, un unico idioma soportado (portugues) y un coste de entrenamiento declarado de 70 minutos y 7,65 USD. El autor advierte que el modelo es "mas directo y tambien menos cuidadoso" que la base, y recomienda revision humana antes de aceptar cambios que puedan borrar o sobrescribir archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, segun tags `qwen4_moe` |
| Parametros totales | ~35B (segun model card) |
| Parametros activos | ~3B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); no se detallan otras variantes |
| Idiomas soportados | Portugues (pt) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, compressed-tensors) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Metodo de ajuste | LoRA, publicado ya fusionado |
| Tamano del repositorio | 81,5 GB |
| Modalidad | image-text-to-text (segun tags), pipeline text-generation |
| Descargas / likes | 42 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts de Qwen4-35B-A3B: aproximadamente 35B de parametros totales con unos 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Sobre esa base se aplico un fine-tuning con LoRA que se publica ya fusionado en los pesos, y posteriormente una cuantizacion FP8 mediante `compressed-tensors`. El repositorio ocupa 81,5 GB, coherente con un modelo de ese orden en precision FP8 junto con tokenizer y ficheros auxiliares.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El autor cifra el coste del entrenamiento en 70 minutos y 7,65 USD, lo que sugiere un ajuste ligero y acotado en lugar de un entrenamiento extensivo. La innovacion declarada es fundamentalmente de estilo y de idioma (portugues, respuestas mas cortas y directas, ausencia de anglicismos), no de arquitectura. Los tags incluyen `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia estandar.

## Capacidades

- Generacion de texto y codigo en portugues, con foco en tareas de repositorio.
- Comprension de repositorios y llamada a herramientas (tool calling) dentro de harnesses de agentes, segun la model card.
- Razonamiento multi-paso orientado a agentes de codigo.
- Capacidad multimodal image-text-to-text declarada en los tags de Hugging Face (no detallada en la model card).
- Estilo de respuesta conciso: respuestas mas cortas, sin negritas ni guiones largos, y sin mezcla de ingles.
- No se documentan capacidades de audio, thinking mode explicito ni matematicas avanzadas.

## Casos de uso

- Agente de codigo sobre repositorios Git: el modelo entiende la estructura del repositorio, propone cambios y llama a herramientas; el autor recomienda hacer commit antes de ejecutarlo y trabajar en sandbox.
- Automatizacion de refactorizaciones en portugues: util para equipos lusofonos que prefieren instrucciones y respuestas en su idioma, con salida mas concisa que la del modelo base.
- Asistente de CI/CD con confirmacion humana: integrable en pipelines donde el agente propone parches y un revisor los aprueba, dado el aviso del autor sobre acciones destructivas.
- Generacion de funciones y utilidades a partir de descripciones en portugues, como el ejemplo de la model card (eliminar duplicados preservando el orden).
- Soporte a desarrolladores en entornos con recursos limitados: al ser MoE con ~3B activos y FP8, el coste por token es menor que el de un denso de 35B.
- Prototipado de harnesses de agentes en portugues: sirve como modelo de referencia para evaluar tool calling y flujos multi-paso antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion es una prueba interna a ciegas del autor con 40 pares de respuestas, que no constituye un benchmark:

| Metrica (40 respuestas) | Qwen4 base | U2 Preview |
|---|---|---|
| Preferencia en prueba a ciegas | 12 | 28 (70%) |
| Aciertos en tareas de codigo (lectura de 28) | 27 | 26 |
| Respuestas con guion largo | 19 | 1 |
| Respuestas con negrita | 12 | 4 |
| Respuestas con ingles | 3 | 0 |
| Longitud media (caracteres) | 406 | 229 |

El propio autor advierte que la muestra es pequena e interna y que la preferencia no implica codigo mas correcto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio pesa 81,5 GB en FP8; el autor no publica requisitos de VRAM.
- GPU recomendadas: no disponible. Por tamano de pesos, un despliegue en FP8 requiere GPUs de centro de datos (A100/H100 de 80 GB) o configuraciones multi-GPU; no se confirma en la informacion.
- GPU de consumo: no confirmado. Un MoE de 35B en FP8 no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional, que no se ofrece en el repositorio.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`), compatible con endpoints (`endpoints_compatible`) y formato `compressed-tensors`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| U2-Preview-FP8 | ~35B | ~3B | no disponible | no disponible | Hugging Face, FP8 |
| Qwen4-35B-A3B (base) | ~35B | ~3B | no disponible | no disponible | Hugging Face |
| Alternativas de codigo en portugues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible con el modelo base, del que este es un ajuste fino. No se dispone de datos de benchmarks para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un preview: el autor indica que es mas directo y menos cuidadoso que el modelo base.
- Puede ser impreciso en codigo, como cualquier LLM; no se han publicado evaluaciones de correccion a escala.
- No se realizo evaluacion de sesgos ni de seguridad mas alla de la prueba interna descrita.
- Como agente puede ejecutar acciones con efecto real: el autor exige mantener una persona en control, usar sandbox y pedir confirmacion para comandos y ediciones.
- No dar acceso a produccion ni a archivos sin copia de seguridad.
- Licencia no declarada: no hay garantia explicita de uso comercial; conviene verificar con el autor antes de desplegarlo en produccion.
- Soporte limitado al portugues; el rendimiento en castellano u otros idiomas no esta documentado.
- Ventana de contexto no publicada.
- Repositorio con muy poca traccion (42 descargas, 0 likes) y sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SynastriaNetworks/U2-Preview-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
