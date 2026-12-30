# ToprakGundogdu/Kaynakli-Bilge-9B

## Resumen
Kaynakli-Bilge-9B (denominado RAG-Bilge-9B en su model card) es un ajuste fino comunitario de DenizDius/Bilge-9B-Talimat, a su vez derivado de BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. Lo publica el usuario ToprakGundogdu y esta disenado como generador RAG en turco: responde a partir de pasajes numerados, cita las fuentes con el formato `[Belge N]` y se abstiene con una frase fija cuando la respuesta no aparece en los documentos.

El modelo resuelve un problema concreto del pipeline RAG en produccion: la trazabilidad de las respuestas y la reduccion de alucinaciones mediante citas verificables y rechazo explicito. Con 9.031.693.312 parametros, licencia bilge-community-1.0 e idiomas turco e ingles, esta pensado para entornos que necesitan respuestas citadas sobre documentacion corporativa o administracion publica en turco. La model card reporta resultados deterministas en su propia evaluacion, con un token de contexto no especificado en la informacion disponible. Su relevancia actual radica en la escasez de modelos RAG especializados en turco con evaluacion publica de abstencion y cita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (etiqueta `qwen3`, no se detalla en la model card) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (nativo), 4-bit (usado en la evaluacion con Transformers), Q4_K_M (GGUF en llama.cpp) |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 (otra, enlazada a https://bilge.gov.tr/license) |
| Formato de pesos | safetensors (repo de 18,1 GB) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
El modelo parte de DenizDius/Bilge-9B-Talimat, derivado de BILGEM-AI/Bilge-9B-base. Sobre esa base se aplico un ajuste con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, en modalidad QLoRA en una Colab T4 con fp16 durante una epoca (1007 pasos); la model card indica que no se dispuso de A100. El conjunto de datos combino WikiRAG-TR con una mezcla de citacion y abstencion derivada de TQuAD, mas aproximadamente un 15 % de replay de conversacion en turco.

La evaluacion se realizo sobre un holdout de 500 elementos disjuntos por documento y un conjunto independiente RizgarOzan/turkish-rag-eval que no se empleo en el entrenamiento. La perdida final de entrenamiento reportada es 0.7992. La model card recomienda mantener `repetition_penalty=1.0`, indicando que valores superiores rompen sufijos, numeros y el EOS en la familia Bilge.

## Capacidades
- Generacion de texto con formato RAG: consume pasajes numerados `[Belge 1]`, `[Belge 2]` y responde citando `[Belge N]`.
- Abstencion controlada: emite la respuesta fija "Bu bilgi verilen belgelerde yer almıyor." cuando la informacion no esta en los documentos.
- Supresion de fugas de plantilla en conversacion normal: 0/50 fugas de `[Belge` en las 50 consultas de chat sin documentos evaluadas.
- Capacidad de ignorar distractor y no citar pasajes irrelevantes: 0 % de citas a distractor en la evaluacion.
- Multilingue limitado: turco e ingles; los datos de entrenamiento son principalmente en turco.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente sobre base documental: el modelo responde con citas `[Belge N]` a consultas de politicas y condiciones, lo que permite mostrar al usuario el fragmento exacto que respalda cada afirmacion y auditar el origin de la respuesta.
- Asistencia administrativa en turco: consulta sobre normativa, pliegos o expedientes indexados, donde la abstencion fija evita inventar articulos o plazos cuando la informacion no esta en los pasajes recuperados.
- Verificacion de compliance y auditoria: la metrica de 100 % de citas en WikiRAG y la ausencia de citas a distractor permiten construir pipelines donde cada salida enlaza con un documento fuente concreto.
- Q&A sobre documentacion tecnica interna: utilizacion con llama.cpp y la version Q4_K_M, que reporta la puntuacion mas alta en la evaluacion (87,2 % WikiRAG answer, 65,5 % en turkish-rag-eval), para desplegar en hardware modesto.
- Generacion de resumenes con trazabilidad: peticiones que exigen citar cada pasaje usado, reduciendo afirmaciones sin soporte documental en informes internos.
- Chat general en turco: como modelo conversacional base en una aplicacion unica, aprovechando el replay de chat (15 % del entrenamiento) y las 0/50 fugas de formato en prompts sin documentos.

## Benchmarks y rendimiento
Evaluacion determinista sin juez LLM, en T4, sobre las primeras 120 muestras del holdout de WikiRAG, el conjunto completo turkish-rag-eval (58 elementos) y 50 prompts de chat sin documentos, con `repetition_penalty=1.0`. Las ejecuciones con Transformers usaron 4 bits.

| Modelo | WikiRAG answer | WikiRAG cite | Abstain | False abstain | Distractor cite | turkish-rag-eval answer | Chat fugas `[Belge` |
|---|---|---|---|---|---|---|---|
| Bilge-9B-base | 51,1 % | 36,2 % | 96,2 % | 36,2 % | 26,6 % | 41,4 % | 27/50 |
| Bilge-9B-Talimat | 56,4 % | 31,9 % | 100 % | 6,4 % | 0 % | 39,7 % | 0/50 |
| Kıvılcım-Bilge-9B-Instruct-TR | 48,9 % | 45,7 % | 100 % | 29,8 % | 2,1 % | 34,5 % | 0/50 |
| Qwen3-8B | 79,8 % | 97,9 % | 100 % | 1,1 % | 0 % | 63,8 % | 0/50 |
| RAG-Bilge-9B | 83,0 % | 100 % | 96,2 % | 0 % | 0 % | 51,7 % | 0/50 |
| RAG-Bilge-9B Q4_K_M | 87,2 % | 100 % | 96,2 % | 0 % | 0 % | 65,5 % | 0/50 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: en bfloat16, alrededor de 18 GB de pesos mas overhead de activaciones y cache KV, por lo que necesita una GPU de 24 GB o mas en precision nativa. En 4 bits el peso ronda los 4,5-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para precision nativa con contextos largos; RTX 4090 (24 GB) para bfloat16 con contexto moderado.
- Consumo en GPU de consumo: la version Q4_K_M de aproximadamente 5,5-6 GB cabe en RTX 3070/4070, RTX 4060 Ti 16 GB y, con contexto corto, en GPUs de 8 GB.
- Opciones de despliegue: Transformers (la model card exige `transformers>=5`) y llama.cpp con el GGUF Q4_K_M; vLLM, TGI o Ollama no se mencionan en la informacion disponible, aunque el formato safetensors y la arquitectura Qwen3 los hacen candidatos a validar.
- Latencia y throughput: no disponible. El ajuste se realizo en Colab T4 y la evaluacion tambien se ejecuto en T4, pero no se publicaron cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiRAG answer | Cite | Abstain | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| RAG-Bilge-9B (este) | 9,03 B | no disponible | 83,0 % (87,2 % Q4_K_M) | 100 % | 96,2 % | bilge-community-1.0 | Hugging Face |
| Bilge-9B-Talimat | 9 B (no disponible) | no disponible | 56,4 % | 31,9 % | 100 % | no disponible | Hugging Face |
| Kıvılcım-Bilge-9B-Instruct-TR | ~9 B | no disponible | 48,9 % | 45,7 % | 100 % | no disponible | Hugging Face |
| Qwen3-8B | 8 B | no disponible | 79,8 % | 97,9 % | 100 % | no disponible | Hugging Face |

## Limitaciones y advertencias
- Es un ajuste comunitario independiente, no oficial de TÜBİTAK BİLGEM, y no ha sido aprobado ni probado por ellos; no debe atribuirse a TÜBİTAK.
- La licencia bilge-community-1.0 es una licencia "other" con condiciones propias: debe revisarse https://bilge.gov.tr/license antes de cualquier uso comercial.
- La evaluacion es pequena (120 muestras de WikiRAG, 58 de turkish-rag-eval y 50 prompts de chat), por lo que las metricas tienen alta varianza; la puntuacion Q4_K_M superior a la bfloat16 (87,2 % frente a 83,0 %) es un indicio de esa varianza.
- La tasa de abstencion es del 96,2 %, no del 100 %: existe riesgo residual de responder sin evidencia documental.
- Debe mantenerse `repetition_penalty=1.0`; valores superiores rompen sufijos, numeros y EOS, lo que puede corromper citas `[Belge N]`.
- El entrenamiento es esencialmente en turco; el soporte en ingles existe por herencia de la base, pero no hay evaluacion en ingles publicada.
- No hay datos sobre longitud de contexto, sesgos, alucinacion fuera de tarea RAG, ni sobre tool calling o razonamiento multi-paso.
- El modelo requiere `transformers>=5`, lo que puede complicar entornos con versiones fijadas.

## Enlaces
- Hugging Face: https://huggingface.co/ToprakGundogdu/Kaynakli-Bilge-9B
- Licencia: https://bilge.gov.tr/license
- Modelo base: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Conjunto de evaluacion independiente: https://huggingface.co/datasets/RizgarOzan/turkish-rag-eval
- Repo base (referenciado en la model card): BILGEM-AI/Bilge-9B-base
