# sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF

## Resumen

Qwen3-4B-Turkish-Legal-QA-v1-GGUF es la version cuantizada en formato GGUF del modelo sinanelms/Qwen3-4B-Turkish-Legal-QA-v1, un ajuste fino de Qwen/Qwen3-4B orientado a preguntas y respuestas sobre derecho turco. Lo desarrolla el usuario independiente sinanelms y esta pensado para ejecucion local en CPU o GPU de consumo mediante llama.cpp, Ollama o LM Studio. El modelo base cuenta con 4.022.468.096 parametros (aproximadamente 4 mil millones) y se entreno sobre el dataset sinanelms/hukukisorularV2, con 278.550 ejemplos de entrenamiento.

El repositorio GGUF ofrece cuatro variantes de cuantizacion (Q8_0, Q5_K_M, Q4_K_M-imatrix y Q4_K_M) con tamanos que van de 2,50 GB a 4,28 GB, lo que permite desplegar el modelo en equipos con 4-6 GB de VRAM o incluso solo con CPU. La model card incluye una comparativa propia sobre un conjunto de 100 preguntas de prueba (test_100) con metricas de F1 de tokens, F1 de nombres de leyes, F1 de articulos exactos, acierto en preguntas de si/no y tasas de repeticion y truncamiento.

La relevancia actual del modelo radica en su especializacion vertical: frente a modelos generalistas, se ha ajustado especificamente para citar legislacion turca (por ejemplo, CMK, TMK, IYUK) y responder con referencias a articulos concretos. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte que no sustituye asesoramiento juridico profesional y recomienda combinarlo con una capa RAG sobre legislacion vigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado en la model card para inferencia) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M-imatrix, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B original, un transformer decoder-only denso de aproximadamente 4 mil millones de parametros. El entrenamiento se realizo sobre el dataset sinanelms/hukukisorularV2, compuesto por 278.550 ejemplos de preguntas y respuestas sobre derecho turco. La model card del repositorio GGUF no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO; esa informacion corresponde al modelo base BF16 + LoRA, cuyo informe tecnico se enlaza desde este repositorio.

La innovacion principal de esta publicacion no esta en la arquitectura, sino en el proceso de cuantizacion: la variante Q4_K_M-imatrix se calibro con llama-imatrix usando un corpus de derecho turco, lo que segun la model card mejora el F1 de nombres de leyes (0,859 frente a 0,848 del Q4_K_M estandar) y reduce los truncamientos a 384 tokens (1 de cada 100 frente a 1-2 del estandar). Ademas, las plantillas de Ollama y las instrucciones para llama.cpp recomiendan desactivar las etiquetas think de Qwen3 mediante el parametro --reasoning-budget 0, de modo que el modelo responda directamente sin cadena de razonamiento visible, tal como se entreno.

## Capacidades

- Generacion de texto especializada en preguntas y respuestas sobre legislacion turca, con citas a articulos concretos (por ejemplo, CMK m. 100, TMK m. 506, IYUK m. 7).
- Respuesta a preguntas de tipo si/no sobre derecho turco, con un acierto medido en la model card de entre el 66,67 % y el 77,78 % segun cuantizacion.
- Identificacion y mencion de nombres de leyes turcas (Law F1 entre 0,823 y 0,862 en las distintas variantes).
- Atribucion de articulos exactos dentro de la legislacion (Exact Art F1 entre 0,565 y 0,606).
- Capacidad conversacional multi-turno segun los tags del repositorio (conversational), aunque la model card no detalla el comportamiento en dialogos largos.
- Soporte de plantilla de chat Qwen3 / ChatML con etiquetas think desactivables.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistencia juridica de primera linea en turco: el modelo responde consultas sobre plazos procesales, requisitos de medidas cautelares o regimenes de sakli pay citando el articulo correspondiente, lo que permite filtrar dudas antes de derivar a un abogado.
- Busqueda aumentada (RAG) sobre legislacion turca: combinado con una capa de recuperacion sobre el Boletin Oficial (Resmi Gazete), el modelo puede redactar respuestas fundamentadas y actualizadas, tal como recomienda el propio autor.
- Soporte a estudiantes de Derecho: generacion de resumenes y explicaciones de instituciones juridicas turcas (tutela, sucesiones, procedimiento administrativo) con referencia normativa.
- Automatizacion de FAQ en despachos y portales legales: el modelo puede gestionar preguntas frecuentes sobre plazos y requisitos con contexto de 4096 tokens y latencias de aproximadamente 0,89 segundos por respuesta en una RTX 5070 con Q8_0.
- Despliegue en entornos con hardware limitado: la variante Q4_K_M funciona solo con CPU a unos 15 tokens por segundo, lo que habilita su uso en portatiles sin GPU para consultas internas.
- Prototipado de asistentes juridicos en produccion: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en servicios propios via llama-server o Ollama sin restricciones de uso comercial.
- Generacion de borradores de escritos y respuestas juridicas en turco: el modelo puede producir respuestas estructuradas con fundamento normativo que un profesional revise y complete.

## Benchmarks y rendimiento

La model card incluye una comparativa propia sobre un conjunto de prueba de 100 preguntas (test_100) para las cuatro cuantizaciones:

| Cuantizacion | Tamano | Tokens/s GPU (RTX 5070) | Tokens/s CPU | Token F1 | Law F1 | Exact Art F1 | Si/No (regex / semantico) | Repeticiones / truncamientos por cada 100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB (3,99 GiB) | 112,60 | no disponible | 0,311 | 0,823 | 0,574 (0,712 in) | 72,22 % (13/18) / 77,78 % (14/18) | 0 / 0 |
| Q5_K_M | 2,89 GB (2,69 GiB) | 143,47 | no disponible | 0,299 | 0,862 | 0,565 | 66,67 % (12/18) / 72,22 % (13/18) | 3 / 4 |
| Q4_K_M-imatrix | 2,50 GB (2,33 GiB) | 153,95 | no disponible | 0,306 | 0,859 | 0,578 (0,718 in) | 66,67 % (12/18) / 66,67 % (12/18) | 1 / 1 |
| Q4_K_M | 2,50 GB (2,33 GiB) | 160,32 | 14,94 | 0,305 | 0,848 | 0,606 (CPU) / 0,573 | 66,67 % (12/18) / 72,22 % (13/18) | 1-2 / 1-3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son evaluaciones propias del autor sobre preguntas de derecho turco.

## Requisitos de hardware

- VRAM estimada: 4 GB para Q4_K_M y Q4_K_M-imatrix (2,50 GB de pesos), 4 GB para Q5_K_M (2,89 GB) y 6 GB o mas para Q8_0 (4,28 GB), segun las recomendaciones de la model card.
- GPU recomendadas: RTX 5070 (mediciones del autor), asi como cualquier GPU consumer con 4-6 GB de VRAM; en GPU de datacenter (A100, H100) el modelo cabe holgadamente pero no se han publicado mediciones.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM para las variantes Q4 y Q5, y con 6 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli con -ngl 99 y --reasoning-budget 0), Ollama (ollama run hf.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF:Q8_0 o creacion con Modelfile), LM Studio (preset Qwen3, temperatura 0,1, top-p 0,9, repeat penalty 1,05, contexto 4096).
- Latencia y throughput: Q8_0 a 112,60 tokens/s en RTX 5070 (aproximadamente 0,89 s por respuesta); Q4_K_M a 160,32 tokens/s en GPU y 14,94 tokens/s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-4B-Turkish-Legal-QA-v1-GGUF (este) | 4,02 B | 4096 (recomendado) | Derecho turco, Q&A | Apache 2.0 | GGUF |
| Qwen3-4B (base) | 4,02 B | no disponible en la informacion | Proposito general, multilingue | Apache 2.0 | safetensors, GGUF |
| sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF | no disponible | no disponible | Derecho turco, instruct, 24k | no disponible | GGUF |
| sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF | no disponible | no disponible | Derecho turco, RAG, 24k | no disponible | GGUF |

La model card enlaza otros modelos de la misma familia (v3 Reasoning, v4 Instruct y Gemma 4 E2B v4) sin aportar tablas comparativas de rendimiento entre ellos. No se dispone de datos de benchmarks frente a modelos de proposito general en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no sustituye asesoramiento juridico profesional; el autor lo indica expresamente y recomienda verificar con la legislacion vigente del Boletin Oficial y, preferiblemente, con una capa RAG.
- Riesgo de alucinacion en citas normativas: aunque el F1 de nombres de leyes es alto (0,82-0,86), el F1 de tokens es bajo (0,30-0,31) y el acierto en preguntas de si/no no supera el 78 %, lo que indica respuestas parcialmente incorrectas con frecuencia.
- Las cuantizaciones Q4 y Q5 presentan repeticiones y truncamientos a 384 tokens (hasta 3-4 casos por cada 100 en Q5_K_M), por lo que Q8_0 es la opcion mas estable segun el autor.
- Idioma limitado al turco; no se documenta soporte de otros idiomas ni capacidades multilingues.
- Contexto de 4096 tokens recomendado, insuficiente para documentos legales extensos sin troceado previo.
- No se documentan capacidades de tool calling, agentes, vision ni audio, lo que limita su integracion en flujos automatizados complejos.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso juridico recae en el integrador.
- No se han publicado evaluaciones independientes ni benchmarks estandar; todas las metricas proceden del autor del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF
- Modelo base (BF16 + LoRA + informe tecnico): https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Gemma 4 E2B v4 GGUF (misma familia): https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Qwen3-4B-2507 v4 GGUF (misma familia): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Qwen3-4B v3 Reasoning GGUF (misma familia): https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v3-Reasoning-GGUF
- Verificacion de integridad SHA256SUMS.txt: incluido en el repositorio GGUF
