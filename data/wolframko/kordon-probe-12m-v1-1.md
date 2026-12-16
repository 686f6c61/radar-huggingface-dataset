# wolframko/Kordon-Probe-12M-v1.1

## Resumen

Kordon-Probe-12M-v1.1 es un modelo de etiquetado de tokens (token classification) especializado en deteccion de informacion personal identificable (PII) y secretos en texto, desarrollado por el usuario wolframko. No es un modelo de lenguaje generativo, sino una cabeza de prediccion ligera (BiGRU de 2 capas con decodificacion CRF y esquema BIOES) montada sobre un encoder congelado de perplexity-ai/pplx-embed-v2-late-0.6b. El componente entrenable ocupa unos 12,54 MiB, con un consumo adicional de VRAM de aproximadamente 12 MiB sobre el encoder.

La version v1.1 es una reedicion orientada a reducir falsos positivos en entornos empresariales, reentrenada desde cero sobre Kordon-Corpus-159K ampliado con negativos duros extraidos de flujos reales de Jira y Confluence (identificadores de ticket, mensajes de commit de bots, logs de CI, nombres de entornos de pruebas). Segun la model card, esta version reduce la tasa de falsos positivos en dominios empresariales entre 4,6 y 4,8 veces respecto a v1.0, manteniendo el recall sobre PII y secretos reales.

Su relevancia actual radica en su uso como primera etapa (Stage 1A) de pipelines de auditoria de privacidad: al ser un modelo de 12 MiB con un rendimiento declarado de 50-70 documentos por segundo, permite filtrar grandes volumenes de documentos antes de pasar a jueces LLM mas costosos. Soporta rusos e ingles, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU de 2 capas (1024 a 384x2) con cabeza CRF y esquema BIOES de 73 clases, sobre encoder congelado pplx-embed-v2-late-0.6b |
| Parametros totales | No disponible (el componente entrenable pesa 12,54 MiB; el encoder base tiene 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en formato binario empaquetado .kpb y checkpoint PyTorch .pt) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | .kpb (binario empaquetado para el motor CUDA de pplx-embed) y best.pt (checkpoint PyTorch) |

## Arquitectura y entrenamiento

El modelo combina un encoder congelado de la familia pplx-embed (perplexity-ai/pplx-embed-v2-late-0.6b) con una cabeza de etiquetado secuencial: un BiGRU de 2 capas con dimension oculta 384 en cada direccion, alimentado por representaciones de dimension 1024, y una capa CRF sobre un etiquetado BIOES de 73 clases. La decodificacion final se realiza mediante Viterbi con un sesgo de calibracion de -0,8 (viterbi_calibration.json), ajustado para controlar la tasa de falsos positivos.

El entrenamiento se realizo desde cero (sin fine-tuning incremental, para evitar olvido catastrofico) sobre el corpus wolframko/Kordon-Corpus-159K, aumentado con negativos duros minados de cargas reales de Jira y Confluence: identificadores de ticket como PROJ-1012 o CORE-11203, mensajes de commit de bots, logs de CI y nombres de entornos de pruebas. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO (no aplicables en un modelo de etiquetado).

## Capacidades

- Deteccion de PII (informacion personal identificable) en texto: nombres, direcciones, identificadores, etc., segun el esquema BIOES de 73 clases.
- Deteccion de secretos y credenciales (claves, tokens, contrasenas) en documentos y logs.
- Reconocimiento de entidades nombradas (NER) orientado a privacidad y guardrails.
- Clasificacion a nivel de token con decodificacion secuencial CRF, lo que impone coherencia en las etiquetas BIOES.
- Soporte bilingue ruso e ingles.
- Integracion como etapa de filtrado de alta velocidad en pipelines de auditoria (50-70 documentos por segundo).
- Empaquetado como binario .kpb para el motor CUDA de pplx-embed, con kernel de inferencia propio (kernels_kordon.cu).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Auditoria de privacidad en repositorios empresariales: el modelo actua como primera etapa (Stage 1A) sobre documentos de Jira y Confluence, filtrando rapidamente los que contienen posibles PII o secretos antes de enviarlos a jueces LLM mas costosos. Su velocidad (50-70 docs/s) permite procesar decenas de miles de documentos en minutos.
- Escaneo de logs de CI/CD en busca de secretos filtrados: al estar entrenado con negativos duros de logs de CI y mensajes de commit de bots, reduce las alertas falsas por identificadores de ticket o nombres de entornos de pruebas.
- Guardrail de entrada/salida en aplicaciones LLM: se puede situar delante o detras de un modelo generativo para detectar y bloquear la exposicion de datos personales en prompts o respuestas.
- Cumplimiento normativo y DLP (prevencion de fuga de datos): clasificacion automatica de documentos internos para localizar informacion sensible antes de compartirlos o exportarlos.
- Enriquecimiento de pipelines de NER en ruso e ingles: extraccion de entidades sensibles en corpus bilingues para anonimizacion o redaccion automatica.
- Monitorizacion continua de bases documentales: ejecucion periodica sobre bases de Confluence o wikis internas para detectar nuevas fugas de credenciales o datos personales introducidas por los usuarios.
- Preprocesamiento para entrenamiento de modelos: marcado y eliminacion de PII en datasets antes de usarlos en fine-tuning, reduciendo el riesgo de memorizacion de datos sensibles.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan v1.0 y v1.1 sobre conjuntos de evaluacion sin fuga (zero-leakage holdouts), con sesgo de Viterbi calibrado de -0,8:

| Benchmark | Metrica | Kordon-1.0 (cal / raw) | Kordon-1.1 (cal / raw) | Delta |
|---|---|---:|---:|---:|
| Enterprise Jira/Confluence Held-Out FP (998 negativos) | Tasa de FP | 76,15% / 65,63% | 16,43% / 13,63% | -59,7 pp (4,6x menos FP) |
| Enterprise Jira/Confluence Real PII (85 positivos) | Recall | 100,0% / 98,82% | 90,59% / 84,71% | Alto recall en PII real |
| val_v3_fp_killers (250 documentos limpios dificiles) | Clean 0-FP | 98,40% / 99,60% | 99,20% / 100,0% | +0,80 / +0,40 pp |
| eval_egemma_secrets | Strict F1 / 0-FP | 92,45% / 100,0% | 93,07% / 100,0% | +0,62 pp |
| eval_castel_ru | Strict F1 / 0-FP | 91,49% / 80,0% | 90,47% / 85,0% | +5,0 pp clean 0-FP |
| eval_redmadrobot | Strict F1 / 0-FP | 79,70% / 79,38% | 79,73% / 85,41% | +6,03 pp clean 0-FP |
| eval_hivetrace | Strict F1 / 0-FP | 87,30% / 95,77% | 85,41% / 97,88% | +2,11 pp clean 0-FP |

Validacion en produccion declarada: sobre 28.909 documentos reales de Jira y Confluence escaneados en 9 minutos y 32 segundos (aproximadamente 50 docs/s) en una RTX 3090, el modelo recupero 156 hallazgos confirmados de PII/secretos que un LLM de 35B paso por alto, dentro de un total verificado de 2.469 hallazgos (565 CRITICAL, 918 HIGH, 986 MEDIUM).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 MiB adicionales sobre el encoder pplx-embed-v2-late-0.6b (0,6B parametros), que requiere su propia memoria (no cuantificada en la informacion disponible).
- GPU recomendadas: el despliegue de produccion reportado usa una RTX 3090. Cualquier GPU con CUDA capaz de ejecutar el encoder de 0,6B deberia ser suficiente.
- Cabe en GPU de consumo: si, segun la validacion en RTX 3090.
- Opciones de despliegue: motor CUDA propio de pplx-embed (kernels_kordon.cu) con el binario empaquetado kordon_probe12m_v11.kpb; checkpoint PyTorch best.pt para integracion via PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de etiquetado de tokens).
- Latencia y throughput estimados: 50-70 documentos por segundo en RTX 3090 (28.909 documentos en 9m 32s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La model card solo compara Kordon-Probe-12M-v1.1 con su version anterior, Kordon-Probe-12M (v1.0), y menciona el uso conjunto con Qwen4-Guard, Strelka-V2 y un juez Qwen4-35B-A3B en el pipeline de auditoria, sin ofrecer metricas comparativas directas frente a ellos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kordon-Probe-12M-v1.1 | 12,54 MiB entrenables + encoder 0,6B | No disponible | Ver tabla de benchmarks | Apache 2.0 | Hugging Face |
| Kordon-Probe-12M (v1.0) | 12,54 MiB entrenables + encoder 0,6B | No disponible | Inferior en FP empresarial (4,6x mas) | Apache 2.0 | Hugging Face |
| Alternativas de deteccion de PII/secretos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recall sobre PII real en el conjunto empresarial held-out cae del 100,0% (v1.0) al 90,59% (v1.1): la reduccion de falsos positivos tiene un coste en sensibilidad que debe tenerse en cuenta en entornos con requisitos estrictos de deteccion.
- Solo soporta ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- No se especifica la longitud de contexto del encoder ni la longitud maxima de documento procesable; documentos muy largos pueden requerir troceado.
- Al ser un modelo de etiquetado y no generativo, no puede explicar sus decisiones ni razonar sobre el contexto; los falsos positivos y negativos deben gestionarse en etapas posteriores del pipeline.
- El despliegue de produccion depende de un kernel CUDA propio (kernels_kordon.cu) y de un formato binario .kpb especifico de pplx-embed, lo que limita la portabilidad fuera de ese ecosistema; la ruta alternativa es el checkpoint PyTorch.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificacion erronea de tokens (falsos positivos en identificadores corporativos y falsos negativos en PII ofuscada).
- No se han publicado datos sobre sesgos por genero, origen o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del encoder base (perplexity-ai/pplx-embed-v2-late-0.6b), no detallada en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Probe-12M-v1.1
- Version base v1.0: https://huggingface.co/wolframko/Kordon-Probe-12M
- Encoder base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Dataset: wolframko/Kordon-Corpus-159K (referenciado en la model card, sin URL directa en la informacion disponible)
- Paper tecnico (EN): paper/kordon_paper.pdf (en el repositorio del modelo)
- Articulo cientifico (RU): paper/kordon_paper_ru.pdf (en el repositorio del modelo)
- Resumen en HF Article: paper/kordon_hf_article.md (en el repositorio del modelo)
- Evaluacion completa: eval_kordon_v11.json (en el repositorio del modelo)
