# PGRG/Qwen3-8B-FinQA-AttnBase-FFNGr-step150

## Resumen

Qwen3-8B-FinQA-AttnBase-FFNGr-step150 es un modelo de analisis construido por el usuario PGRG mediante el ensamblado de tensores en BF16 copiados de checkpoints publicos, sin entrenamiento adicional como modelo independiente. Su proposito declarado es el estudio de atribucion de modulos: combina las proyecciones de atencion (Q, K, V, O y normas Q/K) del checkpoint original Qwen/Qwen3-8B con las proyecciones FFN (gate, up y down) de un fine-tune denominado PGRG/Qwen3-8B-FinQA-Gr-step150.

El resultado es un modelo de 8.190.735.360 parametros con arquitectura Qwen3-8B (transformer denso), licencia Apache 2.0 y formato safetensors, compatible con transformers y text-generation-inference. Su relevancia es metodologica: permite aislar la contribucion de los bloques de atencion frente a los bloques FFN en un fine-tune concreto, algo util para investigacion mecanicista y analisis de interpretabilidad.

No es un modelo pensado para produccion: se publica como artefacto de investigacion para estudios de atribucion modular, y asi debe tratarse en cualquier evaluacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Qwen/Qwen3-8B: un transformer denso de 8.190.735.360 parametros. No ha sido entrenado de forma independiente; el autor lo describe como un modelo de analisis ensamblado copiando tensores completos en BF16 desde checkpoints publicos. En concreto, las proyecciones de atencion (Q, K, V, O y las normas Q/K) proceden de Qwen/Qwen3-8B en la revision `b968826d9c46dd6066d109eabc6255188de91218`, mientras que las proyecciones FFN (gate, up y down) proceden de PGRG/Qwen3-8B-FinQA-Gr-step150 en la revision `49dbc911821e3878ca258674559ccf9c12214eff`.

El resto de parametros (embeddings, layer norms y LM head), el tokenizador y la configuracion provienen tambien de Qwen/Qwen3-8B en la revision indicada. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO para este artefacto, ya que no fue entrenado como tal. La innovacion tecnica no reside en el calculo sino en el diseno experimental: separar modulos de atencion y FFN de dos checkpoints distintos permite atribuir diferencias de comportamiento a cada bloque.

## Capacidades

- Generacion de texto conversacional, heredada de la arquitectura Qwen3-8B y del fine-tune FinQA en el bloque FFN.
- Razonamiento de tipo FinQA (preguntas sobre informes financieros) en la medida en que el fine-tune Gr-step150 lo haya incorporado; no hay evaluacion publicada de este ensamblado.
- Soporte de tool calling y function calling: no confirmado para este artefacto.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Capacidades especiales: no disponibles; el modelo no incluye vision ni audio.
- Uso principal: analisis de atribucion modular (comparar contribucion de atencion frente a FFN).

## Casos de uso

- Estudio de atribucion de modulos en investigacion de interpretabilidad: el modelo permite comparar el comportamiento de un mismo fine-tune FinQA con atencion base frente a atencion finetuneada, aislando el efecto de las proyecciones FFN.
- Analisis de ablacion controlada: al mantener embeddings, layer norms y LM head del Qwen3-8B original, cualquier diferencia observable respecto al checkpoint base puede atribuirse a los bloques FFN del fine-tune.
- Validacion de metodologias de ensamblaje de checkpoints: sirve como referencia reproducible para investigaciones que mezclan tensores de distintos modelos y quieren medir el impacto.
- Docencia y divulgacion tecnica: util para explicar la separacion funcional entre atencion y FFN en transformers densos con un caso real y verificable.
- Diagnostico de fine-tunes en FinQA: permite analizar si las mejoras del fine-tune Gr-step150 residen en los bloques FFN o en los de atencion.
- Evaluacion comparativa en pipelines de investigacion: puede integrarse en scripts de evaluacion con transformers o text-generation-inference para medir tasas de acierto en preguntas financieras frente al Qwen3-8B base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, alrededor de 16.4 GB de pesos, por lo que se necesitan aproximadamente 18-20 GB de VRAM considerando cache KV y overhead.
- En cuantizacion de 8 bits (si se genera a partir de los safetensors), el requisito baja a unos 9-10 GB; en 4 bits, a unos 5-6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en BF16.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB solo mediante cuantizacion, no publicada de forma oficial.
- Opciones de despliegue: transformers, text-generation-inference (tags del Hub: text-generation-inference, endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se ofrece formato GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Qwen3-8B-FinQA-AttnBase-FFNGr-step150 | 8.190.735.360 | no disponible | Apache 2.0 | Analisis de atribucion modular |
| Qwen/Qwen3-8B | 8.190.735.360 (aprox.) | no disponible en la informacion | Apache 2.0 | Modelo base generalista |
| PGRG/Qwen3-8B-FinQA-Gr-step150 | no disponible en la informacion | no disponible | Apache 2.0 | Fine-tune FinQA de origen de los tensores FFN |

El ensamblado comparte arquitectura, tamano y licencia con Qwen/Qwen3-8B, pero no esta destinado a las mismas tareas de produccion; su comparativa natural es con el checkpoint base y con el fine-tune Gr-step150 en estudios de atribucion.

## Limitaciones y advertencias

- No ha sido entrenado como modelo independiente: el autor indica explicitamente que se ensamblo copiando tensores BF16 y que esta destinado a estudios de atribucion de modulos.
- No es recomendable su uso en produccion ni en aplicaciones donde se espere coherencia de comportamiento; la mezcla de atencion base y FFN de un fine-tune puede producir degradaciones no documentadas.
- Riesgo de alucinacion: heredado de la arquitectura Qwen3-8B y del fine-tune; no hay evaluacion publicada.
- Idiomas y longitud de contexto: no disponibles en la informacion del Hub.
- Sesgos conocidos: no documentados para este artefacto.
- Licencia Apache 2.0, sin restricciones comerciales explicitas, pero el proposito declarado es exclusivamente de investigacion.
- El numero de descargas y likes es 0, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- [Hugging Face: PGRG/Qwen3-8B-FinQA-AttnBase-FFNGr-step150](https://huggingface.co/PGRG/Qwen3-8B-FinQA-AttnBase-FFNGr-step150)
- [Qwen/Qwen3-8B (revision b968826d9c46dd6066d109eabc6255188de91218)](https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218)
- [PGRG/Qwen3-8B-FinQA-Gr-step150 (revision 49dbc911821e3878ca258674559ccf9c12214eff)](https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gr-step150/tree/49dbc911821e3878ca258674559ccf9c12214eff)
