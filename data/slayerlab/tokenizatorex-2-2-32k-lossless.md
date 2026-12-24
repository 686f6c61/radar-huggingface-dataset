# SlayerLab/tokenizatorex-2.2-32k-lossless

## Resumen

Tokenizatorex 2.2-32k-lossless es un tokenizador byte-level BPE de 32 000 tokens desarrollado por SlayerLab, publicado el 14 de diciembre de 2026. No es un modelo de lenguaje, sino el componente de tokenizacion que acompana a la familia de modelos pequenos en polaco Ogonek-150M y menores, pensados para ejecutarse en telefono o navegador. Su vocabulario y sus 33 743 merges son identicos a los de SlayerLab/tokenizatorex-2.2-32k (revision `91a3e21`), pero esta variante elimina el normalizador (`normalizer: null`), de modo que `decode(encode(x)) == x` se cumple byte a byte.

La motivacion es la fidelidad en el round-trip: la version 2.2-32k aplica NFC y sustituye 16 caracteres Unicode de categoria Zs (NBSP, espacio fino, NBSP estrecho, espacio ideografico, etc.) por un espacio regular antes de tokenizar, lo que impide recuperar el texto original cuando la entrada esta en NFD o contiene espacios no estandar. Esta variante conserva la compresion practicamente intacta (−0,058 % bytes/token de media en los corpus de medicion) a cambio de un coste mayor en texto NFD (aproximadamente 1,73× mas tokens).

Es relevante para quien construye pipelines de texto en polaco donde la integridad de los bytes importa (procesamiento de documentos legales, extraccion de datos, evaluacion reproducible de tokenizadores) y para desarrolladores que necesitan un tokenizador pequeno, de licencia Apache-2.0 y ejecutable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE |
| Parametros totales | No aplica (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 (ficheros del tokenizador; la licencia del corpus de entrenamiento es independiente) |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`; compatible con `AutoTokenizer` de Transformers) |

Datos adicionales del vocabulario: 32 000 tokens y 33 743 merges, con los 256 tokens de byte presentes. Un unico token especial: `<|endoftext|>` (ID 31999). No hay PAD, BOS, EOS ni MASK adicionales.

## Arquitectura y entrenamiento

El tokenizador es un byte-level BPE con normalizador desactivado. El vocabulario se entreno exactamente igual que el de 2.2-32k; esta variante solo reexporta ese tokenizador sin el normalizador. El fichero de entrenamiento fue HPLT p2 (`data/stability_train.txt`, 400 160 750 bytes, SHA-256 `b0e7447cf94f8e0fa03edfeb3f6f10a2e63c9e32037f086cf5a434709ae6e558`), procedente del pool polaco de HPLT v3 y publicado como SlayerLab/hplt-v3-pl-cleaned. Se usaron 300 MB en la etapa 1 y 100 MB en la etapa 2. Los corpus de evaluacion (muestra BZP Ogonek y dominios PL) no forman parte del fichero de entrenamiento.

La innovacion tecnica de esta variante es precisamente la ausencia de normalizacion: al no aplicar NFC ni reescribir espacios Zs, se preservan NFD, NBSP, tabuladores, emoji con ZWJ, banderas, tonos de piel y puntos de codigo hasta U+10FFFF. El round-trip medido pasa de 3 288/3 468 documentos en la version original a 3 468/3 468 en esta. La contrapartida declarada por el autor es que el texto en NFD cuesta aproximadamente 1,73× mas tokens (ratio 1,7253); para texto ya en NFC el coste es cero.

## Capacidades

- Tokenizacion y detokenizacion byte-level BPE con round-trip exacto (`decode(encode(x)) == x`) sobre todos los documentos medidos.
- Preservacion de texto Unicode sin normalizar: NFD, espacios de categoria Zs, tabuladores, emoji compuestos y puntos de codigo por encima de U+100000.
- Compresion medida de 4,8061 bytes/token de media en el conjunto de corpus de evaluacion (frente a 4,8088 de la version con normalizador).
- Vocabulario optimizado para polaco, con cobertura de ingles y codigo aunque con peor compresion.
- Ejecucion en CPU y en entornos de recursos limitados (telefono, navegador), coherente con su uso previsto en modelos de 150M de parametros o menores.
- No ofrece generacion de texto, razonamiento, tool calling, agentes, vision ni audio: es un componente de preprocesado, no un modelo generativo.

## Casos de uso

- Integridad de documentos legales en polaco: el tokenizador permite tokenizar y reconstruir actas, diarios oficiales o expedientes sin perder espacios no estandar ni caracteres en NFD, algo critico cuando el texto debe almacenarse y recuperarse bit a bit. Los corpus PL_dynaword_dziennik_ustaw y PL_dynaword_eurlex son representativos de este escenario.
- Pipelines de evaluacion reproducible de modelos: al garantizar `decode(encode(x)) == x`, se elimina la normalizacion silenciosa como variable oculta al comparar tokenizadores o medir bytes/token entre ejecuciones.
- Modelos pequenos en dispositivo (Ogonek-150M y menores): el tokenizador esta disenado para inferencia en telefono o navegador, donde el coste de memoria y el tamano del vocabulario (32 000 tokens) condicionan el despliegue.
- Preprocesado de texto multilingue con foco en polaco: util en aplicaciones que mezclan polaco e ingles y necesitan un vocabulario compacto con buena compresion en polaco (4,8061 B/token de media) sin depender de tokenizadores de proposito general mas grandes.
- Analisis de corpus y estadisticas de tokenizacion: la tabla de bytes/token por dominio (desde 3,689 en biblioteka_nauki hasta 5,691 en govpl) permite estimar costes de contexto y presupuestos de tokens por tipo de documento antes de entrenar o desplegar.
- Herramientas de edicion y resaltado de codigo o texto: al preservar exactamente los bytes de entrada, el tokenizador es adecuado para resaltado sintactico, diff o indexacion donde los offsets deben corresponderse con el texto original.
- Extraccion de datos de formularios y OCR: los textos extraidos suelen contener NBSP y espacios irregulares; esta variante evita que se colapsen y se pierda la estructura original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo generativo. El autor publica mediciones de bytes/token (mayor es mejor) obtenidas con el procedimiento comunitario (`pomiar.py`, encode de Hugging Face, `add_special_tokens=False`) sobre los mismos textos:

| Corpus | 2.2-32k | 2.2-32k-lossless | Cambio |
|---|---:|---:|---:|
| PL_dynaword_dziennik_ustaw | 4,145 | 4,069 | −1,850 % |
| PL_dynaword_eurlex | 3,732 | 3,696 | −0,981 % |
| PL_dynaword_global_voices | 4,274 | 4,274 | 0,000 % |
| PL_dynaword_govpl | 5,709 | 5,691 | −0,319 % |
| PL_dynaword_parliamentary | 5,081 | 5,081 | 0,000 % |
| PL_dynaword_plwiki_talk | 4,260 | 4,260 | 0,000 % |
| PL_dynaword_sejm_committee_transcripts | 5,636 | 5,636 | 0,000 % |
| PL_dynaword_wikinews | 5,260 | 5,259 | −0,025 % |
| PL_dynaword_wikipedia | 4,049 | 4,048 | −0,020 % |
| PL_dynaword_biblioteka_nauki | 3,700 | 3,689 | −0,281 % |
| PL_dynaword_wolne_lektury | 4,211 | 4,211 | 0,000 % |
| PL_dynaword_ted_pl | 5,067 | 5,067 | 0,000 % |
| PL_sib200 | 5,353 | 5,353 | 0,000 % |
| EN_sib200 | 2,707 | 2,707 | 0,000 % |
| KOD_python | 1,772 | 1,772 | 0,000 % |
| KOD_c | 1,610 | 1,610 | 0,000 % |
| BZP_800 | 5,004 | 5,002 | −0,036 % |
| **Todos los corpus** | **4,8088** | **4,8061** | **−0,058 %** |

Round-trip por corpus: 3 288/3 468 documentos en 2.2-32k frente a 3 468/3 468 en esta variante. Coste de NFD: ratio 1,7253 (aproximadamente 1,73× mas tokens que el texto compuesto). El autor indica que no se midio la calidad del modelo (BPB/probes) para esta familia y advierte de que menos tokens no demuestran un modelo mejor.

## Requisitos de hardware

- VRAM estimada: no aplica, es un tokenizador y no requiere GPU; el fichero `tokenizer.json` es de tamano reducido (vocabulario de 32 000 tokens y 33 743 merges) y se carga en memoria principal.
- GPU recomendadas: ninguna; el artefacto esta etiquetado explicitamente para CPU.
- Cabe en cualquier equipo: telefono, navegador y portatiles sin GPU, que es el escenario objetivo declarado (modelos Ogonek-150M y menores).
- Opciones de despliegue: libreria `tokenizers` (`Tokenizer.from_file("tokenizer.json")`) o `AutoTokenizer` de Transformers con `add_special_tokens=False` cuando se quiera el comportamiento exacto medido.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Normalizador | Round-trip exacto | Licencia | Idiomas |
|---|---:|---|---|---|---|
| SlayerLab/tokenizatorex-2.2-32k-lossless | 32 000 | No (null) | Si (3 468/3 468) | Apache-2.0 | pl, en |
| SlayerLab/tokenizatorex-2.2-32k (rev. `91a3e21`) | 32 000 | Si (NFC + 16 espacios Zs) | No (3 288/3 468) | Apache-2.0 | pl, en |
| Tokenizadores de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada por el autor es frente a la variante 2.2-32k de la que deriva: mismo vocabulario y mismos merges, con la unica diferencia del normalizador. No hay datos publicados en la informacion disponible para comparar con tokenizadores de modelos polacos de terceros.

## Limitaciones y advertencias

- Vocabulario orientado al polaco: el ingles y el codigo comprimen peor que con tokenizadores globales (EN sib200 2,707 B/token; codigo Python 1,772 B/token; C 1,610 B/token).
- El texto en NFD o con espacios inusuales cuesta mas tokens que tras normalizar (aproximadamente 1,73× para NFD), aunque se preserve byte a byte.
- Un unico token especial (`<|endoftext|>`, ID 31999): no hay PAD, BOS, EOS ni MASK; anadirlos exige redimensionar la matriz de embeddings del modelo.
- Sin case folding: el texto en mayusculas cuesta mas tokens.
- Tokens muertos en la union de los corpus de evaluacion: 11,93 % (mismo vocabulario que 2.2-32k).
- No se ha medido la calidad del modelo (BPB/probes) para esta familia; el autor advierte de que reducir el numero de tokens no implica un modelo mejor.
- Licencia: los ficheros del tokenizador son Apache-2.0, pero la licencia del corpus de entrenamiento es independiente y debe consultarse en la model card del dataset de origen.
- No es un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento, codigo o matematicas; usarlo como sustituto de un LLM no es posible.
- Riesgo de alucinacion y sesgos: no aplica como modelo generativo; cualquier sesgo derivaria del corpus HPLT v3 empleado para entrenar el vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k-lossless
- Variante con normalizador: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k (revision `91a3e21`)
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
