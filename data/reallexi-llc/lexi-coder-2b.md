# Reallexi-llc/lexi-coder-2b

## Resumen

Lexi Coder 2B (identificador `Reallexi-llc/lexi-coder-2b`) es un modelo de lenguaje de generacion de texto de 1,64B de parametros publicado por Reallexi LLC, entrenado mediante un ajuste fino con LoRA sobre el checkpoint base `Reallexi-llc/lexi-1.6b`. Su proposito declarado es el de un modelo especializado en tareas de codigo y razonamiento estructurado, a juzgar por los ejemplos de la model card, que giran en torno a contratos de JavaScript, caches asincronas, invalidacion de selectores y tests de visibilidad frustum/AABB.

El modelo se ha generado de forma automatizada con la plataforma Reallexi AI Model Builder (job de entrenamiento numero 93), con el adaptador LoRA fusionado en los pesos base, de modo que no requiere PEFT en tiempo de ejecucion. La arquitectura es Qwen2 (tag `qwen2` en el repositorio), con una longitud de contexto de entrenamiento de 2.048 tokens y pesos en formato safetensors. El repositorio ocupa 3,3 GB.

Es relevante como ejemplo de modelo pequeno (1,64B) ajustado de forma local y reproducible, pero debe tratarse con cautela: no hay datos publicados de benchmarks independientes, la evaluacion reportada se ha medido sobre filas del propio conjunto de entrenamiento y la licencia hereda los terminos del modelo base y del dataset de entrenamiento, sin que se detallen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, tag `qwen2`) |
| Parametros totales | 1.641.979.392 (1,64B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | FP16/BF16, 8-bit (Q8_0), 4-bit (Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | other: hereda terminos del modelo base y del dataset de entrenamiento (`inherits-base-model-and-dataset-terms`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2 (transformer decoder-only con atencion causal estandar). El ajuste se realizo con estrategia LoRA, adaptador generado automaticamente ("Auto LoRA") con rango 16 y alpha 32, sobre el checkpoint `Reallexi-llc/lexi-1.6b` (tambien referido en la model card como "Lexi 1.637B, local Model Surgery checkpoint"). El adaptador se ha fusionado en los pesos base, por lo que la inferencia es directa con `AutoModelForCausalLM`.

En cuanto a los datos, la model card indica 33.600 muestras aprendidas hasta la fase 14 de 126, con 4.908 pasos de entrenamiento y 2 epocas. No se especifica el numero total de tokens procesados ni la composicion del dataset (solo se referencia una ruta local de ficheros de entrenamiento). No se menciona RLHF, DPO ni decodificacion especulativa. La evaluacion reportada (loss 0,1234 y perplexity 1,1313) se ha medido sobre datos de evaluacion extraidos de las propias filas de entrenamiento, por lo que no constituye una medida de generalizacion.

## Capacidades

- Generacion de texto y completado de codigo, con ejemplos centrados en JavaScript y contratos de funciones.
- Razonamiento estructurado sobre especificaciones: los ejemplos de la model card muestran tareas de diseno de caches asincronas, invalidacion de selectores y tests geometricos frustum/AABB.
- Generacion de salidas en JSON a partir de fixtures de entrada (se observa en los ejemplos de la model card).
- Conversacional (tag `conversational`), aunque no se documenta un formato de chat concreto.
- Compatible con endpoints y text-generation-inference segun los tags del repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta modo thinking ni etiquetas think.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Capacidades multilingues: no disponibles; no se especifican idiomas.

## Casos de uso

- Asistente de codigo en local para desarrolladores: el modelo cabe en 861 MB en cuantizacion Q4_K_M, lo que permite ejecutarlo en un portatil sin GPU dedicada para autocompletado y generacion de funciones cortas en JavaScript.
- Generacion de tests y fixtures a partir de contratos de funciones: los ejemplos de la model card muestran que el modelo trabaja con especificaciones tipo contrato y produce entradas de prueba en JSON, lo que encaja en pipelines de generacion de casos de prueba.
- Prototipado de utilidades de bajo nivel (caches, invalidacion de selectores, tests geometricos): el ajuste parece orientado a este tipo de tareas, por lo que es adecuado para generar borradores que luego se revisan manualmente.
- Educacion y aprendizaje de programacion: con 2.048 tokens de contexto puede explicar fragmentos de codigo y proponer alternativas en un entorno de aula o de estudio individual.
- Evaluacion comparativa de tecnicas de fine-tuning: al ser un modelo pequeno con adaptador LoRA fusionado y metricas reportadas, sirve como caso practico para estudiar el efecto de un ajuste LoRA sobre un checkpoint base.
- Despliegue en entornos con recursos muy limitados (edge, contenedores pequenos): con 861 MB en Q4_K_M y contexto de 2.048 tokens, puede ejecutarse en CPU mediante llama.cpp u Ollama para tareas de generacion de codigo acotadas.
- Filtrado o clasificacion de fragmentos de codigo: aunque no esta documentado como tarea especifica, su tamano permite usarlo en pipelines de preprocesado donde se requiera un modelo ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la evaluacion interna sobre datos de entrenamiento:

| Metrica | Valor | Nota |
|---|---|---|
| Loss | 0,1234 | Medido sobre datos de evaluacion derivados del propio conjunto de entrenamiento |
| Perplexity | 1,1313 | Medido sobre datos de evaluacion derivados del propio conjunto de entrenamiento |

El autor indica explicitamente que se necesitan tests independientes con datos reservados para medir la generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto ni runtime):
  - FP16/BF16: aproximadamente 3,06 GB.
  - 8-bit (Q8_0): aproximadamente 1,53 GB.
  - 4-bit (Q4_K_M): aproximadamente 861 MB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer con al menos 4 GB de VRAM puede alojar la version en FP16; con 2 GB basta para Q8_0 y con 1 GB para Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y tambien en GPUs integradas con memoria compartida para cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI en la model card, aunque el formato safetensors y el tamano permiten conversiones habituales a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano similar de la familia Qwen2 y modelos pequenos de codigo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lexi Coder 2B (`Reallexi-llc/lexi-coder-2b`) | 1,64B | 2.048 tokens | other (hereda base y dataset) | Hugging Face, 0 descargas | Fine-tune LoRA fusionado sobre `lexi-1.6b`; sin benchmarks independientes |
| Qwen2-1.5B | 1,54B | 32.768 tokens | Apache 2.0 (segun la familia Qwen2) | Ampliamente disponible | Modelo base de referencia de la misma arquitectura; contexto mucho mayor |
| Qwen2.5-Coder-1.5B | 1,54B | 32.768 tokens | Apache 2.0 (segun la familia Qwen2.5) | Ampliamente disponible | Especializado en codigo, con benchmarks publicados |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 tokens | Licencia propia de DeepSeek | Ampliamente disponible | Especializado en codigo, con benchmarks publicados |

Los datos de contexto y licencia de los modelos comparables provienen de conocimiento general de sus familias y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sin benchmarks independientes: la unica evaluacion publicada (loss 0,1234, perplexity 1,1313) se ha medido sobre filas del propio conjunto de entrenamiento, por lo que no mide generalizacion.
- Riesgo de alucinacion: al ser un fine-tune sobre un modelo de 1,64B con contexto de 2.048 tokens, es esperable que genere codigo o explicaciones plausibles pero incorrectas en tareas fuera de la distribucion de entrenamiento.
- Contexto muy limitado (2.048 tokens): no es adecuado para tareas que requieran ventanas largas, como analisis de repositorios completos o conversaciones extensas.
- Idiomas no especificados: no se documenta que idiomas soporta; no debe asumirse un buen rendimiento multilingue.
- Sesgos conocidos: no disponibles; no se ha publicado ninguna evaluacion de sesgos.
- Licencia restrictiva y poco clara: la licencia es `other` y hereda los terminos del modelo base y del dataset de entrenamiento, que no se detallan. Antes de cualquier uso comercial o redistribucion deben revisarse ambos terminos.
- Estado del entrenamiento: la model card indica que se han aprendido 33.600 muestras "hasta la fase 14 de 126", lo que sugiere que el entrenamiento podria no haber finalizado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion: el repositorio esta fechado en 2026-12-29, dato que debe tenerse en cuenta al evaluar su vigencia.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de pesos y la VRAM indicados provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Reallexi-llc/lexi-coder-2b
- Plataforma del autor: https://llm.reallexi.io
- Modelo base: `Reallexi-llc/lexi-1.6b` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Ficheros de la model card: `SAMPLES.md`, `samples.json`, `training_curve.png`, `test-and-compare.html`, `compare_models.py` (alojados en el propio repositorio de Hugging Face)
