# sunflake/qwen3_5-4b-igcse-qa-v2

## Resumen

`sunflake/qwen3_5-4b-igcse-qa-v2` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen3.5-4B`, publicado por el usuario sunflake en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text orientado a la generacion de respuestas conversacionales en ingles, entrenado sobre el dataset `phinniaspp/igcse-past-papers`, lo que sugiere una especializacion en preguntas y respuestas del examen IGCSE (International General Certificate of Secondary Education).

El modelo cuenta con aproximadamente 4.660 millones de parametros (4.659.865.088 segun los metadatos del Hub), se distribuye en formato safetensors con un tamano de repositorio de 9,3 GB y se publica bajo licencia Apache 2.0. Su relevancia radica en ser un ejemplo de ajuste fino economico y accesible (realizado con Unsloth y TRL) de un modelo multimodal de ~4B de parametros, util para tareas educativas y de evaluacion automatica de examenes.

No obstante, la model card es extremadamente escasa: no documenta hiperparametros de entrenamiento, longitud de contexto, datos de benchmarks, ni detalles sobre el proceso de ajuste, por lo que muchas especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `unsloth/Qwen3.5-4B`, un transformer multimodal de la familia Qwen3.5 con capacidad de procesar texto e imagenes (pipeline `image-text-to-text`). No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismos de vision o si emplea tecnicas como atencion lineal o decodificacion especulativa, ya que la model card no lo documenta.

El ajuste fino se realizo con Unsloth (que segun el autor acelera el entrenamiento 2x) y la libreria TRL de Hugging Face. El dataset de entrenamiento es `phinniaspp/igcse-past-papers`, un conjunto de examenes pasados de IGCSE. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, la metodologia (SFT, DPO, RLHF) ni los hiperparametros empleados. No hay informacion sobre innovaciones tecnicas adicionales introducidas en este ajuste.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas imagen-texto (pipeline multimodal image-text-to-text), lo que permite responder preguntas sobre imagenes o documentos escaneados.
- Especializacion probable en preguntas y respuestas de examenes IGCSE (ciencias, matematicas, humanidades, segun el dataset).
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`) y text-generation-inference.
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Evaluacion automatica de examenes IGCSE: el modelo puede recibir la imagen de una pregunta de examen (o su transcripcion) y generar una respuesta candidata en ingles, util para construir sistemas de correccion asistida o generacion de solucionarios.
- Tutoria educativa conversacional: dado su tag `conversational`, puede gestionar dialogos multi-turno en ingles para resolver dudas de asignaturas de secundaria, aprovechando su capacidad multimodal para interpretar diagramas o figuras.
- Generacion de bancos de preguntas: a partir de examenes pasados, el modelo puede reformular o ampliar preguntas y respuestas, apoyando la creacion de material de estudio.
- Procesamiento de documentos escaneados con preguntas: al aceptar entrada imagen-texto, puede extraer y responder preguntas contenidas en capturas o fotografias de examenes, integrandose en pipelines de digitalizacion educativa.
- Asistente de estudio para estudiantes internacionales: interfaz conversacional en ingles que combina texto e imagenes para explicar conceptos y verificar respuestas.
- Prototipado rapido de aplicaciones QA educativas: al ser un modelo de ~4,66B con licencia Apache 2.0, es adecuado para desplegar en entornos de investigacion o pruebas de concepto con recursos moderados.
- Clasificacion y respuesta a preguntas cortas en ingles: puede emplearse en tareas de question answering de dominio especifico (educacion secundaria) con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16/bf16 (~9,3 GB de repositorio), se requieren aproximadamente 10-12 GB de VRAM para cargar el modelo completo, mas overhead de contexto y activaciones. En cuantizacion de 8 bits, alrededor de 5-6 GB; en 4 bits, aproximadamente 3-4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX A6000 para inferencia en precision completa y mayor throughput; RTX 4090 (24 GB) permite cargar el modelo en bf16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12GB, RTX 4070, RTX 4090) y en tarjetas de 8 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), Hugging Face Inference Endpoints (`endpoints_compatible`). No se ha publicado version GGUF, por lo que llama.cpp/Ollama requeririan conversion manual. vLLM es compatible con arquitecturas transformer estandar, aunque no esta verificado para esta variante multimodal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunflake/qwen3_5-4b-igcse-qa-v2 | ~4,66B | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face (42 descargas) |
| unsloth/Qwen3.5-4B (base) | ~4B | no disponible | Si | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.5-4B (modelo original) | ~4B | no disponible | Si | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su version original, ya que no se dispone de datos de rendimiento del ajuste fino ni de modelos comparables de la misma especializacion (QA de IGCSE). No disponible informacion adicional para comparar benchmarks, contexto o throughput.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre examenes IGCSE en ingles, puede reflejar sesgos curriculares y culturales del sistema educativo britanico/internacional.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la ausencia de benchmarks y de evaluacion de fidelidad impide cuantificarlo.
- Limitaciones de contexto o idioma: solo se declara ingles (`en`); la longitud de contexto no esta documentada, lo que dificulta planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero el dataset de entrenamiento (`phinniaspp/igcse-past-papers`) puede tener derechos de terceros sobre los examenes originales; conviene revisar su licencia antes de uso comercial.
- Caveats para produccion: model card minima sin evaluacion, sin hiperparametros y sin datos de robustez; el numero de descargas (42) y likes (0) indica un modelo poco validado por la comunidad. No hay versiones cuantizadas oficiales (GGUF/GPTQ/AWQ) publicadas por el autor, lo que anade trabajo de conversion para despliegues optimizados.
- Al ser un ajuste fino de un modelo multimodal, el comportamiento en tareas fuera del dominio IGCSE puede degradarse respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunflake/qwen3_5-4b-igcse-qa-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/phinniaspp/igcse-past-papers
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
