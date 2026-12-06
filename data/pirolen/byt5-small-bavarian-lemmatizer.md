# pirolen/byt5-small-bavarian-lemmatizer

## Resumen

El modelo `byt5-small-bavarian-lemmatizer` es un ajuste fino de `google/byt5-small` (299,6 millones de parámetros) desarrollado por el usuario pirolen para una tarea muy específica: la lematización de formas bávaras al lema canónico del *Bayerisches Wörterbuch* (BWB), el diccionario de los dialectos bávaros de Baviera compilado por la Academia de Ciencias y Humanidades de Baviera (BAdW). Dado un término tal como aparece en un testimonio textual y su contexto de frase, el modelo devuelve la entrada de diccionario bajo la que se archiva.

La elección de una arquitectura byte-level seq2seq responde a una característica del dominio: la ortografía bávara es muy variable y no tiene un vocabulario fijo, por lo que trabajar sobre bytes evita el problema de las palabras fuera de vocabulario. El modelo se entrenó sobre unos 21.000 pares de testimonio y lema del conjunto *Bar-Lem*, que cubre bávaro histórico y moderno.

Su relevancia actual es doble: por un lado, es una herramienta práctica para proyectos de lexicografía y humanidades digitales; por otro, demuestra que un modelo de 300 millones de parámetros puede igualar o superar a LLMs ajustados de 7 a 10B en una tarea lingüística estrecha y bien definida, con un coste computacional muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrada truncada a 256 bytes; salida máxima de 48 bytes |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Bávaro (bar) y alemán (de) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un ajuste fino de `google/byt5-small`, un transformer encoder-decoder que opera directamente sobre bytes en lugar de tokens subword. Esta decisión es clave para el dominio: al no depender de un vocabulario fijo, el modelo puede procesar variantes ortográficas no vistas y formas históricas sin fragmentación arbitraria. El entrenamiento consistió en 3 épocas (1.947 pasos), con batch size de 32, learning rate de 3e-4 y precisión bf16 (el autor advierte que ByT5 diverge en fp16). Se usó una única GPU NVIDIA RTX 5000 Ada de 32 GB durante unos 8 minutos, con semilla 42.

Los datos provienen íntegramente del *Bayerisches Wörterbuch*: 25.862 pares de testimonio y lema, divididos en 20.752 de entrenamiento, 2.687 de validación y 2.423 de test. La partición está agrupada por lema, de modo que el conjunto de test no comparte ningún lema con el de entrenamiento, lo que mide generalización y no memorización. Alrededor del 30 % de las filas están datadas; las regiones con más datos son Alta Baviera, Alto Palatinado y Baja Baviera, mientras que Alta Franconia, Media Franconia y Suabia están poco representadas. Un 24,8 % de los pares son filas de identidad (la forma de superficie ya coincide con el lema), resolubles por copia, por lo que los resultados se reportan por separado.

## Capacidades

- Lematización contextual de formas bávaras al lema del BWB, con formato de entrada fijo `lemma:  | kontext: <testimonio>`.
- Generación de texto seq2seq restringida a la tarea de lematización; no es un modelo conversacional ni de propósito general.
- Manejo de variación ortográfica extrema gracias a la modelización a nivel de byte.
- Procesamiento de formas históricas y modernas del bávaro.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada a bávaro y alemán.
- No incluye modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Lexicografía asistida: el modelo propone el lema BWB para nuevos testimonios recogidos en campo, reduciendo el trabajo manual de archivo bajo la entrada correcta.
- Digitalización de fuentes dialectales: al procesar corpus históricos escaneados, permite enlazar cada ocurrencia con su entrada de diccionario y construir índices consultables.
- Enriquecimiento de corpus para investigación lingüística: la lematización automática facilita análisis de frecuencia, variación regional y evolución diacrónica del léxico bávaro.
- Anotación previa en proyectos de humanidades digitales: sirve como primer paso automático que un filólogo revisa, dado que aproximadamente la mitad de las predicciones no identidad son incorrectas.
- Evaluación comparativa de modelos: al ser un benchmark publicado con test agrupado por lema, permite medir la capacidad de generalización de otros modelos en una tarea morfológica difícil.
- Despliegue ligero en entornos con recursos limitados: sus 300 millones de parámetros permiten ejecutarlo en una GPU de consumo o incluso en CPU para lotes pequeños, algo inviable con LLMs de 7 a 10B.
- Normalización de variantes ortográficas en buscadores de diccionarios: el modelo puede mapear formas divergentes a un lema común para mejorar la recuperación.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test completo agrupado por lema (n = 2.423). STRICT significa coincidencia exacta con el lema de referencia ignorando mayúsculas.

| Subconjunto | n | STRICT | ACCEPTED |
|---|---:|---:|---:|
| No identidad (requiere transformación real) | 1.938 | 53,9 % | 56,1 % |
| Identidad (la forma ya coincide con el lema) | 485 | 90,9 % | 92,0 % |
| Global | 2.423 | 61,3 % | 63,3 % |
| Línea base de copia (global) | 2.423 | 20,0 % | No disponible |
| Línea base de copia (no identidad) | 1.938 | 0 % | No disponible |

El autor señala que la métrica principal es el STRICT no identidad, ya que la precisión global está inflada por las filas de identidad resolubles por copia. Como comparación, nueve LLMs de 7 a 10B ajustados con QLoRA (Apertus, Occiglot, EuroLLM, LLaMmlein, Mistral, Llama-3.1, Gemma-2, Qwen2.5 y genba-10b) obtuvieron entre 45,9 % y 52,2 % en STRICT no identidad; este modelo, unas 25 veces menor, supera ligeramente al mejor de ellos (Occiglot, 52,2 %). Salamandra-7B (36,6 %) y Teuken-7B (23,0 %) quedaron muy por debajo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,2 GB de pesos; en bf16 aproximadamente 0,6 GB. Con cuantización de 8 bits cabe por debajo de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 4090, A100 o H100 es sobredimensionada para este modelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060 y superiores.
- También es viable la inferencia en CPU para lotes pequeños, dado el reducido tamaño.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM`, text-generation-inference (el repo está marcado como compatible con endpoints) y exportación a otros runtimes seq2seq; no se documenta soporte específico de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento de 3 épocas en una RTX 5000 Ada requirió unos 8 minutos, lo que sugiere una inferencia muy rápida por muestra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | STRICT no identidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byt5-small-bavarian-lemmatizer | 299,6 M | 256 bytes entrada / 48 salida | 53,9 % | CC-BY-SA-4.0 | Hugging Face |
| Occiglot (7-10B, QLoRA) | 7-10B | No disponible | 52,2 % | No disponible | No disponible |
| Salamandra-7B (ajustado) | 7B | No disponible | 36,6 % | No disponible | No disponible |
| Teuken-7B (ajustado) | 7B | No disponible | 23,0 % | No disponible | No disponible |

La comparación se limita a los datos aportados por el autor; no se dispone de información sobre contextos, licencias ni disponibilidad de los LLMs comparados en esta ficha.

## Limitaciones y advertencias

- El modelo predice convenciones de lema propias del BWB, que pueden diferir del lema estándar alemán (por ejemplo, `Abtritt(s)adel` o lemas con sufijo como `-a`); no es un lematizador de alemán estándar.
- Cerca de la mitad de las predicciones no identidad son incorrectas; los errores típicos son formas plausibles pero no canónicas.
- La licencia CC-BY-SA-4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución, lo que condiciona el uso comercial.
- Los conjuntos de entrenamiento y validación no están publicados; solo el test está disponible, por lo que no es posible reentrenar el modelo con los datos originales.
- La cobertura regional es desigual: Alta Baviera, Alto Palatinado y Baja Baviera están bien representadas, mientras que Alta Franconia, Media Franconia y Suabia son escasas.
- Solo un 30 % de las filas está datado, lo que limita el análisis diacrónico fino.
- La entrada se trunca a 256 bytes y la salida a 48 bytes, lo que restringe el contexto disponible.
- Riesgo de alucinación léxica: el modelo puede generar formas que parecen lemas válidos pero no existen en el diccionario.
- No se han publicado evaluaciones de sesgos; al tratarse de un corpus lexicográfico histórico, puede reflejar sesgos presentes en las fuentes originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pirolen/byt5-small-bavarian-lemmatizer
- Dataset Bar-Lem: https://huggingface.co/datasets/pirolen/bar-lem
- Modelo base: https://huggingface.co/google/byt5-small
- Artículo asociado: EACL 2027 (referenciado en la model card; enlace no disponible)
