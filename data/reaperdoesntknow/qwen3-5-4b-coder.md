# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un ajuste fino (fine-tune) del checkpoint Qwen3.5-4B publicado por el usuario reaperdoesntknow bajo licencia Apache-2.0. El modelo base es la version de Unsloth del Qwen3.5-4B, un transformer multimodal de aproximadamente 4.660 millones de parametros que combina configuracion de texto y vision en la clase `Qwen3_5ForConditionalGeneration`. Se distribuye en formato Safetensors fragmentado en dos shards, con tokenizer, processor y plantilla de chat incluidos en el repositorio.

El nombre del repositorio lo presenta como una version orientada a codigo, pero la model card es explicitamente cauta: no documenta dataset de entrenamiento, receta de ajuste, hiperparametros ni evaluacion reproducible. La propia ficha advierte que el nombre no debe interpretarse como evidencia de mejora en rendimiento de programacion. Es, por tanto, un checkpoint de experimentacion local mas que un modelo validado para produccion.

Su relevancia actual es limitada pero concreta: ofrece un punto de partida pequeno (4B) y de licencia permisiva para quien quiera evaluar el ecosistema Qwen3.5 en tareas de asistencia a la programacion sin depender de pesos propietarios, asumiendo que debera validar por su cuenta cualquier ganancia frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, configuracion de texto y vision) |
| Parametros totales | 4.659.865.088 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe un repositorio GGUF separado (qwen3.5-4B-Code-GGUF) |
| Idiomas soportados | ingles (segun metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards + indice de pesos), tokenizer, processor y chat template |

## Arquitectura y entrenamiento

La configuracion registrada corresponde a `Qwen3_5ForConditionalGeneration`, con subconfiguracion de texto y de vision, lo que situa al modelo en la familia de transformers multimodales de Qwen3.5. El dtype configurado para el texto es bfloat16, aunque la model card aclara que se trata de un valor de configuracion y no de una afirmacion sobre el dtype real de cada tensor almacenado; la plantilla de exportacion original etiquetaba el modelo como FP16. El repositorio guarda la configuracion de Transformers 5.3.0 como dato de procedencia, no como version minima verificada.

En cuanto al entrenamiento, la informacion disponible es minima: la plantilla original identifica Unsloth y Hugging Face TRL como herramientas de entrenamiento, pero no se documentan composicion del dataset, preprocesado, hiperparametros, duracion ni criterios de seleccion de checkpoint. Tampoco se aporta evaluacion de seguridad ni comparacion con baseline. Cualquier afirmacion sobre la calidad del ajuste fino carece de respaldo en los ficheros publicados.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat incluida en el repositorio.
- Asistencia a la programacion por intencion declarada del autor, sin benchmarks que la respalden.
- Arquitectura con configuracion de vision (image-text-to-text), aunque la model card advierte que no se ha demostrado rendimiento en comprension de imagenes.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles segun metadatos.
- Modo thinking: no disponible (no documentado).

## Casos de uso

- Evaluacion comparativa de fine-tunes: usar el checkpoint como variante a contrastar frente al Qwen3.5-4B base en un banco de pruebas propio de generacion de codigo, midiendo pass@1 sobre tareas internas antes de adoptarlo.
- Prototipado local de autocompletado de codigo: al ser un modelo de 4B en Safetensors, puede cargarse en un entorno de desarrollo para experimentar con sugerencias de linea o de funcion, siempre con revision humana.
- Generacion de tests unitarios en un pipeline de CI: integrar el modelo para proponer casos de prueba a partir de diffs, con validacion automatica de que los tests compilan y pasan antes de aceptarlos.
- Explicacion de fragmentos de codigo heredado: alimentar funciones antiguas y pedir resumenes o documentacion preliminar, utiles como borrador que un desarrollador revisa y corrige.
- Traduccion de pseudocodigo o especificaciones en lenguaje natural a esqueletos de codigo: aprovechar la ventana conversacional para iterar sobre requisitos antes de escribir la implementacion definitiva.
- Base para nuevos ajustes finos: al ser Apache-2.0 y estar en formato Transformers estandar, sirve como punto de partida para experimentos propios con Unsloth o TRL en tareas de codigo especificas del dominio.
- Experimentacion multimodal controlada: probar el pipeline image-text-to-text con capturas de errores o diagramas, asumiendo que el rendimiento en vision no esta validado y debe medirse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se suministra ningun benchmark de codigo reproducible, comparacion con baseline ni evaluacion de seguridad, y que la afirmacion generica de velocidad de entrenamiento de la plantilla original no se considera un resultado medido para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos (4,66B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 11 y 14 GB segun longitud de contexto y lote.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5 a 3 GB. Estas cifras son estimaciones por tamano, no medidas publicadas para este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con lotes grandes y contexto largo; L40S o RTX 6000 Ada para servicio de una sola instancia.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con margen; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) sera necesario cuantizar o limitar el contexto.
- Opciones de despliegue: Transformers (version que soporte la arquitectura Qwen3.5 conditional-generation), text-generation-inference (etiqueta presente en el repositorio), vLLM si soporta la arquitectura, y llama.cpp/Ollama mediante el repositorio GGUF separado del mismo autor.
- Latencia y throughput: no disponible; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| reaperdoesntknow/Qwen3.5-4B-Coder | 4,66B | no disponible | Apache-2.0 | Fine-tune sin benchmarks ni receta documentada |
| unsloth/Qwen3.5-4B (base) | ~4,66B | no disponible | segun modelo upstream (no verificada aqui) | Modelo de partida; referencia natural para comparar el ajuste |
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | no disponible | no disponible | Apache-2.0 (segun repositorio) | Misma familia en formato GGUF; la relacion exacta de conversion no esta registrada |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks de codigo, comparaciones con baseline ni evaluacion de seguridad, por lo que no puede afirmarse que mejore al modelo base.
- Receta de entrenamiento no documentada: sin dataset, hiperparametros ni criterios de seleccion de checkpoint, la reproducibilidad es nula.
- Riesgo de alucinacion y codigo incorrecto: la model card advierte que las salidas pueden ser erroneas, inseguras o incompatibles con las dependencias del proyecto; no deben ejecutarse comandos generados con acceso a secretos o sistemas de produccion sin revision.
- Vision no validada: la presencia de configuracion de vision no demuestra rendimiento en comprension de imagenes.
- Idioma: metadatos solo en ingles; el comportamiento en castellano no esta garantizado ni evaluado.
- Contexto: no se publica la longitud de contexto soportada, lo que impide planificar cargas con documentos largos.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream (unsloth/Qwen3.5-4B) y las condiciones de los datos de ajuste, no documentadas.
- Version de Transformers: la configuracion registra 5.3.0; usar versiones anteriores puede fallar al cargar la arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF relacionado: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
