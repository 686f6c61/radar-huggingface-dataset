# t4g5g4dr4/nyx-kb-1b

## Resumen

nyx-kb-1b es un ajuste fino (fine-tune) mediante QLoRA del modelo google/gemma-3-1b-it, desarrollado por el usuario t4g5g4dr4 y distribuido en formato GGUF para llama.cpp y Ollama. Su objetivo es responder en arabe egipcio (masri) sobre terminologia de programacion y gestion de pequenos negocios, siempre a partir de un corpus cerrado de 26 ficheros Markdown en arabe que el autor integro en el entrenamiento, y rechazar de forma explicita las preguntas que requieran informacion fuera de ese corpus.

El modelo tiene 1B parametros (heredados de Gemma 3 1B instruction-tuned), una ventana de contexto no especificada en la documentacion disponible y se publica bajo Gemma Terms of Use. La propuesta es relevante como ejemplo de ajuste fino pequeno y totalmente offline orientado a dominio cerrado y control de alucinaciones: el autor reporta 21 rechazos limpios sobre 24 preguntas fuera de ambito y 0 casos de "disculparse y luego inventar". El nombre del modelo es provisional segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-1b-it) |
| Parametros totales | 1B (modelo base Gemma 3 1B; el recuento del repo no esta verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unico fichero publicado, 806 MB) |
| Idiomas soportados | Arabe (ar), con enfasis en arabe egipcio; el autor indica mezcla ocasional de arabe estandar en explicaciones tecnicas |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it y se ajusta con QLoRA (rango r=16, longitud de secuencia 2048, dos epocas) durante aproximadamente 67 minutos en una instancia Kaggle T4 x2. El conjunto de entrenamiento suma 23.387 filas y se compone de tres bloques: 26 ficheros Markdown en arabe sobre programacion y negocios (unos 2.900 terminos y 352 bloques de codigo), 2.474 respuestas unicas extraidas de un FAQ propio (cada respuesta con 2-3 formulaciones de pregunta) y 2.000 ejemplos de rechazo con una unica plantilla de respuesta ("no estoy seguro, y no tengo esa informacion en los ficheros").

No se indica en la documentacion disponible si hubo RLHF, DPO u otra fase de alineamiento posterior; el proceso descrito se limita al ajuste supervisado QLoRA sobre el modelo instruct. Tampoco se detalla la composicion exacta de tokens del dataset ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El autor subraya que las respuestas se derivan exclusivamente del contenido de los ficheros y que el codigo se reproduce literalmente.

## Capacidades

- Explicacion de terminos de programacion y de gestion empresarial en arabe egipcio, con nivel de detalle variable.
- Generacion y explicacion de ejemplos de codigo en varios lenguajes, tomados de los bloques de codigo del corpus.
- Respuesta a preguntas operativas de pequenos negocios: precios, costes, punto de equilibrio, contratos, marketing, estudios de viabilidad.
- Rechazo controlado fuera de ambito: responde con una frase cerrada cuando la pregunta requiere informacion en vivo o no presente en los ficheros.
- Conversacion multi-turno basica (etiqueta `conversational` en los metadatos del repo).
- Soporte de system prompt configurable mediante el fichero `Modelfile`; el autor advierte que cambiar el system prompt modifica el comportamiento de rechazo.
- No dispone de vision, audio, tool calling ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Asistente interno de documentacion tecnica en arabe egipcio: el modelo responde sobre los 2.900 terminos y 352 bloques de codigo del corpus, adecuado para equipos que necesitan explicaciones en dialecto local sin depender de conectividad.
- Soporte a desarrolladores junior en un dominio acotado: al estar entrenado para rechazar lo que no esta en sus ficheros, sirve como primera linea de consulta sobre convenciones y ejemplos de codigo internos, evitando respuestas inventadas.
- Formacion de pequenos emprendedores: cubre preguntas de costes, precios, punto de equilibrio y estudios de viabilidad con respuestas trazables al material formativo cargado.
- Despliegue en CPU o entornos sin GPU: el GGUF Q4_K_M de 806 MB se ejecuta con Ollama o llama.cpp en portatiles y servidores modestos, util para demos y prototipos offline.
- Base para ajustes de dominio adicionales: al ser un fine-tune QLoRA sobre Gemma 3 1B con receta documentada (r=16, seq 2048, 2 epocas, ~67 min en T4 x2), sirve como plantilla reproducible para otros corpus cerrados.
- Filtro de preguntas fuera de ambito en un chatbot de atencion: el patron de 2.000 ejemplos de rechazo con plantilla unica puede reutilizarse para entrenar la negativa controlada en otros asistentes.
- Validacion de tecnicas anti-alucinacion: el modelo permite medir tasas de rechazo limpio frente a "disculparse e inventar" con las metricas estricta y laxa que el autor define.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones propias del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Conjunto de evaluacion | Metrica estricta | Metrica laxa |
|---|---|---|
| 50 preguntas generales | 15/50 | 16/50 |
| 50 terminos reservados del corpus (no vistos en entrenamiento) | 17/50 | 27/50 |
| 20 preguntas de los 5 ficheros nuevos | 1/20 | 1/20 |

- Rechazo fuera de ambito: sobre 24 preguntas, 21 rechazos limpios cerrados, 2 respuestas sin afirmacion, 1 invencion y 0 casos de "disculparse y luego inventar".
- Falsos rechazos: 5 de 50 preguntas conocidas respondidas con "no estoy seguro".
- Definiciones del autor: metrica estricta exige que esten presentes todas las palabras clave de la rubrica; metrica laxa exige al menos una palabra distintiva. Ambas se calculan sobre las mismas respuestas.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el unico fichero publicado es un GGUF Q4_K_M de 806 MB, por lo que la inferencia cabe en menos de 2 GB de memoria en la mayoria de configuraciones; el autor lo orienta a ejecucion en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en Kaggle T4 x2, pero la inferencia no requiere GPU.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU consumer moderna (por ejemplo RTX 3060 o superiores) y tambien en CPU.
- Opciones de despliegue: Ollama (`ollama create nyx-kb-1b -f Modelfile` y `ollama run nyx-kb-1b`) y llama.cpp; el repo incluye el `Modelfile` con el system prompt de entrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nyx-kb-1b | 1B | No disponible | Fine-tune QLoRA de Gemma 3 1B para arabe egipcio, dominio programacion y negocios, con rechazo fuera de ambito | Gemma Terms of Use | GGUF en Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| google/gemma-3-1b-it | 1B | No disponible | Modelo base instruct generalista multilingue | Gemma Terms of Use | Amplia, pesos oficiales y multiples cuantizaciones |
| Fine-tunes comunitarios de Gemma 3 1B para arabe | 1B | No disponible | Ajustes de dominio o dialecto, sin evaluacion publica comparable | Gemma Terms of Use | Repos comunitarios en Hugging Face |

El autor indica que el mismo corpus sobre un modelo de 3B esta pendiente de medir, sin resultados publicados. No se dispone de comparativas con modelos de la misma categoria y mismo dialecto con datos verificables.

## Limitaciones y advertencias

- Tamano de 1B: el propio autor reconoce menor precision en preguntas generales que un modelo de 3B con el mismo corpus.
- Rendimiento bajo en material nuevo: 1/20 en los 5 ficheros nuevos, lo que sugiere poca generalizacion a contenido no visto durante el entrenamiento.
- Falsos rechazos: 5 de 50 preguntas conocidas se respondieron con "no estoy seguro".
- Alucinacion: se registro 1 invencion sobre 24 preguntas fuera de ambito; la metrica no es cero.
- Sin conocimiento temporal ni acceso a red: no sabe nada del dia actual ni puede buscar en internet.
- Mezcla de dialectos: responde en arabe egipcio pero puede introducir arabe estandar en explicaciones tecnicas, ya que el corpus esta en arabe estandar tecnico.
- Errores en detalles tecnicos avanzados, especialmente en terminologia nueva.
- Dependencia del system prompt: cambiarlo altera el comportamiento de rechazo, lo que exige fijarlo en produccion.
- Licencia: Gemma Terms of Use, con las restricciones de uso prohibido de Google; los ficheros derivados heredan la licencia.
- Estado del repositorio: 0 descargas y 0 likes, nombre provisional y sin pipeline declarado; no hay senales de mantenimiento ni de evaluacion independiente.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse VRAM ni tamano de pesos a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/t4g5g4dr4/nyx-kb-1b
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
