# Snapkitty/pocketlearn

## Resumen

PocketLearn es un proyecto de Snapkitty (Ahmad Ali Parr, Bel Esprit D'Accord Irrevocable Trust) que se presenta como una arquitectura cognitiva simbolica construida con XML, XSLT, programacion logica inductiva (ILP), Answer Set Programming (ASP) y FORTH, sin usar Python en ninguna etapa del pipeline. No se trata de un modelo de lenguaje neuronal ni de un transformer: el repositorio contiene un pipeline que tokeniza un corpus de texto, lo representa en XML, genera mediante XSLT un motor Prolog de induccion de reglas, valida las reglas inducidas con clingo y exporta un diccionario FORTH ejecutable con gforth.

El objetivo declarado es que el aprendizaje sea inspeccionable y reproducible: en lugar de ajustar pesos numericos opacos, el sistema construye una teoria visible en `ontology_induced.xml`, de modo que la misma entrada XML produce el mismo FORTH bit a bit. El autor lo posiciona explicitamente como una alternativa a los transformers para tareas de induccion de vocabulario y ontologias simples, reconociendo que no descubre semantica profunda.

La relevancia practica es limitada como modelo de IA generativa: no hay pesos, no hay parametros, no hay ventana de contexto en el sentido habitual y no se publican benchmarks. Su interes es conceptual y educativo, como ejemplo de pipeline simbolico verificable y auto-descriptivo (el XSLT genera el propio motor Prolog de induccion). Los datos disponibles en la model card son escasos y no permiten caracterizar el sistema con las metricas habituales de un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simbolica: pipeline XML + XSLT + Prolog (ILP) + ASP (clingo) + FORTH (gforth); sin red neuronal |
| Parametros totales | no disponible (no aplica: no hay pesos neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa corpus tokenizados en XML) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (el corpus de ejemplo es texto en ingles sobre terminos de programacion) |
| Licencia | SnapKitty Tri-License (AGPL-3.0 para uso open source; licencia comercial propietaria de pago) |
| Formato de pesos | no disponible (no hay pesos; salidas en XML, Prolog `.pl`, ASP `.asp` y FORTH `.fth`) |

## Arquitectura y entrenamiento

El sistema no entrena una red neuronal. El pipeline, descrito en la model card, parte de `sample_corpus.txt`, que se tokeniza a `corpus_tokens.xml` (69 tokens, vocabulario de 52). A partir de ahi, una ontologia semilla (`ontology.xml`) con conceptos como `stack_op`, `compiler_word` y `meta_word` se combina con estadisticas de co-ocurrencia extraidas por XSLT hacia hechos Prolog (`background.pl`). La innovacion central es que `ontology_to_induction.xslt` genera el propio motor de ILP en Prolog (`ontology_induction_generated.pl`), que swipl ejecuta para inducir reglas del tipo `is_a(W, stack_op) :- cooccur(W, 'drop')`.

Las reglas inducidas se incorporan a `ontology_induced.xml`, se validan con ASP mediante clingo (que rechaza contradicciones, por ejemplo que un termino sea simultaneamente `stack_op` y `compiler_word`) y finalmente se exportan a un diccionario FORTH (`generated_corpus_induced.fth`) ejecutable con gforth. El autor reporta valores de F1 por regla inducida (0,60 para `stack_op`, 0,75 para `compiler_word`, 0,80 para `learning_word`), aunque no se especifica el conjunto de evaluacion ni el metodo de calculo. No hay datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO, porque el paradigma no las contempla.

## Capacidades

- Induccion de reglas logicas a partir de estadisticas de co-ocurrencia en un corpus tokenizado.
- Representacion explicita e inspeccionable del conocimiento en XML y Prolog.
- Validacion de consistencia logica mediante ASP (deteccion de contradicciones).
- Generacion automatica de un motor de ILP a partir de la ontologia (auto-descripcion via XSLT).
- Exportacion a un diccionario FORTH ejecutable.
- Reproducibilidad bit a bit: misma entrada XML, misma salida FORTH.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso generativo, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el ejemplo esta en ingles y el vocabulario es de 52 tokens.

## Casos de uso

- Docencia de programacion logica e ILP: el pipeline permite mostrar paso a paso como se inducen reglas a partir de co-ocurrencias y como ASP las valida, con artefactos intermedios legibles en cada etapa.
- Prototipado de ontologias ligeras: a partir de un corpus pequeno de documentacion tecnica se puede generar una ontologia inicial con miembros inducidos y revisarla manualmente en `ontology_induced.xml`.
- Auditoria de consistencia de taxonomias: las reglas ASP rechazan asignaciones contradictorias, lo que sirve para validar ontologias existentes antes de integrarlas en un sistema mayor.
- Experimentos de reproducibilidad en IA simbolica: al no depender de semillas aleatorias, el mismo corpus y ontologia producen resultados identicos, util para publicaciones y pruebas de regresion.
- Generacion de diccionarios FORTH para sistemas embebidos o entornos minimalistas donde no se quiere arrastrar un runtime de Python ni dependencias pesadas.
- Ensenanza de XSLT aplicado a pipelines de datos: el proyecto ejemplifica transformaciones XML encadenadas que generan codigo (Prolog, ASP, FORTH) a partir de datos.
- Comparacion conceptual simbolico frente a neuronal en articulos o seminarios sobre interpretabilidad, usando el propio codigo como material de demostracion.

## Benchmarks y rendimiento

La model card unicamente reporta valores de F1 por regla inducida en el ejemplo incluido, sin especificar conjunto de evaluacion ni metodologia:

| Regla inducida | F1 reportado |
|---|---|
| `is_a(W, stack_op) :- cooccur(W, 'drop')` | 0,60 |
| `is_a(W, compiler_word) :- cooccur(W, 'semicolon')` | 0,75 |
| `is_a(W, learning_word) :- cooccur(W, 'statistical')` | 0,80 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el pipeline se ejecuta con herramientas de linea de comandos (xsltproc, swipl, clingo, gforth).
- Dependencias en macOS: `brew install libxslt swi-prolog clingo gforth`.
- Dependencias en Linux: `sudo apt install -y xsltproc swi-prolog gringo gforth`.
- El demo precompilado (`make demo-prebuilt`) solo necesita gforth.
- VRAM estimada: no aplica (0 GB de GPU).
- Opciones de despliegue: ejecucion local via Makefile; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Latencia y throughput: no disponibles; el corpus de ejemplo es de 69 tokens, por lo que el coste es despreciable.

## Comparativa con modelos similares

No hay modelos comparables directos en la categoria de modelos fundacionales, ya que PocketLearn no es un modelo neuronal. A modo de contraste conceptual con sistemas de la misma familia (IA simbolica e induccion logica):

| Sistema | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PocketLearn | XML + XSLT + ILP + ASP + FORTH | no aplica | no aplica | SnapKitty Tri-License (AGPL-3.0 / comercial) | Hugging Face y GitHub |
| Aleph / Progol (ILP clasico) | Induccion logica en Prolog | no aplica | no aplica | variables segun implementacion | Amplia, academica |
| Transformers pequenos (p. ej. modelos de menos de 1B) | Red neuronal | cientos de millones | miles de tokens | variables | Amplia |

La comparacion con transformers no es homogenea: PocketLearn ofrece inspeccionabilidad y reproducibilidad totales, pero carece de capacidad generativa, semantica profunda y cobertura linguistica.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no responde preguntas y no mantiene conversaciones.
- El autor reconoce explicitamente que no descubre semantica profunda; solo induce relaciones superficiales de co-ocurrencia.
- Vocabulario de ejemplo muy reducido (52 tokens), lo que limita cualquier evaluacion de generalizacion.
- Los valores de F1 reportados no vienen acompanados de metodologia, conjunto de test ni tamano de muestra.
- No hay informacion sobre sesgos, pero al derivarse de un corpus minimo en ingles, cualquier sesgo del corpus se trasladaria a la ontologia inducida.
- Riesgo de alucinacion bajo por diseno (ASP rechaza contradicciones), pero la cobertura es muy limitada y puede producir ontologias incompletas.
- Licencia AGPL-3.0 para uso open source, con obligaciones de compartir codigo y de red; el uso comercial propietario requiere licencia de pago de Snapkitty Collective LLC.
- Proyecto con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; madurez y soporte comunitario no verificables.
- La model card incluye afirmaciones de marketing y datos de contacto del autor que conviene tratar con cautela; no se han encontrado publicaciones revisadas por pares asociadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/pocketlearn
- Repositorio en GitHub: https://github.com/SNAPKITTYWEST/pocketlearn
- Licencia SnapKitty Tri-License: https://huggingface.co/Snapkitty/pocketlearn/blob/main/LICENSE.tri
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
