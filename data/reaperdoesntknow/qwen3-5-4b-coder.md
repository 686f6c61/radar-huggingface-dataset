# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un checkpoint afinado de Qwen3.5 4B publicado por el usuario reaperdoesntknow, derivado del modelo base unsloth/Qwen3.5-4B. Se distribuye en formato Safetensors fragmentado en dos shards, con configuracion de arquitectura Qwen3_5ForConditionalGeneration que incluye tanto configuracion de texto como de vision, lo que lo situa en la categoria de modelos multimodales image-text-to-text.

El nombre del repositorio sugiere una orientacion a tareas de programacion, pero la model card no documenta receta de entrenamiento, dataset, hiperparametros ni evaluacion comparativa, por lo que la denominacion "Coder" no debe interpretarse como evidencia de mejora en rendimiento de codigo. El modelo cuenta con 4.659.865.088 parametros y se publica bajo licencia Apache-2.0, lo que facilita su uso comercial y su experimentacion local.

Su relevancia actual radica en que ofrece una alternativa de ~4.700 millones de parametros con soporte multimodal declarado en la configuracion y licencia permisiva, adecuada para entornos de desarrollo con recursos limitados. No obstante, al carecer de benchmarks publicados y de documentacion de entrenamiento, debe tratarse como un checkpoint experimental que requiere evaluacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (texto + vision) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio (existe un repo GGUF separado: reaperdoesntknow/qwen3.5-4B-Code-GGUF) |
| Idiomas soportados | ingles (segun metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards + indice de pesos) |
| Dtype configurado en texto | bfloat16 (valor de configuracion, no garantia de dtype uniforme de todos los tensores) |
| Version de Transformers registrada | 5.3.0 (procedencia, no minimo verificado) |
| Tamano del repositorio | 18.7 GB |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/Qwen3.5-4B |

## Arquitectura y entrenamiento

La arquitectura registrada en config.json es Qwen3_5ForConditionalGeneration, con configuracion tanto de texto como de vision. El checkpoint se exporta en dos shards de Safetensors acompanados de indice de pesos, tokenizer, configuracion de processor y plantilla de chat. El dtype configurado para el modulo de texto es bfloat16, aunque la propia model card advierte que esto es un valor de configuracion y no una afirmacion sobre el dtype de todos los tensores almacenados; la plantilla de exportacion original etiquetaba el modelo como FP16.

En cuanto al entrenamiento, la model card original identifica Unsloth y Hugging Face TRL como herramientas de entrenamiento, pero no documenta composicion del dataset, preprocesado, hiperparametros, duracion del entrenamiento ni criterios de seleccion de checkpoint. Tampoco se especifica si hubo fases de RLHF, DPO u otro tipo de alineacion. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida en el repositorio.
- Orientacion declarada a asistencia de codigo por el nombre del repositorio, aunque sin evidencia documentada de mejora frente al modelo base.
- Configuracion multimodal image-text-to-text en la arquitectura; la model card advierte explicitamente que la presencia de configuracion de vision no establece rendimiento probado en comprension de imagenes.
- Compatibilidad con endpoints (tag endpoints_compatible) y con text-generation-inference.
- Soporte de inferencia mediante Transformers (se requiere una version que soporte la arquitectura Qwen3.5 conditional-generation).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades de audio en la informacion disponible.
- Capacidades multilingues: solo ingles segun los metadatos del repositorio.

## Casos de uso

- Asistencia de codigo en entorno local: el modelo puede utilizarse como asistente conversacional para explicar fragmentos de codigo, proponer refactorizaciones o generar funciones sencillas en un entorno de desarrollo personal, aprovechando su tamano de ~4.700 millones de parametros para ejecucion en hardware de consumo.
- Experimentacion academica con checkpoints afinados: investigadores pueden usar este checkpoint como punto de partida para estudiar el efecto de fine-tuning sobre el modelo base unsloth/Qwen3.5-4B, comparando salidas y midiendo degradacion o mejora con sus propios conjuntos de evaluacion.
- Evaluacion de pipelines multimodales: dado que la arquitectura declara configuracion de vision, el modelo puede servir para probar la integracion de pipelines image-text-to-text en Transformers, verificando si el checkpoint conserva capacidades visuales tras el afinado.
- Generacion de documentacion tecnica en ingles: el modelo puede redactar comentarios, docstrings y documentacion de API a partir de fragmentos de codigo, con revision humana obligatoria antes de incorporar los resultados a un repositorio.
- Prototipado de chatbots de codigo: integrado mediante text-generation-inference o endpoints compatibles, puede desplegarse como backend de un asistente interno de preguntas sobre sintaxis, librerias y patrones de programacion en ingles.
- Banco de pruebas de cuantizacion: junto con el repositorio GGUF separado (reaperdoesntknow/qwen3.5-4B-Code-GGUF), permite comparar calidad de salida entre pesos Safetensors en bfloat16 y versiones cuantizadas en distintos formatos GGUF.
- Educacion y aprendizaje de programacion: puede emplearse como tutor conversacional en ingles para explicar conceptos basicos, siempre que el usuario valide las respuestas, dado el riesgo de alucinacion documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se suministra ningun benchmark de codigo reproducible, comparacion con baseline ni evaluacion de seguridad, y que la afirmacion generica de velocidad de entrenamiento de la plantilla original no debe tratarse como resultado medido para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos (4.659.865.088 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,7 GB para pesos, mas overhead; viable en GPUs consumer de 8 GB con contexto limitado.
- VRAM estimada en cuantizacion de 4 bits (via GGUF del repositorio separado): alrededor de 2,5-3 GB para pesos, viable en GPUs de 6-8 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en bfloat16 sin cuantizar; RTX 3090, RTX 4080 o RTX 4070 Ti para bfloat16 con contexto reducido; RTX 3060 12GB, RTX 4060 Ti 16GB o GPUs de 8 GB para cuantizacion 4-8 bits.
- Cabe en GPU consumer: si, en configuraciones cuantizadas de 4-8 bits; en bfloat16 completo requiere GPUs de gama alta con al menos 12-16 GB.
- Opciones de despliegue: Transformers (requiere version compatible con Qwen3.5 conditional-generation), text-generation-inference, endpoints compatibles; llama.cpp u Ollama a traves del repositorio GGUF separado reaperdoesntknow/qwen3.5-4B-Code-GGUF, aunque la model card advierte que no se registra la revision fuente de conversion.
- Latencia y throughput estimados: no disponibles; la model card no reporta mediciones de inferencia ni de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Coder (este) | 4.659.865.088 | no disponible | Apache-2.0 | Hugging Face, Safetensors + GGUF separado | Fine-tune sin benchmarks publicados |
| unsloth/Qwen3.5-4B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva este checkpoint |
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face, GGUF | Repositorio hermano en formato GGUF; relacion exacta de conversion no registrada |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento, contexto o calidad frente a alternativas de la misma categoria. La comparativa se limita a los repositorios directamente relacionados mencionados en la model card.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evaluacion reproducible de codigo, comparacion con baseline ni evaluacion de seguridad; el nombre "Coder" no constituye evidencia de mejora.
- Receta de entrenamiento no documentada: se desconocen dataset, hiperparametros, duracion y criterios de seleccion de checkpoint, lo que impide reproducir o auditar el afinado.
- Riesgo de alucinacion: la model card advierte que las salidas pueden ser incorrectas, inseguras o incompatibles con las dependencias del usuario; todo codigo generado debe revisarse y probarse antes de su uso.
- Capacidades de vision no verificadas: la configuracion multimodal existe en la arquitectura, pero no se ha probado el rendimiento en comprension de imagenes para este checkpoint concreto.
- Idioma limitado: solo ingles segun los metadatos; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no disponible: no se documenta la ventana de contexto, lo que dificulta planificar cargas con conversaciones o ficheros largos.
- Dtype no uniforme: el dtype configurado es bfloat16 pero no se garantiza que todos los tensores almacenados lo sean; la plantilla original etiquetaba FP16.
- Version de Transformers: se registra 5.3.0 como procedencia, no como minimo verificado; versiones anteriores pueden no cargar la arquitectura Qwen3.5 conditional-generation.
- Relacion con el repo GGUF no acreditada: la revision fuente de conversion del repositorio GGUF separado no esta registrada, por lo que no se puede afirmar equivalencia exacta entre ambos checkpoints.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la ausencia de evaluacion de seguridad y de documentacion de datos de entrenamiento introduce riesgos que deben valorarse antes de desplegarlo en produccion.
- No ejecutar codigo o comandos generados con acceso a secretos o sistemas de produccion sin revision previa, segun la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF relacionado: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
