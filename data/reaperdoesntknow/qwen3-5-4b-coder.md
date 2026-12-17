# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un checkpoint afinado de Qwen3.5 4B publicado por el usuario reaperdoesntknow sobre la base `unsloth/Qwen3.5-4B`. Se distribuye en formato Safetensors fragmentado en dos shards, con configuracion de arquitectura `Qwen3_5ForConditionalGeneration` que incluye tanto configuracion de texto como de vision, lo que lo situa en la categoria de modelos imagen-texto-a-texto. El repositorio ocupa 18,7 GB y declara 4.659.865.088 parametros en los metadatos del Hub.

El nombre del repositorio indica una orientacion a programacion, pero la model card no documenta conjunto de datos de entrenamiento, receta de ajuste fino ni informe de benchmarks, por lo que la denominacion "Coder" no debe interpretarse como evidencia de mejora en tareas de codigo. Su relevancia actual es limitada: se trata de un experimento comunitario de bajo uso (628 descargas, 1 like) que sirve como caso de estudio de exportaciones Unsloth/TRL y de la arquitectura Qwen3.5, no como un modelo de referencia para produccion.

La licencia Apache-2.0 y el soporte de plantilla de chat y procesador incluidos facilitan la experimentacion local, siempre que se valide el checkpoint concreto antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con configuracion de texto y vision) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe un repositorio GGUF separado del mismo autor |
| Idiomas soportados | ingles (segun metadatos del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards con indice de pesos), tokenizer, configuracion de procesador y plantilla de chat |

## Arquitectura y entrenamiento

La arquitectura registrada en `config.json` es `Qwen3_5ForConditionalGeneration`, con subconfiguraciones de texto y de vision. El dtype de texto configurado es bfloat16, aunque la model card advierte que se trata de un valor de configuracion y no de una afirmacion sobre el dtype de todos los tensores almacenados; la plantilla original de exportacion etiquetaba el modelo como FP16. La configuracion guardada registra Transformers 5.3.0 como procedencia, no como version minima verificada.

El entrenamiento se realizo con Unsloth y Hugging Face TRL, segun la tarjeta original de exportacion. No se documentan la composicion del dataset, el preprocesado, los hiperparametros, la duracion del entrenamiento ni los criterios de seleccion de checkpoint. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. La afirmacion generica de velocidad de entrenamiento de la plantilla original no se presenta como resultado medido de esta release.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida en el repositorio.
- Generacion de codigo y asistencia a la programacion, segun la orientacion declarada en el nombre del repositorio (sin evidencia de benchmarks que lo respalde).
- Configuracion multimodal de imagen-texto-a-texto presente en la arquitectura, aunque la model card no confirma que el comportamiento multimodal haya sido probado en esta exportacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion local con asistentes de codigo: el checkpoint puede cargarse en Transformers para evaluar la calidad de las sugerencias en entornos de desarrollo personal, comparando su salida con la del modelo base `unsloth/Qwen3.5-4B`.
- Evaluacion de exportaciones Unsloth/TRL: util como referencia para verificar que el pipeline de exportacion a Safetensors fragmentados, tokenizer y plantilla de chat produce artefactos cargables en Transformers 5.x.
- Pruebas de integracion con TGI: el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, por lo que puede desplegarse en un endpoint compatible para validar latencia y formato de respuesta antes de adoptar un modelo mayor.
- Generacion de fragmentos de codigo en cuadernos y scripts de analisis: con 4,66 mil millones de parametros cabe en GPU de consumo en cuantizacion reducida, lo que permite prototipado rapido sin infraestructura dedicada.
- Banco de pruebas de seguridad de codigo generado: al no existir evaluacion de seguridad publicada, el modelo sirve para construir conjuntos de prueba propios que detecten salidas incorrectas o inseguras antes de usar cualquier checkpoint derivado en produccion.
- Comparativa de arquitecturas Qwen3.5: permite estudiar el comportamiento de la configuracion `Qwen3_5ForConditionalGeneration` con y sin ajuste fino, aislando el efecto del ajuste sobre prompts de programacion en ingles.
- Validacion de pipelines multimodales: la presencia de configuracion de vision permite comprobar si el stack de inferencia carga correctamente el procesador de imagen, aunque el rendimiento real en tareas visuales no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se suministra ningun benchmark de codigo reproducible, comparacion con lineas base ni evaluacion de seguridad, y que la afirmacion generica de velocidad de entrenamiento de la plantilla original no se trata como resultado medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (4,66 mil millones de parametros), en bfloat16 los pesos ocupan aproximadamente 9,3 GB, por lo que se necesitarian del orden de 10-12 GB de VRAM contando cache KV y overhead; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. Estas cifras son estimaciones basadas en el numero de parametros, no medidas publicadas para este checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs de consumo con 12 GB o mas en bfloat16, y en GPUs de 8 GB con cuantizacion de 4 u 8 bits.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 12 GB o mas en bfloat16 y en tarjetas de 8 GB con cuantizacion, aunque no hay pruebas documentadas para esta exportacion.
- Opciones de despliegue: Transformers (requiere una version que soporte la arquitectura Qwen3.5 conditional-generation), Text Generation Inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y llama.cpp/Ollama mediante el repositorio GGUF separado del mismo autor, cuya revision de conversion no esta documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/Qwen3.5-4B-Coder | 4,66 mil millones | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, Safetensors y GGUF separado |
| unsloth/Qwen3.5-4B (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | no disponible | no disponible | sin benchmarks publicados | no disponible en la informacion proporcionada | Hugging Face, GGUF |

La comparativa con alternativas de otros autores de la misma categoria (modelos de codigo de ~4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos que respalden que el ajuste mejore el rendimiento en codigo respecto al modelo base; el nombre "Coder" es la unica indicacion.
- Riesgo de alucinacion y codigo incorrecto: la model card advierte que las salidas pueden ser incorrectas, inseguras o incompatibles con las dependencias del proyecto; hay que revisar y probar el codigo generado antes de usarlo.
- No ejecutar comandos o codigo generado con acceso a secretos o sistemas de produccion sin revision previa.
- Capacidad multimodal no verificada: la configuracion de vision existe, pero no hay evidencia de rendimiento en comprension de imagenes para este checkpoint.
- Idioma limitado al ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar tareas que requieran ventanas largas.
- Procedencia de entrenamiento opaca: sin dataset, hiperparametros ni criterios de seleccion de checkpoint, la reproducibilidad es nula.
- Compatibilidad de version: la configuracion registra Transformers 5.3.0 como procedencia; usar versiones anteriores puede fallar al cargar la arquitectura.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los artefactos derivados deben verificarse individualmente; la informacion disponible no detalla obligaciones adicionales del modelo base.
- Relacion con el repositorio GGUF no confirmada: la revision de conversion no esta registrada, por lo que no se garantiza que ambos repositorios correspondan al mismo checkpoint exacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF relacionado: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
