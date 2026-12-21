# willtheorangeguy/cozy-coding-hour-qwen2.5-7b

## Resumen

`willtheorangeguy/cozy-coding-hour-qwen2.5-7b` es un adaptador LoRA (PEFT) entrenado sobre `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` para generar intercambios de texto ficticios entre los anfitriones TJ y Begin del pódcast Cozy Coding Hour. Lo desarrolla el usuario de Hugging Face `willtheorangeguy` como experimento no oficial y no está respaldado por los anfitriones del programa. No sintetiza audio ni reproduce declaraciones reales: el objetivo es producir diálogo escrito con el estilo de la conversación del pódcast.

El adaptador se publica en dos formatos: un archivo GGUF (`cozy.gguf`) pensado para cargarse como LoRA sobre Qwen2.5 7B Instruct con escala 0,70 dentro de la aplicación Podcast Lab, y los ficheros PEFT estándar (`adapter_model.safetensors` y `adapter_config.json`) para uso desde Python. El repositorio ocupa 0,2 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo base. Su relevancia es acotada: sirve como ejemplo de ajuste fino ligero con Unsloth sobre un modelo de 7B cuantizado en 4 bits, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-7B-Instruct; rango 16, alpha 16 |
| Parametros totales | No disponible (solo se publican los pesos del adaptador; el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento |
| Tipos de cuantizacion | Base cargada en 4 bits (bnb-4bit) durante el entrenamiento; adaptador en safetensors y GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT) y `cozy.gguf` (LoRA en GGUF) |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth sobre el modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, cargado en cuantizacion de 4 bits. La configuración LoRA usa rango 16 y alpha 16, con pérdida restringida a los tokens de completado (completion-only loss), contexto de 2.048 tokens y 2 épocas. El conjunto de entrenamiento consta de 180 intercambios extraídos de 5 episodios del pódcast; la evaluación usa 29 intercambios de un episodio distinto. El índice de búsqueda cubre los 6 episodios con 586 pasajes, aunque la evaluación se ejecutó sin búsqueda.

Los datos se construyeron alineando marcas temporales con el audio y agrupando las intervenciones mediante dos clústeres de hablante. Los prompts de tema se derivaron de los títulos de los episodios y de palabras clave de los intercambios. La pérdida de entropía cruzada en el conjunto reservado bajó de 3,3268 antes del entrenamiento a 2,7071 después, una mejora de aproximadamente 0,62 puntos que mide únicamente la predicción de texto de transcripción, no la fidelidad de los anfitriones ni la exactitud factual.

## Capacidades

- Generación de texto en inglés con el estilo de diálogo de dos hablantes (TJ y Begin) del pódcast.
- Producción de intercambios conversacionales de varios turnos a partir de un tema o prompt.
- Integración con búsqueda por pasajes dentro de la aplicación Podcast Lab (índice de 586 pasajes sobre 6 episodios), aunque no se evaluó con búsqueda activa.
- Carga como LoRA sobre Qwen2.5 7B Instruct con escala configurable (0,70 por defecto en la aplicación).
- No sintetiza audio.
- No dispone de modo de razonamiento, visión, tool calling ni capacidades de agente propias; hereda únicamente las del modelo base si se combinan con él.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Generación de guiones ficticios de pódcast: el adaptador produce diálogos entre dos hablantes a partir de un tema, útil para prototipar formatos de episodio o material de práctica sin grabar audio.
- Demostración de ajuste fino con Unsloth: sirve como plantilla reproducible de LoRA de rango 16 sobre un 7B en 4 bits con 180 ejemplos y 2 épocas, para validar pipelines de entrenamiento ligeros.
- Evaluación de adaptadores GGUF en aplicaciones de escritorio: el archivo `cozy.gguf` permite probar la carga de LoRA en GGUF con escala 0,70 dentro de Podcast Lab o en runtimes compatibles.
- Generación de datos sintéticos de conversación: los intercambios generados pueden usarse como corpus de arranque para clasificadores de diálogo o para pruebas de interfaz conversacional.
- Investigación sobre memorización en ajustes pequeños: con 180 ejemplos y una pérdida de 2,7071, el modelo es un caso práctico para estudiar cuándo un adaptador reproduce pasajes literales del corpus.
- Educación y divulgación: ejemplo didáctico de cómo un adaptador de 0,2 GB modifica el comportamiento de un modelo base sin redistribuir los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo es la pérdida de entropía cruzada en el conjunto reservado:

| Metrica | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| Entropia cruzada (held-out, 29 intercambios) | 3,3268 | 2,7071 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen2.5 7B Instruct, cuyos requisitos dependen de la cuantización elegida (no especificada en la ficha).
- GPU recomendadas: no disponible. El entrenamiento se realizó con carga en 4 bits mediante Unsloth, lo que sugiere GPU con soporte de bitsandbytes, pero la model card no indica modelo concreto.
- Cabe en GPU de consumo: no disponible; depende del formato en que se cargue el modelo base.
- Opciones de despliegue: PEFT con Python (ficheros `adapter_model.safetensors` y `adapter_config.json`) y carga de LoRA en GGUF (`cozy.gguf`) dentro de Podcast Lab. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros adaptadores ni con el modelo base sin ajustar, y no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los hablantes se agruparon con dos clústeres de hablante; interjecciones cortas, invitados, solapamientos de diálogo, anuncios y errores de transcripción pueden estar mal asignados.
- El modelo puede memorizar pasajes del corpus o inventar hechos; hay que revisar las salidas antes de compartirlas.
- La pérdida de entropía cruzada mide predicción de texto de transcripción; la fidelidad a los anfitriones, la originalidad y la exactitud factual requieren revisión humana independiente.
- El entrenamiento usó solo 180 intercambios de 5 episodios y 2 épocas, un volumen muy pequeño que favorece el sobreajuste y la reproducción literal.
- Licencia no disponible: hay que revisar los derechos del programa original y del modelo base antes de distribuir o usar comercialmente.
- El adaptador no está respaldado por los anfitriones del pódcast y no representa sus declaraciones reales.
- Soporte de idioma limitado al inglés.
- Contexto de entrenamiento de 2.048 tokens, insuficiente para diálogos largos sin truncar.
- No sintetiza audio; cualquier expectativa de voz queda fuera del alcance del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/cozy-coding-hour-qwen2.5-7b
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
