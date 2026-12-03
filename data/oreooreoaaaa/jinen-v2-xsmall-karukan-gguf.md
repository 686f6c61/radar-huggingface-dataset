# OReOOreoaaaa/jinen-v2-xsmall-karukan.gguf

## Resumen

jinen-v2-xsmall-karukan es un modelo de lenguaje especializado en conversion kana-kanji (la transcripcion de lecturas en hiragana a texto japones con kanji y katakana), derivado del modelo base jinen-v2-xsmall de Hitoshi Togasaki. Lo publica el usuario OReOOreoaaaa en formato GGUF y esta afinado especificamente para integrarse en karukan, un motor de conversion de IME japones. Su funcion dentro de ese sistema es doble: actuar como modelo ligero de respaldo cuando el modelo principal no llega a tiempo y servir como generador de candidatos adicionales.

El modelo es extremadamente pequeno: 35.660.544 parametros totales, con pesos cuantizados en Q8_0 que ocupan 39 MB. Esto lo situa en la categoria de modelos de conversion para teclados y entradas de texto, no en la de asistentes conversacionales generales. La ventana de contexto y el vocabulario estan disenados para conversiones cortas con contexto izquierdo limitado (tipicamente 25 caracteres en las evaluaciones), no para generacion de documentos largos.

Su relevancia actual radica en que demuestra que un transformer de decenas de millones de parametros, con un entrenamiento adicional cuidadosamente dirigido (30.000 pasos sobre datos de IME), puede mejorar de forma medible la precision de conversion respecto al modelo base: del 78,5 % al 82,5 % en AJIMEE-Bench y del 47,8 % al 55,0 % en conversion caracter a caracter con karukan. La licencia es CC BY-SA 4.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta del modelo base no detallada en la informacion disponible) |
| Parametros totales | 35.660.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado para ventanas cortas con contexto izquierdo; evaluado con 25 caracteres de contexto) |
| Tipos de cuantizacion | Q8_0 (unica publicada, 39 MB por fichero) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (con tokenizer.json adicional) |

## Arquitectura y entrenamiento

El modelo parte de jinen-v2-xsmall, un transformer de 35,6 millones de parametros orientado a conversion kana-kanji. Sobre esa base se realizo un ajuste fino de 30.000 pasos con tasa de aprendizaje 1e-5, sin promediado con los pesos originales. El formato de prompt se mantiene identico al del modelo base: caracteres de area de uso privado U+EE02 para el contexto izquierdo, U+EE00 para la lectura de entrada y U+EE01 para marcar el inicio de la salida, con normalizacion NFKC obligatoria y decodificacion greedy.

Los datos de entrenamiento combinan varias fuentes: el dataset zenz-v2.5-dataset (porciones de Wikipedia y llm-jp-corpus-v3) recortado en la forma de fragmentos que usa el IME (desplazando la primera mitad al contexto izquierdo); lineas cortas de 1 a 3 segmentos extraidas sin contexto, tanto de inicio como de interior de frase; lineas cortas con expresiones coloquiales (anadidas en la revision r18x, ya que la r17x tendia a producir palabras distintas con registros informales); pares de palabras de diccionario (Mozc OSS, SudachiDict, JMdict) con la escritura habitual por lectura y el coste de Mozc; ventanas cortas con numeros, contadores y caracteres latinos; y correcciones de lectura como "kesshite" o "nanika". La anotacion de lecturas se realizo con UniDic (unidic-lite).

## Capacidades

- Conversion kana-kanji con contexto izquierdo: transforma lecturas en hiragana a la escritura japonesa correcta (kanji, katakana, mezclas) usando el texto precedente como desambiguacion.
- Conversion sin contexto: maneja lecturas cortas aisladas de 1 a 3 segmentos, con precision del 85,7 % en el conjunto de evaluacion de expresiones cortas.
- Desambiguacion de homofonos: 85,6 % de acierto en un conjunto de 1.086 preguntas con 25 caracteres de contexto.
- Manejo de expresiones coloquiales: entrenado especificamente para reducir la tasa de sustitucion por palabras distintas en registros informales (6,1 % en r18x frente al 8,3 % del modelo base).
- Procesamiento de numeros, contadores japoneses y caracteres latinos en ventanas cortas.
- Generacion de candidatos multiples para el IME, no solo la mejor conversion.
- No soporta tool calling, agentes, vision ni audio: es un modelo de conversion de texto puro.
- No es un modelo conversacional: no esta pensado para responder preguntas ni mantener dialogos.

## Casos de uso

- Respaldo de bajo coste en un IME japones: cuando el modelo principal de karukan no responde dentro del presupuesto de latencia, este modelo de 39 MB puede generar la conversion en su lugar, manteniendo la experiencia de escritura sin bloqueos perceptibles.
- Generacion de candidatos adicionales en el IME: ademas de la conversion principal, el modelo produce alternativas que se ofrecen en el menu de seleccion, mejorando la cobertura en casos ambiguos de homofonos.
- Desambiguacion de homofonos en contexto: con 25 caracteres de contexto izquierdo alcanza el 85,6 % de acierto, lo que lo hace util en la conversion de frases habituales donde la lectura sola es ambigua.
- Conversion de expresiones coloquiales en mensajeria: el ajuste especifico de la revision r18x reduce la tasa de sustitucion por palabras distintas al 6,1 %, adecuado para chats y correo informal en japones.
- Procesamiento de numeros y contadores en formularios: las ventanas de entrenamiento con numeros, contadores y letras latinas permiten convertir lecturas como fechas, cantidades o identificadores en contextos de entrada estructurada.
- Correccion de lecturas irregulares: el entrenamiento incluye pares como "kesshite" o "nanika" para forzar la escritura convencional en lecturas que se desvian de la regla fonetica.
- Despliegue en dispositivos con recursos limitados: con 39 MB en Q8_0 y 35,6 millones de parametros, cabe en moviles, navegadores y sistemas embebidos mediante llama.cpp u otros runners GGUF, sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, coincidencia exacta tras NFKC):

| Metrica | jinen-v2-xsmall (base) | r17x | r18x |
|---|---:|---:|---:|
| AJIMEE-Bench (200 casos) | 78,5 % | 81,5 % | 82,5 % |
| AJIMEE sin contexto | 75,5 % | 77,5 % | 77,0 % |
| Homofonos, 1.086 preguntas (contexto 25 caracteres) | 85,0 % | 85,9 % | 85,6 % |
| Expresiones cortas sin contexto, 1.500 preguntas | 84,1 % | 85,8 % | 85,7 % |
| Tasa de sustitucion por otra palabra en registro coloquial, 1.200 preguntas | 8,3 % | 9,0 % | 6,1 % |
| Conversion caracter a caracter en karukan, 30.066 preguntas | 47,8 % | 55,0 % | 55,0 % |

No se han publicado resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a un modelo de esta categoria.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en Q8_0 (39 MB de pesos mas overhead del runtime); puede ejecutarse integramente en CPU.
- GPU recomendadas: ninguna en particular; el modelo esta pensado para inferencia en CPU. Cualquier GPU consumer (incluso integradas) puede alojarlo, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en dispositivos moviles o embebidos.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF; el autor lo integra en karukan mediante su propio pipeline de IME. El repo incluye tokenizer.json para reproducir la tokenizacion del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica que el modelo se usa como respaldo cuando el modelo principal "no llega a tiempo", lo que implica un presupuesto de latencia muy ajustado, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jinen-v2-xsmall-karukan r18x | 35,66 M | no disponible (contexto corto) | Conversion kana-kanji para IME karukan | CC BY-SA 4.0 | GGUF en Hugging Face |
| jinen-v2-xsmall (base) | 35,66 M | no disponible | Conversion kana-kanji generica | CC BY-SA 4.0 | GGUF en Hugging Face |
| jinen-v2-small-karukan | no disponible | no disponible | Misma receta de ajuste sobre jinen-v2-small, modelo principal de karukan | CC BY-SA 4.0 | GGUF en Hugging Face |

La comparativa con modelos de conversion alternativos (por ejemplo, los basados en zenz de Miwa-Keita) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo realiza conversion kana-kanji; no es util para generacion de texto general, dialogo, codigo ni razonamiento.
- Solo japones: no soporta otros idiomas, y la model card advierte que las palabras inglesas escritas en kana tienden a convertirse a katakana antes que a alfabeto latino (por ejemplo, "ribeeto" produce "リベート").
- Contexto limitado: las evaluaciones usan ventanas de 25 caracteres; no hay datos sobre el comportamiento con contextos mas largos.
- Riesgo de sustitucion por palabras distintas en registros coloquiales: aunque r18x lo reduce al 6,1 %, sigue existiendo y puede producir conversiones incorrectas en entradas informales.
- Dependencia del formato de prompt: requiere los caracteres de area de uso privado U+EE02, U+EE00 y U+EE01, normalizacion NFKC y decodificacion greedy; usarlo fuera de ese protocolo degrada el resultado.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integracion en productos propietarios.
- El ajuste adicional no esta respaldado por el autor del modelo base, la Biblioteca Nacional de la Dieta ni los proveedores de datos; la model card lo declara explicitamente.
- Los datos de entrenamiento incluyen porciones de Common Crawl (llm-jp-corpus-v3) bajo ODC-BY y terminos de uso de Common Crawl, con los riesgos habituales de sesgo y contenido de web rastreada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OReOOreoaaaa/jinen-v2-xsmall-karukan.gguf
- Modelo base: https://huggingface.co/togatogah/jinen-v2-xsmall.gguf
- Version principal (small): https://huggingface.co/OReOOreoaaaa/jinen-v2-small-karukan.gguf
- Repositorio de karukan: https://github.com/togatoga/karukan
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- JMdict: https://www.edrdg.org/jmdict/j_jmdict.html
- UniDic: https://clrd.ninjal.ac.jp/unidic/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ja
