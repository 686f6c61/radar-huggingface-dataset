# Tizzzzy/HD-RL

## Resumen

HD-RL (Human Decision RL Policy) es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.6-27B. Lo desarrolla el usuario Tizzzzy y su proposito es generar explicaciones linguisticas estructuradas que ayuden a un lector humano a decidir si un texto ha sido escrito por una persona o por una IA. No es un modelo autonomo, sino un complemento que se carga encima del modelo base mediante la libreria PEFT.

El adaptador resuelve un problema muy concreto: producir listas planas de entre 2 y 6 vinetas que senalen marcadores linguisticos ("Look for ...") siguiendo una plantilla estricta, sin introduccion, veredicto final ni formato Markdown especial. Es relevante para pipelines de deteccion de texto generado por IA en los que se necesita una salida explicativa y homogenea, no solo una etiqueta binaria.

El repositorio ocupa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador (no el modelo completo de 27B). La informacion publica es escasa: no se detallan datos de entrenamiento, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only (Qwen3.6-27B) |
| Parametros totales | no disponible (adaptador de 0,1 GB; el base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la inferencia de ejemplo trunca a 5096 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B, un transformer decoder-only de 27.000 millones de parametros. La tecnica es LoRA: se congelan los pesos del modelo base y se entrenan matrices de baja dimension que se inyectan en las capas. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization), un algoritmo de RL sin modelo critico que compara respuestas dentro de un mismo grupo para estimar la ventaja, y con la libreria TRL de Hugging Face.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, el rango de LoRA, el alpha ni los hiperparametros de RL. La innovacion principal no es arquitectonica sino de formato: la politica aprende a respetar restricciones estrictas de salida (lista plana de 2 a 6 vinetas, plantillas exactas, ausencia de Markdown) mediante recompensas de RL. El prompt de inferencia desactiva el modo de razonamiento del modelo base (enable_thinking=False).

## Capacidades

- Generacion de explicaciones linguisticas estructuradas sobre un texto de entrada.
- Salida en formato de lista plana de 2 a 6 vinetas con plantillas fijas ("Look for ...").
- Analisis de marcadores de autoria (IA frente a humana) a nivel de frase y vocabulario.
- Cumplimiento estricto de restricciones de formato: sin introduccion, sin veredicto, sin negritas ni cursivas.
- Generacion de texto conversacional a traves del pipeline text-generation.
- No se documentan capacidades de codigo, matematicas, vision, tool calling ni agentes; el adaptador esta especializado en una unica tarea.

## Casos de uso

- Deteccion asistida de texto generado por IA: el adaptador recibe un fragmento y devuelve vinetas con los marcadores linguisticos a revisar, utiles como capa explicativa sobre un clasificador binario.
- Moderacion de contenido en plataformas: integrado en un pipeline que marca publicaciones sospechosas y adjunta una justificacion legible para el revisor humano.
- Verificacion academica: ayuda a un docente a identificar senales de autoria sintetica en entregas, con criterios homogeneos y auditables.
- Auditoria editorial: revision de articulos o notas de prensa para detectar frases y patrones tipicos de generacion automatica antes de publicar.
- Investigacion en deteccion de IA: generacion de explicaciones controladas y comparables para construir datasets de evaluacion o estudiar la percepcion humana de los marcadores.
- Formacion y concienciacion: producir ejemplos didacticos de que senales debe mirar un lector para distinguir texto humano de texto generado.
- Integracion en herramientas de analisis forense de documentos: capa de explicacion en informes periciales sobre autoria textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB, pero requiere cargar el modelo base Qwen3.6-27B en bfloat16, lo que implica aproximadamente 54 GB de VRAM solo para los pesos.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con device_map="auto".
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bfloat16; seria necesario cuantizar el modelo base (por ejemplo, a 4 bits) para acercarse a los 14-16 GB.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM o TGI fusionando el adaptador en el modelo base, llama.cpp u Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles. La generacion de ejemplo limita la salida a 512 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HD-RL (este) | LoRA sobre 27B | no disponible | Explicaciones de autoria IA/humana | no disponible | Hugging Face, 18 descargas |
| Qwen3.6-27B base | 27B | no disponible | Generacion general | no disponible | Hugging Face |
| Clasificadores de deteccion de IA (p. ej. RoBERTa fine-tuned) | 0,1-0,4B | 512 tokens | Clasificacion binaria | variable | Amplia |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Especializacion extrema: fuera de la tarea de generar vinetas de marcadores linguisticos, el adaptador puede degradar el comportamiento general del modelo base.
- Riesgo de alucinacion: puede citar marcadores linguisticos inexistentes en el texto analizado; las vinetas son heuristicas, no pruebas.
- Sesgos: no documentados, pero hereda los del modelo base y los del dataset de RL, no publicado.
- Contexto limitado en la practica: el codigo de ejemplo trunca la entrada a 5096 tokens, por lo que textos largos se recortan.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Idiomas no declarados: el prompt y las plantillas estan en ingles, por lo que el rendimiento en castellano es incierto.
- Repositorio con muy poca traccion (18 descargas, 0 likes) y sin documentacion de evaluacion; no apto como unica senal en decisiones de alto impacto.
- El autor recomienda desactivar el modo de razonamiento (enable_thinking=False); activarlo puede romper el formato exigido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tizzzzy/HD-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL (GRPO): https://github.com/huggingface/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
