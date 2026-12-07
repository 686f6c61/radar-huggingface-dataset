# stukenov/sozuz-vocab-bpe-47k-uz-manual

## Resumen

SozUZ Uzbek Manual BPE 47K es un tokenizador BPE para lengua uzbeka desarrollado por el usuario de Hugging Face `stukenov`, publicado bajo licencia MIT el 7 de diciembre de 2026. No es un modelo generativo: es un componente de tokenizacion (libreria `tokenizers`) disenado para alimentar modelos de generacion de texto en uzbeko, con un vocabulario de 46.850 tokens construido a mano sobre evidencia de frecuencias del corpus Digitaluz.

El tokenizador cubre tres sistemas de escritura del uzbeko: latin tradicional, cirilico y el alfabeto latin de 2027. Su rasgo diferencial es el tratamiento morfologico: mantiene separados los sufijos productivos del uzbeko (una lengua aglutinante) y reconstruye el texto original byte a byte al decodificar. Para ello se seleccionaron manualmente 262 raices de diccionario en dos pasadas sobre el corpus de referencia.

Es relevante para quien entrene o adapte modelos en uzbeko, ya que un tokenizador morfologicamente consciente reduce el numero de tokens por palabra (2,609 en FLORES devtest latin frente a 2,703 del build de 42K) y mejora la calidad de la segmentacion en una lengua con alta productividad sufijal. El modelo card no proporciona informacion sobre arquitectura de red, parametros ni contexto, porque no es un modelo de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (byte pair encoding) con segmentacion morfologica manual |
| Parametros totales | no disponible (no es un modelo de red neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | vocabulario y merges en formato de la libreria `tokenizers` (JSON), mas script `sozuz_tokenizer.py` |

## Arquitectura y entrenamiento

El componente es un tokenizador BPE entrenado sobre el corpus `Digitaluz/uzbek-language-corpus`, con un vocabulario final de 46.850 tokens. La construccion combina el algoritmo BPE con una capa de morfologia manual: en dos pasadas sobre evidencia de frecuencias del corpus se seleccionaron a mano 262 raices de diccionario, y el tokenizador mantiene separados los sufijos productivos del uzbeko. El build de 47K conserva los 41.552 IDs y el orden de merges del build de referencia de 42K; los IDs nuevos requieren un modelo con tamano de vocabulario compatible.

El tokenizador acepta texto Unicode y devuelve piezas, IDs y offsets de caracteres, y al decodificar reconstruye el texto original. Incluye una funcion `load_uzbek_bpe()` que carga la gramatica junto al BPE. La model card menciona una auditoria de 100 pasajes de Digitaluz restaurados byte a byte y 23 formas de palabra revisadas manualmente, asi como un conjunto de tests de reglas (`report.json`). No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de la referencia al corpus Digitaluz.

## Capacidades

- Segmentacion morfologica del uzbeko: separa raiz y sufijos productivos (por ejemplo, `vakil + i`, `вакил + лар + и`, `bosqiç + lar + imiz + ga`).
- Soporte de tres sistemas de escritura: latin tradicional, cirilico y alfabeto latin de 2027.
- Codificacion de texto Unicode a piezas, IDs y offsets de caracteres.
- Decodificacion con reconstruccion del texto original byte a byte.
- Carga de gramatica morfologica junto al BPE mediante `load_uzbek_bpe()`.
- Compatibilidad con la libreria `tokenizers` (version 0.22.2 indicada en la model card) y con pipelines de generacion de texto.
- No incluye capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en uzbeko: el tokenizador sirve como capa de tokenizacion para modelos de generacion de texto, reduciendo tokens por palabra gracias a la separacion de sufijos.
- Adaptacion de modelos multilingues al uzbeko: permite sustituir o ampliar el vocabulario de un modelo existente con un vocabulario especifico del uzbeko y offsets de caracteres utiles para tareas de etiquetado.
- Procesamiento de corpus en cirilico y latin: un mismo tokenizador cubre ambos alfabetos y el alfabeto latin de 2027, lo que simplifica pipelines que ingieren fuentes heterogeneas.
- Analisis morfologico y stemming ligero: la separacion de raiz y sufijos facilita tareas de normalizacion, busqueda y recuperacion de informacion en uzbeko.
- Etiquetado de secuencias (NER, POS): los offsets de caracteres permiten alinear tokens con anotaciones a nivel de caracter.
- Evaluacion de calidad de tokenizacion: los scripts de benchmark y auditoria incluidos permiten medir tokens por palabra y reconstruccion sobre corpus propios.
- Investigacion sobre lenguas aglutinantes: sirve como referencia reproducible para comparar estrategias de tokenizacion morfologica frente a BPE puro.

## Benchmarks y rendimiento

| Metrica | Referencia 42K | Compacto 45K | 47K |
|---|---:|---:|---:|
| Vocabulario | 41.552 | 44.963 | 46.850 |
| Tokens por palabra, FLORES devtest latin | 2,703 | 2,633 | 2,609 |
| Tokens por palabra, Digitaluz cirilico | 2,789 | 2,718 | 2,684 |
| Tokens por palabra, FLORES en latin 2027 | 2,692 | 2,622 | 2,598 |
| Raices completas (de 3.288) | 2.399 | 2.462 | 2.463 |
| Fronteras de raiz correctas (de 3.288) | 2.857 | 2.859 | 2.859 |

La model card indica que el build de 47K restauro los 100 pasajes de Digitaluz byte a byte y coincidio con las 23 formas de palabra revisadas manualmente. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque el componente no es un modelo generativo.

## Requisitos de hardware

- VRAM: no aplica; un tokenizador no requiere GPU para funcionar.
- CPU: la codificacion y decodificacion se ejecutan en CPU con la libreria `tokenizers`; el coste depende del volumen de texto.
- GPU recomendadas: no aplica.
- Cabe en cualquier maquina: si, incluidos entornos de bajos recursos, al no necesitar acelerador.
- Opciones de despliegue: script `sozuz_tokenizer.py` incluido, libreria `tokenizers` de Hugging Face, e integracion en pipelines de `transformers` como tokenizador de un modelo de generacion de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Enfoque morfologico | Licencia |
|---|---:|---|---|---|
| SozUZ Uzbek Manual BPE 47K | 46.850 | uzbeko | Si (262 raices manuales, sufijos separados) | MIT |
| SozUZ 42K (referencia del mismo autor) | 41.552 | uzbeko | Si | MIT |
| SozUZ 45K compacto (mismo autor) | 44.963 | uzbeko | Si | MIT |
| Tokenizadores multilingues genericos | variable | multiples | No especifico | variable |

No se dispone de datos sobre tokenizadores comparables de otros autores para uzbeko en la informacion proporcionada.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto, no razona y no responde preguntas por si mismo.
- Los IDs nuevos del build de 47K requieren un modelo con vocabulario de tamano compatible; no es intercambiable sin mas con modelos entrenados sobre el vocabulario de 42K.
- Solo cubre uzbeko; no soporta otros idiomas.
- La seleccion manual de 262 raices puede no cubrir toda la morfologia productiva del uzbeko; la model card reporta 2.463 raices completas de 3.288 evaluadas, lo que deja margen de error en la segmentacion.
- Las metricas de tokens por palabra se limitan a FLORES devtest y Digitaluz; no hay evidencia publicada sobre otros dominios.
- Riesgo de sesgo derivado del corpus Digitaluz: la cobertura lexica y la frecuencia de formas dependen de la composicion de ese corpus.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del corpus de entrenamiento por separado.
- La model card indica versiones concretas de dependencias (`tokenizers==0.22.2`, `pyyaml==6.0.3`); cambios de version pueden alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/stukenov/sozuz-vocab-bpe-47k-uz-manual
- Coleccion SozUZ: https://huggingface.co/collections/stukenov/sozuz-uzbek-language-resources-6b16c3c71465b4ce90faa359
- Informe de desarrollo: README_WORK.md (en el repositorio del modelo)
- Historial hasta 42K: history/README_42K.md (en el repositorio del modelo)
- Benchmark: metrics/benchmark_47k.json (en el repositorio del modelo)
- Tests de reglas: report.json (en el repositorio del modelo)
- Auditoria de 100 pasajes: metrics/random_100_audit_47k.json (en el repositorio del modelo)
- Corpus de entrenamiento: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
