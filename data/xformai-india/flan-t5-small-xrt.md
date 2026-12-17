# XformAI-india/Flan-T5-small-xrt

## Resumen

Flan-T5-small-xrt es una conversión del modelo google/flan-t5-small al formato `.xrt`, el runtime de inferencia on-device de XformAI. El modelo original es un transformer encoder-decoder de 77 millones de parámetros entrenado por Google mediante instruction tuning sobre la familia T5, orientado a tareas de texto a texto como traducción, resumen y respuesta a preguntas. La conversión no implica reentrenamiento: los pesos son los publicados por Google, y lo que cambia entre ficheros es únicamente el número de bits por peso.

El interés de esta publicación radica en el empaquetado: cada fichero `.xrt` contiene el modelo completo junto con su tokenizador en un único archivo, con variantes de 16, 8, 6, 5 y 4 bits por peso que van de 155 MB a 49 MB. Está pensado para ejecutarse en dispositivos móviles, con velocidades medidas de 163 a 509 tokens por segundo en la CPU de un MediaTek Dimensity 1200 con cuatro hilos.

Se trata de un modelo muy pequeño, adecuado para tareas acotadas en entornos con recursos limitados, no para razonamiento complejo ni generación abierta de alta calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia T5, instruction-tuned) |
| Parámetros totales | 77 millones (flan-t5-small) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | 16, 8, 6, 5 y 4 bits por peso (formato .xrt); se probó 3 bits y no se publicó |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | .xrt (fichero único con modelo y tokenizador) |

Tamaños por variante:

| Fichero | Bits por peso | Tamaño | Velocidad en móvil (tokens/s) | Notas |
|---|---|---|---|---|
| Flan-T5-small-q16.xrt | 16 | 155 MB | 163 | Calidad de referencia |
| Flan-T5-small-q8.xrt | 8 | 78 MB | 211-290 | Recomendado |
| Flan-T5-small-q6.xrt | 6 | 68 MB | 312 | |
| Flan-T5-small-q5.xrt | 5 | 58 MB | 310 | Error observado en un test ("Die Haus" por "Das Haus") |
| Flan-T5-small-q4.xrt | 4 | 49 MB | 387-509 | La variante publicada más pequeña |

## Arquitectura y entrenamiento

El modelo base es google/flan-t5-small, un transformer encoder-decoder de la familia T5 con 77 millones de parámetros. Flan-T5 se obtiene mediante instruction tuning (fine-tuning sobre un conjunto de tareas formuladas como instrucciones) a partir de T5. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión a XRT no modifica los pesos más allá de la cuantización: el autor indica que el pack de 16 bits elige la misma palabra que la librería `transformers` en 41 de 41 posiciones de respuesta probadas. La decodificación es greedy, sin beam search. Se probó una variante de 3 bits que no se publicó porque sus resúmenes resultaban incorrectos. La inferencia puede ejecutarse en CPU (cuatro hilos) o en la GPU del dispositivo; en un modelo de este tamaño la GPU resulta más lenta.

## Capacidades

- Generación de texto texto a texto: traducción, resumen y respuesta a preguntas.
- Traducción de frases cortas con calidad aceptable según el autor.
- Resumen de texto: fluido, aunque puede afirmar cosas que el texto no dice.
- Ejecución on-device en dispositivos móviles mediante el runtime XRT.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada (el ejemplo de la model card traduce inglés a alemán).

## Casos de uso

- Traducción de frases cortas en el dispositivo: el modelo traduce bien frases breves, por lo que puede integrarse en una app móvil para traducción puntual sin conexión usando el pack q8 (78 MB).
- Resumen de notas o mensajes breves en local: con el pack q4 (49 MB) cabe en cualquier terminal y genera resúmenes fluidos, aunque conviene revisar que no añada información no presente en el texto.
- Respuesta a preguntas sobre textos cortos: el modelo responde preguntas formuladas como instrucción sobre un pasaje, adecuado para asistentes sencillos sin red.
- Clasificación y transformación de texto en pipelines ligeros: tareas como reescritura, extracción de respuestas o normalización de texto en entornos con poca memoria.
- Prototipado de aplicaciones on-device con XRT: sirve como modelo de referencia para validar el runtime y el flujo de empaquetado `.xrt` antes de pasar a modelos mayores.
- Inferencia en dispositivos sin GPU: al ejecutarse en CPU a 211-509 tokens/s en un Dimensity 1200, es viable en móviles de gama media y en sistemas embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las velocidades de inferencia medidas por el autor en un MediaTek Dimensity 1200 con cuatro hilos en CPU (tabla de especificaciones) y la comprobación de coincidencia con `transformers` en 41 de 41 posiciones para el pack de 16 bits.

## Requisitos de hardware

- VRAM/RAM estimada: entre 49 MB (q4) y 155 MB (q16) de pesos; el consumo total depende del runtime XRT.
- GPU recomendadas: no aplica; el autor indica que la GPU del móvil es más lenta que la CPU para este tamaño de modelo.
- Cabe en cualquier GPU consumer y en cualquier móvil actual; el pack q4 de 49 MB es el más ligero.
- Despliegue: runtime XRT (comando `xrt`), con soporte de hilos configurable (`--threads 4`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 163 tokens/s (q16), 211-290 (q8), 312 (q6), 310 (q5), 387-509 (q4) en CPU de MediaTek Dimensity 1200 con cuatro hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Flan-T5-small-xrt | 77 M | no disponible | Apache 2.0 | .xrt (16/8/6/5/4 bits) | Hugging Face, runtime XRT |
| google/flan-t5-small | 77 M | no disponible | Apache 2.0 | safetensors/PyTorch | Hugging Face, transformers |
| google/t5-small | 60 M | no disponible | Apache 2.0 | safetensors/PyTorch | Hugging Face, transformers |

La diferencia principal frente al checkpoint original es el empaquetado en fichero único con tokenizador y las variantes cuantizadas para ejecución on-device. No hay datos de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Modelo muy pequeño: los resúmenes pueden afirmar cosas que el texto no dice, en todas las anchuras, incluida la de 16 bits.
- La cuantización a 5 bits produjo al menos un error gramatical observado ("Die Haus" por "Das Haus"); la variante de 3 bits se descartó por resúmenes incorrectos.
- Decodificación greedy sin beam search, lo que limita la calidad en tareas generativas.
- Sin datos publicados sobre sesgos, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales relevantes.
- Dependencia del runtime XRT: no es un formato estándar y requiere el software de XformAI para ejecutarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Flan-T5-small-xrt
- Modelo base: https://huggingface.co/google/flan-t5-small
