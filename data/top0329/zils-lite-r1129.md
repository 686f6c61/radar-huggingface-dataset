# top0329/zils-lite-r1129

## Resumen

zils-lite-r1129 es un modelo de decisión publicado por el usuario top0329 bajo el identificador `top0329/zils-lite-r1129`. Según la model card, se trata de un "d3-lite decision body" destinado al "lite pool" de la subnet 127 de Zils, es decir, una pieza de un sistema distribuido de decisión más que un modelo generativo de propósito general. Su función declarada es emitir decisiones binarias de tipo sí/no sobre pares de texto, en concreto sobre resultados de reversión en Wikipedia.

El modelo parte de un "soup" (mezcla de pesos) publicado el 26 de noviembre de 2026, combinado al 70 por ciento con un fine-tune al 30 por ciento, y posteriormente ajustado mediante LoRA sobre resultados de reversión de Wikipedia. Los pesos están en formato safetensors y suman 852.985.920 parámetros (aproximadamente 853 millones), con un repositorio de 1,7 GB.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeño, de licencia Apache-2.0, orientado a una tarea de clasificación muy específica dentro de una infraestructura de subred. No hay información publicada sobre arquitectura base, contexto, idiomas ni benchmarks, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como "decision-model", "d3-lite") |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo que sí indica es el proceso de construcción: se parte de un "soup" (mezcla de pesos) publicado el 26 de noviembre de 2026, que se combina con un fine-tune en una proporción 0,7 / 0,3, y sobre ese resultado se aplica un ajuste LoRA entrenado con resultados de reversión de Wikipedia. El resultado es un "decision body" para el "lite pool" de la subnet 127 de Zils.

No se especifican el número de tokens de entrenamiento, la composición del dataset más allá de la mención a resultados de reversión de Wikipedia, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La model card remite a un fichero NOTICE para las atribuciones de modelos upstream y datos de entrenamiento, pero ese contenido no está disponible en la información proporcionada.

## Capacidades

- Emisión de decisiones binarias (sí/no) sobre pares de texto, orientada a resultados de reversión en Wikipedia.
- Integración como "decision body" dentro del "lite pool" de la subnet 127 de Zils.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Moderación de ediciones en Wikipedia: el modelo puede puntuar si una edición debe revertirse, ya que su ajuste LoRA se entrenó específicamente con resultados de reversión de Wikipedia.
- Filtrado previo en pipelines de curación de datos: usar la señal binaria del modelo para descartar ediciones o pares de texto sospechosos antes de un revisor humano.
- Componente de decisión en la subnet 127 de Zils: integrado como "decision body" del lite pool para tareas de arbitraje dentro de la subred.
- Clasificación de pares texto-resultado en entornos de anotación: el modelo puede servir como preetiquetador en flujos de anotación colaborativa.
- Señal auxiliar en sistemas de control de calidad de contenido colaborativo: complementar reglas heurísticas con una decisión aprendida.
- Evaluación comparativa de políticas de reversión: ejecutar el modelo sobre un histórico de ediciones para medir la concordancia con las decisiones humanas y calibrar umbrales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 853 millones de parámetros, en fp16 requiere aproximadamente 1,7 GB de pesos; en int8 unos 0,9 GB; en int4 unos 0,5 GB (estimación a partir del recuento de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder alojar los pesos en fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, siempre que la arquitectura base sea compatible con los runners habituales.
- Opciones de despliegue: no documentadas por el autor; al estar en safetensors, sería compatible con Transformers, vLLM o TGI si la arquitectura base es un transformer estándar, y con llama.cpp u Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría ("decision body" para subredes Zils) ni alternativas de clasificación binaria con características equivalentes.

## Limitaciones y advertencias

- La información pública es mínima: no se documentan arquitectura, contexto, idiomas ni datos de entrenamiento más allá de la mención a reversiones de Wikipedia.
- El modelo está especializado en una única tarea (decisión binaria sobre reversiones) y no debe esperarse de él comportamiento generativo general.
- Riesgo de alucinación y de sobreajuste al dominio de Wikipedia: fuera de ese dominio, sus decisiones pueden ser poco fiables.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.
- Aunque la licencia es Apache-2.0, la model card remite a un fichero NOTICE con atribuciones de modelos upstream y datos de entrenamiento; conviene revisarlo antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- No se documentan sesgos conocidos; al entrenarse sobre decisiones de reversión de Wikipedia, puede heredar los sesgos de las políticas editoriales y de los revisores de esa plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/top0329/zils-lite-r1129
- Fichero NOTICE (atribuciones de upstream y datos de entrenamiento): referenciado en la model card, no disponible como enlace directo en la información proporcionada.
