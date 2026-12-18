# stukenov/sozuz-vocab-bpe-47k-uz-manual

## Resumen

SozUZ 47K es un tokenizador BPE para uzbeko con conciencia morfologica, desarrollado por el usuario stukenov y publicado el 7 de diciembre de 2026. No es un modelo generativo, sino un componente de tokenizacion: un vocabulario de 46.850 entradas disenado para segmentar palabras aglutinantes uzbekas respetando la frontera entre raiz y sufijos, de modo que `kitoblarimizdan` se descompone en `kitob + lar + imiz + dan` en lugar de fragmentos arbitrarios.

Su relevancia radica en tres puntos: cubre simultaneamente el alfabeto latino tradicional, el cirilico y el alfabeto latino de 2027 en un unico vocabulario; preserva raices en 2.859 de 3.288 formas anotadas frente a las 1.363 de un BPE estadistico de 32K; y garantiza reconstruccion exacta byte a byte con offsets de caracter en el script original. Esta pensado para quien entrena modelos de lenguaje en uzbeko desde cero o investiga morfologia turquica de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE con pre-tokenizador gramatical (reglas de raiz y afijo en Python) |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Uzbeko (latino tradicional, cirilico y latino 2027) |
| Licencia | MIT (tokenizador y codigo); corpus Digitaluz bajo ODC-BY |
| Formato de pesos | `bpe.json` (vocabulario y reglas de merge), `grammar.yaml` (reglas de raiz y afijo), `sozuz_tokenizer.py` |

Datos adicionales: vocabulario de 46.850 entradas; tokens especiales `<|endoftext|>` = 0, `<|padding|>` = 1, `<|startoftext|>` = 2, insertados por el llamador. Requiere Python con `tokenizers` 0.22.2 y `PyYAML` 6.0.3 (probado en Python 3.12). Tamano del repositorio: 0.0 GB. Descargas: 0. Likes: 1.

## Arquitectura y entrenamiento

SozUZ no sigue el enfoque estadistico puro de BPE. Primero aplica un pre-tokenizador gramatical que identifica raiz y sufijos mediante reglas declaradas en `grammar.yaml`, y solo despues ejecuta BPE dentro de cada pieza resultante. El vocabulario se construyo a partir del conteo de 5.900 millones de palabras del corpus Digitaluz (5,6 millones de documentos segun la version en uzbeko de la model card), y 262 raices se anadieron manualmente tras ese analisis de frecuencia.

La innovacion principal es la separacion entre gramatica y estadistica: las fronteras morfologicas se respetan antes de que actue el algoritmo de merge. El tokenizador funciona como pre-tokenizador de Python, por lo que no puede empaquetarse en un unico `tokenizer.json` ni cargarse con `AutoTokenizer`; se carga con `load_uzbek_bpe()`. Un modelo que use SozUZ necesita un vocabulario compatible de 46.850 entradas. La reconstruccion es sin perdidas: 100 de 100 pasajes muestreados de Digitaluz se decodifican de forma exacta, con offsets de caracter en el script de origen.

## Capacidades

- Segmentacion morfologica de palabras aglutinantes uzbekas en raiz y sufijos reutilizables.
- Cobertura de tres ortografias en un mismo vocabulario: latino tradicional (`oʻ`, `gʻ`), cirilico y latino 2027 (`işçilarimizdan`).
- Procesamiento de texto mixto latino y cirilico dentro de una misma cadena.
- Reconstruccion exacta del texto original byte a byte tras la decodificacion.
- Devolucion de offsets de caracter hacia la entrada original.
- Gestion de espacios iniciales como parte del token (`␣Respublika`, `␣Prezident`).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en uzbeko desde cero: al mantener raices y sufijos como unidades reutilizables, el modelo puede generalizar mejor entre formas flexivas y reducir la fragmentacion del vocabulario efectivo.
- Procesamiento de corpus mixtos latino-cirilico: un unico tokenizador evita mantener dos pipelines paralelos cuando el corpus Digitaluz u otras fuentes mezclan scripts.
- Preparacion para el alfabeto latino de 2027: permite tokenizar ya textos renderizados en la nueva ortografia sin cambiar de vocabulario ni reentrenar.
- Analisis morfologico y estudios linguisticos: la segmentacion en raiz y afijos y los offsets de caracter facilitan tareas de anotacion, alineamiento y extraccion de morfemas.
- Sistemas de recuperacion y busqueda lexica: la preservacion de raices mejora la coincidencia entre formas flexivas de una misma palabra en indices invertidos.
- Evaluacion comparativa de tokenizadores: sirve como referencia morfologica frente a BPE estadisticos en estudios de eficiencia de tokenizacion en lenguas turquicas.
- Pipelines que exigen reconstruccion exacta: la garantia de round-trip 100/100 permite usarlo en tareas donde la integridad del texto es critica.

## Benchmarks y rendimiento

| Metrica | SozUZ 47K | BPE 32K (IslombekT) |
|---|---|---|
| Preservacion de raices (3.288 formas anotadas) | 2.859 fronteras correctas | 1.363 fronteras correctas |
| Round-trip exacto (100 pasajes Digitaluz) | 100/100 | No disponible |
| Tokens por palabra en latino tradicional (FLORES-200 devtest, 1.012 frases) | No disponible en cifras | Aproximadamente 37% menos que SozUZ |

El autor indica que un BPE estadistico como IslombekT Uzbek BPE 32K usa alrededor de un 37% menos de tokens por palabra en latino tradicional, a cambio de fragmentar muchas mas raices. No se publican cifras absolutas de tokens por palabra para SozUZ en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el tokenizador es Python puro con `tokenizers` y `PyYAML`; no requiere GPU ni VRAM apreciable.
- GPU: no aplica. Cualquier maquina capaz de ejecutar Python 3.12 sirve.
- Cabe en cualquier equipo consumer, incluidos portatiles basicos.
- Despliegue: instalacion via `huggingface-hub`, `tokenizers==0.22.2` y `PyYAML==6.0.3`; descarga con `hf download stukenov/sozuz-vocab-bpe-47k-uz-manual`. No es compatible con `AutoTokenizer`, vLLM, llama.cpp, Ollama ni TGI como tokenizador autonomo, aunque puede integrarse en el pipeline de preprocesado de cualquiera de ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | SozUZ 47K | IslombekT Uzbek BPE 32K |
|---|---|---|
| Tipo | BPE con pre-tokenizador gramatical | BPE estadistico |
| Vocabulario | 46.850 | 32.000 |
| Scripts | Latino, cirilico, latino 2027 | No disponible |
| Preservacion de raices | 2.859 / 3.288 | 1.363 / 3.288 |
| Tokens por palabra (latino tradicional) | No disponible | Aproximadamente 37% menos |
| Round-trip exacto | 100/100 pasajes | No disponible |
| Licencia | MIT | No disponible |
| Compatibilidad con `AutoTokenizer` | No (pre-tokenizador Python) | No disponible |

No se dispone de datos de otros tokenizadores uzbekos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de inferencia; solo tokeniza.
- No puede guardarse en un unico `tokenizer.json` ni cargarse con `AutoTokenizer`; requiere `load_uzbek_bpe()` y los tres archivos de runtime.
- Un modelo que lo use debe tener un vocabulario compatible de exactamente 46.850 entradas.
- La segmentacion morfologica depende de las reglas de `grammar.yaml`; formas no cubiertas por las reglas recaen en BPE puro y pueden fragmentarse.
- Consume mas tokens por palabra que un BPE estadistico (aproximadamente 37% mas en latino tradicional segun la comparacion del autor), lo que penaliza la longitud de secuencia.
- Solo cubre uzbeko; no hay soporte declarado para otras lenguas turquicas.
- El corpus Digitaluz subyacente tiene licencia ODC-BY, distinta de la MIT del tokenizador; conviene revisar las obligaciones de atribucion si se redistribuye el corpus.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y validacion externa muy limitados.
- Riesgo de alucinacion no aplica al tokenizador, pero si al modelo que lo integre.

## Enlaces

- Hugging Face: https://huggingface.co/stukenov/sozuz-vocab-bpe-47k-uz-manual
- Corpus Digitaluz: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Codigo fuente en GitHub: https://github.com/stukenov/slm/tree/e601e25daf8ee3c10750cdbca8e906c319e2ad66
- Coleccion SozUZ: https://huggingface.co/collections/stukenov/sozuz-uzbek-language-resources-6b16c3c71465b4ce90faa359
- Tokenizador BPE 32K comparado: https://huggingface.co/IslombekT/uzbek-bpe-v2-32k
