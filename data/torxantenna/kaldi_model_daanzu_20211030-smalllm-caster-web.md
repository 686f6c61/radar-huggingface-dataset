# torxantenna/kaldi_model_daanzu_20211030-smalllm-caster-web

## Resumen

`kaldi_model_daanzu_20211030-smalllm` es un modelo de reconocimiento automático del habla (ASR) para inglés basado en Kaldi, desarrollado originalmente por David Zurow (daanzu) como parte del motor `kaldi-active-grammar` (KAG). Es el más pequeño de los modelos en inglés que el autor publicó para KAG v3.0.0, y sirve como motor de reconocimiento para los frameworks de dictado por voz Dragonfly y Caster en Linux.

Este repositorio concreto, mantenido por el usuario `torxantenna`, no modifica el modelo original: lo redistribuye junto con artefactos derivados para ejecutar Caster íntegramente en un navegador web, con Caster, Dragonfly y KAG compilados a WebAssembly mediante el proyecto `caster-web`. Incluye el modelo acústico recortado para inferencia (`final.mdl`), un léxico ampliado con 54 palabras de las gramáticas por defecto de Caster y grafos de dictado podados y comprimidos con Brotli para reducir el peso de descarga.

Su relevancia radica en que demuestra que un motor ASR completo con gramáticas activas puede ejecutarse en el navegador sin servidor, con grafos de dictado que bajan de 679 MB a 24-54 MB comprimidos manteniendo la misma cobertura léxica de 136.396 palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kaldi nnet3 (modelo acústico) + grafo de reconocimiento FST con modelo de lenguaje trigrama |
| Parametros totales | No disponible (el modelo acústico `final.mdl` ocupa 63,8 MB tras recorte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (reconocimiento por enunciado, no ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (no se distribuye en formatos cuantizados tipo GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Kaldi nnet3 (`final.mdl`), grafos FST (`Dictation-pruned-*.fst.br`), archivo `kaldi_model.tar.br` con Brotli |

## Arquitectura y entrenamiento

El modelo combina un modelo acústico neuronal de Kaldi (`nnet3`) con un decodificador basado en grafos de transductores de estados finitos (FST). El léxico y el modelo de lenguaje se compilan en un grafo de dictado (`Dictation.fst`) generado a partir de un modelo de lenguaje trigrama de 136.396 palabras (`G.fst`), con 4.275.332 bigramas y 3.906.726 trigramas en su versión completa.

Los artefactos de este repositorio introducen dos transformaciones técnicas. Primero, el modelo acústico se recorta con `nnet3-am-copy` eliminando la salida `output-xent` usada solo en entrenamiento, reduciendo `final.mdl` de 70,6 MB a 63,8 MB sin cambiar las palabras reconocidas (las puntuaciones difieren en el séptimo dígito significativo por redondeo en coma flotante). Segundo, el modelo de lenguaje se renormaliza con OpenGrm NGram (los unigramas sumaban 0,835 y cerca del 1 % de los estados no estaban normalizados) y se poda con `ngramshrink` por entropía relativa con umbrales θ = 1e-7 y θ = 3e-7, manteniendo todas las palabras pero eliminando los bigramas y trigramas menos informativos.

El léxico se amplía con `user_lexicon.txt`, que añade pronunciaciones para 54 palabras de las gramáticas por defecto de Caster ausentes en el léxico original (como "brov" y "stoosh"), generadas con `g2p_en` del mismo modo que hace Caster nativo. No se dispone de información sobre el corpus de entrenamiento original del modelo acústico ni sobre el número de tokens o horas de audio utilizadas.

## Capacidades

- Reconocimiento de voz en inglés mediante el motor Kaldi Active Grammar (KAG).
- Reconocimiento de comandos por voz definidos en gramáticas de Dragonfly/Caster, compiladas previamente en `cache/*.fst`.
- Dictado de texto libre mediante ranuras de texto libre en las reglas de Caster (por ejemplo, "say ..."), resueltas con el grafo de dictado.
- Ejecución en navegador web mediante compilación a WebAssembly de Caster, Dragonfly y KAG.
- Tres grafos de dictado alternativos con distinto equilibrio entre tamaño, memoria y tasa de error.
- Soporte de léxico de 136.396 palabras en todas las variantes de grafo.
- No dispone de capacidades de visión, audio generativo, tool calling, agentes ni razonamiento multi-paso: es un motor ASR especializado.

## Casos de uso

- Dictado por voz en el navegador: el modelo permite transcribir texto dictado tras la palabra clave "say" en una aplicación web sin backend, usando el grafo podado de 24 MB comprimido con Brotli para minimizar la descarga inicial.
- Control de aplicaciones web por comandos de voz: las gramáticas de Caster compiladas en `cache/*.fst` permiten mapear comandos hablados a acciones de la interfaz, con reconocimiento restringido al vocabulario de cada gramática.
- Automatización de escritorio en Linux con Caster nativo: el zip original con `Dictation.fst` completo ofrece la tasa de error más baja (3,2 % en voz `ryan`, 1,0 % en `lessac`) para usuarios que priorizan precisión sobre peso de descarga.
- Accesibilidad y entrada manos libres: al ejecutarse en WebAssembly dentro del navegador, puede integrarse en aplicaciones web para usuarios con movilidad reducida sin instalar software nativo.
- Prototipado de interfaces de voz: los tres grafos permiten elegir el compromiso entre memoria (540-1.130 MB de heap WebAssembly) y precisión, útil para ajustar requisitos en dispositivos con RAM limitada.
- Investigación en ASR embebido: el repositorio documenta el proceso completo de renormalización, podado y compilación de grafos FST, sirviendo como referencia reproducible para reducir modelos de lenguaje trigrama en entornos con restricciones de ancho de banda.
- Transcripción de voz sintética en pruebas: los scripts de `caster-web` (`test/dictation.sh`) usan voces Piper para medir la tasa de error de palabra de cada grafo, útil como banco de pruebas de pipelines ASR.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las tasas de error de palabra (WER) medidas en la compilación WebAssembly sobre 50 frases cotidianas tras "say", sintetizadas con dos voces Piper (`en_US-ryan-low` y `en_US-lessac-medium`) sin variación aleatoria:

| Grafo de dictado | Bigramas | Trigramas | Tamano | Con Brotli | WER ryan | WER lessac | Memoria |
|---|---|---|---|---|---|---|---|
| `Dictation.fst` original | 4.275.332 | 3.906.726 | 679 MB | (solo en el zip) | 3,2 % | 1,0 % | 1.130 MB |
| Podado θ = 1e-7 | 1.747.072 | 673.263 | 244 MB | 54 MB | 3,2 % | 2,9 % | 700 MB |
| Podado θ = 3e-7 | 737.137 | 223.521 | 114 MB | 24 MB | 6,1 % | 4,9 % | 540 MB |

La memoria indicada es el heap de WebAssembly tras arrancar Caster. El autor advierte de que la voz sintética es más limpia que una persona frente a un micrófono, por lo que en uso real cabe esperar tasas de error superiores; los datos sirven para comparar los grafos entre sí. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU mediante WebAssembly o de forma nativa con Kaldi. El consumo relevante es memoria RAM/heap: 540 MB con el grafo θ = 3e-7, 700 MB con θ = 1e-7 y 1.130 MB con el grafo completo.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en hardware consumer: sí, en cualquier equipo capaz de ejecutar un navegador moderno con al menos 540 MB de heap disponible para WebAssembly.
- Opciones de despliegue: navegador web mediante `caster-web` (WebAssembly), o Caster nativo en Linux con KAG v3.0.0 usando el zip original.
- Latencia y throughput: no disponibles; solo se documentan tasas de error y tamaño de memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `kaldi_model_daanzu_20211030-smalllm` (este) | ASR Kaldi + FST | Modelo acustico de 63,8 MB; grafos de 24-679 MB | No aplica | WER 3,2-6,1 % en voz sintetica | AGPL-3.0 | Hugging Face, repo de 0,6 GB |
| `kaldi_model_daanzu_20211030` (modelo con LM grande de daanzu) | ASR Kaldi + FST | Mayor que la variante smalllm | No aplica | No disponible en esta ficha | AGPL-3.0 | Publicado por daanzu con KAG v3.0.0 |
| Otros modelos KAG para ingles de daanzu | ASR Kaldi + FST | Varios tamanos | No aplica | No disponible en esta ficha | AGPL-3.0 | Repos de daanzu / KAG |

La información disponible no incluye comparaciones cuantitativas con motores ASR alternativos como Whisper o Vosk; la única comparación documentada es entre los tres grafos de dictado del propio repositorio.

## Limitaciones y advertencias

- Solo reconoce inglés; no hay soporte multilingüe.
- Las tasas de error publicadas se midieron con voz sintética (Piper); en uso real con micrófono serán previsiblemente más altas.
- El grafo podado con θ = 3e-7 duplica aproximadamente la tasa de error del grafo completo en la voz `lessac` (4,9 % frente a 1,0 %), por lo que no es adecuado cuando se exige máxima precisión.
- La renormalización del modelo de lenguaje cambió un reconocimiento de cada 100 en una prueba nativa, según documenta el autor.
- Licencia AGPL-3.0: cualquier uso, modificación o distribución, incluido el servicio en red, obliga a liberar el código derivado bajo la misma licencia; es una restricción importante para uso comercial propietario.
- El modelo acústico recortado (`final.mdl`) difiere del original en el séptimo dígito significativo de las puntuaciones por redondeo en coma flotante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-20; no hay evidencia de adopción ni mantenimiento continuado.
- El proyecto depende de Kaldi, OpenFST, OpenGrm NGram y g2p_en; la licencia del modelo de g2p_en se apoya en el diccionario de pronunciación CMU, cuyo texto queda truncado en la model card.
- No se documentan sesgos del modelo acústico ni evaluación sobre acentos o hablantes no nativos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/torxantenna/kaldi_model_daanzu_20211030-smalllm-caster-web
- kaldi-active-grammar (KAG): https://github.com/daanzu/kaldi-active-grammar
- Release KAG v3.0.0: https://github.com/daanzu/kaldi-active-grammar/releases/tag/v3.0.0
- Dragonfly: https://github.com/dictation-toolbox/dragonfly
- Caster: https://github.com/dictation-toolbox/Caster
- caster-web (compilación WebAssembly): https://github.com/torxantenna/numenWeb/tree/fc962f9381b4a304423b927e59d9a2a1c5bda1a1/caster-web
- Brotli: https://github.com/google/brotli
- g2p_en: https://github.com/Kyubyong/g2p
- OpenGrm NGram: https://www.opengrm.org
- Piper (voces de prueba): https://github.com/rhasspy/piper
