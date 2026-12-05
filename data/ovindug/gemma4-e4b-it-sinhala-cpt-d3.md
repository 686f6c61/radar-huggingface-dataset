# ovinduG/gemma4-e4b-it-sinhala-cpt-d3

## Resumen

`gemma4-e4b-it-sinhala-cpt-d3` es un adaptador LoRA de continued pre-training (CPT) sobre el checkpoint instruct `unsloth/gemma-4-E4B-it`, desarrollado por el usuario ovinduG. El objetivo es reforzar la competencia en cingalés (sinhala) de un modelo Gemma 4 de tamano E4B mediante un corpus bilingue cingalés-inglés de aproximadamente 42,7 millones de tokens, sin aplicar supervisión posterior (no hay SFT). Es un artefacto de investigacion, no un modelo de produccion.

El adaptador forma parte de un estudio controlado de dos brazos ("Arm A" y "Arm B") que compara si un backbone base o uno ajustado por instrucciones es mejor punto de partida para CPT en lenguas de bajos recursos. Este repositorio corresponde al Arm B (backbone instruct). La contribucion principal es empirica: el autor documenta que la capacidad de seguir instrucciones sobrevivio al CPT sobre texto crudo, en contraste con lo reportado por Sainz et al. (EMNLP 2025) para euskera, y atribuye la diferencia a la mezcla del corpus (53% ingles), al uso de LoRA r=16, a una sola epoca y al volumen reducido de tokens.

El adaptador pesa 2.856 MB porque incluye `embed_tokens` y `lm_head` entrenables (vocabulario de 262.144 tokens por 2.048 de dimension oculta). Las torres de vision y audio se eliminaron en carga, no se congelaron: se retiraron 478.087.456 parametros, de modo que el resultado es un adaptador exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B), adaptador LoRA (PEFT) |
| Parametros totales | no disponible (backbone Gemma 4 E4B; adaptador de 2.856 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con seq 2048 y packing) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | cingales (si), ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-4-E4B-it`, un transformer decoder-only de la familia Gemma 4. El entrenamiento se realizo con LoRA en bf16 (no QLoRA) usando Unsloth, con rango r=16, alpha=16, y modulos entrenables q/k/v/o, gate/up/down, ademas de `embed_tokens` y `lm_head`. La tasa de aprendizaje fue de 5e-05 para el cuerpo y 5e-06 para los embeddings, con schedule coseno hasta 0, warmup del 5%, optimizador adamw_8bit y weight decay de 0,01. El batch efectivo fue de 16 con secuencia de 2048 y packing activado, durante 1 epoca (semilla 42), en una unica GPU A40 con torch 2.13.0+cu132. Se completaron aproximadamente 1.303 pasos sobre unos 42,7 millones de tokens.

El corpus "D3" es bilingue 1:1 cingales-ingles, con aproximadamente el 53% de contenido en ingles. Los fragmentos se terminan con `<eos>` (id 1), tomado del tokenizer del checkpoint base y no del instruct, porque el `eos_token` del instruct es `<turn|>` (id 106) y usarlo habria ensenado al modelo que un parrafo de prosa cierra un turno del asistente. Las torres de vision y audio se eliminaron al cargar (478.087.456 parametros retirados). Resultados de entrenamiento: perdida de entrenamiento 2,2246 (perplejidad 9,25) y perdida en held-out con perplejidad 9,09; la curva de held-out se aplanó al final (deltas de -0,030 y luego -0,002), lo que indica que una epoca basto para este corpus y que no hubo sobreajuste.

## Capacidades

- Generacion de texto y continuacion de documentos en cingales e ingles.
- Seguimiento de instrucciones conservado tras el CPT: con la plantilla de chat aplicada, el modelo formula preguntas de aclaracion y emite Markdown en ambos idiomas.
- Continuacion de texto crudo cuando se le consulta sin plantilla de chat (comportamiento esperado del CPT).
- Capacidad bilingue cingales-ingles reforzada por el corpus D3.
- Capacidades de vision y audio eliminadas del adaptador (torres retiradas en carga).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- No se ha aplicado SFT, por lo que la precision factual y la fluidez en cingales son limitadas.

## Casos de uso

- Investigacion sobre CPT en lenguas de bajos recursos: sirve como Arm B de un estudio controlado para comparar backbones base frente a instruct en adaptacion de dominio linguistico, con receta y semilla documentadas.
- Generacion y continuacion de texto en cingales: util para tareas de completado de documentos y corpus cuando se invoca sin plantilla de chat, aprovechando el entrenamiento sobre prosa cingalesa.
- Prototipos de asistentes bilingues cingales-ingles: con la plantilla de chat de Gemma 4 (marcadores `<|turn>` y `<turn|>`) el modelo mantiene el formato de turnos y responde en ambos idiomas, adecuado para pruebas de concepto.
- Experimentos de evaluacion de retencion de instrucciones: permite reproducir el hallazgo de que el CPT sobre texto crudo no destruye el seguimiento de instrucciones cuando el corpus es mayoritariamente ingles y el ajuste es LoRA de bajo rango.
- Estudios de tokenizacion y separadores de documento: el repositorio documenta el uso de `<eos>` frente a `<turn|>` como terminador de fragmento, lo que lo convierte en referencia para disenos de corpus en modelos con vocabularios grandes.
- Base para SFT posterior en cingales: al conservar el seguimiento de instrucciones, puede servir como punto de partida para un ajuste supervisado especifico de tarea en ese idioma.
- Analisis de artefactos de corpus: la documentacion de defectos (saltos de linea en el 61% de las filas, 16% de conjuntos yansaya sin zero-width joiner) permite estudiar su impacto en la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento | 2,2246 (perplejidad 9,25) |
| Perdida en held-out | perplejidad 9,09 |
| Pasos | ~1.303 (1 epoca) |
| Tokens vistos | ~42,7M |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 2.856 MB y requiere cargar el backbone Gemma 4 E4B en bf16, lo que condiciona el consumo real.
- GPU recomendadas: el entrenamiento se realizo en 1x A40; para inferencia se requiere una GPU con memoria suficiente para el backbone completo en bf16.
- Cabe en GPU de consumo: no disponible (depende del backbone y de la cuantizacion aplicada, no documentada).
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`) segun el ejemplo de la model card; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-e4b-it-sinhala-cpt-d3 (este) | backbone E4B + adaptador LoRA | no disponible | perplejidad held-out 9,09; sin benchmarks | gemma | Hugging Face (22 descargas) |
| unsloth/gemma-4-E4B-it (base) | E4B | no disponible | no disponible | gemma | Hugging Face |
| unsloth/gemma-4-E4B (Arm A, backbone base) | E4B | no disponible | perdida CPT no comparable entre brazos | gemma | Hugging Face |

La comparacion con alternativas de la misma categoria (adaptadores CPT para lenguas de bajos recursos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha aplicado SFT: la precision factual es baja y la fluidez en cingales es irregular.
- Los hiperparametros se heredaron del Arm A por comparabilidad, no se ajustaron.
- Artefactos del corpus: aproximadamente el 61% de las filas contienen saltos de linea, incluidos cortes duros a mitad de frase, y alrededor del 16% de los conjuntos yansaya carecen de su zero-width joiner.
- El texto institucional de UCSC representa solo el 0,2% del corpus, por lo que el modelo ensena el idioma, no el dominio.
- La perdida CPT entre brazos no es comparable, ya que parten de checkpoints distintos.
- Es un artefacto de investigacion; no se recomienda su uso en produccion sin validacion adicional.
- La licencia "gemma" impone las restricciones de uso de la familia Gemma; deben revisarse antes de cualquier uso comercial.
- Es necesario usar la plantilla de chat de Gemma 4 (marcadores `<|turn>` y `<turn|>`, roles system/user/model) y detener la generacion en `<turn|>`, no en `eos_token`; los marcadores `<start_of_turn>` de Gemma 2/3 no existen en este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ovinduG/gemma4-e4b-it-sinhala-cpt-d3
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Referencia citada: Sainz et al., *Instructing LLMs for Low-Resource Languages: A Systematic Study for Basque* (EMNLP 2025) — enlace no disponible en la informacion proporcionada.
- Repositorio de entrenamiento (`training/`): incluido en el repositorio de Hugging Face del modelo.
