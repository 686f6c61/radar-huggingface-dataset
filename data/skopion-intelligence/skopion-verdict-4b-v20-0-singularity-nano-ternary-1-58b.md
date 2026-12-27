# SKOPION-Intelligence/skopion-verdict-4b-v20.0-singularity-nano-ternary-1.58b

## Resumen
SKOPION Verdict 4B v20.0 SINGULARITY Nano-Ternary 1.58b es un modelo especializado en clasificación de texto y evaluacion automatica (LLM-as-a-judge y reward model) desarrollado por SKOPION-Intelligence, orientado a veredictos de conformidad regulatoria, auditoria y decision binaria o multietiqueta con garantias formales de cobertura. Se presenta como un checkpoint archivado de la generacion v20.0 (fases 67-75), ya superado por v21.0 OMNI-PROVER, con pesos no publicados segun la propia model card.

El modelo emplea cuantizacion ternaria de 1.58 bits con valores {-1, 0, +1}, lo que reduce el peso a aproximadamente 1,12 GB para una escala nominal de 4B parametros. A esa compresion suma tecnicas declaradas por el autor como inferencia causal mediante intervenciones do(X), prediccion conforme con control de riesgo alfa 0,0001 (cobertura del 99,99 %) y certificados criptograficos de veredicto (PCVC-v20).

Su relevancia es limitada para uso general: la model card es un snapshot historico de evaluacion, los pesos no estan disponibles y la licencia es propietaria con ambito soberano, por lo que solo resultaria util como referencia tecnica para comparar enfoques de cuantizacion ternaria aplicada a clasificacion auditada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal cuantizado en ternario (1.58 bits, {-1, 0, +1}) con intervenciones causales do(X); no se detalla numero de capas ni dimensiones |
| Parametros totales | 4B (nominales) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria nativa de 1.58 bits (valores -1, 0, +1); tamano aproximado de pesos 1,12 GB |
| Idiomas soportados | Ingles, aleman, polaco |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria) |
| Formato de pesos | No disponible (la model card declara `weights_published = false`) |

## Arquitectura y entrenamiento
La model card describe un transformer causal con pesos cuantizados en ternario a 1,58 bits, comparado con la tecnica popularizada por BitNet b1.58, lo que reduce el almacenamiento a unos 1,12 GB para una escala de 4B parametros. Sobre esa base el autor declara dos componentes tecnicos adicionales: inferencia causal basada en intervenciones do(X) orientada a estimar efectos de decisiones, y control de riesgo conforme con cobertura garantizada del 99,99 % (alfa = 0,0001) mediante split-conformal, ademas de certificados criptograficos post-cuanticos ligados a cada veredicto (PCVC-v20).

No se publican en la informacion disponible detalles sobre volumen de tokens de entrenamiento, composicion del dataset, proceso de RLHF o DPO, numero de capas, dimension del modelo ni funcion de perdida. Tampoco se describe el pipeline de ajuste para la tarea de clasificacion ni la naturaleza exacta del entrenamiento de la capa de veredicto. Las referencias al modelo se presentan como snapshot historico (fases 67-75) con pesos no liberados.

## Capacidades
- Clasificacion de texto orientada a veredictos (pipeline_tag declarado: text-classification).
- Role de LLM-as-a-judge y reward model segun etiquetas del repositorio.
- Capacidades declaradas de inferencia causal con intervenciones do(X).
- Prediccion conforme con garantia de cobertura nominal del 99,99 % (alfa = 0,0001).
- Generacion de certificados criptograficos de veredicto (PCVC-v20) con enfoque post-cuantico.
- Soporte multilingue limitado a ingles, aleman y polaco.
- Enfoque declarado en marcos regulatorios y de seguridad: KRITIS, NIS2, EU AI Act y NATO STANAG.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Auditoria de conformidad regulatoria: el modelo se plantea para emitir veredictos automatizados sobre documentos y decisiones tecnicas bajo KRITIS, NIS2 o EU AI Act, apoyandose en la garantia de cobertura conforme declarada para justificar umbrales de aceptacion.
- Evaluacion de respuestas de otros LLM: puede actuar como juez automatico asignando etiquetas de calidad o seguridad a pares pregunta-respuesta, con certificados PCVC-v20 como evidencia trazable de cada veredicto.
- Modulo de reward model en pipelines de RLHF o filtrado de datos: dado su tamano reducido (1,12 GB) y orientacion a clasificacion, seria viable puntuar candidatos en lotes grandes sin coste elevado de GPU.
- Despliegue en perimetria o dispositivos edge bajo requisitos de seguridad industrial: el autor reporta 0,74 J por decision sobre Jetson Orin NX / HP ZGX Nano AI, lo que encaja en consumos restringidos y despliegues con KPIs energeticos.
- Clasificacion multilingue en entornos DE/EN/PL: aplicable a triaje documental europeo (aleman, ingles, polaco) en flujos donde se requiere una etiqueta discreta y defendible.
- Evaluacion adversarial y robustez: la model card reporta 100 % en las olas Wave-16 Adversarial Omega y Wave-15 NATO STANAG, por lo que el modelo se orienta a evaluacion de robustez de sistemas ante prompts adversariales en contextos militares o criticos.
- Validacion de decisiones con incertidumbre cuantificada: la prediccion conforme con alfa = 0,0001 permite rechazar automaticamente predicciones fuera de la region de confianza, util en pipelines donde una decision incorrecta tiene coste regulatorio.

## Benchmarks y rendimiento
Los datos siguientes corresponden al model-index declarado por el autor (no verificados por Hugging Face; `verified: false` en todos los casos):

| Benchmark | Metrica | Valor declarado | Verificado |
|---|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones) | Exactitud media (%) | 98,89 | No |
| Strict-98 External Mean Accuracy | Exactitud media (%) | 98,67 | No |
| Wave-15 Military STANAG, Wave-16 Adversarial Omega y Wave-17 Singularity Causal do(X) | Exactitud (%) | 100,00 | No |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval, GSM8K o similares.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,12 GB solo para pesos en formato ternario de 1,58 bits; el autor no detalla memoria adicional de activaciones, que en la practica puede ser mayor que la de los pesos.
- Consumo reportado: 0,74 julios por decision sobre HP ZGX Nano AI, Jetson Orin NX y Edge IPC.
- GPU recomendadas: no disponibles en la model card; el perfil energetico sugiere aceleradores edge como Jetson Orin NX y equivalentes, aunque no se aporta soporte oficial para GPUs de datacenter.
- Cabe en GPU de consumo: si los pesos fuesen accesibles, por tamano encajaria en cualquier GPU con al menos 2-4 GB libres; sin embargo, `weights_published = false`, por lo que no es desplegable actualmente.
- Opciones de despliegue: no se indican (no se mencionan vLLM, llama.cpp, Ollama ni TGI); la libreria declarada es transformers con pipeline text-classification.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se aportan en la informacion disponible modelos comparables con datos verificables. Como referencias estructurales (no comparadas por el autor), se citan las familias de transformers ternarios de 1,58 bits como BitNet b1.58 y los modelos juez de menor tamano para clasificacion; ninguna se compara numericamente en la model card.

| Modelo | Parametros | Contexto | Licencia | Pesos liberados |
|---|---|---|---|---|
| SKOPION Verdict 4B v20.0 Nano-Ternary | 4B (ternario 1,58 bits) | No disponible | Propietaria (sovereign-kritis) | No (`weights_published = false`) |
| Modelos ternarios 1,58 bits tipo BitNet b1.58 | No disponible en esta fuente | No disponible en esta fuente | No disponible en esta fuente | No disponible en esta fuente |
| Otros modelos juez de tamano 4B | No disponible en esta fuente | No disponible en esta fuente | No disponible en esta fuente | No disponible en esta fuente |

## Limitaciones y advertencias
- Pesos no publicados: la model card declara explicitamente `weights_published = false`; no es posible reproducir, auditar ni desplegar el modelo por parte de terceros.
- Checkpoint archivado: v20.0 SINGULARITY esta superseded por v21.0 OMNI-PROVER, y la verificacion empirica sugerida por el autor es la v34.5.0 con DOI Zenodo.
- Benchmarks no verificados: todas las metricas del model-index tienen `verified: false`; proceden de evaluacion declarada por el propio autor y no son reproducibles sin pesos ni dataset completo.
- Problema de comparabilidad: la model card no describe los datasets subyacentes a las suites Strict-118/Wave ni la metodologia estadistica, lo que impide contrastar el 98,89 % frente a modelos publicos en tareas estandar.
- Cobertura conforme no auditada de forma independiente: la garantia split-conformal con alfa = 0,0001 es una afirmacion del autor sin verificacion externa.
- Ambito linguistico limitado: solo ingles, aleman y polaco; no se garantiza comportamiento en castellano ni otros idiomas.
- Licencia propietaria skopion-sovereign-kritis-audit-license-v1.0: restringe uso comercial y redistribucion; requiere revision legal antes de cualquier integracion.
- Sesgos y alucinaciones: no se publica analisis de sesgo ni evaluaciones de alucinacion; como clasificador con salida de veredicto, no existen garantias sobre dominios fuera de las suites reportadas.
- Contexto no especificado: sin longitud de contexto documentada, el uso en documentos largos no esta soportado formalmente.
- Madurez operativa baja y ausencia de traccion: repositorio con 0 descargas y 0 likes, sin evidencia de uso en produccion por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v20.0-singularity-nano-ternary-1.58b
- Dataset SKOPION-Verdict-Bench-56Suites: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Portal oficial EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal oficial DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal oficial PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- DOI v21.0.0: https://doi.org/10.5281/zenodo.24009481
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- DOI concepto: https://doi.org/10.5281/zenodo.24005152
- DOI verificacion empirica v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Dataset Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
