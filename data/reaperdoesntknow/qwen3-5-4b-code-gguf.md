# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen

reaperdoesntknow/qwen3.5-4B-Code-GGUF es una publicación de pesos en formato GGUF derivada de un modelo Qwen3.5 de 4B orientado a código, distribuida por el usuario reaperdoesntknow. El repositorio no contiene un modelo entrenado desde cero, sino una conversión a GGUF de un checkpoint Qwen3.5-4B, realizada según la model card con Unsloth. Incluye tres cuantizaciones del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) y un proyector multimodal en BF16 (mmproj), lo que confirma que el modelo base es de tipo vision-language.

El modelo subyacente declara 4.326.350.848 parámetros totales (aproximadamente 4,3 mil millones) y una arquitectura Qwen3_5ForConditionalGeneration con componentes de texto y visión, según el config.json citado. El componente de texto se configura en bfloat16, aunque eso no describe la precisión de almacenamiento de los ficheros GGUF cuantizados.

La relevancia de esta ficha es acotada: el repositorio tiene 4.622 descargas y 10,7 GB de tamaño, pero la model card no documenta licencia, idiomas, benchmarks, datos de entrenamiento ni evaluación de seguridad. Se trata, por tanto, de un artefacto de conversión para experimentación local, no de una release con garantías de rendimiento o de calidad de código verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con componente de texto y componente de visión) |
| Parametros totales | 4.326.350.848 (aprox. 4,3 B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (modelo de lenguaje); BF16 en el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los metadatos GGUF no la declaran) |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |

## Arquitectura y entrenamiento

El config.json incluido identifica la clase Qwen3_5ForConditionalGeneration, con un componente de texto y un componente de visión; el componente de texto se especifica en bfloat16. Esto sitúa al modelo base en la familia Qwen3.5 multimodal, no en un transformer de texto puro. La model card no detalla el número de capas, dimensión oculta, cabezas de atención ni el mecanismo de atención empleado, por lo que no es posible confirmar si incorpora atención lineal, decodificación especulativa u otras innovaciones de la familia.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste específico para código. La conversión a GGUF se atribuye a Unsloth, pero la model card no identifica la revisión exacta del checkpoint de origen, el comando de conversión ni la versión de la herramienta de cuantización, de modo que no se puede afirmar una correspondencia exacta entre estos GGUF y un checkpoint concreto. El nombre "Code" del repositorio no está respaldado por documentación de entrenamiento ni por una evaluación de código publicada.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Procesamiento de imágenes: el repositorio incluye un proyector multimodal (Qwen3.5-4B.BF16-mmproj.gguf) que, junto con un runtime compatible, habilita entradas visuales.
- Orientación a código por nombre del release, si bien no hay benchmark ni documentación que lo verifique.
- Compatibilidad con llama.cpp y llama-cpp, incluyendo el soporte multimodal mediante llama-mtmd-cli.
- Compatibilidad declarada con endpoints (etiqueta "endpoints_compatible"), lo que sugiere despliegue vía API en infraestructura de Hugging Face.
- Soporte de plantillas de chat mediante la opción --jinja en llama-cli, sujeta a la revisión del runtime instalado.
- Tool calling, razonamiento multi-paso, modo thinking, audio y capacidades multilingües: no disponible (no documentado en la información proporcionada).

## Casos de uso

- Experimentación local con modelos multimodales: cargar el Q4_K_M junto con el proyector mmproj en llama.cpp permite probar entradas de imagen y texto en hardware de consumo, sin depender de servicios en la nube.
- Evaluación de cuantizaciones: al ofrecer Q4_0, Q4_K_M y Q8_0 del mismo modelo, el repositorio sirve para medir la degradación de calidad y el ahorro de memoria entre niveles de cuantización en una tarea concreta.
- Pruebas de pipelines de generación de código en local: útil para validar flujos de autocompletado o revisión de código en entornos aislados, asumiendo que el código generado debe revisarse y probarse antes de ejecutarse.
- Prototipado de asistentes con entrada de imagen: combinando el modelo de lenguaje con el proyector, se pueden construir demos de descripción de capturas o de ayuda contextual sobre imágenes en un portátil con GPU consumer.
- Integración en herramientas de desarrollo basadas en llama.cpp: el formato GGUF permite incorporar el modelo a editores o plugins que ya usan llama-cpp como backend, sin reescribir la integración.
- Comparación de runtimes: sirve como banco de pruebas para verificar el soporte de Qwen3.5 en distintas revisiones de llama.cpp y en herramientas derivadas, dado que la model card advierte que el soporte depende de la versión instalada.
- Despliegue en endpoints compatibles: la etiqueta "endpoints_compatible" permite probar el modelo como servicio HTTP en infraestructura de Hugging Face para evaluaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los ficheros revisados no incluyen benchmark de código, comparación entre cuantizaciones ni evaluación de seguridad.

## Requisitos de hardware

- VRAM estimada: no documentada por el autor. Como referencia de orden de magnitud, un modelo de 4,3 B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, en Q8_0 del orden de 4,5-5 GB y en Q4_0 ligeramente menos que Q4_K_M; a ello hay que sumar el proyector multimodal en BF16 y la caché KV, cuyo tamaño depende del contexto configurado.
- GPU recomendadas: no disponible. No hay pruebas de inferencia ni requisitos de memoria específicos publicados para estas exportaciones.
- GPU consumer: por tamaño de pesos, las cuantizaciones Q4 y Q8 son compatibles con GPUs consumer de 8 GB o más, siempre que el runtime soporte Qwen3.5 y se ajuste el contexto; esta afirmación es una estimación por tamaño, no un dato del autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli para multimodal), runtimes GGUF compatibles con Qwen3.5 y endpoints compatibles con el formato del repositorio. vLLM, TGI y Ollama no están mencionados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye benchmarks ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el repositorio relacionado Qwen3.5-4B-Coder (formato Transformers, del mismo autor) sería el punto de partida natural para comparar la versión GGUF frente al checkpoint sin cuantizar, pero no se dispone de datos de rendimiento de ninguno de los dos.

## Limitaciones y advertencias

- Licencia no declarada: los metadatos GGUF no incluyen licencia ni modelo base; es obligatorio confirmar los términos del modelo de origen antes de redistribuir o usar comercialmente.
- Sin evaluación de calidad: no hay benchmark de código, comparación entre cuantizaciones ni evaluación de seguridad; el nombre "Code" no garantiza mejor rendimiento en programación.
- Riesgo de código defectuoso: la model card advierte que el código generado puede contener errores o vulnerabilidades y debe revisarse y probarse antes de ejecutarse.
- Riesgo de alucinación: no evaluado en la documentación disponible.
- Idiomas y contexto: no documentados, lo que impide garantizar un comportamiento multilingüe o una ventana de contexto concreta.
- Dependencia del runtime: el soporte de Qwen3.5 y de las opciones --jinja y multimodal depende de la revisión instalada de llama.cpp; una versión antigua puede fallar al cargar el modelo.
- El proyector mmproj no es un modelo independiente: no puede sustituir al fichero principal del modelo de lenguaje.
- La cuantización altera las salidas: conviene evaluar el fichero y el runtime exactos que se vayan a usar en producción.
- No exponer secretos ni sistemas de producción a código generado sin revisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF/tree/main
- Repositorio relacionado en Transformers: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
