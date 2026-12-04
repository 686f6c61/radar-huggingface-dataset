# Omarrran/ks-g2p

## Resumen

ks-g2p es un paquete de Python y una herramienta de línea de comandos desarrollado por Omarrran que implementa la conversión de grafemas a fonemas (G2P) para el idioma cachemir escrito en alfabeto perso-árabe. No se trata de un modelo de aprendizaje profundo con pesos neuronales, sino de un sistema basado en reglas que traduce texto cachemir a fonemas IPA, pensado como front-end para sistemas de síntesis de voz (TTS) y para la generación de léxicos de alineamiento forzado en Montreal Forced Aligner.

El sistema resuelve un problema específico y poco cubierto: la lecturа contextual de la escritura perso-árabe del cachemir, incluyendo la desambiguación de و y ی como vocal o consonante, la ہ final como portadora vocálica, la palatalización con ؠ, el sukun, la shadda, el artículo árabe ال y las grafías heredadas y de ASR que aparecen en corpus reales. El lector es el mismo que utiliza el transliterador ks-devanagari, lo que garantiza coherencia entre ambos paquetes.

La relevancia actual radica en que el cachemir es un idioma de bajos recursos con escasa cobertura en herramientas de procesamiento de voz. Este paquete, puro Python y sin dependencias, ofrece una precisión del 97,2 % de palabras exactas frente al IPA de Wiktionary (1.197 palabras), con una tasa de error de caracteres del 0,63 % y un 99,0 % dentro de una edición. La licencia Apache 2.0 y su naturaleza determinista lo hacen adecuado para integrarse en pipelines de producción de TTS y alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en reglas (lector contextual de escritura perso-árabe), sin redes neuronales |
| Parametros totales | no disponible (no es un modelo con pesos; el repositorio contiene código) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (procesamiento por palabra y por línea) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Cachemir (ks), escritura perso-árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (paquete Python instalable; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

ks-g2p no es un modelo entrenado, sino un motor determinista de reglas implementado en Python puro y sin dependencias externas. El núcleo es un lector contextual del alfabeto perso-árabe adaptado al cachemir que resuelve ambigüedades grafema-fonema: و y ی como vocal o consonante según el contexto, ہ final como portadora vocálica, ؠ para palatalización, sukun y shadda, el artículo árabe ال, portadores de hamza y ayn, y grafías heredadas o de ASR (ۍ, ٮ۪, ۅ, ۭ, grupos con ٛ). El mismo lector se comparte con el transliterador ks-devanagari.

Los valores fonéticos se toman de las notas de ortografía cachemir de r12a (ژ → ʦ, ژھ → ʦʰ, ٕ → ɨ, ٟ → ɨː, ٔ → ə, ٲ → əː, ۄ → ɔ, ؠ → ʲ; letras prestadas ق → k, غ → ɡ, ع → ʔ, ث/ص → s, ذ/ض/ظ → z, ح → h, ط → t; خ se escribe como kʰ nativo). Además, el sistema aplica reglas fonológicas que la ortografía no muestra: asimilación de lugar nasal (رَنگ → raŋɡ, اَنبار → ambaːr), vocales nasales (چھے٘ → ʧʰeː̃), la *a* no escrita en grupos no marcados (کران → karaːn, یِمن → jiman), ہہ final = h (کیٚنٛہہ → kenh), ہ final tras vocal corta escrita = h (دٔہ → dəh), el genitivo hund/hindʲ/hanz (تُہنٛدِس → tuhundis), ُو final = uʋ (نیٚچُو → neʧuʋ) y glides de y (بیٛارِ → bʲaːri, سُے → suj, زٲمِیہِ → zəːmiji). La salida utiliza únicamente símbolos del vocabulario fonético Kokoro/Mithi (un símbolo por africada: ʦ, ʧ, ʤ) y existe una lista de excepciones extensible desde fichero TSV para préstamos. Cada palabra distinta se convierte una vez y se cachea.

## Capacidades

- Conversión de texto cachemir en escritura perso-árabe a fonemas IPA, con lectura contextual de grafemas ambiguos.
- Fonemización de texto completo (`phonemize`), de palabra individual a IPA (`word_to_ipa`) y a tuplas de tokens fonéticos (`word_phones`).
- Generación de léxicos de pronunciación para Montreal Forced Aligner en formato `palabra<TAB>fonemas`, con recuento de frecuencia opcional.
- Carga de excepciones de pronunciación desde fichero TSV (`load_exceptions`) para préstamos y casos irregulares.
- Verificación de compatibilidad con el vocabulario Kokoro/Mithi mediante `unsupported(ipa)`.
- Procesamiento por lotes desde línea de comandos con entrada de texto, JSONL, CSV y TSV, añadiendo campos o columnas `_ipa`.
- Procesamiento paralelo multiproceso (`-j, --workers N`) para corpus grandes.
- Opciones configurables: `implicit_schwa` para texto sin marcas de vocal corta, `unwritten_a` para suministrar *a* en grupos no marcados y `glottal` para escribir o descartar ع intermedia/final.
- Paso de texto latino y dígitos sin cambios; conversión de puntuación cachemir (۔ ؟ ، ؛) a `. ? , ;`.
- Integración directa con pandas y con Hugging Face `datasets` mediante `map` batcheado.

## Casos de uso

- Front-end de síntesis de voz en cachemir: el paquete convierte texto perso-árabe a fonemas compatibles con el vocabulario Kokoro/Mithi, lo que permite alimentar directamente un motor TTS sin capa intermedia de normalización.
- Generación de léxicos para Montreal Forced Aligner: con `--lexicon` y `--counts` se produce un TSV palabra-fonemas ordenado por frecuencia, listo para alineamiento forzado de corpus de voz cachemir.
- Preparación de corpus para entrenamiento de modelos acústicos: la conversión por lotes de ficheros JSONL, CSV o TSV añade columnas `_ipa` a cada registro, facilitando la creación de datasets fonetizados a escala con `-j` para paralelizar.
- Normalización fonética en pipelines de ASR: las grafías heredadas y de ASR (ۍ, ٮ۪, ۅ, ۭ, grupos con ٛ) se leen correctamente, lo que permite fonetizar transcripciones ruidosas antes de compararlas con léxicos de referencia.
- Investigación lingüística sobre fonología cachemir: `word_phones` devuelve tokens individuales conservando diacríticos (ʰ, ʲ, ː, nasalización), útil para análisis de patrones fonotácticos y estudios de asimilación nasal.
- Enriquecimiento de datasets multilingües: al ser Python puro sin dependencias, se integra en entornos restringidos y se aplica con `datasets.map` batcheado sobre corpus cachemir para añadir transcripciones IPA.
- Corrección y revisión de pronunciación: la lista de excepciones TSV permite incorporar pronunciaciones validadas por hablantes nativos para préstamos y topónimos, manteniendo el resto del sistema determinista.
- Herramienta de línea de comandos para conversión rápida: `ks-g2p -t "texto"` permite comprobar pronunciaciones puntuales durante el desarrollo de sistemas de voz.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión de palabra exacta frente a IPA de Wiktionary (1.197 palabras, diferencias de notación normalizadas) | 97,2 % |
| Tasa de error de caracteres (CER) | 0,63 % |
| Precisión dentro de una edición | 99,0 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el sistema es Python puro sin pesos neuronales ni aceleración GPU.
- CPU: cualquier procesador capaz de ejecutar Python 3.8 o superior; el rendimiento depende del número de procesos (`-j`).
- GPU: no requiere GPU; no se beneficia de A100, H100 ni RTX 4090.
- Cabe en cualquier equipo, incluidos entornos de bajos recursos y contenedores mínimos.
- Despliegue: instalación vía `pip install "ks-g2p @ git+https://huggingface.co/Omarrran/ks-g2p"` o `pip install .` desde copia local; uso como biblioteca (`from ks_g2p import ...`) o como CLI (`ks-g2p` o `python -m ks_g2p`).
- Latencia y throughput: no disponibles de forma numérica; el cacheo por palabra distinta y el paralelismo multiproceso reducen el coste en corpus grandes, pero no se publican cifras.

## Comparativa con modelos similares

| Sistema | Tipo | Idiomas | Licencia | Precisión publicada | Disponibilidad |
|---|---|---|---|---|---|
| ks-g2p | Reglas, Python puro | Cachemir (perso-árabe) | Apache 2.0 | 97,2 % palabra exacta (Wiktionary) | Hugging Face |
| ks-devanagari (mismo autor) | Reglas, transliterador | Cachemir (devánagari) | no disponible | no disponible | Referenciado por el autor |
| eSpeak NG | Reglas, motor TTS | Múltiples, incluido cachemir | GPL | no disponible | Repositorio público |
| Modelos G2P neuronales genéricos | Redes neuronales | Multilingüe | Variable | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a eSpeak NG ni frente a modelos G2P neuronales en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo convierte grafemas a fonemas bajo reglas deterministas.
- La precisión del 97,2 % se midió contra el IPA de Wiktionary con normalización de notación; el rendimiento en corpus reales con ortografía inconsistente puede diferir.
- Depende de la calidad de la entrada: texto sin marcas de vocal corta requiere activar `implicit_schwa`, y las decisiones sobre ع (`glottal`) y *a* no escrita (`unwritten_a`) cambian la salida.
- El vocabulario de salida está restringido a los símbolos Kokoro/Mithi; fonemas fuera de ese inventario se marcan con `unsupported` y pueden requerir tratamiento externo.
- Cobertura limitada al cachemir en escritura perso-árabe; no soporta devánagari (para ello existe ks-devanagari) ni otros idiomas.
- Los préstamos e irregularidades requieren mantenimiento manual mediante la lista de excepciones TSV.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud en dominios no evaluados.
- El repositorio figura como privado en las instrucciones de instalación, lo que puede complicar el acceso sin token; verificar la disponibilidad pública antes de integrarlo en producción.
- No hay datos publicados sobre latencia, throughput ni comportamiento en corpus de gran escala más allá de la evaluación con Wiktionary.

## Enlaces

- Hugging Face: https://huggingface.co/Omarrran/ks-g2p
- Notas de ortografía cachemir de r12a: https://r12a.github.io/scripts/arab/ks.html
- Wiktionary (fuente de la evaluación IPA): https://www.wiktionary.org/
- Montreal Forced Aligner: https://montreal-forced-aligner.readthedocs.io/
- Kokoro TTS (vocabulario fonético de referencia): no disponible en la información proporcionada
- ks-devanagari (transliterador del mismo autor): no disponible en la información proporcionada
