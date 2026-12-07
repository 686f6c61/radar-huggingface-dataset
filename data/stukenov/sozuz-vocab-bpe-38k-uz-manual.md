# stukenov/sozuz-vocab-bpe-38k-uz-manual

## Resumen

SozUZ Uzbek Manual BPE 38K es un tokenizador para lengua uzbeka desarrollado por el usuario de Hugging Face stukenov, publicado el 7 de diciembre de 2026 bajo licencia MIT. No es un modelo generativo: es un tokenizador de vocabulario fijo construido de forma manual a partir de raíces y reglas morfológicas seleccionadas, sin entrenamiento sobre corpus. Cubre tres sistemas de escritura del uzbeko (latino tradicional, latino reformado y cirílico) con un único vocabulario de 38.195 tokens.

El problema que aborda es la fragmentación ortográfica del uzbeko, que convive con alfabeto latino y cirílico y con una reforma ortográfica reciente del latino. Un tokenizador entrenado solo con corpus suele segmentar de forma inconsistente entre variantes; este propone una segmentación morfológica explícita (raíz y afijos) que se aplica por igual a las tres escrituras, de modo que la misma palabra produce el mismo número de piezas en cualquier alfabeto.

Es relevante para quien construya pipelines de preprocesado o modelos de lenguaje para uzbeko y necesite tokenización determinista, auditable y con preservación exacta de la ortografía original al decodificar. La contrapartida es clara: su ratio de tokens por palabra en los benchmarks publicados es notablemente peor que el de un BPE entrenado con corpus, por lo que su interés es más morfológico y de control que de eficiencia de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de vocabulario construido manualmente (raíces y reglas de afijos), sin entrenamiento sobre corpus |
| Parametros totales | no disponible (no es un modelo neuronal; vocabulario de 38.195 tokens) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | uzbeko (uz) en latino tradicional, latino reformado y cirílico |
| Licencia | MIT |
| Formato de pesos | bundle descargable con `huggingface-hub`; incluye `sozuz_tokenizer.py`, gramática YAML y ficheros `benchmark.json` y `report.json` |

## Arquitectura y entrenamiento

El tokenizador se describe como BPE con vocabulario de autoría manual: las piezas se derivan de raíces y reglas de afijos seleccionadas a mano, no de un corpus. La model card indica explícitamente que no hubo entrenamiento sobre corpus, lo que lo diferencia de los BPE convencionales cuyo vocabulario se induce por frecuencia de merges. El resultado es un vocabulario de 38.195 tokens que segmenta por morfemas: por ejemplo, `ishchilarimizdan` se divide en `ish · chi · lar · imiz · dan`, y la misma palabra en latino reformado (`işçilarimizdan`) y en cirílico (`ишчиларимиздан`) produce el mismo número de piezas.

La innovación principal es la cobertura simultánea de tres escrituras con un único vocabulario y la garantía de que la decodificación preserva la ortografía y los espacios originales. Según la model card, todas las cadenas evaluadas se restauraron de forma exacta. El paquete se distribuye como bundle con una gramática YAML incluida y una interfaz de línea de órdenes (`python sozuz_tokenizer.py encode --bundle . "..."`) que devuelve IDs, piezas y offsets.

## Capacidades

- Tokenización de texto uzbeko en latino tradicional, latino reformado y cirílico con un solo vocabulario.
- Segmentación morfológica explícita (raíz y afijos) en lugar de merges inducidos por frecuencia.
- Codificación que devuelve token IDs, piezas y offsets sobre el texto original.
- Decodificación con preservación exacta de la ortografía y los espacios de entrada.
- Interfaz de línea de órdenes incluida en el bundle, con gramática YAML para la tokenización.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesado de corpus uzbeko multiescritura: normalizar y tokenizar de forma consistente textos en latino y cirílico antes de entrenar o evaluar modelos, gracias a que la misma palabra produce el mismo número de piezas en ambas escrituras.
- Análisis morfológico y lingüística computacional: la segmentación raíz-afijos permite estudiar productividad de sufijos y prefijos en uzbeko sin depender de un analizador morfológico externo.
- Evaluación de tokenizadores: servir como referencia determinista y auditable en comparaciones de ratio de tokens por palabra frente a BPE entrenados con corpus.
- Construcción de vocabularios controlados: usar las 38.195 piezas como base para tareas de etiquetado, indexación o búsqueda léxica en uzbeko.
- Pipelines de traducción automática: tokenizar el lado uzbeko en sistemas de traducción con preservación exacta de la ortografía al reconstruir la salida.
- Verificación de reforma ortográfica: comparar la segmentación entre latino tradicional y reformado para detectar inconsistencias en corpus que mezclan ambas convenciones.
- Docencia y prototipado: su licencia MIT y su naturaleza determinista lo hacen adecuado para entornos educativos donde se quiere explicar la tokenización morfológica sin depender de un corpus de entrenamiento.

## Benchmarks y rendimiento

La model card publica un benchmark de tokens por palabra (menos es mejor):

| Tokenizer | Latino tradicional | Latino reformado | Cirílico |
|---|---:|---:|---:|
| SozUZ Manual 38K | 2,832 | 2,819 | 2,936 |
| Uzbek BPE 32K | 1,644 | 1,693 | 1,801 |

Los valores de latino proceden de FLORES-200, los de latino reformado de las mismas líneas convertidas a la nueva ortografía y los de cirílico del corpus Digitaluz. Según la model card, SozUZ restauró todas las cadenas evaluadas de forma exacta. No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo generativo.

## Requisitos de hardware

- Inferencia en CPU: el tokenizador es ligero y no requiere GPU; el bundle se ejecuta con Python, `huggingface-hub`, `tokenizers` y `pyyaml`.
- VRAM estimada: no aplica (no hay pesos neuronales que cargar en memoria de vídeo).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el coste dominante es la memoria del proceso Python, no el modelo.
- Opciones de despliegue: script incluido en el bundle (`sozuz_tokenizer.py`), biblioteca `tokenizers` de Hugging Face y descarga vía `hf download`; no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Escrituras cubiertas | Tokens por palabra (latino) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SozUZ Manual 38K | 38.195 | Latino tradicional, latino reformado, cirílico | 2,832 | MIT | Hugging Face |
| Uzbek BPE 32K (IslombekT) | 32.000 | no disponible | 1,644 | no disponible | Hugging Face |

El comparador directo citado en la model card es Uzbek BPE 32K, que obtiene mejor ratio de compresión (1,644 frente a 2,832 tokens por palabra en latino) pero no documenta en la información disponible cobertura de las tres escrituras ni preservación exacta de la ortografía. No se dispone de datos de otros tokenizadores uzbekos comparables en la información proporcionada.

## Limitaciones y advertencias

- Eficiencia de compresión inferior: con 2,832 tokens por palabra en latino frente a 1,644 del BPE 32K, este tokenizador genera secuencias más largas y encarece el entrenamiento y la inferencia de modelos que lo adopten.
- Construcción manual sin corpus: la cobertura de vocabulario depende de las raíces y reglas elegidas a mano; palabras, neologismos o préstamos no contemplados pueden segmentarse de forma subóptima.
- Idiomas: solo uzbeko; no se documenta soporte para otras lenguas túrquicas ni para texto mixto uzbeko-ruso.
- No es un modelo generativo: no puede usarse para generación de texto, razonamiento ni ninguna tarea downstream por sí mismo.
- Riesgo de alucinación: no aplica al tokenizador, pero cualquier modelo que lo use hereda sus limitaciones de segmentación.
- Licencia MIT: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Advertencia de producción: al ser un vocabulario manual, conviene validar la segmentación sobre el dominio concreto (por ejemplo, textos jurídicos o técnicos) antes de fijarlo en un pipeline, y verificar la preservación exacta en los casos límite de puntuación y espacios.
- Fecha de publicación futura (7 de diciembre de 2026) y ausencia de descargas y likes: el proyecto es muy reciente y no cuenta aún con validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stukenov/sozuz-vocab-bpe-38k-uz-manual
- Colección SozUZ: https://huggingface.co/collections/stukenov/sozuz-uzbek-language-resources-6b16c3c71465b4ce90faa359
- Tokenizador comparado Uzbek BPE 32K: https://huggingface.co/IslombekT/uzbek-bpe-v2-32k
- Benchmark FLORES-200: https://github.com/facebookresearch/flores/tree/main/flores200
- Corpus Digitaluz: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Benchmark completo: `benchmark.json` (incluido en el repositorio del modelo)
- Comprobaciones de reglas: `report.json` (incluido en el repositorio del modelo)
