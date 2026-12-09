# Thelivu/Thelivu-750M-Embedding

## Resumen

Thelivu-750M-Embedding es un adaptador LoRA de 61 MB que convierte el codificador del modelo base Thelivu-750M en un modelo de embeddings de texto para busqueda semantica y generacion aumentada por recuperacion (RAG). Lo desarrolla Thelivu (Saravanan Arjuna Ravi) y se publica bajo licencia Apache 2.0 para el adaptador, con una licencia propia para el modelo base. El adaptador no es un modelo autonomo: requiere Thelivu-750M para funcionar y emplea unicamente su codificador, de 358M parametros.

El adaptador entrena el codificador para producir vectores de 1.024 dimensiones con norma unitaria, disenados para poder truncarse a 512, 256 o 128 dimensiones (Matryoshka). Parte de un modelo base que, sin adaptar, obtiene unos 0.04 nDCG@10 en recuperacion; con el adaptador alcanza 0.610 de media en diez tareas publicas de recuperacion en ingles, por delante de all-MiniLM-L6 (0.589) y sentence-t5-large (0.542) en las mismas tareas.

Su relevancia actual reside en dos factores: su tamano reducido (un archivo de 61 MB sobre una base compartida) y su soporte de late chunking, que permite leer hasta 2.048 tokens en una sola pasada y mantener la precision en tareas de aguja hasta 32.768 tokens. Es un modelo asimetrico que distingue prefijos de consulta y de pasaje, y esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre el codificador de Thelivu-750M (encoder-decoder) |
| Parametros totales | 15,14M entrenables en el adaptador; codificador en uso de 358M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por texto en uso ordinario; hasta 2.048 tokens en una pasada con late chunking |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 para el adaptador; el modelo base tiene licencia propia |
| Formato de pesos | adapter.safetensors con adapter_config.json (formato Thelivu, no PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica un LoRA de rank 32 (15,14M parametros entrenables) sobre el codificador del modelo base Thelivu-750M, que es de tipo encoder-decoder. El adaptador se almacena como un unico archivo de rango 32 resultante de la fusion ponderada de tres adaptadores entrenados por separado. La salida son vectores float de 1.024 dimensiones con norma unitaria, entrenados para poder recortarse a 512, 256 o 128 dimensiones mediante el parametro `dim=` (Matryoshka). El modelo es asimetrico: las consultas y los pasajes se codifican con prefijos distintos (`query: ` y `passage: `) y el codigo anade automaticamente el prefijo y el token de fin. Las consultas se truncan a 64 tokens y los pasajes a 512.

El entrenamiento uso pares de texto publicos: pares pregunta-respuesta, pares de FAQ, pares de afirmacion-evidencia y pares titulo-resumen de texto cientifico y enciclopedico, incluido texto con formulas y notacion. El dataset se limpio y preproceso antes del entrenamiento; solo se emplearon datos cuya licencia permite uso comercial y se eliminaron todos los textos que aparecen en los benchmarks. La tecnica de entrenamiento fue aprendizaje contrastivo in-batch. El adaptador no contiene texto de entrenamiento. Incluye late chunking integrado, con ventana y solapamiento configurables por llamada.

## Capacidades

- Generacion de embeddings de texto en ingles para busqueda semantica y recuperacion consulta-pasaje.
- Vectores de 1.024 dimensiones truncables a 512, 256 o 128 dimensiones (Matryoshka), todos con norma unitaria.
- Late chunking integrado: lectura de hasta 2.048 tokens en una sola pasada, de modo que cada vector de fragmento conserva el contexto circundante.
- Precision mantenida en la tarea de aguja (needle) de 0,76 a 0,92 a todas las longitudes entre 256 y 32.768 tokens.
- Modelo asimetrico con prefijos diferenciados para consulta y pasaje.
- Soporte de texto cientifico y tecnico, incluido texto con formulas y notacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un modelo de embeddings.
- No soporta otros idiomas distintos del ingles.

## Casos de uso

- Recuperacion en pipelines RAG: el modelo genera el vector de la consulta y de cada pasaje de la base documental para seleccionar los fragmentos mas relevantes antes de pasarlos a un LLM generador; su tamano reducido permite autohospedarlo en CPU o GPU.
- Busqueda semantica sobre documentacion tecnica y cientifica: los pares titulo-resumen y afirmacion-evidencia del entrenamiento, incluido texto con formulas, lo hacen adecuado para buscar en articulos y manuales tecnicos.
- Recuperacion sobre documentos largos con late chunking: se lee el documento completo en una pasada de hasta 2.048 tokens y se generan vectores por fragmento que conservan el contexto, lo que mejora la recuperacion frente a modelos con ventana de 512 tokens o menor.
- Despliegue autocontenido y privado: al ser un archivo de 61 MB sobre una base compartida, el texto no sale de la maquina del usuario, lo que encaja en entornos con requisitos de privacidad.
- Sistemas de busqueda de preguntas frecuentes y soporte: el modelo obtiene 0.946 en Quora, por lo que es adecuado para emparejar preguntas de usuarios con respuestas de una FAQ.
- Indexacion con vectores compactos: el truncado Matryoshka a 512, 256 o 128 dimensiones reduce el almacenamiento y el coste de busqueda por similitud cuando la precision exigida lo permite.
- Verificacion de afirmaciones contra evidencia: los pares afirmacion-evidencia del entrenamiento y el resultado de 0.661 en SciFact lo orientan a tareas de comprobacion factual sobre literatura cientifica.

## Benchmarks y rendimiento

Resultados de nDCG@10 en tareas publicas de recuperacion en ingles, segun la model card:

| Tarea | Thelivu-750M-Embedding |
|---|---|
| Media en diez tareas de recuperacion | 0.610 |
| Quora | 0.946 |
| HotpotQA | 0.863 |
| FiQA | 0.387 |
| SciFact | 0.661 |
| Documentos largos (un vector por documento) | 0.494 |
| Base sin adaptador | ~0.04 |

Comparativa en documentos largos (un vector por documento, ventana de 512 tokens o menor):

| Modelo | nDCG@10 |
|---|---|
| Thelivu-750M-Embedding | 0.494 |
| Arctic-Embed-M | 0.472 |
| e5-base | 0.462 |
| bge-base | 0.421 |
| all-MiniLM-L6 | 0.355 |

Comparativa en la media de diez tareas de recuperacion:

| Modelo | nDCG@10 |
|---|---|
| Thelivu-750M-Embedding | 0.610 |
| all-MiniLM-L6 | 0.589 |
| sentence-t5-large | 0.542 |

Tarea de aguja (needle): precision de 0,76 a 0,92 a todas las longitudes entre 256 y 32.768 tokens, el mejor resultado de late chunking entre los modelos probados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 61 MB y el codificador en uso tiene 358M parametros, por lo que la huella es moderada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma explicita; el modelo declara ejecutarse en CPU o GPU.
- Opciones de despliegue: el adaptador usa formato Thelivu (no PEFT) y requiere el codigo de carga del repositorio de GitHub (adapter/embedding_adapter) junto con torch, numpy, safetensors, tokenizers, pyyaml y huggingface_hub. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio | nDCG@10 docs largos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Thelivu-750M-Embedding | LoRA 15,14M sobre codificador de 358M | 512; 2.048 con late chunking | 0.610 | 0.494 | Apache 2.0 (adaptador) | Hugging Face, requiere modelo base |
| all-MiniLM-L6 | no disponible | no disponible (512 o menor) | 0.589 | 0.355 | no disponible | Hugging Face |
| sentence-t5-large | no disponible | no disponible | 0.542 | no disponible | no disponible | Hugging Face |
| bge-base | no disponible | 512 o menor | no disponible | 0.421 | no disponible | Hugging Face |
| e5-base | no disponible | 512 o menor | no disponible | 0.462 | no disponible | Hugging Face |
| Arctic-Embed-M | no disponible | 512 o menor | no disponible | 0.472 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo admite ingles; cualquier otro idioma queda fuera de su alcance declarado.
- No esta disenado para similitud de frases ni para puntuacion de parafrasis: esta construido para emparejamiento pregunta-pasaje.
- En texto corto en ingles, modelos compactos gratuitos como bge-base y e5-base obtienen puntuaciones superiores en el benchmark; conviene compararlos si el objetivo es unicamente la maxima puntuacion en ese caso.
- Riesgo de alusionacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El adaptador es Apache 2.0, pero el modelo base tiene su propia licencia, que debe revisarse antes de uso comercial.
- El adaptador comprueba una huella de los pesos base y se niega a cargarse sobre cualquier base distinta de Thelivu-750M.
- Usa un formato propio (adapter.safetensors con adapter_config.json) y no el formato PEFT, por lo que requiere el codigo de carga del repositorio del proyecto.
- El adaptador no contiene texto de entrenamiento, pero no se detallan mas garantias sobre el dataset empleado.

## Enlaces

- Hugging Face: https://huggingface.co/Thelivu/Thelivu-750M-Embedding
- Modelo base: https://huggingface.co/Thelivu/Thelivu-750M
- Informe tecnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M-Embedding/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
