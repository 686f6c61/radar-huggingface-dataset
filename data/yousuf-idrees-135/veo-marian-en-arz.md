# Yousuf-Idrees-135/veo-marian-en-arz

## Resumen

VEO Marian EN-ARZ es un modelo de traduccion automatica neuronal fine-tuned a partir de `Helsinki-NLP/opus-mt-en-ar` (MarianMT) para traducir de ingles a arabe egipcio (codigo `arz`). Lo desarrolla el equipo del proyecto VEO (Yousuf Idrees, Hany Yasser y Marawan Khaled), una asistente wearable de lectura y traduccion dirigida a personas ciegas o con baja vision. El modelo resuelve el problema de traducir texto en ingles a la variedad dialectal egipcia del arabe, algo que los modelos genericos entrenados en arabe estandar moderno (MSA) cubren mal.

Arquitectura transformer encoder-decoder de tipo seq2seq (MarianMT) con 76.355.922 parametros, pesos en safetensors y un tamano de repositorio de 0,3 GB. Se publica bajo licencia Apache 2.0 y esta pensado para inferencia ligera mediante la libreria `transformers`. Su relevancia es acotada: es un fine-tune especializado de un modelo base pequeno, entrenado sobre un corpus paralelo reducido, y con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (MarianMT) |
| Parametros totales | 76.355.922 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con cuantizacion generica via transformers/optimum) |
| Idiomas soportados | en (ingles), ar (arabe, variante egipcia `arz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `Helsinki-NLP/opus-mt-en-ar`, un MarianMT de 76,4 millones de parametros con arquitectura transformer encoder-decoder y mecanismo de atencion estandar. El fine-tuning se realizo sobre un corpus paralelo de arabe egipcio, segun indica la model card, sin especificar el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no disponibles).

La innovacion practica no esta en la arquitectura, sino en la especializacion dialectal: el modelo espera un prefijo de idioma `>>arz<<` al inicio de la secuencia fuente para dirigir la generacion hacia arabe egipcio. La decodificacion recomendada por el autor es beam search con `num_beams=4` y `no_repeat_ngram_size=3`, con un maximo de 128 tokens nuevos. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Traduccion de texto de ingles a arabe egipcio (`arz`), en una unica direccion (en a arz).
- Generacion condicionada por prefijo de idioma `>>arz<<`.
- Compatible con el pipeline `translation` de Hugging Face y con `AutoModelForSeq2SeqLM`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a los dos idiomas declarados (en, ar).
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Asistente wearable de lectura para personas ciegas o con baja vision: el modelo traduce carteles, etiquetas o texto en ingles a arabe egipcio hablado, que es la variedad que el usuario final entiende en Egipto. Su tamano de 76 millones de parametros permite ejecutarlo en dispositivos con recursos limitados.
- Traduccion de rotulos y senaletica en entornos urbanos: integrado en una camara con OCR, el modelo convierte texto en ingles (farmacias, transporte, comercios) a arabe egipcio en tiempo casi real.
- Traduccion de menus y etiquetas de producto: util en turismo o en contextos donde el usuario necesita entender texto corto en ingles; el autor indica que en VEO se suprime la salida para texto de medicina/dosificacion y horas de reloj.
- Prototipado de pipelines de traduccion dialectal: sirve como punto de partida para investigar traduccion a variedades dialectales del arabe con un modelo base pequeno y licencia permisiva.
- Traduccion de conversaciones cortas en aplicaciones de mensajeria: frases de una o dos lineas con beam search de 4 haces, adecuado para mensajes de chat.
- Generacion de subtitulos o transcripciones traducidas: combinado con un ASR en ingles, el modelo puede traducir segmentos cortos a arabe egipcio para contenido audiovisual.
- Evaluacion comparativa de fine-tuning dialectal: al partir de un checkpoint publico conocido (`opus-mt-en-ar`), permite medir la ganancia de un corpus dialectal frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo fue entrenado y evaluado sobre un corpus pequeno y que los resultados en entradas del mundo real seran inferiores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB para los pesos (76,4 M de parametros), mas overhead de activaciones y tokenizador; en la practica cabe en menos de 1 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,15 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU con latencia aceptable para frases cortas.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi o dispositivos moviles con optimizacion.
- Opciones de despliegue: `transformers` (recomendado por el autor), exportacion a ONNX via `optimum`, y conversion a CTranslate2 para inferencia acelerada en CPU. No se documenta soporte directo en vLLM, llama.cpp ni Ollama (son formatos GGUF/LLM, no aplicables a un MarianMT seq2seq).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEO Marian EN-ARZ | 76,4 M | no disponible | en, ar (arz) | Apache 2.0 | Hugging Face, 0 descargas |
| Helsinki-NLP/opus-mt-en-ar | ~77 M (modelo base) | no disponible | en, ar (MSA) | Apache 2.0 | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-en-ar (fine-tunes dialectales) | ~77 M | no disponible | en, ar | variable | Hugging Face |
| NLLB-200 distilled 600M | 600 M | no disponible | 200 idiomas | CC-BY-NC 4.0 | Hugging Face |

El modelo base `opus-mt-en-ar` traduce a arabe estandar moderno, no a dialecto egipcio; el fine-tune de VEO anade la variante `arz` a costa de un corpus de entrenamiento reducido. Frente a NLLB-200, VEO es mucho mas pequeno (76 M frente a 600 M) pero su cobertura linguistica es minima (dos idiomas frente a 200) y su licencia es permisiva para uso comercial (Apache 2.0 frente a CC-BY-NC 4.0).

## Limitaciones y advertencias

- Entrenado y evaluado sobre un corpus pequeno; el rendimiento en entradas reales sera inferior al de los benchmarks de laboratorio.
- Riesgo de alucinacion y de traducciones incorrectas en frases largas o ambiguas; el autor recomienda descartar cualquier linea en la que cambie un numero.
- En el proyecto VEO se suprime la salida para texto de medicina/dosificacion y horas de reloj, lo que indica que el modelo no es fiable en dominios sensibles.
- Requiere el prefijo `>>arz<<` en la fuente; sin el, el comportamiento puede desviarse hacia arabe estandar.
- Cobertura limitada a ingles y arabe egipcio; no traduce en sentido inverso (arz a en).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no documentadas en la ficha.
- Cero descargas y cero likes en el Hub: no hay evidencia de uso en produccion ni de validacion independiente.
- No se documenta la longitud maxima de secuencia soportada; frases muy largas pueden truncarse o degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yousuf-Idrees-135/veo-marian-en-arz
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ar
- Codigo y proyecto completo: https://github.com/Yousuf-Idrees/veo-nlp-project
