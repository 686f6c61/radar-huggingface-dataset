# sinanelms/Qwen3-14B-Turkish-Legal-QA-v1

## Resumen

Qwen3-14B-Turkish-Legal-QA-v1 es un ajuste fino del modelo Qwen/Qwen3-14B orientado a la respuesta de preguntas juridicas en turco. Lo publica el usuario sinanelms en Hugging Face y parte de la arquitectura densa de Qwen3 con 14.768.307.200 parametros totales. El modelo resuelve el problema de la escasez de asistentes legales especializados en turco: se ha entrenado sobre un corpus de derecho turco con un conjunto de SFT de 6.400 ejemplos declarados como libres de filtracion en test y un conjunto de DPO de 1.500 pares orientado a corregir razonamientos juridicos erroneos y premisas falsas.

La relevancia del modelo esta en su especializacion: no es un modelo general multilingue, sino un ajuste monoidioma (tr) que aplica preferencias directas sobre respuestas juridicas. El autor reporta resultados sobre un conjunto propio de 649 preguntas fuera de OSYM (el examen de acceso a la judicatura turca) con una media general del 59,77 % y 25,4 tokens por segundo en cuantizacion Q4_K_M sin RAG. La licencia apache-2.0 heredada del modelo base permite uso comercial, aunque el modelo se distribuye con cero descargas y cero likes en el momento de la consulta, lo que indica que no ha sido validado de forma independiente.

El contexto de Qwen3-14B es de 32.768 tokens nativos, ampliable a 131.072 mediante YaRN segun la documentacion del modelo base. El ajuste conserva la torre de texto original y anade un estilo de respuesta juridica en turco, por lo que mantiene las capacidades generales del Qwen3 subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Qwen3) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; hasta 131.072 con YaRN (segun Qwen3-14B base) |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (Q4_K_M reportado); safetensors en BF16/FP16 |
| Idiomas soportados | Turco (tr) como idioma objetivo; herencia multilingue del base no garantizada tras el ajuste |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) seguido de optimizacion por preferencias directas (DPO) sobre Qwen3-14B, un transformer denso decoder-only con atencion por cabezas de consulta agrupadas y mecanismos de atencion estandar de la familia Qwen3. No se trata de un modelo MoE: los 14.768 millones de parametros son todos activos en cada token generado. El autor declara 6.400 ejemplos de SFT de derecho turco con separacion estricta entre entrenamiento y test, y 1.500 pares de DPO construidos a partir de correcciones juridicas reales y de premisas erroneas, lo que sugiere un enfasis en la robustez frente a razonamientos legales mal planteados.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, la mezcla de datos generales frente a juridicos ni los hiperparametros de DPO (beta, epochs, tasa de aprendizaje). Tampoco se documenta si se aplico RLHF adicional o decodificacion especulativa. El modelo base Qwen3 incorpora modo de razonamiento con etiquetas think, pero la model card del ajuste no confirma si se conserva ni como se ha tratado durante el entrenamiento.

## Capacidades

- Generacion de texto y respuesta a preguntas juridicas en turco sobre derecho turco.
- Razonamiento juridico multi-paso orientado a casos y supuestos practicos.
- Correccion de premisas erroneas y deteccion de errores de razonamiento legal, fruto del entrenamiento DPO.
- Soporte de conversacion multi-turno (tag conversational).
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Herencia potencial de tool calling y function calling de Qwen3-14B, no verificada en la model card del ajuste.
- Capacidades multilingues del base presentes en los pesos, aunque el ajuste esta orientado exclusivamente al turco.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Asistencia juridica de primer nivel en turco: el modelo responde consultas sobre derecho turco con contexto de hasta 32.768 tokens, suficiente para incorporar expedientes y articulado en el prompt.
- Revision de borradores contractuales: dado un fragmento de contrato en turco, el modelo puede senalar clausulas problematicas y proponer redacciones alternativas, aprovechando el entrenamiento en correccion juridica.
- Deteccion de premisas erroneas en escritos: el DPO sobre premisas falsas lo hace util para revisar demandas y alegaciones antes de presentarlas.
- Formacion de estudiantes de derecho: el conjunto de evaluacion del autor incluye preguntas de tipo OSYM, por lo que encaja en preparacion de examenes de acceso a la judicatura.
- Clasificacion y respuesta en atencion al cliente de despachos: gestion de consultas entrantes con contexto largo y derivacion a abogado cuando el caso excede el ambito cubierto.
- Generacion de resumenes de jurisprudencia: el modelo puede condensar sentencias y articulos largos en turco manteniendo terminologia juridica.
- Integracion en pipelines de TGI o vLLM para servir una API interna de consulta legal con cuantizacion Q4_K_M en GPU de consumo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 649 preguntas fuera de OSYM, en cuantizacion Q4_K_M y sin RAG:

| Conjunto | Tamano | Precision |
|---|---|---|
| Enes Bilgi | 100 | 86,00 % |
| Enes Vaka | 100 | 94,00 % |
| Ticari Legal-NLI | 150 | 37,33 % |
| MMLU Hukuk | 227 | 75,33 % |
| Media general | 649 | 59,77 % |

El autor reporta 25,4 tokens por segundo en Q4_K_M. No se aportan resultados en BF16 ni comparaciones con otros modelos legales turcos en la informacion disponible. La cifra de Legal-NLI (37,33 %) es notablemente inferior al resto y sugiere debilidad en tareas de inferencia de lenguaje natural juridica, posiblemente por un desequilibrio del dataset de entrenamiento hacia QA y casos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 29,5 GB de pesos, mas overhead de activaciones y cache KV; se recomienda 40-48 GB para contexto largo.
- VRAM estimada en Q4_K_M: en torno a 9-10 GB de pesos, viable en GPUs de 12-16 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto completo; RTX 4090 (24 GB) para BF16 con contexto reducido o Q8; RTX 3090/4080 para Q4_K_M.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M en tarjetas de 12 GB o superiores; en Q8 requiere 16-24 GB.
- Despliegue: transformers, text-generation-inference, vLLM, llama.cpp y Ollama mediante el repositorio GGUF del autor.
- Rendimiento reportado: 25,4 tokens/s en Q4_K_M (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-14B-Turkish-Legal-QA-v1 | 14,8 B | 32.768 (131.072 con YaRN) | tr | apache-2.0 | Ajuste legal turco con DPO; benchmarks solo del autor |
| Qwen/Qwen3-14B | 14,8 B | 32.768 (131.072 con YaRN) | multilingue | apache-2.0 | Base general; sin especializacion juridica |
| Modelos legales turcos de la comunidad | no disponible | no disponible | tr | variable | No se dispone de comparativas publicadas en la informacion proporcionada |

No se han identificado en la informacion disponible modelos legales turcos comparables con benchmarks publicos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo sin validacion independiente: cero descargas y cero likes en el momento de la consulta; los benchmarks son autoevaluados por el autor.
- Debilidad marcada en Legal-NLI (37,33 %), lo que sugiere dificultades en tareas de inferencia entre premisas y hipotesis juridicas.
- Riesgo de alucinacion en citas de articulos, sentencias y jurisprudencia: no se documenta verificacion contra fuentes primarias ni uso de RAG.
- Entrenado exclusivamente en turco; el rendimiento en otros idiomas puede degradarse respecto al base.
- No sustituye asesoramiento juridico profesional; cualquier salida debe ser revisada por un abogado colegiado.
- No se documenta el tratamiento del modo de razonamiento con etiquetas think del Qwen3 base, lo que puede afectar a la reproducibilidad.
- Sesgos potenciales derivados del corpus juridico turco y de la seleccion de ejemplos por parte del autor, no auditados.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad legal del uso recae en el integrador.
- Fecha de creacion futura (2026-12-12) en los metadatos, lo que puede indicar un error de registro y complica la trazabilidad.
- Sin informacion sobre tokens de entrenamiento, composicion del dataset ni hiperparametros de DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-14B-Turkish-Legal-QA-v1
- Repositorio GGUF: https://huggingface.co/sinanelms/Qwen3-14B-Turkish-Legal-QA-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
