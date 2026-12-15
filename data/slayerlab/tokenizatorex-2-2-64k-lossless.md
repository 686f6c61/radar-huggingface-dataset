# SlayerLab/tokenizatorex-2.2-64k-lossless

## Resumen

TOKENIZATOREX 2.2-64k-lossless es un tokenizador BPE a nivel de byte con un vocabulario de 65.536 tokens, desarrollado por SlayerLab para polaco (con soporte secundario de inglés). Se trata de la variante sin normalizador del tokenizador original de 64k de la misma familia de recetas que SlayerLab/tokenizatorex-2.2-32k: conserva exactamente el mismo vocabulario y los mismos merges (67.279 merges, 256 tokens de byte), pero elimina el normalizador (`normalizer: null`) para garantizar que `decode(encode(x)) == x` byte a byte.

El problema que resuelve es concreto: el tokenizador original aplica NFC y sustituye 16 caracteres Unicode de espacio de la categoría Zs (NBSP, espacio fino, espacio ideográfico, etc.) por un espacio regular, de modo que la ida y vuelta falla en texto NFD, con NBSP o con tabuladores. Esta variante mantiene la compresión prácticamente intacta (−0,065 % en bytes/token en el conjunto de corpus de medición de la comunidad) mientras logra una ida y vuelta del 100 % en los 3.468 documentos medidos. Es relevante para pipelines que necesitan reconstrucción exacta del texto original (análisis forense, deduplicación, almacenamiento comprimido reversible, evaluación de modelos sin pérdida de información).

No es un modelo de lenguaje, sino un componente de tokenización: la librería es `tokenizers` y no tiene pipeline de inferencia asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPE a nivel de byte (byte-level BPE) con los 256 tokens de byte |
| Parametros totales | no disponible (no es un modelo neuronal; 65.536 tokens de vocabulario y 67.279 merges) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | pl, en |
| Licencia | Apache-2.0 (ficheros del tokenizador; la licencia del corpus de entrenamiento es independiente) |
| Formato de pesos | tokenizer.json (librería `tokenizers`; compatible con `AutoTokenizer` de transformers) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con 65.536 tokens y 67.279 merges, incluyendo los 256 tokens de byte. La única diferencia respecto al tokenizador 64k original es la eliminación del normalizador: el original aplicaba NFC y reemplazaba 16 caracteres Unicode de la categoría Zs por espacio regular antes de tokenizar; esta variante no aplica ninguna normalización, por lo que la secuencia de bytes de entrada se preserva íntegra en la salida de `decode`.

El vocabulario se entrenó con la receta 2.2 a 65.536 tokens sobre el fichero HPLT p2 (`data/stability_train.txt`, 400.160.750 bytes, SHA-256 `b0e7447cf94f8e0fa03edfeb3f6f10a2e63c9e32037f086cf5a434709ae6e558`), procedente del pool polaco de HPLT v3 (dataset SlayerLab/hplt-v3-pl-cleaned). El uso fue de 300 MB en la etapa 1 y 100 MB en la etapa 2, con transición de etapa en 20.000. Los corpus de evaluación (muestra BZP Ogonek y dominios polacos) son disjuntos del fichero de entrenamiento. Esta variante solo reexporta el tokenizador original sin normalizador; no se reentrenó el vocabulario.

## Capacidades

- Tokenización y detokenización reversible byte a byte: `decode(encode(x)) == x` en el 100 % de los 3.468 documentos medidos, incluido texto polaco en NFD (1.233/1.233), NBSP y todos los espacios Zs, tabuladores, emoji (ZWJ, banderas, tonos de piel) y puntos de código por encima de U+100000 hasta U+10FFFF.
- Compresión en polaco competitiva: primera posición de 25 en la clase 64K en PL dynaword y en PL FLORES según la medición de la comunidad.
- Soporte de inglés y código a nivel de tokenización, aunque con compresión claramente inferior a tokenizadores multilingües de referencia.
- Token especial único: `<|endoftext|>` (ID 65535). No incluye PAD, BOS, EOS ni MASK adicionales.
- Sin plegado de mayúsculas: el texto en mayúsculas consume más tokens.
- Integración directa con `transformers.AutoTokenizer` y con la librería de bajo nivel `tokenizers` mediante `tokenizer.json`.
- No dispone de tool calling, agentes, razonamiento multi-paso, visión ni audio: es un tokenizador, no un modelo generativo.

## Casos de uso

- Almacenamiento comprimido reversible de corpus polacos: al garantizar `decode(encode(x)) == x`, se puede tokenizar un corpus, almacenar los IDs y reconstruir el texto original byte a byte, algo necesario en archivos legales, transcripciones parlamentarias o documentación administrativa donde no se admite pérdida de normalización.
- Deduplicación exacta de documentos: la ida y vuelta completa permite comparar documentos por su representación tokenizada sin riesgo de colisiones introducidas por NFC o por la sustitución de espacios Zs, útil en pipelines de limpieza de datasets.
- Análisis forense y de integridad de texto: la preservación de NFD, NBSP, tabuladores y espacios Unicode inusuales permite detectar manipulación sutil de documentos (por ejemplo, espacios no estándar insertados en contratos o registros).
- Evaluación de modelos de lenguaje en polaco: al ser el mismo vocabulario que el tokenizador 64k original, sirve para medir bytes por token y perplejidad en corpus polacos (dynaword, FLORES, BZP) sin que la normalización altere las métricas.
- Tokenización de código y texto mixto con requisitos de fidelidad: en pipelines que procesan código fuente o texto con emoji y caracteres fuera del BMP, la variante lossless evita la pérdida de puntos de código, aunque la compresión en código Python (1,869 B/token) y C (1,693 B/token) sea baja.
- Preprocesamiento para modelos pequeños en CPU: la etiqueta `small-models` y `cpu` indica que está pensado para entrenar o servir modelos pequeños en entornos sin GPU, donde un vocabulario de 64k con buena compresión en polaco reduce la longitud de secuencia.
- Integración en herramientas de búsqueda y recuperación sobre texto polaco: la tokenización determinista y reversible facilita indexar y resaltar coincidencias exactas sobre el texto original.

## Benchmarks y rendimiento

Medición de bytes por token (mayor es mejor) con el procedimiento de la comunidad (`pomiar.py`, encode de Hugging Face, `add_special_tokens=False`) sobre los mismos textos. La columna «cambio» es relativa al tokenizador 64k original; el signo menos indica ligeramente más tokens.

| Corpus | 2.2-64k | 2.2-64k-lossless | Cambio |
|---|---:|---:|---:|
| PL_dynaword_dziennik_ustaw | 4,423 | 4,336 | −1,969 % |
| PL_dynaword_eurlex | 3,965 | 3,925 | −1,024 % |
| PL_dynaword_global_voices | 4,733 | 4,733 | +0,000 % |
| PL_dynaword_govpl | 6,584 | 6,559 | −0,378 % |
| PL_dynaword_parliamentary | 5,677 | 5,677 | +0,000 % |
| PL_dynaword_plwiki_talk | 4,815 | 4,815 | +0,000 % |
| PL_dynaword_sejm_committee_transcripts | 6,272 | 6,272 | +0,000 % |
| PL_dynaword_wikinews | 6,005 | 6,003 | −0,028 % |
| PL_dynaword_wikipedia | 4,542 | 4,541 | −0,024 % |
| PL_dynaword_biblioteka_nauki | 3,989 | 3,979 | −0,246 % |
| PL_dynaword_wolne_lektury | 4,633 | 4,633 | +0,000 % |
| PL_dynaword_ted_pl | 5,817 | 5,817 | +0,000 % |
| PL_sib200 | 6,163 | 6,163 | +0,000 % |
| EN_sib200 | 2,989 | 2,989 | +0,000 % |
| KOD_python | 1,869 | 1,869 | +0,000 % |
| KOD_c | 1,693 | 1,693 | +0,000 % |
| BZP_800 | 5,705 | 5,702 | −0,040 % |
| **Todos los corpus** | **5,4495** | **5,4459** | **−0,065 %** |

Ida y vuelta por corpus: 3.288/3.468 en el original frente a 3.468/3.468 en esta variante. Coste de NFD: el texto descompuesto consume aproximadamente 1,86× más tokens que el compuesto (ratio 1,8561); el original normaliza NFD a NFC y paga 1,0×, pero devuelve NFC en lugar de los bytes originales (17/1004 documentos vuelven como NFD). Para texto ya en NFC el coste es 0. Posición en la clasificación de la comunidad (clases por tamaño de vocabulario): 1.º de 25 en PL dynaword y 1.º de 25 en PL FLORES en la clase 64K, las mismas posiciones que el tokenizador 64k original. En inglés y código queda en la parte baja de la clase. No se midió calidad de modelo (BPB/sondas) para esta familia.

## Requisitos de hardware

- VRAM: no aplica; es un tokenizador de ficheros JSON que se ejecuta en CPU.
- GPU recomendadas: ninguna; la model card lo etiqueta explícitamente como `cpu`.
- Cabe en cualquier equipo, incluidos portátiles y contenedores sin acelerador; el coste en memoria es el del vocabulario (65.536 tokens y 67.279 merges) cargado en RAM.
- Opciones de despliegue: `transformers.AutoTokenizer`, librería `tokenizers` (`Tokenizer.from_file("tokenizer.json")`), o cualquier runtime que consuma `tokenizer.json`.
- Latencia y throughput: no disponibles en la información proporcionada; la tokenización BPE a nivel de byte en CPU es de microsegundos a milisegundos por documento típico, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Reversibilidad | Licencia | Notas |
|---|---:|---|---|---|---|
| SlayerLab/tokenizatorex-2.2-64k-lossless | 65.536 | pl, en | 100 % (3.468/3.468) | Apache-2.0 | Variante sin normalizador; 5,4459 B/token global |
| SlayerLab/tokenizatorex-2.2-64k (original) | 65.536 | pl, en | 3.288/3.468 | Apache-2.0 | Aplica NFC y sustituye 16 espacios Zs |
| SlayerLab/tokenizatorex-2.2-32k | 32.768 | pl, en | no disponible | Apache-2.0 | Misma familia de receta, mitad de vocabulario |
| Tokenizadores multilingües de referencia (p. ej. familia XLM-R/SentencePiece) | 250.000 | multilingüe | no disponible | según modelo | Mejor compresión en inglés y código, peor en polaco según la clasificación de la comunidad citada |

La comparativa se limita a los datos publicados en la model card; no hay cifras de benchmarks de otros tokenizadores en la información disponible.

## Limitaciones y advertencias

- Vocabulario orientado al polaco: el inglés y el código comprimen claramente peor que con tokenizadores de referencia mundial (EN sib200 2,989 B/token; código Python 1,869 B/token; última posición de la clase 64K en inglés y código).
- El texto en NFD o con espacios inusuales consume más tokens que tras normalizar (aproximadamente 1,86× en NFD), aunque la ida y vuelta sea byte a byte.
- Un único token especial: `<|endoftext|>` (ID 65535). No hay PAD, BOS, EOS ni MASK; añadirlos requiere redimensionar el embedding del modelo que lo use.
- Sin plegado de mayúsculas: el texto en mayúsculas consume más tokens.
- Tokens muertos en la unión de los corpus de evaluación: 27,2 % (17.851 de 65.535), el mismo vocabulario que el original.
- No se midió la calidad del modelo (BPB/sondas) para esta familia; menos tokens no demuestran un modelo mejor.
- Licencia: los ficheros del tokenizador son Apache-2.0, pero la licencia del corpus de entrenamiento (SlayerLab/hplt-v3-pl-cleaned) es independiente y debe consultarse en la tarjeta del dataset antes de uso comercial.
- Al ser un tokenizador y no un modelo, no genera texto ni razona; cualquier expectativa de capacidades generativas es improcedente.
- Riesgo de alucinación: no aplica directamente, pero un tokenizador sin normalizador puede producir secuencias de tokens distintas para texto visualmente idéntico (NFC frente a NFD), lo que afecta a la reproducibilidad de pipelines de entrenamiento si no se controla la forma Unicode de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-64k-lossless
- Tokenizador 32k de la misma familia: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
- Repositorio de la librería `tokenizers`: https://github.com/huggingface/tokenizers
- Repositorio de `transformers`: https://github.com/huggingface/transformers
