# OReOOreoaaaa/jinen-v2-small-karukan.gguf

## Resumen

jinen-v2-small-karukan es un modelo de lenguaje especializado en conversion de kana a kanji (kana-kanji conversion) para el IME japones karukan. Lo desarrolla el usuario OReOOreoaaaa como un ajuste fino del modelo base jinen-v2-small, obra de Hitoshi Togasaki, y se distribuye en formato GGUF con cuantizacion Q8_0. Con 109,5 millones de parametros, es un modelo pequeno disenado especificamente para la tarea de convertir lecturas cortas (kana) en su representacion correcta en kanji, teniendo en cuenta el contexto izquierdo del texto.

La relevancia de este modelo radica en su enfoque: no es un modelo de proposito general, sino una especializacion para una tarea concreta dentro del ecosistema de entrada de texto en japones. El ajuste se ha realizado para corregir problemas especificos del modelo base en el contexto de karukan, como la conversion de expresiones coloquiales o de lecturas cortas sin contexto. La version r18 incorpora unas 190.000 lineas adicionales de lenguaje coloquial para reducir errores de conversion en registros informales.

El modelo mantiene el mismo formato, vocabulario y esquema de prompt que el modelo base, por lo que puede sustituirlo directamente en karukan. Su licencia CC BY-SA 4.0, heredada del modelo original, permite uso comercial con atribucion y compartir bajo la misma licencia. Es, por tanto, una pieza de infraestructura linguistica mas que un modelo generativo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; modelo base jinen-v2-small) |
| Parametros totales | 109.533.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (disenado para contexto izquierdo corto en IME) |
| Tipos de cuantizacion | Q8_0 (117 MB por archivo) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de jinen-v2-small, un transformer de 109,5 millones de parametros orientado a la conversion kana-kanji. Sobre esa base, el autor realizo un ajuste fino adicional con datos especificos para el IME karukan: lecturas cortas con contexto izquierdo, lineas sin contexto extraidas de corpus web y, en la version r18, aproximadamente 190.000 lineas de lenguaje coloquial (la mitad con la frase anterior como contexto). El entrenamiento empleo el dataset zenz-v2.5-dataset (Miwa-Keita), combinando la parte de Wikipedia (CC BY-SA 4.0) y la parte de llm-jp-corpus-v3 (Common Crawl, ODC-BY), junto con diccionarios Mozc, SudachiDict y JMdict, y anotacion de lecturas con UniDic (unidic-lite).

Una innovacion destacable es el uso de un esquema de prompt con caracteres de area de uso privado: U+EE02 para el contexto izquierdo, U+EE00 para la lectura de entrada y U+EE01 para el inicio de la salida, con normalizacion NFKC obligatoria y decodificacion greedy. Este diseno permite que el modelo reciba contexto limitado pero suficiente para desambiguar homofonos, que es el nucleo del problema de la conversion kana-kanji. La version r18 elimino la media con los pesos originales que usaba r17, lo que permitio recuperar el rendimiento en lenguaje coloquial sin degradar el rendimiento en lenguaje escrito.

## Capacidades

- Conversion kana-kanji con contexto izquierdo: transforma lecturas en kana a su representacion correcta en kanji, usando el texto precedente para desambiguar homofonos.
- Conversion de lecturas cortas sin contexto: maneja entradas de una a tres frases cortas, con mejoras especificas en la version r17 y r18.
- Manejo de lenguaje coloquial: reconoce expresiones informales como "要は使わん" o "〜じゃん" y evita conversiones erroneas (reduccion del 8,5% al 5,1% en la tasa de conversion erronea de expresiones coloquiales).
- Generacion de texto limitada a la tarea de conversion: no es un modelo conversacional ni de razonamiento general.
- Soporte multilingue: solo japones; las palabras en ingles escritas en kana tienden a convertirse a katakana antes que a caracteres latinos, aunque el ingles permanece entre las candidatas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- IME japones karukan: sustituto directo del modelo base dentro del IME, ya que comparte formato, vocabulario y esquema de prompt. Se usa para convertir lo que el usuario escribe en kana a kanji en tiempo real.
- Entrada de texto en movil y escritorio: integrado en teclados japoneses que necesiten conversion kana-kanji ligera, con un modelo de 117 MB que cabe en dispositivos con recursos limitados.
- Desambiguacion de homofonos con contexto: en frases donde una lectura admite varios kanji, el modelo usa el contexto izquierdo para elegir la representacion correcta (por ejemplo, distinguir "みる" como "見る" o "診る" segun la frase).
- Procesamiento de lenguaje coloquial en redes sociales o chats: la version r18 esta entrenada para no fallar en expresiones informales, lo que la hace adecuada para entradas de texto en registros coloquiales.
- Correccion de transcripciones de voz a texto en japones: tras una transcripcion en kana, el modelo puede convertirla a kanji con contexto, util en asistentes de voz o subtitulado.
- Herramientas de accesibilidad para escritura japonesa: personas con dificultades para seleccionar kanji manualmente pueden beneficiarse de una conversion automatica contextualizada.
- Preprocesamiento en pipelines de NLP japones: normalizacion de texto kana a kanji antes de tareas posteriores como analisis morfologico o traduccion.

## Benchmarks y rendimiento

| Metrica | jinen-v2-small (base) | r9b | r17 | r18 |
|---|---:|---:|---:|---:|
| AJIMEE-Bench (200) | 86,5% | 87,5% | 85,5% | 84,0% |
| AJIMEE sin contexto | no disponible | 85,0% | 80,5% | 81,5% |
| Homofonos 1086 preguntas (contexto 25 caracteres) | 88,5% | 89,6% | 88,6% | 88,9% |
| Expresiones cortas sin contexto 1.500 preguntas | 84,1% | 81,5% | 86,1% | 86,1% |
| Expresiones coloquiales 1.200 preguntas (tasa de conversion erronea) | 6,5% | 6,5% | 8,5% | 5,1% |
| Entrada caracter a caracter en karukan 30.066 preguntas (resultado de Enter) | no disponible | 55,7% | 56,9% | 56,8% |

Los datos proceden de la model card del autor, con evaluacion greedy y coincidencia NFKC. La version r18 sacrifica algo de rendimiento en AJIMEE-Bench (84,0% frente al 86,5% del base) a cambio de mejorar la conversion de expresiones coloquiales (5,1% de errores frente al 8,5% de r17 y el 6,5% del base) y mantener el rendimiento en expresiones cortas sin contexto (86,1%).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cuantizacion Q8_0 (117 MB de pesos mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090 o superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM disponible, e incluso en dispositivos de gama baja.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo (109,5 M de parametros), se espera una latencia muy baja en inferencia local, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| jinen-v2-small-karukan (r18) | 109,5 M | no disponible | Conversion kana-kanji para karukan | CC BY-SA 4.0 | GGUF Q8_0 |
| jinen-v2-small (base) | 109,5 M | no disponible | Conversion kana-kanji generica | CC BY-SA 4.0 | GGUF |
| jinen-v2-xsmall-karukan | no disponible | no disponible | Conversion kana-kanji para karukan (version ligera) | CC BY-SA 4.0 | GGUF |

La comparativa se limita a variantes del mismo linaje, ya que no se dispone de datos de otros modelos de conversion kana-kanji comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversion kana-kanji: no es adecuado para generacion de texto general, razonamiento, codigo ni tareas conversacionales.
- Solo soporta japones; no maneja otros idiomas de forma fiable.
- Riesgo de alucinacion en la conversion: puede producir kanji incorrectos en lecturas ambiguas o poco frecuentes, especialmente sin contexto suficiente.
- La version r18 reduce el rendimiento en AJIMEE-Bench respecto al modelo base (84,0% frente a 86,5%), por lo que en textos formales o de dominio general el base puede ser preferible.
- Las palabras en ingles escritas en kana tienden a convertirse a katakana en lugar de a caracteres latinos, aunque el ingles permanece entre las candidatas.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion, pero obliga a compartir las obras derivadas bajo la misma licencia.
- El autor del ajuste no esta afiliado al autor del modelo base, a la Biblioteca Nacional de la Dieta ni a los proveedores de datos, y no ofrece garantias.
- El esquema de prompt requiere el uso de caracteres de area de uso privado (U+EE00, U+EE01, U+EE02) y normalizacion NFKC; un uso incorrecto del formato degrada la salida.
- Decodificacion greedy obligatoria; no se documenta el comportamiento con muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OReOOreoaaaa/jinen-v2-small-karukan.gguf
- Modelo base: https://huggingface.co/togatogah/jinen-v2-small.gguf
- Version ligera: https://huggingface.co/OReOOreoaaaa/jinen-v2-xsmall-karukan.gguf
- Repositorio del IME karukan: https://github.com/togatoga/karukan
- Dataset zenz-v2.5-dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Diccionario Mozc: https://github.com/google/mozc
- Diccionario SudachiDict: https://github.com/WorksApplications/SudachiDict
- Diccionario JMdict: https://www.edrdg.org/jmdict/j_jmdict.html
- UniDic: https://clrd.ninjal.ac.jp/unidic/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ja
