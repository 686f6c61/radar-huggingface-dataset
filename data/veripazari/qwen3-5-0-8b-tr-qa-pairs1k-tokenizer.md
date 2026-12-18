# veripazari/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer

## Resumen

`veripazari/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer` es un tokenizer para el modelo base `Qwen/Qwen3.5-0.8B`, ampliado con 1000 tokens adicionales obtenidos mediante mineria de candidatos sobre un corpus turco de pares pregunta-respuesta (pairs+words) y fusionados con la estrategia `merge_append`. Lo publica el usuario `veripazari` como archivo de un trabajo original de `canbingol`, con la documentacion original preservada. No es un modelo de pesos: es un artefacto de tokenizacion (repo de 0.0 GB, sin pipeline asignado) pensado para usarse junto al modelo base en tareas de ajuste fino supervisado (SFT) o FVT sobre turco.

Su relevancia es practica y acotada: la tokenizacion de turco en tokenizers originalmente orientados a ingles y chino consume muchos mas tokens por caracter, y este tokenizer reduce el consumo en el corpus QA turco de 311.9 a 260.6 tokens por cada 1000 (una mejora del 16.47 %) sin degradar el rendimiento en ingles (`wiki_en` se mantiene en 159.6 tokens/1k, 0.00 % de regresion). El modelo base asociado, Qwen3.5-0.8B, es un transformer de 0.8B parametros de la familia Qwen; el tokenizer hereda su licencia Apache 2.0 y declara soporte para turco (tr) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (tokenizer); modelo base: transformer Qwen3.5-0.8B |
| Parametros totales | No aplica al tokenizer; 0.8B en el modelo base |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al tokenizer; depende del modelo base |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto de tokenizer (ficheros de tokenizer de Hugging Face); no contiene pesos safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es un tokenizer derivado del de `Qwen/Qwen3.5-0.8B` al que se han anadido 1000 tokens nuevos. La seleccion de candidatos se realizo con mineria sobre un corpus turco de pares pregunta-respuesta usando la fuente `both` (pairs + words), con los parametros `min_gain=2` y `max_en_regression=0`, es decir, exigiendo una ganancia minima de 2 tokens por candidato y cero regresion en el corpus de control en ingles. La insercion de los nuevos tokens se hizo con `merge_append`.

El bucle de optimizacion reporta una reduccion del 16.47 % en tokens por cada 1000 en el corpus `qa` (311.9 a 260.6) y una variacion nula en `wiki_en` (159.6 a 159.6). El tokenizer resultante presenta aproximadamente 51 tokens muertos de cada 1000, un dato relevante para estimar el aprovechamiento real del vocabulario ampliado. No se documenta el tamano total del vocabulario resultante ni detalles sobre el proceso de entrenamiento del modelo base Qwen3.5-0.8B en la informacion disponible.

## Capacidades

- Tokenizacion optimizada para turco en dominios de preguntas y respuestas, con una reduccion medida del 16.47 % en tokens consumidos sobre el corpus QA turco.
- Preservacion del comportamiento en ingles: sin regresion en `wiki_en` segun las metricas del autor.
- Integracion directa con la libreria `transformers` mediante `AutoTokenizer` y `trust_remote_code=True`.
- Uso previsto como tokenizer de partida para FVT/SFT sobre el modelo base `Qwen/Qwen3.5-0.8B`, requiriendo redimensionado de embeddings (`resize`) y warmup para enlazar los nuevos IDs.
- No es un modelo generativo por si mismo: no realiza generacion de texto, razonamiento, codigo, tool calling ni agentes. Todas esas capacidades dependen del modelo base al que se acople.
- No dispone de modo thinking, vision ni audio en el artefacto.

## Casos de uso

- Ajuste fino supervisado (SFT) de Qwen3.5-0.8B en turco: el tokenizer reduce el numero de tokens por ejemplo de entrenamiento en un 16.47 % en el corpus QA, lo que permite secuencias mas largas dentro de la misma ventana de contexto y menor coste computacional por paso.
- Sistemas de preguntas y respuestas en turco para atencion al cliente: al reducir la longitud en tokens de las consultas y respuestas, se abaratan los costes de inferencia y se mejora la eficiencia en conversaciones multi-turno con el modelo base.
- Investigacion en eficiencia de tokenizers: el artefacto sirve como caso reproducible de mineria de candidatos (`pairs+words`, `min_gain=2`, `max_en_regression=0`) y de la estrategia `merge_append` para evaluar tecnicas de extension de vocabulario.
- Evaluacion comparativa de tokenizers para lenguas de morfologia rica: permite medir el impacto de anadir 1000 tokens en turco frente al tokenizer original de Qwen3.5-0.8B usando las metricas de tokens por 1000 sobre `qa` y `wiki_en`.
- Pipelines bilingues turco-ingles: al no degradar `wiki_en`, el tokenizer es adecuado para modelos que deben atender ambos idiomas sin penalizar el rendimiento en ingles.
- Reproducibilidad y auditoria de artefactos de la comunidad: al conservar la documentacion original y la referencia a `canbingol`, facilita la trazabilidad en proyectos que auditan tokenizers derivados antes de desplegarlos en produccion.

## Benchmarks y rendimiento

| Corpus | Base tok/1k | Best tok/1k | Cambio |
|---|---|---|---|
| qa | 311.9 | 260.6 | -16.47 % |
| wiki_en | 159.6 | 159.6 | 0.00 % |

Metricas adicionales reportadas por el autor: aproximadamente 51 tokens muertos de cada 1000 en la version optimizada; fuente `both` (pairs + words), `min_gain=2`, `max_en_regression=0`.

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un artefacto de tokenizer y no de un modelo de pesos.

## Requisitos de hardware

- El tokenizer en si no requiere GPU: es un artefacto de ficheros de texto y JSON que se carga en CPU con la libreria `transformers`.
- Los requisitos de VRAM corresponden al modelo base `Qwen/Qwen3.5-0.8B`, no al tokenizer. Con 0.8B parametros, la inferencia en FP16 se situa en torno a 1.6 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 4 bits el peso baja aproximadamente a 0.4-0.5 GB.
- GPU recomendadas para el modelo base: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en cuantizacion; en FP16 basta una RTX 3060 o superior. Para despliegue en servidor, A100, H100 o L4 son opciones validas aunque sobredimensionadas para 0.8B.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM en cuantizacion, y en GPUs integradas o CPU para inferencia de baja latencia.
- Opciones de despliegue del modelo base: vLLM, llama.cpp, Ollama, TGI y `transformers`. El tokenizer se carga con `AutoTokenizer.from_pretrained(..., trust_remote_code=True)`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer | Tokenizer derivado | No aplica (base 0.8B) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| canbingol/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer | Tokenizer original | No aplica (base 0.8B) | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (tokenizer original) | Tokenizer base | No aplica (base 0.8B) | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al tokenizer original de Qwen3.5-0.8B y a la publicacion original de `canbingol`, que son los unicos artefactos directamente comparables en la informacion disponible. No se dispone de datos sobre otros tokenizers turcos de la misma familia para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El autor no documenta sesgos del tokenizer ni del corpus de mineria.
- Riesgo de alucinacion: no aplica al tokenizer; depende del modelo base al que se acople.
- Limitaciones de contexto o idioma: el tokenizer esta optimizado para turco sobre un corpus concreto de pares QA y palabras; su ganancia fuera de ese dominio no esta documentada. El rendimiento en ingles se mantiene segun las metricas, pero no se reportan otros idiomas.
- Aproximadamente 51 de cada 1000 tokens del vocabulario ampliado son tokens muertos, lo que reduce el aprovechamiento efectivo de la extension.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia. Al ser un artefacto derivado de Qwen3.5-0.8B, conviene verificar que se cumplen las condiciones de la licencia del modelo base.
- Para usar el tokenizer con el modelo base es obligatorio redimensionar los embeddings y realizar un warmup de los nuevos IDs; sin ese paso, los tokens anadidos no tienen representacion aprendida y degradan la generacion.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0.0 GB: conviene verificar que los ficheros del tokenizer estan efectivamente subidos antes de integrarlo en un pipeline.
- El artefacto no incluye pesos: no puede desplegarse por si solo ni sustituye al modelo base.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/veripazari/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer
- Tokenizer original de canbingol: https://huggingface.co/canbingol/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Plataforma VeriPazari: https://veripazari.com.tr
