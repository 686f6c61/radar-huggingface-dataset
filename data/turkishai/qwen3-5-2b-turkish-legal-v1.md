# turkishai/Qwen3.5-2B-Turkish-Legal-v1

## Resumen

Qwen3.5-2B-Turkish-Legal-v1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-2B especializado en derecho turco, publicado originalmente por sinanelms y redistribuido como espejo de comunidad por la organizacion turkishai. Con 1.881.825.088 parametros, el modelo resuelve la necesidad de un asistente conversacional en turco capaz de responder consultas juridicas, analizar casos y trabajar con tecnicas de recuperacion aumentada (RAG) sobre normativa turca.

El entrenamiento combina SFT enmascarado solo en turnos de asistente sobre 18.098 filas con un r=64, seguido de DPO sobre 3.450 pares de correcciones reales con r=32. El autor reporta una puntuacion global del 65,00 % en una evaluacion de 9 suites, con un 67,45 % en modo Hybrid RAG v5 y un 62,55 % sin RAG.

Es relevante ahora porque el ecosistema de modelos legales abiertos en turco es muy limitado y este checkpoint, con licencia Apache 2.0 y menos de 2.000 millones de parametros, puede ejecutarse en GPU de consumo, lo que facilita desplegar asistentes juridicos on-premise en despachos o entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, tipo `qwen3_5_text` (según tags del Hub); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; existe repositorio GGUF del autor original |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta en dos fases. La primera es un SFT enmascarado solo en turnos de asistente sobre 18.098 filas del corpus Turkish Legal Arena Full, con rango LoRA r=64. La segunda es un DPO entrenado sobre 3.450 pares de correcciones reales, con rango r=32. Los tags del repositorio indican tambien el uso de RAFT (recuperacion aumentada durante el ajuste), coherente con las evaluaciones con y sin RAG que publica el autor.

No se publican detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas adicionales como decodificacion especulativa. El pipeline declarado es `text-generation` con libreria `transformers`, y el tamaño del repositorio es de 3,8 GB.

## Capacidades

- Generacion de texto conversacional en turco con dominio juridico (hukuk).
- Respuesta a preguntas legales abiertas (OpenQA), con mejor rendimiento cuando se combina con RAG.
- Analisis de casos y situaciones practicas (suites Enes Vaka y Enes Bilgi).
- Razonamiento juridico tipo NLI sobre textos comerciales (Ticari Legal-NLI).
- Resolucion de preguntas de opcion multiple del MMLU en su bloque de derecho.
- Integracion con pipelines de recuperacion aumentada (RAFT/Hybrid RAG v5).
- Capacidad de rechazo de casos fabricados en modo adversarial con RAG (tasa de deteccion del 87,50 %).
- Capacidades de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Asistente juridico conversacional para despachos en Turquia: el modelo responde consultas multi-turno en turco y puede desplegarse on-premise con 2.000 millones de parametros, lo que reduce el coste y mantiene los datos del cliente dentro de la infraestructura del bufete.
- Busqueda semantica sobre jurisprudencia con RAG: los resultados de la suite Hybrid RAG v5 muestran una mejora de 12,07 puntos en OpenQA (81,30 % frente a 69,23 %) al conectar el modelo a un retriever de normativa, por lo que es adecuado como generador final en un pipeline RAG legal.
- Clasificacion de texto comercial (NLI): con un 75,33 % en la suite Ticari Legal-NLI 150, puede usarse para identificar relaciones de inferencia entre clausulas o apartados contractuales.
- Apoyo academico para estudiantes de Derecho: el 22,68 % en TRLawBench 97 OSYM y el 61,67 % en MMLU Hukuk lo hacen util como tutor interactivo en preparacion de examenes, siempre con supervision.
- Filtrado y deteccion de alucinaciones en produccion juridica: la tasa de deteccion adversarial del 87,50 % con RAG permite montar una capa de control que marque respuestas no respaldadas por las fuentes recuperadas.
- Asistente de atencion inicial a ciudadanos en portales de servicios legales: puede gestionar preguntas frecuentes y derivar casos complejos, ya que su tamaño permite servir varias instancias concurrentes en una sola GPU.
- Base para fine-tuning vertical en subdominios del derecho turco: al estar bajo Apache 2.0 y ser un modelo pequeno, es una base practica para entrenar variantes especificas (laboral, fiscal, penal) con costes de entrenamiento bajos.

## Benchmarks y rendimiento

El autor publica una evaluacion de 9 suites en la model card:

| Metrica | Resultado |
|---|---:|
| Overall Score | 65,00 % |
| No-RAG Composite | 62,55 % |
| Hybrid RAG v5 | 67,45 % |
| Val BPB | 0,6375 |
| Turkish Fertility (tok/100ch) | 32,35 |
| 649 Non-OSYM Overall | 55,27 % |
| Enes Bilgi 100 | 74,00 % |
| Enes Vaka 100 | 60,00 % |
| Ticari Legal-NLI 150 | 75,33 % |
| MMLU Hukuk 227 | 61,67 % |
| OpenQA No-RAG | 69,23 % |
| OpenQA Hybrid RAG v5 | 81,30 % |
| Master Strat200 No-RAG | 69,81 % |
| Master Strat200 Hybrid RAG v5 | 74,83 % |
| Adversarial Catch Rate (RAG) | 87,50 % |
| Casos fabricados detectados (total de 12) | 12 |
| TRLawBench 97 OSYM | 22,68 % |

Las suites de memoria de la HMK (72 preguntas) muestran resultados muy bajos: 5,35 % sin RAG y 24,99 % con Hybrid RAG v5. No se han publicado resultados de benchmarks estandar para modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16/fp16, los 1.881.825.088 parametros ocupan aproximadamente 3,7 GB de pesos, mas overhead de activaciones y cache KV; en GGUF Q4 el peso ronda los 1,1-1,2 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para produccion; RTX 4090 y RTX 3090 (24 GB) con holgura amplia.
- GPU de consumo: cabe en RTX 4080, RTX 4070 Ti, RTX 3080 (10-16 GB) e incluso RTX 4060 Ti 16 GB; con cuantizacion Q4 puede ejecutarse en GPU de 8 GB.
- Despliegue: vLLM, TGI y llama.cpp/Ollama (via el repositorio GGUF del autor original `sinanelms/Qwen3.5-2B-Turkish-Legal-v1-GGUF`); tambien compatible con endpoints estandar del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Turkish-Legal-v1 (este) | 1.881.825.088 | no disponible | Legal turco | Apache 2.0 | HF (espejo + original + GGUF) |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | Generalista multilingue | Apache 2.0 | HF |
| Otros modelos legales turcos abiertos | no disponible | no disponible | Legal turco | no disponible | no disponible |

No se dispone de datos publicados para comparar con otros modelos legales turcos de tamano similar.

## Limitaciones y advertencias

- El rendimiento en tareas de memoria normativa es muy bajo: 5,35 % sin RAG en HMK 72 y 24,99 % con RAG, lo que sugiere que el modelo no retiene articulado legal especifico y depende de la recuperacion externa.
- Las metricas publicadas proceden del propio autor y no estan auditadas de forma independiente.
- El modelo es monoidioma (turco); las respuestas en otros idiomas probablemente degradadas y no se han evaluado.
- Riesgo de alucinacion juridica: en los casos adversariales con RAG se detectaron 12 casos fabricados sobre el total evaluado; sin RAG no hay datos de proteccion.
- No se indica la longitud de contexto soportada, lo que impide fijar limites seguros para consultas largas o documentos completos.
- La salida corresponde a "orientacion informativa", no a asesoria legal; conviene marcar las respuestas con advertencia legal y revision humana en cualquier uso productivo.
- Es un espejo de comunidad: los pesos no se han modificado, pero la responsabilidad de la evaluacion y el mantenimiento recae en el autor original (sinanelms).
- Al ser un ajuste con LoRA (r=64 y r=32), no se publica si los adaptadores se han fusionado en los pesos finales o si la calidad depende del procedimiento de fusion; el repo pesa 3,8 GB con safetensors, compatible con pesos ya fusionados.

## Enlaces

- Repositorio del espejo: https://huggingface.co/turkishai/Qwen3.5-2B-Turkish-Legal-v1
- Repositorio original: https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1
- Repositorio GGUF del autor original: https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1-GGUF
- Revision citada: https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1/tree/dc7d5d45938b1cc66686e8e69ab488a98496a2d1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
