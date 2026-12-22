# vinaypoduri/vinayslm-small

## Resumen

VinaySLM-small es un modelo de lenguaje decoder-only de 3,56 millones de parametros desarrollado desde cero por Vinay Poduri, ingeniero full stack de IA. Se trata de un proyecto educativo: no parte de pesos preentrenados ni de un tokenizador preentrenado, sino que implementa en PyTorch una arquitectura tipo GPT con pre-LayerNorm y la entrena sobre un corpus propio de pares pregunta-respuesta sobre su creador.

El modelo resuelve una tarea muy acotada: responder preguntas factuales sobre la biografia, formacion, habilidades y proyectos de Vinay Poduri. Con una ventana de contexto de solo 128 tokens y un vocabulario de 718 palabras con tokenizador a nivel de palabra, no es un chatbot de proposito general ni tiene conocimiento fuera de sus datos de entrenamiento.

Su relevancia es principalmente didactica y de investigacion aplicada: sirve como ejemplo reproducible de entrenamiento completo de un transformer pequeno, incluyendo tokenizador, arquitectura y evaluacion honesta sobre un conjunto de test con reformulaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT, pre-LayerNorm) |
| Parametros totales | 3.559.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (entrenado en ingles, salida en minusculas) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

Detalles adicionales de arquitectura: 4 capas, 8 cabezas de atencion, dimension de embedding 256, dimension de FFN 1024, dropout de entrenamiento 0,1, vocabulario de 718 palabras con tokenizador word-level.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only escrito desde cero en PyTorch, sin pesos ni tokenizador preentrenados. Usa pre-LayerNorm, 4 capas, 8 cabezas de atencion y una dimension de embedding de 256 con FFN de 1024. El tokenizador es a nivel de palabra, en minusculas, con un vocabulario de 718 palabras; las palabras no vistas se convierten en `<unk>` y los digitos se ignoran en las preguntas.

El entrenamiento se realizo sobre aproximadamente 1.100 lineas: unas 270 preguntas distintas sobre unos 35 hechos, con variaciones automaticas de formulacion (formas "can you tell me...", "he/his"), mas un corpus de 48 frases de tematica de IA. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO. El formato esperado de entrada es `Q: <pregunta> A:` y se recomienda decodificacion greedy (`do_sample=False`). El modelo memoriza los hechos del corpus; no razona sobre ellos.

## Capacidades

- Generacion de texto en formato pregunta-respuesta (`Q: ... A:`).
- Respuesta a preguntas factuales sobre Vinay Poduri: trabajo, habilidades, proyectos, educacion y logros.
- Gestion basica de rechazo ante solicitudes de datos personales sensibles (telefono, correo), segun los ejemplos de la model card.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues documentadas; el corpus y las salidas estan en ingles y en minusculas.
- Sin modo de pensamiento, vision ni audio.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: sirve para ilustrar el ciclo completo de tokenizacion, definicion de arquitectura, entrenamiento y evaluacion de un transformer pequeno en PyTorch, con codigo y pesos publicados.
- Asistente de preguntas frecuentes sobre una persona concreta: integrado en una web personal o portfolio, responde preguntas sobre formacion, habilidades y experiencia siempre que se formule en el formato `Q: ... A:` y con vocabulario dentro de las 718 palabras del tokenizador.
- Banco de pruebas de pipelines de transformers: al requerir `trust_remote_code=True` y un tokenizador propio, es util para validar flujos de carga de modelos con codigo personalizado en entornos de desarrollo.
- Evaluacion de robustez ante reformulaciones: el autor publica un test de 96 preguntas con redaccion distinta a la de entrenamiento (78% de acierto), lo que lo convierte en un caso de estudio para medir generalizacion de modelos memoristicos.
- Prototipo de extraccion de hechos biograficos estructurados: puede usarse como ejemplo de como un modelo diminuto responde a consultas factuales sobre un dominio cerrado, antes de escalar a un modelo mayor o a RAG.
- Docencia sobre limitaciones de los LLM: sus fallos (respuestas fluidas sobre hechos distintos, `<unk>` con palabras fuera de vocabulario, ignorancia de digitos) son un material practico para explicar alucinacion y cobertura de vocabulario.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Test held-out de 96 preguntas con redaccion distinta | ~78% de acierto | Segun la model card; cuando falla suele dar una respuesta fluida sobre otro hecho |
| Preguntas con redaccion similar al entrenamiento | Respuestas correctas | Segun la model card, sin cifra exacta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (3,56 millones de parametros, unos 14 MB en fp32), mas el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer, incluso integradas o CPU; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: `transformers` con `pipeline` o `AutoModelForCausalLM` y `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera inferencia en milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VinaySLM-small | 3,56 M | 128 tokens | MIT | Hugging Face, requiere `trust_remote_code` |
| vinaypoduri/vinayslm-tiny | 466 K | no disponible | no disponible | Hugging Face (version previa del mismo autor, corpus de juguete) |
| GPT-2 small (referencia) | 124 M | 1024 tokens | MIT | Hugging Face |

No hay modelos comparables publicados con la misma tarea (preguntas sobre una persona concreta) en la informacion disponible. Frente a GPT-2 small, VinaySLM-small es unas 35 veces menor en parametros y con contexto de 128 tokens, pero esta especializado en un dominio cerrado y no tiene conocimiento general.

## Limitaciones y advertencias

- Tokenizador a nivel de palabra y en minusculas: la salida es siempre en minusculas; las palabras fuera de las 718 del vocabulario se convierten en `<unk>` y los digitos se ignoran en las preguntas (hay que escribir "five", no "5").
- Datos de entrenamiento muy reducidos (unas 1.100 lineas, ~270 preguntas sobre ~35 hechos): el modelo memoriza y no razona; no tiene conocimiento general.
- Riesgo de alucinacion: cuando falla, suele producir una respuesta fluida sobre un hecho distinto; hay que verificar cualquier dato importante contra el CV o LinkedIn del autor.
- Los hechos personales provienen del CV de Vinay Poduri y pueden quedar desactualizados.
- Telefono y correo se excluyeron intencionalmente del entrenamiento; el modelo rechaza ese tipo de preguntas.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo no es un chatbot de proposito general y su utilidad fuera del dominio es nula.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo en produccion.
- Contexto de solo 128 tokens: no admite conversaciones multi-turno largas ni documentos extensos.
- Proyecto educativo: el autor lo declara explicitamente como no apto para uso general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinaypoduri/vinayslm-small
- Modelo previo del autor: https://huggingface.co/vinaypoduri/vinayslm-tiny
