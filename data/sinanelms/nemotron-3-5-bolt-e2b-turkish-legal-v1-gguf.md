# sinanelms/Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1-GGUF

## Resumen

Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1-GGUF es una coleccion de cuantizaciones GGUF (Q8_0, Q5_K_M y Q4_K_M) de un ajuste fino en turco y dominio legal del modelo NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 de NVIDIA. El autor del ajuste y de las cuantizaciones es el usuario sinanelms. El modelo esta especializado en generacion de texto conversacional en turco para tareas juridicas, y segun su model card se ha entrenado con DPO (Direct Preference Optimization) sobre el modelo base.

La relevancia de esta ficha radica en que cubre un nicho muy concreto: asistencia legal en turco con decodificacion local mediante GGUF. El modelo base pertenece a la familia Nemotron 3.5 Bolt de NVIDIA, con aproximadamente 4,63 mil millones de parametros en los pesos completos segun los metadatos del Hub, y el ajuste incorpora evaluaciones especificas de dominio (HMK, TRLawBench, MMLU Hukuk, Legal-NLI y pruebas de RAG hibrido). El repositorio ocupa 12,0 GB y se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nemotron 3.5 Bolt de NVIDIA; detalles internos no disponibles) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, derivado de la familia Nemotron 3.5 Bolt de NVIDIA. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones), por lo que solo puede confirmarse que se trata de un modelo de generacion de texto de aproximadamente 4,63 mil millones de parametros.

El ajuste se ha realizado sobre datos en turco y de dominio legal, segun las etiquetas del repositorio (turkish, legal, hukuk, dpo). La presencia de la etiqueta dpo indica que se aplico Direct Preference Optimization, aunque la model card no especifica el volumen de datos, la composicion del dataset ni el numero de tokens de entrenamiento. Si se documentan metricas de evaluacion especificas del ajuste, como la fertilidad turca (31,09 tokens por cada 100 caracteres) y el BPB de validacion (0,5620). Las cuantizaciones GGUF se han generado a partir del checkpoint afinado en BF16.

## Capacidades

- Generacion de texto conversacional en turco, orientada a consultas y razonamiento juridico.
- Respuesta a preguntas de conocimiento legal en turco (evaluada en pruebas como Enes Bilgi 100 y MMLU Hukuk 227).
- Analisis de casos y escenarios legales (evaluada en Enes Vaka 100 y Ticari Legal-NLI 150).
- Razonamiento aumentado por recuperacion (RAG) en modo hibrido, con mejoras documentadas frente a la inferencia sin RAG en varias pruebas.
- Comportamiento robusto ante consultas adversariales en contexto RAG (tasa de deteccion del 100 % en la prueba Adversarial Catch Rate RAG).
- Formato conversacional compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistencia juridica conversacional en turco: el modelo puede mantener dialogos multi-turno sobre cuestiones de derecho turco, apoyandose en su ajuste DPO para respuestas alineadas con preferencias humanas en el dominio legal.
- Sistemas de preguntas y respuestas legales con RAG: segun las metricas de la model card, el rendimiento en OpenQA sube del 71,48 % sin RAG al 84,49 % con RAG hibrido v5, lo que lo hace adecuado para pipelines que recuperan normativa o jurisprudencia antes de generar la respuesta.
- Analisis de casos y escenarios hipoteticos: con un 46,00 % en Enes Vaka 100 y un 67,33 % en Ticari Legal-NLI 150, puede emplearse como asistente de primera linea para clasificar y resumir supuestos legales antes de la revision humana.
- Clasificacion de relaciones de inferencia legal (NLI): util en tareas de verificacion de coherencia entre premisas normativas y afirmaciones, por ejemplo en sistemas de control de calidad documental.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF con cuantizaciones Q4_K_M, Q5_K_M y Q8_0, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU de datacenter, algo relevante para despachos o entornos con requisitos de confidencialidad.
- Evaluacion de robustez y filtrado de alucinaciones en pipelines legales: la tasa de deteccion adversarial del 100 % en RAG y el registro de 9 casos fabricados en las pruebas permiten integrarlo en flujos con verificacion posterior.
- Generacion de borradores de documentos legales en turco: el modelo puede redactar textos preliminares que despues se revisan por un profesional, aprovechando su especializacion linguistica y de dominio.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (no se dispone de comparativas con otros modelos en la informacion proporcionada):

| Metrica | Resultado |
|---|---:|
| Val BPB | 0,5620 |
| Turkish Fertility (tok/100ch) | 31,09 |
| 649 Non-OSYM Overall (%) | 52,02 |
| Enes Bilgi 100 (%) | 71,00 |
| Enes Vaka 100 (%) | 46,00 |
| Ticari Legal-NLI 150 (%) | 67,33 |
| MMLU Hukuk 227 (%) | 64,76 |
| HMK 72 No-RAG (%) | 11,00 |
| HMK 72 Hybrid RAG v5 (%) | 29,28 |
| TRLawBench 97 OSYM (%) | 18,56 |
| OpenQA No-RAG (%) | 71,48 |
| OpenQA Hybrid RAG v5 (%) | 84,49 |
| Master Strat200 No-RAG (%) | 72,65 |
| Master Strat200 Hybrid RAG v5 (%) | 75,04 |
| Adversarial Catch Rate RAG (%) | 100,00 |
| Fabricated Cases (total) | 9 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia orientativa para un modelo de aproximadamente 4,63 mil millones de parametros en GGUF, las cuantizaciones Q4_K_M, Q5_K_M y Q8_0 suelen requerir del orden de 3 a 6 GB de VRAM, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponible. El modelo base es de NVIDIA y el formato GGUF permite ejecucion en CPU y en GPU de consumo, pero la model card no especifica GPUs recomendadas.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el formato GGUF y el tamano del modelo son compatibles con GPUs de consumo habituales, pero no se aportan datos concretos.
- Opciones de despliegue: llama.cpp y Ollama son los motores habituales para GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar, aunque no se detallan motores concretos como vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo se puede situar frente a otros ajustes legales en turco o frente al propio checkpoint base nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, pero no hay cifras publicadas en esta ficha para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1-GGUF | ~4,63 B | no disponible | openmdw-1.1 | GGUF | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | ~4,63 B (base) | no disponible | no disponible | BF16 | Hugging Face |
| Otros modelos legales en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un ajuste en turco y dominio legal, su comportamiento fuera de ese dominio o idioma no esta evaluado.
- Riesgo de alucinacion: la model card registra 9 casos fabricados (Fabricated Cases) en las pruebas, lo que indica que el modelo puede generar contenido legal inexacto o inventado; requiere verificacion humana en contextos profesionales.
- Rendimiento limitado en pruebas sin RAG: HMK 72 No-RAG obtiene un 11,00 % y TRLawBench 97 OSYM un 18,56 %, lo que sugiere que el modelo depende fuertemente de la recuperacion de contexto para tareas normativas complejas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el modelo esta orientado exclusivamente al turco (idioma declarado: tr), por lo que su uso en otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia OpenMDW-1.1 debe revisarse antes de uso comercial, ya que no se detallan en la informacion proporcionada las condiciones concretas de atribucion o redistribucion.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado detalles de entrenamiento (datos, tokens, hiperparametros), lo que dificulta auditar su procedencia y reproducibilidad.
- El modelo es una cuantizacion GGUF de un ajuste fino de terceros sobre un modelo de NVIDIA; la calidad final depende tanto del ajuste como del proceso de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sinanelms/Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1-GGUF
- Repositorio del ajuste en BF16: https://huggingface.co/sinanelms/Nemotron-3.5-Bolt-E2B-Turkish-Legal-v1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia OpenMDW-1.1: no se proporciona enlace directo en la informacion disponible.
