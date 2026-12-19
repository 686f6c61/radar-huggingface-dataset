# sinanelms/Qwen3.5-2B-Turkish-Legal-v1

## Resumen

Qwen3.5-2B-Turkish-Legal-v1 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sinanelms, orientado a generacion de texto en el dominio juridico turco. El modelo parte de una arquitectura transformer de la familia Qwen3.5 con aproximadamente 1.881 millones de parametros totales (segun metadatos del Hub), y ha sido especializado mediante SFT con mascara solo en el turno del asistente y DPO con correcciones reales, lo que lo hace adecuado para tareas de asistencia legal conversacional en turco.

Su relevancia radica en que aborda un nicho poco cubierto: modelos pequenos (2B) especializados en derecho turco, con evaluacion propia en 9 suites que incluyen tareas de RAG hibrido, NLI legal, preguntas tipo examen OSYM y deteccion adversarial. Al estar bajo licencia Apache 2.0 y con version GGUF publicada, resulta desplegable en hardware modesto, lo que facilita su uso en entornos de investigacion o prototipos de asistencia juridica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1.88B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe repo GGUF (cuantizaciones concretas no detalladas) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-2B, un transformer de ~1.88B parametros. El ajuste fino se realizo en dos fases segun la model card: primero un SFT con mascara solo en el turno del asistente ("Assistant-Only Masked SFT") sobre 18.098 filas del dataset Turkish Legal Arena, con rango LoRA r=64; despues un DPO con 3.450 pares de correcciones reales, con rango r=32. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la referencia al Turkish Legal Arena.

La combinacion SFT + DPO busca alinear las respuestas hacia correcciones consideradas de mayor calidad en el dominio legal turco. La model card reporta metricas de evaluacion propias (9 suites) que incluyen BPB de validacion (0.6375), fertilidad turca (32.35 tokens/100 caracteres) y diversos tests de conocimiento legal, aunque no se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en turco, orientada al dominio juridico.
- Razonamiento y respuesta a preguntas legales (evaluado en MMLU Hukuk, Enes Bilgi, Enes Vaka, Ticari Legal-NLI).
- Integracion con pipelines RAG: la model card reporta mejoras notables con "Hybrid RAG v5" en varias suites (por ejemplo, OpenQA pasa de 69.23% sin RAG a 81.30% con RAG).
- Soporte de evaluacion adversarial: tasa de deteccion del 87.50% en RAG adversarial.
- Capacidad multilingue limitada al turco segun los metadatos (`language: tr`).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia legal conversacional en turco: el modelo puede mantener dialogos multi-turno sobre consultas juridicas generales, aprovechando el ajuste SFT + DPO para respuestas alineadas con correcciones reales del dominio.
- Sistemas RAG sobre legislacion turca: la model card muestra mejoras consistentes al combinar el modelo con recuperacion hibrida (OpenQA 81.30%, Master Strat200 74.83%), por lo que es adecuado como generador en pipelines RAG legales.
- Clasificacion y NLI legal: con un 75.33% en Ticari Legal-NLI 150, puede emplearse para tareas de inferencia de relacion textual entre documentos comerciales o contractuales.
- Preparacion de examenes juridicos turcos: el modelo reporta 22.68% en TRLawBench 97 OSYM y 61.67% en MMLU Hukuk 227, lo que lo hace util como apoyo de estudio o generacion de preguntas de practica, con supervision humana.
- Deteccion de casos fabricados en respuestas legales: la tasa de captura adversarial del 87.50% sugiere uso como filtro o segunda capa de verificacion en sistemas de QA legal.
- Prototipos de bajo coste en hardware consumer: al ser un modelo de ~1.88B con version GGUF, puede desplegarse en estaciones de trabajo modestas para pruebas de concepto de asistencia juridica antes de escalar a modelos mayores.
- Analisis de documentos contractuales con contexto recuperado: combinado con un recuperador, puede resumir o responder preguntas sobre clausulas, aunque con las limitaciones de contexto no documentadas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (porcentajes salvo indicacion):

| Metrica | Resultado |
|---|---|
| Overall Score | 65.00% |
| Hybrid RAG v5 | 67.45% |
| No-RAG Composite | 62.55% |
| Val BPB | 0.6375 |
| Turkish Fertility (tok/100ch) | 32.35 |
| 649 Non-OSYM Overall | 55.27% |
| Enes Bilgi 100 | 74.00% |
| Enes Vaka 100 | 60.00% |
| Ticari Legal-NLI 150 | 75.33% |
| MMLU Hukuk 227 | 61.67% |
| HMK 72 No-RAG | 5.35% |
| HMK 72 Hybrid RAG v5 | 24.99% |
| TRLawBench 97 OSYM | 22.68% |
| OpenQA No-RAG | 69.23% |
| OpenQA Hybrid RAG v5 | 81.30% |
| Master Strat200 No-RAG | 69.81% |
| Master Strat200 Hybrid RAG v5 | 74.83% |
| Adversarial Catch Rate RAG | 87.50% |
| Fabricated Cases (total) | 12 |

No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~1.88B en fp16 se situaria en torno a 4 GB de pesos, y en cuantizaciones GGUF de 4 bits aproximadamente 1-1.5 GB, aunque estos calculos no los proporciona la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano (~1.88B) y la existencia de repo GGUF, pero no se confirma en la documentacion.
- Opciones de despliegue: transformers (libreria declarada); repo GGUF disponible para llama.cpp/Ollama y similares; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B comparte arquitectura y tamano (~1.88B), pero no se han publicado metricas comparativas en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B-Turkish-Legal-v1 | ~1.88B | No disponible | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen/Qwen3.5-2B (base) | ~1.88B | No disponible | No disponible en la informacion | HF |
| Alternativas legales en turco | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: la propia evaluacion reporta 12 "Fabricated Cases" en el conjunto evaluado, lo que indica que el modelo puede inventar casos o referencias legales; requiere verificacion humana en produccion.
- Rendimiento bajo en tareas tipo examen OSYM (22.68% en TRLawBench 97) y en HMK 72 (5.35% sin RAG, 24.99% con RAG), lo que sugiere limitaciones importantes en razonamiento juridico complejo.
- Limitacion idiomatica: el modelo esta orientado exclusivamente al turco (`language: tr`); su rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-2B.
- Caveat de produccion: las metricas son autoinformadas por el autor y no han sido verificadas de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados que requieran invocacion de herramientas sin capas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1
- Repo GGUF: https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
