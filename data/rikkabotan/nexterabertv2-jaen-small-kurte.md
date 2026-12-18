# RikkaBotan/NexteraBERTv2-JaEn-small-kurte

## Resumen

NexteraBERTv2-JaEn-small-kurte es un modelo de clasificacion de texto (encoder) desarrollado por RikkaBotan, un investigador independiente japones, obtenido mediante fine-tuning del encoder bilingue NexteraBERTv2-JaEn-small sobre el conjunto KU RTE de JGLUE (reconocimiento de implicacion textual en japones). El modelo resuelve tareas de clasificacion de pares de frases, prediciendo si una frase implica a otra, y esta pensado como pieza especializada y ligera dentro del ecosistema NexteraBERT v2.

Con 85,8 millones de parametros, una ventana de entrada maxima de 128 tokens durante el ajuste y pesos en safetensors, es un modelo pequeno que puede ejecutarse en CPU o en GPU de consumo. Su relevancia actual es acotada: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, orientado a experimentacion con arquitecturas de encoder propias (denominadas NexteraBERT v2) y a la evaluacion en JGLUE, no a un despliegue productivo generalista.

La model card destaca que el codigo del modelo se incluye en el repositorio y requiere `trust_remote_code=True`, y que existe una version cuantizada en GGUF publicada aparte, ademas de un repositorio C++ basado en ggml para conversion y cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (NexteraBERT v2, con mixer BGM2S segun el codigo incluido) |
| Parametros totales | 85.825.043 (85,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el fine-tuning uso una longitud maxima de 128 tokens |
| Tipos de cuantizacion | GGUF (version cuantizada publicada en repositorio aparte); niveles concretos no disponibles |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors); GGUF en el repositorio cuantizado |
| Pipeline | text-classification |
| Modelo base | RikkaBotan/NexteraBERTv2-JaEn-small |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers (con codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERT v2, una arquitectura propia del autor con clases de modelo personalizadas (`modeling_nexterabert_v2.py`, `modeling_nexterabert_v2_hf.py`). La model card menciona un mixer denominado BGM2S, para el que se incluye un kernel opcional de CPU (`bgm_kernels.py`). No se detallan en la informacion disponible el numero de capas, dimensiones ocultas, numero de cabezas ni el volumen o composicion de los datos de preentrenamiento del modelo base.

El fine-tuning se realizo sobre el conjunto KU RTE de JGLUE (2.224 ejemplos de entrenamiento) con la siguiente receta: tasa de aprendizaje 3e-5, 10 epocas, tamano de lote 16, weight decay 0,01, optimizador AdamW con beta = (0,9, 0,98), decaimiento lineal con 5% de warm-up, longitud maxima de 128 tokens y semilla 19. La seleccion de hiperparametros se hizo por mejor puntuacion media de validacion, conservando la ultima epoca. El repositorio contiene el modelo entrenado una vez mas sobre todos los ejemplos de entrenamiento, mientras que la tabla de JGLUE del modelo base reporta la media de 5 folds.

## Capacidades

- Clasificacion de pares de frases para reconocimiento de implicacion textual (entailment) en japones, tarea KU RTE de JGLUE.
- Clasificacion de texto de una sola frase o de pares, segun el ejemplo de uso de la model card (el segundo texto es opcional).
- Salida de logits por clase mediante `AutoModelForSequenceClassification`, con mapas `id2label`/`id2label` en la configuracion.
- Soporte bilingue japones-ingles heredado del modelo base NexteraBERTv2-JaEn-small.
- No se documentan capacidades de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Clasificacion de implicacion textual en japones: el modelo recibe un par de frases y devuelve la clase predicha; es adecuado para experimentos de evaluacion en JGLUE y para comparar arquitecturas de encoder propias frente a baselines.
- Filtrado de pares de preguntas y respuestas en japones: dado un par (consulta, respuesta candidata), el modelo puede puntuar si la respuesta es coherente con la consulta, aprovechando su ajuste especifico en entailment.
- Deteccion de contradicciones en documentacion japonesa: util como componente de un pipeline de verificacion donde se comparan afirmaciones extraidas de un texto con una fuente de referencia.
- Clasificacion de pares de frases en entornos con recursos limitados: con 85,8 M de parametros y una version GGUF, puede ejecutarse en CPU o en GPU de consumo para tareas de moderacion o etiquetado por lotes.
- Base para fine-tuning adicional: al ser un encoder pequeno con licencia MIT y codigo incluido, sirve como punto de partida para tareas de clasificacion bilingue ja/en en dominios concretos.
- Evaluacion comparativa de arquitecturas: el repositorio incluye receta completa de fine-tuning y resultados, lo que facilita reproducir el experimento y comparar el mixer BGM2S con encoders estandar.
- Integracion en pipelines de transformers: se carga con `AutoTokenizer` y `AutoModelForSequenceClassification` con `trust_remote_code=True`, por lo que puede incorporarse a flujos existentes de clasificacion sin cambios mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones multiplicadas por 100):

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 62,50 |
| test | MCC | 30,89 |

La model card indica que la tabla JGLUE del modelo base NexteraBERTv2-JaEn-small reporta 62,82 para KU RTE, correspondiente a la media de accuracy de test de los cinco modelos de la validacion cruzada de 5 folds. Este repositorio contiene la misma configuracion entrenada una vez mas sobre los 2.224 ejemplos de entrenamiento. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (float32): aproximadamente 0,34 GB solo para pesos (85,8 M de parametros), mas activaciones y overhead; en float16/bfloat16, alrededor de 0,17 GB.
- Cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4090) y tambien en CPU, dado el tamano reducido del modelo.
- El repositorio incluye un kernel opcional de CPU para el mixer BGM2S (`bgm_kernels.py`), lo que sugiere soporte de ejecucion en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; version GGUF para llama.cpp u otros runners compatibles con ggml; el repositorio NexteraBERTv2.cpp proporciona conversion y cuantizacion GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (por ejemplo, encoders japoneses de tamano similar como variantes de BERT o DeBERTa ajustadas a JGLUE), por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el modelo se situa en la categoria de encoders de ~85 M de parametros, bilingues ja/en, con licencia MIT y pesos safetensors/GGUF, frente a encoders japoneses habituales de 100-140 M de parametros; la comparacion de accuracy en KU RTE solo puede hacerse contra el propio modelo base (62,82 de media en 5 folds frente a 62,50 en este repositorio).

## Limitaciones y advertencias

- Rendimiento modesto: accuracy de 62,50 y MCC de 30,89 en KU RTE indican un margen de mejora amplio para tareas de entailment; no es un modelo adecuado para decisiones de alta precision sin validacion adicional.
- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado sobre un corpus japones de JGLUE, puede heredar sesgos del dominio y del idioma de ese conjunto.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificaciones erroneas en pares de frases fuera de la distribucion de entrenamiento.
- Limitacion de contexto: el fine-tuning uso una longitud maxima de 128 tokens; entradas mas largas pueden truncarse o degradar el rendimiento.
- Restriccion de licencia: el modelo es MIT, pero la model card advierte que los datos de evaluacion de entailment textual de la Universidad de Kioto no declaran licencia, y la licencia del modelo no cambia los terminos de esos datos.
- Caveat de produccion: requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de desplegarlo en entornos sensibles.
- Adopcion muy baja: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni de mantenimiento continuado.
- La model card no detalla la arquitectura interna completa ni los datos de preentrenamiento del modelo base, lo que dificulta evaluar su robustez fuera del dominio JGLUE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-kurte
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Version cuantizada GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-kurte-gguf
- Repositorio C++ (conversion y cuantizacion GGUF): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
