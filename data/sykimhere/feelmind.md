# sykimhere/FeelMind

## Resumen

FeelMind es un adaptador PEFT/LoRA entrenado sobre el modelo base `google/gemma-4-E4B-it`, desarrollado por el usuario sykimhere. Su proposito es generar respuestas breves de empatia a partir de frases cargadas de emocion escritas por usuarios coreanoparlantes. El repositorio no contiene los pesos completos de Gemma, sino unicamente el adaptador LoRA (0,1 GB), que debe combinarse con el modelo base para poder utilizarse.

El modelo se orienta a la investigacion sobre conversacion emocional y empatia en coreano, asi como a la creacion de prototipos de IA de reconocimiento emocional y a pruebas internas de calidad de respuesta. No esta pensado como sustituto de diagnostico medico, asesoramiento psicologico ni atencion de crisis.

Se trata de un modelo de generacion de texto con un formato de salida estructurado que combina una etiqueta de emocion con su probabilidad y un mensaje de respuesta empatica. La model card advierte explicitamente de que no se ha completado una evaluacion formal de su calidad ni de su precision en la clasificacion emocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `google/gemma-4-E4B-it` |
| Parametros totales | no disponible (el repositorio solo contiene el adaptador LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 (segun metadatos de Hugging Face); la model card remite a las condiciones del modelo base Gemma y del dataset de entrenamiento |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

FeelMind es un adaptador LoRA de bajo rango entrenado mediante PEFT sobre el modelo `google/gemma-4-E4B-it`. No se especifican en la informacion disponible el rango del adaptador, los hiperparametros de entrenamiento, el numero de tokens utilizados ni la composicion exacta del dataset. La model card indica que el entrenamiento se realizo sobre frases con carga emocional en coreano y que se emplearon seis categorias de emocion, sin detallar cuales son.

El formato de salida aprendido durante el entrenamiento sigue el esquema `감정: [emocion] ([probabilidad])` seguido de `응답: [mensaje empatico]`. La propia model card aclara que el valor de probabilidad no es una confianza calibrada del modelo y recomienda calcular la etiqueta de emocion y su probabilidad con un clasificador de emociones independiente en produccion. No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto conversacional breve orientado a respuestas empaticas en coreano.
- Clasificacion aproximada de emocion en seis categorias, expresada dentro del texto generado.
- Produccion de un mensaje de respuesta empatica acompanando a la etiqueta emocional.
- Formato de salida estructurado y predecible (`감정:` / `응답:`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al coreano segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de asistentes de acompanamiento emocional en coreano: el adaptador puede integrarse sobre Gemma para generar respuestas empaticas breves en entornos de prueba internos, siempre con validacion humana.
- Investigacion academica sobre generacion de empatia: permite comparar la salida del modelo base frente a la version con LoRA en estudios sobre naturalidad y adecuacion contextual de las respuestas.
- Etiquetado asistido de emociones en corpus coreanos: el formato de salida con etiqueta y probabilidad facilita un primer filtrado, aunque la model card recomienda sustituirlo por un clasificador dedicado.
- Generacion de respuestas de apoyo en aplicaciones de bienestar emocional de baja criticidad: puede redactar mensajes de acompannamiento para pantallas de diario o check-in emocional, con supervision editorial.
- Experimentacion con PEFT y LoRA: sirve como ejemplo practico de adaptacion de un modelo Gemma a una tarea concreta y de un idioma especifico para equipos que quieran replicar el flujo.
- Evaluacion de riesgos y seguridad en IA conversacional: util para estudiar como responde un adaptador de empatia ante frases agresivas o situaciones de crisis, dado que la model card reconoce la necesidad de politicas de seguridad adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones de naturalidad, adecuacion contextual, efecto del LoRA frente al modelo base, repeticion y seguridad estan pendientes de realizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base `google/gemma-4-E4B-it` y de la cuantizacion elegida, no del adaptador LoRA, que ocupa 0,1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de su cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con librerias compatibles (por ejemplo, Transformers con PEFT); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de empatia en coreano sobre Gemma) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo se limita a conversacion empatica en coreano; no se ha validado su comportamiento en otros idiomas.
- No se ha completado una evaluacion formal de la precision en clasificacion emocional ni de la calidad de las respuestas generadas.
- El entrenamiento cubre solo seis categorias de emocion, por lo que puede no representar adecuadamente el espectro emocional completo.
- Riesgo de alucinacion: la model card advierte de que puede generar contenido factualmente incorrecto o malinterpretar la emocion del usuario.
- El valor de probabilidad incluido en la salida no es una confianza calibrada; no debe usarse como tal en produccion.
- No debe emplearse para diagnostico medico, sustitucion de asesoramiento psicologico ni respuesta ante crisis de emergencia.
- Requiere politicas de seguridad adicionales para frases agresivas o situaciones de crisis.
- La licencia del adaptador figura como apache-2.0 en los metadatos, pero la model card exige revisar por separado las condiciones del modelo base Gemma y las del dataset de entrenamiento antes de redistribuir o desplegar el adaptador.
- El repositorio contiene unicamente el adaptador LoRA, no los pesos completos; es imprescindible disponer del modelo base `google/gemma-4-E4B-it`.

## Enlaces

- Hugging Face: https://huggingface.co/sykimhere/FeelMind
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
