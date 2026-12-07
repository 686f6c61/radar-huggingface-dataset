# thurstonpowers/xll-laya-verifier

## Resumen

XLL Laya Verifier v1.1 es un modelo de clasificación de texto especializado en la verificación de aserciones SPO (sujeto-predicado-objeto) orientadas a actores, extraídas de estatutos y reglamentos de Estados Unidos. Es un fine-tune de parámetros completos sobre Laya (421M de parámetros, backbone ModernBERT-large), desarrollado por el usuario thurstonpowers. Resuelve un problema concreto: dada una sección fuente y una aserción candidata (actor → relación → objetivo), devuelve tres veredictos calibrados de tipo noul (probabilidad de verdadero/falso) sobre dirección de roles, soporte de la afirmación y preservación del alcance normativo.

El modelo está diseñado para emparejarse con XLL SPO Nemotron 4B, que se encarga de extraer las relaciones candidatas; el verificador las valida. La versión v1.1 introduce un contrato de tres preguntas que rompe con la revisión anterior de una sola pregunta (`claim_stated`), por lo que las campañas que citaban el checkpoint `laya-2ep` deben consultar el historial git.

Es relevante para pipelines de auditoría normativa y fact-checking legal, donde se necesita comprobar si una relación extraída por un LLM respeta roles semánticos, modalidad, negación y restricciones de alcance de la fuente original. Corre en CPU y su licencia Apache 2.0 facilita la integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large como backbone de Laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | convaiinnovations/laya |
| Libreria | laya |
| Tamano del repo | 1.7 GB |
| Dataset de entrenamiento | thurstonpowers/xll-spo-verifier (split v1.1/laya/) |
| Fecha de creacion | 2026-10-07 |
| Ultima actualizacion | 2026-11-18 |

## Arquitectura y entrenamiento

El modelo parte de Laya, un backbone ModernBERT-large de 421M de parámetros, y se somete a un fine-tune de parámetros completos. La tarea es de clasificación multi-pregunta: en una sola pasada forward el modelo responde a tres preguntas congeladas (`direction_correct`, `claim_supported`, `scope_preserved`) y emite para cada una un valor noul, es decir, una probabilidad calibrada de que la respuesta sea verdadera. Las preguntas canónicas se distribuyen en `questions.json` con un SHA-256 canónico `d24107da8afca6260de1366b7a17e6a857b1e3a9e06b436ce9fffacfed993962` y un SHA-256 de fichero crudo `1de33a92f9a0a9b33a757d308620484cba6982980395d9b86c61d8ed13737469`, byte-idénticas a las usadas en entrenamiento.

El entrenamiento se realizó en una flota DGX Spark con entrenamiento de parámetros completos y ritmo térmico (pausa a 87 °C, reanudación a 80 °C), micro-batch 1 y batch efectivo 64. Se usaron 61.279 filas de entrenamiento (34.193 únicas) y 2.104 de desarrollo, con splits disjuntos por grupo de parte del CFR y deduplicación exacta de payloads; los gold contradictorios se rechazaron. Se completó 1 época de las 2 previstas por parada temprana del operador; después del checkpoint se aplicó calibración sobre 4.767 ítems con grupos de fuente disjuntos, finalizando el 2026-10-12. La evaluación calibrada se hizo sobre `DEV_EVAL.json` (6.312 ítems, disjuntos por grupo de fuente).

## Capacidades

- Verificación de aserciones SPO orientadas a actores: evalúa dirección de roles semánticos (sujeto, predicado, objetivo, receptor).
- Comprobación de soporte completo de la afirmación: roles, acción, modalidad, negación y significado del objetivo.
- Preservación de alcance: condiciones, excepciones, aplicabilidad, cantidades y alternativas AND/OR de la fuente.
- Emisión de tres veredictos noul calibrados en una sola pasada forward.
- Clasificación de texto en inglés sobre fuentes legales (estatutos y reglamentos federales de EE. UU.).
- Ejecución en CPU, sin requisito de GPU.
- Integración con el extractor XLL SPO Nemotron 4B como etapa previa del pipeline.
- Soporte de bandas de decisión heurísticas (fail si algún noul < 0,5; flag si < 0,65; pass en caso contrario).

## Casos de uso

- Auditoría de extracción de relaciones legales: tras ejecutar XLL SPO Nemotron 4B sobre una sección del eCFR, el verificador comprueba si la relación extraída respeta la dirección de roles y el alcance; las que fallan se enrutan a revisión humana.
- Control de calidad en pipelines de knowledge graph normativo: se valida cada tripleta actor-relación-objetivo antes de insertarla en el grafo, reduciendo falsos positivos del extractor.
- Fact-checking de resúmenes regulatorios: dado un resumen generado por un LLM y la sección fuente, se verifica si cada afirmación está soportada y conserva las restricciones originales.
- Detección de cambios de modalidad o negación: el verificador detecta si una extracción convierte un "may" en un "shall" o pierde una negación, un error frecuente en pipelines legales.
- Preprocesado para asesoría de cumplimiento: se filtran aserciones mal formadas antes de que lleguen a un sistema de consulta o a un revisor jurídico.
- Investigación en verificación de hechos: sirve como componente de referencia en experimentos de atribución y verificación de afirmaciones sobre corpus legales, con contrato reproducible y hashes verificables.
- Despliegue en entornos sin GPU: al correr en CPU, puede integrarse en servicios de validación batch o en CI/CD para auditar extracciones de forma periódica.

## Benchmarks y rendimiento

Evaluación calibrada sobre `DEV_EVAL.json` (6.312 ítems, disjuntos por grupo de fuente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,949 |
| Confianza media | 0,968 |
| ECE | 0,019 |
| Brier | 0,091 |
| Brier top-1 | 0,0455 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo corre en CPU según la model card.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en GPU consumer: previsiblemente sí por tamaño (421M de parámetros, repo de 1,7 GB), aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `laya` (carga vía `laya.load`), con `snapshot_download` de `huggingface_hub` para fijar la revisión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (verificadores de aserciones legales con backbone ModernBERT) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Solo verifica afirmaciones enviadas; no detecta relaciones que nunca se enviaron (el soporte de una aserción no equivale a completitud de la sección).
- Entrenado con fuentes federales de EE. UU. (datos docentes eCFR/GPO); Connecticut se usa aguas abajo, no en entrenamiento.
- Los veredictos de alcance y roles son juicios del modelo sobre evidencia citada; los flujos de adjudicación deben tratar flags y fails como colas de revisión, no como verdad absoluta.
- Aviso de calibración: la temperatura noul ajustada se saturó en el límite superior de su rango [0,5, 5] y el runtime de laya reporta algunas entradas de temperatura fuera del intervalo válido (sustituidas por 0,5); tratar las confianzas como aproximadamente calibradas y usar bandas de umbral en lugar de interpretación directa de la confianza.
- Solo soporta inglés.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la procedencia de los pesos (`WEIGHTS_PROVENANCE.json`) y la cadena de verificación antes de desplegar.
- Breaking change: la v1.1 no es compatible con la revisión anterior de una sola pregunta (`claim_stated`); las campañas que citan `checkpoint laya-2ep` deben recuperarla del historial git.
- Solo se completó 1 época de 2 planificadas por parada temprana del operador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-laya-verifier
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Extractor emparejado XLL SPO Nemotron 4B: https://huggingface.co/thurstonpowers/xll-spo-nemotron-4b
- Dataset de replicación: https://huggingface.co/datasets/thurstonpowers/xll-spo-verifier
