# projectlosangeles/midilyr

## Resumen

Midilyr es un conjunto de modelos de lenguaje de pequeno tamano desarrollados por Project Los Angeles (Tegridy Code) para el procesamiento y la generacion de letras de canciones en ingles. Se compone de un encoder enmascarado (masked encoder) y un decoder autorregresivo, ambos descritos por el autor como "tiny", orientados especificamente al dominio de las letras musicales y a su representacion como embeddings. El modelo se publica bajo licencia Apache 2.0 y esta etiquetado en Hugging Face con el pipeline de generacion de texto.

La relevancia del proyecto reside en su especializacion: en lugar de competir con modelos generalistas, se centra en el subdominio de las letras, lo que permite obtener representaciones densas (lyrics-embeddings) y generar texto lirico a partir de un corpus especifico, el dataset `asigalov61/clean-songs-lyrics-dataset`. La model card lo presenta como parte de la familia Tegridy Code 2026 del autor.

No obstante, la informacion publica disponible es muy limitada: no se especifican el numero de parametros, la longitud de contexto, los detalles de entrenamiento ni resultados de benchmarks. Esta ficha refleja unicamente lo que consta en la informacion proporcionada y marca como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder enmascarado y decoder autorregresivo (descritos como "tiny"; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El autor describe el modelo como una pareja de modelos "tiny": un encoder enmascarado y un decoder autorregresivo, ambos orientados a trabajar con letras de canciones en ingles. El encoder enmascarado sugiere un planteamiento tipo BERT para obtener representaciones contextuales de las letras (lyrics-embeddings), mientras que el decoder autorregresivo corresponde al uso de generacion de texto declarado en el pipeline. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) ni si existe alguna innovacion tecnica destacable.

El entrenamiento se asocia al dataset `asigalov61/clean-songs-lyrics-dataset`, un corpus de letras de canciones. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La metrica declarada en los metadatos es "accuracy", pero no se aportan valores. La informacion sobre el proceso de entrenamiento es, por tanto, insuficiente para evaluar su calidad de forma independiente.

## Capacidades

- Generacion de texto orientada a letras de canciones en ingles.
- Generacion de embeddings de letras (lyrics-embeddings) mediante el encoder enmascarado.
- Modelado de lenguaje autorregresivo para continuar o completar texto lirico.
- Procesamiento de texto en ingles como unico idioma declarado.
- No consta soporte de tool calling ni de function calling.
- No consta soporte explicito de agentes ni de razonamiento multi-paso.
- No consta capacidad de vision, audio ni modo thinking.
- No consta soporte multilingue mas alla del ingles.

## Casos de uso

- Generacion asistida de letras: el decoder autorregresivo puede completar o continuar fragmentos de letras en ingles a partir de un prompt, util para borradores creativos en estudios musicales.
- Busqueda semantica de letras: los embeddings del encoder permiten indexar y recuperar letras por similitud semantica en lugar de por coincidencia exacta de palabras.
- Agrupacion y clasificacion de canciones: usar los lyrics-embeddings para agrupar temas por tematica, tono o estilo lirico dentro de un catalogo musical.
- Sistemas de recomendacion musical: incorporar la representacion de la letra como una senal adicional junto a caracteristicas de audio para mejorar la recomendacion.
- Etiquetado y moderacion de contenido lirico: clasificar letras por tematicas o detectar contenido sensible en plataformas de streaming, apoyandose en el encoder.
- Prototipado de herramientas creativas: integrar el modelo en editores o asistentes de composicion para sugerir versos o estribillos en ingles, dado su reducido tamano y su licencia permisiva.
- Investigacion en NLP musical: servir como modelo de referencia ligero para experimentos academicos sobre letras de canciones sin los costes de un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica "accuracy" en los metadatos, pero no aporta ningun valor numerico ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el numero de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por la descripcion "tiny" es plausible que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no se indican frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el pipeline declarado es text-generation.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de Midilyr, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Midilyr | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican parametros, contexto ni detalles de entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Sesgos conocidos: no documentados; al entrenarse con un corpus de letras, puede heredar sesgos de estilo, genero o tematica presentes en el dataset.
- Riesgo de alucinacion: no evaluado; como modelo generativo de texto, es probable que pueda producir contenido inventado o incoherente, aunque no hay datos que lo cuantifiquen.
- Limitacion de idioma: solo se declara soporte de ingles, por lo que su uso en castellano no esta respaldado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento por si impone restricciones adicionales sobre los pesos derivados.
- Madurez: el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- No se documentan limitaciones de contexto ni de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/projectlosangeles/midilyr
- Dataset de entrenamiento: https://huggingface.co/datasets/asigalov61/clean-songs-lyrics-dataset
