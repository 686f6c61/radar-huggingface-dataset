# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli

## Resumen

NexteraBERTv2-JaEn-extratiny-jsnli es un modelo encoder de clasificación de texto en japonés e inglés, desarrollado por el investigador independiente RikkaBotan. Se trata de un fine-tuning del encoder NexteraBERTv2-JaEn-extratiny (31,5 millones de parámetros) sobre el conjunto JSNLI, la tarea de inferencia de lenguaje natural en japonés del benchmark JGLUE. El resultado es un clasificador de tres clases (implicación, neutral y contradicción) para pares de frases.

Con solo 31,5M de parámetros y un repositorio de 0,1 GB, el modelo está pensado para entornos con recursos muy limitados, incluyendo CPU. Su relevancia radica en ofrecer una alternativa compacta y de código abierto (CC BY-SA 4.0) para NLI en japonés, un idioma con menos modelos disponibles que el inglés, con un rendimiento reportado de 91,75 de accuracy en el split de test.

El modelo requiere `trust_remote_code=True` porque la arquitectura NexteraBERT v2 no está integrada de forma nativa en la librería `transformers`; el código de modelado se distribuye dentro del propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder, con mixer BGM2S; detalles internos no disponibles) |
| Parametros totales | 31.469.841 (31,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en el fine-tuning) |
| Tipos de cuantizacion | GGUF (disponible en repositorio separado); cuantizaciones concretas no disponibles |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); código del modelo MIT |
| Formato de pesos | safetensors (model.safetensors); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es NexteraBERT v2, un encoder propio del autor con un componente denominado mixer BGM2S (se incluye un kernel opcional de CPU en `bgm_kernels.py`). No se dispone de detalles públicos sobre el número de capas, dimensiones ocultas, mecanismo de atención o datos de preentrenamiento del encoder base en la información proporcionada.

El fine-tuning se realizó sobre JSNLI (JGLUE), con 533.005 ejemplos de entrenamiento. La receta: learning rate 5e-5, 2 épocas, batch size 64, weight decay 0,01, optimizador AdamW con β = (0,9; 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud máxima de 128 tokens y semilla 19. La selección de hiperparámetros se hizo por mejor puntuación media de validación, conservando la última época. Este repositorio contiene el modelo entrenado una vez sobre todos los ejemplos de entrenamiento, mientras que la tabla JGLUE del modelo base reporta la media de accuracy de test de cinco modelos de validación cruzada de 5 folds (91,53 en JSNLI).

## Capacidades

- Clasificación de pares de frases (NLI): determina si la segunda frase implica, es neutral o contradice a la primera.
- Clasificación de una sola frase cuando se omite la segunda (según el ejemplo de uso de la model card).
- Procesamiento bilingüe japonés-inglés.
- Inferencia en CPU viable gracias al tamaño reducido (31,5M de parámetros).
- Exportación a GGUF mediante la herramienta NexteraBERTv2.cpp para despliegue en entornos ggml.
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-paso: es un encoder de clasificación.

## Casos de uso

- Detección de contradicciones en bases de conocimiento: dado un par de afirmaciones extraídas de documentos, el modelo etiqueta si se contradicen, lo que permite filtrar inconsistencias en pipelines de curación de datos en japonés.
- Búsqueda semántica con reordenación: usar la salida de NLI para reordenar pares consulta-documento, priorizando los que se implican mutuamente; los 128 tokens de contexto encajan con pasajes cortos.
- Moderación de contenido basada en pares: comparar una afirmación de usuario con una política de referencia para detectar contradicciones, con coste de cómputo mínimo al ejecutarse en CPU.
- Evaluación de resúmenes: comprobar si frases del resumen implican o contradicen frases del texto fuente, como métrica de fidelidad en japonés.
- Filtrado de datos de entrenamiento: clasificar pares de frases de corpus masivos para eliminar ejemplos contradictorios antes de entrenar otros modelos; el tamaño de 0,1 GB permite procesar volúmenes grandes en hardware modesto.
- Verificación de respuestas en sistemas de preguntas y respuestas: contrastar la respuesta candidata con la evidencia recuperada para descartar respuestas contradictorias antes de mostrarlas al usuario.
- Clasificación de relaciones entre titulares y cuerpos de noticia en medios japoneses, para detectar titulares engañosos.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 91,75 |
| test | MCC | 87,64 |

Las puntuaciones están multiplicadas por 100, según la model card. El modelo base reporta 91,53 de accuracy media en JSNLI (media de 5 folds); este repositorio entrena sobre el conjunto completo de 533.005 ejemplos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (31,5M de parámetros); aproximadamente 0,2-0,4 GB en cuantizaciones GGUF de 4-8 bits.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, etc. También es viable en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU con más de 1 GB de VRAM, y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; GGUF mediante NexteraBERTv2.cpp (basado en ggml); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base NexteraBERTv2-JaEn-extratiny comparte arquitectura y tamaño (31,5M) y reporta 91,53 de accuracy media en JSNLI frente a 91,75 de este fine-tuning sobre el conjunto completo; no se han encontrado en la información disponible otros modelos NLI en japonés de tamaño comparable para comparar parámetros, contexto, licencia y rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede ser errónea en pares ambiguos o fuera de dominio; el MCC de 87,64 indica errores no despreciables.
- Limitación de contexto: máximo de 128 tokens, insuficiente para documentos largos; los pares deben truncarse o dividirse.
- Cobertura de idiomas: solo japonés e inglés; el rendimiento en otros idiomas no está evaluado.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento en JSNLI (derivado de SNLI) puede heredar sesgos de ese corpus.
- Licencia: los pesos son CC BY-SA 4.0, lo que obliga a compartir obras derivadas bajo la misma licencia y exige atribución; para uso comercial es necesario cumplir esas condiciones. El código del modelo es MIT.
- Dependencia de `trust_remote_code=True`: ejecutar código del repositorio implica revisar y confiar en `modeling_nexterabert_v2_hf.py` y el resto de módulos incluidos.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- El modelo está especializado exclusivamente en NLI; no debe usarse para tareas generativas ni de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
