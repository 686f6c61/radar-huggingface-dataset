# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un checkpoint de la familia Qwen3.5 de 4B de parametros, afinado por el usuario reaperdoesntknow sobre la variante publicada por Unsloth (unsloth/Qwen3.5-4B) y distribuido en formato Safetensors para Transformers. Segun la configuracion registrada, el modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, con configuracion tanto de texto como de vision, lo que lo situa como un modelo multimodal de tipo image-text-to-text.

El problema que aborda es disponer de una variante local y ligera (4.659.865.088 parametros) orientada a asistencia de codigo, con licencia Apache-2.0 y compatible con el ecosistema transformers/TRL. Su relevancia actual radica en que permite ejecutar un modelo multimodal de ~4,6B en hardware modesto, si bien el propio autor advierte que el nombre del repositorio no constituye evidencia de mejoras de rendimiento en codigo, ya que no se publican dataset, receta de entrenamiento ni benchmarks.

Las cifras clave disponibles son: ~4,66B de parametros totales, licencia Apache-2.0, idioma declarado en ingles y un tamano de repositorio de 18,7 GB repartido en dos shards de Safetensors. La longitud de contexto no esta documentada en la informacion revisada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con configuracion de texto y vision) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio Safetensors; existe un repositorio GGUF separado (reaperdoesntknow/qwen3.5-4B-Code-GGUF) |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards con indice de pesos); dtype de texto configurado en bfloat16 |

## Arquitectura y entrenamiento

La configuracion del modelo (config.json) corresponde a Qwen3_5ForConditionalGeneration, con subconfiguraciones de texto y de vision, por lo que se trata de un modelo multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El dtype de texto configurado es bfloat16; la plantilla original de exportacion etiquetaba el modelo como FP16, por lo que no se garantiza un dtype uniforme en todos los tensores almacenados. La configuracion guardada registra Transformers 5.3.0 como procedencia, no como version minima verificada.

En cuanto al entrenamiento, la card original identifica Unsloth y Hugging Face TRL como herramientas de entrenamiento, pero no documenta composicion del dataset, preprocesado, hiperparametros, duracion del entrenamiento ni criterios de seleccion de checkpoint. No se ha publicado evaluacion reproducible de codigo, comparacion con lineas base ni evaluacion de seguridad. La afirmacion generica de la plantilla sobre velocidad de entrenamiento no se considera un resultado medido de esta release.

## Capacidades

- Generacion de texto y asistencia de codigo (proposito declarado por el nombre del repositorio, sin evidencia de benchmark publicada).
- Pipeline multimodal image-text-to-text: la configuracion incluye vision, aunque no se acredita rendimiento en comprension de imagenes probado.
- Conversacional, con plantilla de chat y processor incluidos en el repositorio.
- Compatibilidad con Text Generation Inference (tag text-generation-inference) y con endpoints compatibles.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multietapa: no documentado.
- Capacidades multilingues: el metadato declara unicamente ingles.
- Modo de razonamiento explicito: no documentado; no se menciona el uso de etiquetas think.

## Casos de uso

- Asistencia de codigo en local: ejecutar el modelo con Transformers sobre GPU consumer para autocompletar y revisar fragmentos de codigo durante el desarrollo, aprovechando que el checkpoint cabe en cuantizaciones de 8 bits y en GPU de 8-16 GB con cuantizacion agresiva.
- Generacion de pruebas unitarias y esqueletos de funciones: a partir de una firma o docstring, generar tests iniciales que el desarrollador revisa antes de integrarlos en el repositorio.
- Exploracion multimodal en prototipos: al incluir configuracion de vision, puede emplearse para experimentar con tareas de imagen y texto (por ejemplo, describir capturas de pantalla junto a una consulta), siempre validando el comportamiento porque no hay evaluacion publicada.
- Pipelines de revision estatica asistida: integrar el modelo en un script que proponga refactors o detecte patrones sospechosos en diffs, con revision humana obligatoria antes de aplicar cambios.
- Evaluacion comparativa interna: servir de linea base local en experimentos de fine-tuning con Unsloth/TRL, dado su origen y su licencia permisiva.
- Docencia y aprendizaje: usar el modelo en talleres sobre inferencia local y modelos multimodales, al ser ligero y de licencia Apache-2.0.
- Despliegue experimental con TGI: por ser compatible con Text Generation Inference y endpoints compatibles, permite montar un servicio de pruebas interno con la plantilla de chat incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medicion; por tamano (~4,66B parametros) se situaria en torno a 9-10 GB en bfloat16/FP16 y aproximadamente 5-6 GB en cuantizacion de 8 bits, estimaciones orientativas no verificadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en GPUs de 16-24 GB (RTX 4090, A10, L4) en precision completa y en GPUs de 8 GB con cuantizacion.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) sin cuantizar y en tarjetas de 8-12 GB con cuantizacion, aunque no hay pruebas publicadas para esta exportacion.
- Opciones de despliegue: Transformers (con version que soporte Qwen3.5), Text Generation Inference (tag text-generation-inference), endpoints compatibles; para GGUF existe el repositorio separado reaperdoesntknow/qwen3.5-4B-Code-GGUF, lo que habilita llama.cpp y Ollama. No se documenta compatibilidad con vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-Coder (este) | ~4,66B | no disponible | Apache-2.0 | Fine-tune comunitario sobre Qwen3.5-4B; sin benchmarks publicados |
| unsloth/Qwen3.5-4B | no disponible | no disponible | no disponible en la informacion revisada | Modelo base declarado |
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | no disponible | no disponible | no disponible en la informacion revisada | Conversion GGUF del mismo autor; revision de origen no registrada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria (por ejemplo, otros modelos de codigo de ~4B), ya que no hay benchmarks publicados ni especificaciones del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evaluacion reproducible de codigo, comparacion con lineas base ni evaluacion de seguridad; el nombre "Coder" no garantiza mejora en tareas de programacion.
- Riesgo de alucinacion y de codigo incorrecto o inseguro: el autor recomienda revisar y probar el codigo generado antes de usarlo y no ejecutar comandos generados con acceso a secretos o sistemas de produccion.
- Vision no verificada: la configuracion incluye vision, pero no se acredita rendimiento probado en comprension de imagenes.
- Idioma: los metadatos solo declaran ingles; el comportamiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar tareas que requieran ventanas largas.
- Procedencia del entrenamiento opaca: no se documentan dataset, hiperparametros ni seleccion de checkpoint.
- Version de Transformers: se registra Transformers 5.3.0 como procedencia, no como minimo verificado; usar una version que soporte la arquitectura Qwen3.5.
- Relacion con el repositorio GGUF: la revision de conversion no esta registrada, por lo que no se puede afirmar correspondencia exacta entre ambos checkpoints.
- Licencia Apache-2.0 permisiva para uso comercial, pero al ser un fine-tune comunitario conviene verificar las condiciones del modelo base antes de distribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF relacionado: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
