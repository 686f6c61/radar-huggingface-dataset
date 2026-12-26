# trec-ragtime/2026-nugget-matching-judges

## Resumen

Los clasificadores de nugget-matching de TREC RAGTIME 2026 son un conjunto de modelos derivados de `castorini/monot5-base-msmarco-10k` (un T5-base afinado para reordenación de pasajes) que deciden si una oración de un informe responde a un "nugget" de una batería de nuggets. Los desarrolla el grupo trec-ragtime y producen los juicios automáticos de nuggets de las evaluaciones de generación de informes y de Autonuggetization de TREC 2026 RAGTIME.

El repositorio contiene un modelo base de todos los temas (T5-base, arquitectura encoder-decoder estándar de T5) afinado durante 16.000 pasos sobre 552.998 pares (oración, respuesta) etiquetados por evaluadores humanos del TREC, más 49 adaptadores LoRA (rango 16, alpha 32), uno por tema, y un archivo `thresholds.json` con el umbral de decisión de cada adaptador y del modelo global. El formato de entrada sigue la plantilla monoT5 con un máximo de 512 tokens, y la salida booleana se obtiene del primer token decodificado (logits de `▁false` y `▁true`).

Su relevancia es doble. Por un lado, es una herramienta de evaluación específica de dominio para sistemas de generación de informes basados en recuperación. Por otro, la propia tarjeta advierte de que estos clasificadores contienen información oráculo sobre los temas de test de RAGTIME 2026 y no deben usarse como señal de entrenamiento, destilación o selección, bajo pena de invalidar las evaluaciones de RAGTIME 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5-base (encoder-decoder transformer, reformulado como monoT5) con adaptadores LoRA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptadores PEFT/LoRA; tamano del repo 2,2 GB (aprox. 2,9 GB con la copia `base/`) |

## Arquitectura y entrenamiento

El modelo parte de `castorini/monot5-base-msmarco-10k`, un T5-base adaptado al formato monoT5 para puntuación de relevancia, aquí reformulado como clasificador binario de coincidencia entre una oración y la respuesta de un nugget. La entrada sigue el patrón `Query: {question} (Reference answers) {answer} Document: {sentence} Relevant:` truncada a 512 tokens (se recorta el final de la pares query-documento y se conserva el sufijo ` Relevant:`). La probabilidad de "true" es el softmax sobre los logits de `▁false` y `▁true` en el primer token decodificado.

El entrenamiento del modelo global duró 16.000 pasos sobre 552.998 pares (oración, respuesta) etiquetados por evaluadores de RAGTIME, procedentes de 29 ejecuciones de generación de informes y 49 temas. Sobre él se construyen 49 adaptadores LoRA (rango 16, alpha 32), uno por tema, entrenados con los pares de ese tema; el modelo base de cada adaptador es el modelo global de este repositorio, no el monoT5 original. Los umbrales de decisión se fijaron mediante validación cruzada en 5 particiones agrupadas por equipo. El entrenamiento y los umbrales se validaron en bfloat16 en GPU; en float32 las probabilidades difieren ligeramente.

## Capacidades

- Clasificación binaria de coincidencia: determina si una oración de un informe afirma la respuesta contenida en el gold nugget de un tema.
- Razonamiento sobre pares (pregunta, respuesta, oración) mediante puntuación de verosimilitud del token `▁true` frente a `▁false`.
- Juicio por tema mediante adaptadores LoRA (49 adaptadores) y juicio genérico fuera de tema mediante el modelo global.
- Cambio de adaptador en tiempo de inferencia sin recargar pesos (`set_adapter`, `load_adapter`).
- Integración como bundle de clasificador en `autoargue` (`--backend classifier --classifier <folder>`), tanto en modo por-tema como en modo `all-topics`.
- No dispone de capacidades generativas, de tool calling, de agentes, multimedia ni multilingües declaradas.

## Casos de uso

- Evaluación automática de sistemas de generación de informes: aplicar el adaptador del tema correspondiente a cada oración del informe generado y contar coincidencias con el banco de nuggets, empleando los umbrales de `thresholds.json`.
- Puntuación de Autonuggetization intrínseca: con `DIR` como bundle de `autoargue`, cada tema se juzga con su adaptador y su umbral, lo que reproduce las etiquetas publicadas por el TREC 2026 RAGTIME.
- Puntuación de Autonuggetization extrínseca: con `DIR/all-topics` y el umbral 0,8007 del modelo global, cuando el sistema genera nuggets para temas fuera del conjunto evaluado.
- Investigación en evaluación de generación aumentada por recuperación: reutilizar el enfoque monoT5 + LoRA por tema para construir clasificadores de documentos o pasajes en otros conjuntos de juicios humanos.
- Comparación de configuraciones de recuperación: contrastar informes generados con distintos recuperadores aplicando el mismo clasificador y los mismos umbrales para aislar el efecto del recuperador.
- Análisis de concordancia entre evaluadores y modelos: cruzar las coincidencias predichas por adaptador y por modelo global para estudiar el impacto de ajustar los umbrales por tema.
- Auditoría de sistemas propios: como paso intermedio en un pipeline de CI que compruebe que las oraciones de un informe cubren los nuggets esperados antes de publicar una ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 2,2 GB en `safetensors` para el modelo global; la descarga para `autoargue` ronda los 2,9 GB porque `base/` duplica los archivos.
- La model card recomienda inferencia en bfloat16 en GPU para reproducir las etiquetas publicadas; en CPU es factible con float32 pero puede alterar las probabilidades de decisión respecto a los umbrales.
- VRAM orientativa: con un modelo T5-base en bfloat16 cabe holgadamente en GPU de gama de consumo (por ejemplo, una RTX 4090), aunque no se han publicado medidas exactas de VRAM en la información disponible.
- Carga de múltiples adaptadores LoRA en el mismo modelo medía memoria adicional mínima (rango 16, alpha 32), pero no se ha cuantificado.
- Opciones de despliegue: `transformers` + `peft` para carga directa; el repositorio está marcado como compatible con text-generation-inference y endpoints; `autoargue` como empaquetado de clasificador.
- No se han publicado datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trec-ragtime/2026-nugget-matching-judges | no disponible (T5-base + LoRA) | 512 tokens | Clasificación de coincidencia de nuggets | Apache 2.0 | HF |
| castorini/monot5-base-msmarco-10k | no disponible | 512 tokens | Reordenación de pasajes | no disponible | HF |
| Otros clasificadores monoT5 | no disponible | 512 tokens | Relevancia | Apache 2.0 | no disponible |

No se han identificado alternativas equivalentes de nugget-matching en la información disponible; los comparables más cercanos son reordenadores monoT5 genéricos, cuyo rendimiento en esta tarea no está documentado aquí.

## Limitaciones y advertencias

- Información oráculo: los clasificadores se entrenaron con los juicios de evaluadores sobre los temas de test de RAGTIME 2026. No deben usarse para entrenar, ajustar, destilar o seleccionar sistemas de generación de informes, recuperación o nuggetización; hacerlo invalida la evaluación en RAGTIME 2026.
- Los adaptadores por tema solo deben usarse en su tema; para otros temas o bancos de nuggets hay que recurrir al modelo global.
- Los trays de inferencia en float32 producen probabilidades ligeramente distintas a los de bfloat16, en el que se calcularon las etiquetas y los umbrales; pueden aparecer discrepancias en los bordes de decisión.
- Cada tema fue etiquetado por un solo evaluador, lo que introduce sesgo individual no cuantificado.
- No se han publicado evaluaciones de sesgo, robustez multilingüe ni tasas de alucinación; idiomas y cuantizaciones no disponibles.
- La licencia Apache 2.0 se aplica al artefacto, pero la condición de uso como instrumento de evaluación es una advertencia publicada por los autores que conviene respetar en producción y en publicaciones.
- La longitud máxima de 512 tokens recorta el final del par query-documento; oraciones largas o contextos extensos pueden perder información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trec-ragtime/2026-nugget-matching-judges
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco-10k
- Aviso de la búsqueda: los resultados devueltos (espn.com, cbssports.com, ncaa.com sobre fútbol americano universitario 2026) no guardan relación con el modelo y no se incluyen como referencias técnicas.
