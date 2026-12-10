# North-ML1/starlight-mini

## Resumen

Starlight Mini es un modelo de generacion de texto y codigo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) publicado por North-ML1 bajo licencia Apache 2.0. Se presenta como un fine-tune orientado a tareas de ingenieria de software, con la afirmacion por parte del autor de alcanzar un 60-65% en SWE-Bench. El modelo deriva de `arthu1/astrocoder-star-merge`, un merge de modelos de la familia Qwen2, y esta empaquetado en formato safetensors para su uso con la libreria transformers.

El modelo se distribuye unicamente en ingles y esta etiquetado como `text-generation` y `conversational`. Su propuesta de valor declarada es ofrecer capacidades de asistencia a la programacion en un tamano de 8B que pueda ejecutarse en dispositivos locales, comparandose explicitamente con Claude Haiku 3.5 (que el autor cifra en 100B) reconociendo un rendimiento inferior. La model card es escueta y no incluye detalles sobre datos de entrenamiento, proceso de alineacion ni resultados de evaluacion reproducibles.

La relevancia del modelo es limitada y debe interpretarse con cautela: cuenta con 14 descargas y 0 likes en el momento de la consulta, y las afirmaciones de rendimiento no estan respaldadas por datos publicados en la informacion disponible. Se trata, por tanto, de un modelo pequeno y de nicho, adecuado para experimentacion local pero sin validacion externa conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 7.615.616.512 (aprox. 7,6B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (la model card menciona MIT de forma contradictoria; prevalece la metadato del repo: apache-2.0) |
| Formato de pesos | safetensors |
| Modelo base | arthu1/astrocoder-star-merge |
| Tamano del repo | 15,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible indica que Starlight Mini es un transformer decoder-only de la familia Qwen2, derivado mediante fine-tune del merge `arthu1/astrocoder-star-merge`. El tag `qwen2` en Hugging Face confirma la base arquitectonica, que en Qwen2 emplea atencion con RoPE, normalizacion RMSNorm y activacion SwiGLU, aunque no se detallan las modificaciones especificas introducidas por el autor.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT supervisado. La model card unicamente menciona que el modelo fue "fine-tuned from other models" para tareas de codigo, sin especificar hiperparametros, hardware ni metodologia. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Toda la informacion sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y asistencia de codigo, con orientacion declarada a tareas de ingenieria de software (SWE-Bench).
- Razonamiento multi-turno basico segun el tag `conversational`.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no documentado; la referencia a SWE-Bench sugiere cierta capacidad para tareas de reparacion de codigo, pero sin datos verificables.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistencia de programacion en local: el modelo, con 7,6B de parametros, puede ejecutarse en una GPU de consumo y emplearse como autocompletado o generador de funciones en editores como VS Code mediante extensiones compatibles con servidores OpenAI.
- Reparacion de bugs en repositorios pequenos: dado su enfoque declarado hacia SWE-Bench, podria integrarse en flujos de resolucion de issues acotadas, siempre con revision humana y sin garantias de rendimiento verificadas.
- Generacion de tests unitarios: puede producir casos de prueba a partir de fragmentos de codigo, util en pipelines de CI para aumentar cobertura en proyectos con tests escasos.
- Prototipado rapido de scripts: para desarrolladores que trabajan en local sin acceso a APIs en la nube, permite generar scripts de automatizacion y utilidades en Python o JavaScript.
- Chatbot tecnico de documentacion: con contexto conversacional, puede responder preguntas sobre una base de codigo o API concreta si se le proporciona el contexto necesario en el prompt.
- Educacion y aprendizaje de programacion: puede explicar fragmentos de codigo y proponer ejercicios, aunque su limitacion al ingles restringe su uso en entornos hispanohablantes sin traduccion intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma un 60-65% en SWE-Bench, pero no se aportan detalles sobre la variante del benchmark (SWE-Bench, SWE-Bench Lite, SWE-Bench Verified), el harness de evaluacion ni la fecha de la medicion, por lo que la cifra no es verificable ni comparable.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB (7,6B parametros x 2 bytes + overhead de activaciones y KV cache).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 5-6 GB (requiere conversion a GGUF/AWQ/GPTQ, no incluida en el repo).
- GPU recomendadas: A100 40GB, H100, L40S para produccion en FP16; RTX 4090 (24 GB) para FP16 en local; RTX 3090/4080 (16-24 GB) para FP16 o 8 bits; RTX 3060 12 GB o superiores para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo del repo), vLLM y TGI previa conversion o carga directa en safetensors; llama.cpp y Ollama requeririan conversion a GGUF no disponible en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Starlight Mini | 7,6B | no disponible | Codigo / conversacion | Apache 2.0 | Hugging Face (14 descargas) |
| Qwen2.5-Coder-7B | 7,6B | 32K (128K en variantes) | Codigo | Apache 2.0 | Hugging Face, ampliamente adoptado |
| CodeLlama-7B | 6,7B | 16K | Codigo | Llama 2 Community | Hugging Face, ampliamente adoptado |
| DeepSeek-Coder-6.7B | 6,7B | 16K | Codigo | DeepSeek License | Hugging Face, ampliamente adoptado |

La comparacion se basa en la categoria (modelos de codigo de aproximadamente 7B), no en resultados medidos de Starlight Mini, que no estan disponibles. Los tres alternativos cuentan con evaluaciones publicas y comunidades activas, mientras que Starlight Mini carece de validacion externa.

## Limitaciones y advertencias

- Las cifras de rendimiento declaradas (60-65% en SWE-Bench) no son verificables ni estan documentadas metodologicamente.
- Contradiccion de licencia: la model card indica MIT mientras que los metadatos del repo indican Apache 2.0; conviene confirmar con el autor antes de uso comercial.
- Modelo unicamente en ingles; sin soporte documentado para castellano.
- Longitud de contexto no especificada, lo que impide planificar su uso en tareas con contexto largo.
- Riesgo de alucinacion en generacion de codigo: no hay datos sobre tasas de error ni pruebas de robustez.
- Sesgos conocidos: no documentados, pero al derivar de modelos base de codigo y entrenarse sin informacion sobre alineacion, pueden persistir sesgos de los datos originales.
- Comunidad practicamente inexistente (14 descargas, 0 likes), sin issues ni discusiones que permitan evaluar su comportamiento en produccion.
- No se ofrecen variantes cuantizadas oficiales, lo que complica el despliegue en hardware limitado.
- La model card incluye contenido no tecnico (referencias religiosas) que no aporta informacion util para evaluacion; no debe tomarse como aval tecnico.

## Enlaces

- Hugging Face: https://huggingface.co/North-ML1/starlight-mini
- Modelo base: https://huggingface.co/arthu1/astrocoder-star-merge
- Perfil del autor: https://huggingface.co/North-ML1
