# rexmhall09/kenchi-base

## Resumen

Kenchi 1 base es un modelo de lenguaje de tipo base (checkpoint previo al ajuste fino) desarrollado por Rex Hall (rexmhall09), publicado en Hugging Face con el identificador `rexmhall09/kenchi-base`. Se trata de un modelo de aproximadamente 496 millones de parámetros entrenado desde cero sobre unos 7,06 mil millones de tokens, con una ventana de contexto de 2.048 tokens y etiquetas que indican una arquitectura híbrida basada en Mamba2 combinada con componentes transformer.

Su función es la continuación de texto sin ajuste conversacional: no es un chatbot ni dispone de un mecanismo entrenado para reconocer cuándo no sabe algo. Es la base sobre la que se construye Kenchi 1, la versión ajustada del mismo proyecto, y resulta relevante ahora como caso de estudio de entrenamiento desde cero de un modelo de menos de 500 millones de parámetros con una arquitectura híbrida Mamba2 y licencia MIT, lo que facilita su inspección, reproducción y uso experimental en entornos con recursos limitados.

El modelo está orientado principalmente al inglés, aunque el corpus de entrenamiento incluyó texto web en japonés, español, chino, código, matemáticas y libros de texto sintéticos. Su código es personalizado (`custom_code`), por lo que requiere `trust_remote_code=True` en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 (etiquetas: kenchi, mamba2, hybrid, custom_code) |
| Parametros totales | 496.486.362 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (etiqueta `en`); entrenamiento con algo de japonés, español, chino y otro texto web |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kenchi 1 base emplea una arquitectura híbrida de tipo Mamba2, según las etiquetas de la model card (`mamba2`, `hybrid`), implementada con código personalizado en `transformers`. No se detallan en la información disponible el número de capas, el tamaño oculto, las cabezas de atención ni la proporción exacta entre capas Mamba y capas transformer. El modelo tiene aproximadamente 496,5 millones de parámetros y una ventana de contexto limitada a 2.048 tokens.

El entrenamiento se realizó desde cero sobre unos 7,06 mil millones de tokens. La composición del corpus incluía mayoritariamente texto web educativo en inglés, junto con algo de texto web en japonés, español, chino y otros idiomas, además de código, matemáticas y libros de texto sintéticos. En la última fase del preentrenamiento se mezclaron ejemplos de instrucciones, conversación y llamadas a funciones. Parte de los datos de entrenamiento fue generada por modelos Qwen. No se indica en la información disponible si hubo fases de RLHF o DPO; al ser un checkpoint base, no se espera un ajuste alineado de ese tipo. El modelo comparte código con Kenchi 1 y conserva un método `chat()` y pesos de autocomprobación, pero la model card advierte explícitamente de que no están pensados para usarse con el modelo base.

## Capacidades

- Generación de texto y continuación de documentos en inglés, con el token de inicio de documento `<|endoftext|>`.
- Procesamiento de código, matemáticas y contenido educativo, dado el corpus de entrenamiento.
- Soporte multilingüe limitado: aunque entrenado principalmente en inglés, el corpus incluyó texto en japonés, español y chino.
- Capacidad residual de instrucciones, conversación y llamadas a funciones por la mezcla de ejemplos en la última fase del preentrenamiento, sin garantías de funcionamiento consistente.
- No dispone de modo de razonamiento explícito ni de capacidades de visión o audio según la información disponible.
- No es un modelo ajustado para diálogo ni para reconocer sus propios límites de conocimiento.

## Casos de uso

- Generación y autocompletado de texto educativo: el modelo puede continuar explicaciones sobre temas como fotosíntesis o conceptos científicos, aprovechando su entrenamiento mayoritario en texto web educativo en inglés.
- Prototipado de pipelines de generación de texto con arquitecturas híbridas: sirve para experimentar con Mamba2 en `transformers` con código personalizado en un tamaño manejable de menos de 500 millones de parámetros.
- Investigación sobre entrenamiento desde cero: el proyecto documenta datos, tokens y código, lo que lo convierte en referencia reproducible para estudiar curvas de aprendizaje en modelos pequeños.
- Generación de fragmentos de código y ejemplos técnicos: aunque sin garantías de corrección, el corpus incluyó código, por lo que puede emplearse en tareas exploratorias de autocompletado.
- Base para ajuste fino posterior: al ser un checkpoint base con licencia MIT, puede usarse como punto de partida para fine-tuning supervisado en dominios concretos con menos de 2.048 tokens de contexto.
- Evaluación comparativa de arquitecturas híbridas frente a transformers puros del mismo orden de parámetros en tareas de perplejidad y continuación de texto.
- Experimentación docente sobre tokenización con SentencePiece y despliegue con `transformers>=4.44.2` en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no ha sido evaluado por separado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para los pesos (496,5 millones de parámetros) más memoria para activaciones y caché de estado, holgadamente por debajo de 2 GB en la mayoría de configuraciones.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4070 y RTX 4090, así como en CPU para pruebas.
- GPU de centro de datos como A100 o H100 no son necesarias para inferencia; pueden usarse para entrenamiento o fine-tuning.
- Despliegue mediante `transformers>=4.44.2` con `trust_remote_code=True`, `torch`, `sentencepiece` y `safetensors`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible, y el formato disponible es safetensors, no GGUF.
- Latencia y throughput: la model card advierte de que `generate` recalcula todo el texto para cada token, por lo que la generación es lenta; no se proporcionan cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenchi 1 base | 496,5 M | 2.048 tokens | Híbrida Mamba2 | MIT | Hugging Face (`rexmhall09/kenchi-base`) |
| Kenchi 1 | no disponible (mismo proyecto) | no disponible | Híbrida Mamba2 | MIT | Hugging Face (`rexmhall09/kenchi`) |
| Alternativas de ~500 M parámetros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de otros modelos comparables en la misma categoría; la única comparación documentada es con Kenchi 1, la versión ajustada del mismo proyecto.

## Limitaciones y advertencias

- No ha sido evaluado con benchmarks, por lo que no existen métricas públicas de calidad.
- Tiende a inventar contenido (alucinaciones) y no está entrenado para indicar cuándo no sabe algo.
- Contexto muy limitado: 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Uso principal en inglés; el rendimiento en español, japonés, chino u otros idiomas no está garantizado pese a su presencia en el corpus.
- Conserva un método `chat()` y pesos de autocomprobación heredados de Kenchi 1 que no deben usarse con el modelo base.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene revisar el repositorio antes de desplegarlo en producción.
- La generación mediante `generate` es lenta porque recalcula todo el texto en cada token.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; parte de los datos de entrenamiento fue generada por modelos Qwen, lo que puede introducir sesgos o artefactos de esos modelos.
- No es adecuado como asistente conversacional ni para tareas que requieran fiabilidad factual sin verificación posterior.

## Enlaces

- Hugging Face: https://huggingface.co/rexmhall09/kenchi-base
- Modelo ajustado Kenchi 1: https://huggingface.co/rexmhall09/kenchi
- Repositorio de código: https://github.com/rexmhall09/kenchi
- Documentación de datos: https://github.com/rexmhall09/kenchi/blob/main/DATA.md
