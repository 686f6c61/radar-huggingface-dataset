# sciedoc/neurojenml-inference

## Resumen

`neurojenml-inference` es un modelo multimodal de tipo image-text-to-text publicado por el usuario `sciedoc`, resultado de fusionar el adaptador LoRA `sciedoc/neurojenml` sobre el modelo base `google/medgemma-4b-it`. La especializacion declarada en las etiquetas del repositorio es el ambito de la enfermedad de Alzheimer y la demencia sistemica (`alzheimers`, `systemic-ad`), con un pipeline de generacion de texto conversacional.

El modelo cuenta con 4.300.079.472 parametros (aproximadamente 4,3 mil millones) segun los metadatos del Hub, y se distribuye en formato `safetensors` bajo la libreria `transformers`. La model card indica que el adaptador se entreno sobre 2.565 ejemplos con una perdida final de 0,4940, y que esta version fusionada esta pensada para inferencia directa, incluyendo su despliegue mediante el router de Hugging Face o mediante conversion local a GGUF para Ollama.

Su relevancia practica radica en que ofrece una variante afinada y lista para servir de un modelo medico multimodal de Google (MedGemma 4B IT), orientada a tareas conversacionales de apoyo en neurologia y deterioro cognitivo. No obstante, la documentacion publicada es muy escasa: no se detallan licencia, idiomas, contexto ni evaluaciones de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de `google/medgemma-4b-it`; detalles internos no disponibles |
| Parametros totales | 4.300.079.472 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el autor menciona conversion a GGUF para Ollama |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA del modelo base `google/medgemma-4b-it`, una arquitectura multimodal de aproximadamente 4,3 mil millones de parametros que procesa imagen y texto. El adaptador `sciedoc/neurojenml` se ha fusionado en los pesos base, de modo que el repositorio contiene un unico conjunto de pesos listo para inferencia sin necesidad de cargar el adaptador por separado.

Segun la model card, el entrenamiento del adaptador se realizo sobre 2.565 ejemplos y alcanzo una perdida de entrenamiento de 0,4940. No se especifica el numero de tokens, la composicion del dataset, el metodo de alineacion (RLHF, DPO u otro) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se documenta el procedimiento de fusion ni si se aplicaron tecnicas de regularizacion o evaluacion intermedia.

## Capacidades

- Generacion de texto conversacional en el dominio medico y neurologico, con enfasis declarado en Alzheimer y demencia sistemica.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), heredado del modelo base MedGemma.
- Razonamiento y respuesta a preguntas dentro del ambito clinico cubierto por los datos de ajuste.
- Soporte multilingue: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Apoyo a la anamnesis neurologica: el modelo puede mantener conversaciones multi-turno con pacientes o cuidadores para recoger antecedentes cognitivos, siempre como herramienta de apoyo y no como sustituto del juicio clinico.
- Analisis de informes y pruebas de imagen: al heredar la naturaleza image-text-to-text de MedGemma, puede procesar imagenes medicas acompanadas de texto para generar descripciones o resumenes orientativos.
- Educacion y formacion de cuidadores: generacion de explicaciones adaptadas sobre sintomas, progresion y manejo cotidiano de la enfermedad de Alzheimer.
- Triage conversacional en aplicaciones de salud: clasificacion inicial de consultas relacionadas con deterioro cognitivo y derivacion a profesionales.
- Generacion de resumenes de historiales: sintesis de notas clinicas y cuestionarios cognitivos en texto estructurado para revision humana.
- Prototipado de asistentes de investigacion: punto de partida para experimentos de NLP clinico en demencia, con ajuste adicional sobre datos propios.
- Integracion en pipelines de inferencia gestionados: al estar fusionado y ser compatible con `text-generation-inference` y endpoints, puede servirse directamente desde el router de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento del adaptador (0,4940 sobre 2.565 ejemplos), que no permite comparar rendimiento con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,5-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): alrededor de 2,5-3 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para servicio en produccion; RTX 4090, RTX 3090 o RTX A6000 para inferencia local en fp16/bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas usando cuantizacion de 8 o 4 bits; en fp16 requiere al menos 12-16 GB.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), endpoints compatibles del router de Hugging Face, y Ollama tras conversion local a GGUF (procedimiento indicado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sciedoc/neurojenml-inference` | ~4,3 B | no disponible | imagen-texto | no disponible | Hugging Face (149 descargas) |
| `google/medgemma-4b-it` (base) | ~4,3 B | no disponible en esta ficha | imagen-texto | no disponible en esta ficha | Hugging Face |
| `sciedoc/neurojenml` (adaptador LoRA) | adaptador sobre base | no disponible | imagen-texto | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia frente a alternativas de la misma categoria; la unica diferencia documentada respecto al modelo base es la fusion del adaptador LoRA especializado en Alzheimer.

## Limitaciones y advertencias

- Documentacion muy escasa: no se especifican licencia, idiomas, longitud de contexto ni evaluacion clinica, lo que impide verificar su idoneidad regulatoria.
- Modelo de ambito medico: cualquier uso en contextos clinicos requiere validacion profesional y no debe emplearse como herramienta diagnostica autonoma.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B, especialmente en afirmaciones clinicas; se recomienda supervision humana.
- Sesgos conocidos: no disponibles; al derivar de un modelo medico general, puede heredar sesgos de los datos de entrenamiento de MedGemma.
- El ajuste se realizo con solo 2.565 ejemplos, lo que limita la cobertura y generalizacion del dominio especializado.
- Restricciones de licencia para uso comercial: no disponibles; debe consultarse la licencia del modelo base `google/medgemma-4b-it` antes de cualquier despliegue comercial.
- El repositorio ocupa 103,2 GB, muy por encima del tamano de los pesos, probablemente por artefactos adicionales; conviene revisar el contenido antes de descargarlo completo.
- No hay evidencia publicada de benchmarks ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sciedoc/neurojenml-inference
- Adaptador LoRA referenciado: https://huggingface.co/sciedoc/neurojenml
- Modelo base: https://huggingface.co/google/medgemma-4b-it
