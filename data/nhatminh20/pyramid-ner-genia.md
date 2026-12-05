# NhatMinh20/pyramid-ner-genia

## Resumen

Pyramid NER on GENIA (`protocol_clean_v1`) es un conjunto de checkpoints de PyTorch publicados por el autor NhatMinh20 para la tarea de reconocimiento de entidades nombradas anidadas (nested NER) sobre el corpus biomédico GENIA. No se trata de un modelo de lenguaje generativo, sino de un modelo discriminativo de etiquetado de secuencias entrenado especificamente para extraer entidades biomedicas con estructuras solapadas y anidadas, un problema que los esquemas BIO planos no resuelven bien.

El repositorio contiene 290 ficheros (unos 688 MB) con checkpoints `best_valid.pt`, vocabularios y historiales de entrenamiento correspondientes a multiples configuraciones experimentales (B0_convergence, R0, R1, O1-O3, Full_L4/L8/L32, H1-H6, A1-A5, T1-T2). La publicacion esta pensada para reproducibilidad de experimentos academicos, no como artefacto listo para produccion.

El modelo se distribuye bajo licencia MIT, soporta los idiomas ingles y vietnamita segun sus metadatos, y esta vinculado a un repositorio de dataset del mismo autor y a un repositorio de codigo fuente en GitHub. Es relevante para investigadores que trabajen en extraccion de informacion biomedica y en arquitecturas de NER jerarquico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de PyTorch para NER anidado; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch `.pt` sin cuantizar) |
| Idiomas soportados | en, vi |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), junto con vocabularios `.pkl` e historiales `.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: solo indica que se trata de checkpoints de PyTorch para NER anidado sobre GENIA bajo un protocolo denominado `protocol_clean_v1`. El nombre "pyramid" sugiere una estructura jerarquica o multinivel para capturar entidades anidadas, pero no se aporta detalle tecnico sobre capas, mecanismos de atencion ni dimensiones ocultas.

Respecto al entrenamiento, el repositorio incluye historiales (`best_valid.history.json`) y manifiestos de ejecucion (`run_manifest.json`) para cada configuracion evaluada (B0_convergence, R0, R1, O1-O3, Full_L4/L8/L32, H1-H6, A1-A5, T1-T2), lo que sugiere una bateria de experimentos de ablacion y convergencia. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en una tarea de etiquetado supervisado).

## Capacidades

- Reconocimiento de entidades nombradas anidadas (nested NER) sobre texto biomedico del corpus GENIA.
- Extraccion de entidades solapadas y jerarquicas, no solo planas.
- Etiquetado a nivel de token con vocabularios de palabras, caracteres y etiquetas incluidos en el repositorio.
- Soporte declarado de ingles y vietnamita en los metadatos del modelo.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Extraccion de entidades biomedicas en articulos cientificos: el modelo puede etiquetar menciones de proteinas, celulas, ADN y otras entidades del corpus GENIA, incluyendo casos en los que una entidad contiene a otra.
- Investigacion en NER jerarquico: sirve como baseline reproducible para comparar estrategias de anidamiento (configuraciones Full_L4/L8/L32, H1-H6) en publicaciones academicas.
- Reproduccion de experimentos: los checkpoints e historiales permiten replicar curvas de convergencia y resultados de validacion sin reentrenar desde cero.
- Construccion de pipelines de mineria de literatura: integrado como modulo de etiquetado en flujos de procesamiento de PubMed u otras fuentes biomedicas.
- Anotacion asistida de corpus: el modelo puede preetiquetar textos biomedicos para que anotadores humanos corrijan, reduciendo el coste de creacion de datasets.
- Docencia y practicas de deep learning: el repositorio de codigo asociado y los multiples checkpoints lo hacen util como material didactico para estudiar NER anidado.
- Analisis comparativo de arquitecturas: las variantes A1-A5 y T1-T2 permiten estudiar el efecto de distintas decisiones de diseno sobre la validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio (688 MB) sugiere un modelo de dimension moderada, pero no se puede inferir con precision la VRAM de inferencia.
- GPU recomendadas: no disponibles; por el tamano del checkpoint, es probable que quepa en GPUs consumer, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint, pero no confirmado por el autor.
- Opciones de despliegue: al ser checkpoints de PyTorch con vocabularios propios, el despliegue requiere cargar los pesos con el codigo del repositorio GitHub asociado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos de NER anidado ni con alternativas como SpERT, Biaffine NER o modelos basados en transformers para GENIA.

## Limitaciones y advertencias

- La model card no describe la arquitectura, el numero de parametros ni el proceso de entrenamiento, lo que dificulta evaluar su calidad tecnica.
- No se publican resultados de benchmarks ni metricas de validacion en la informacion disponible.
- El modelo esta especializado en NER biomedico sobre GENIA; no es un modelo de proposito general.
- El soporte de vietnamita aparece en los metadatos, pero no se documenta su rendimiento en ese idioma.
- Al ser checkpoints de investigacion sin pipeline declarado, no esta listo para uso en produccion sin trabajo de integracion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos y negativos en la etiquetacion de entidades.
- Sesgos conocidos: no documentados; el corpus GENIA tiene un dominio y una distribucion muy especificos que pueden no generalizar a otros textos biomedicos.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion tecnica limita la confianza para entornos productivos.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NhatMinh20/pyramid-ner-genia
- Dataset asociado: https://huggingface.co/datasets/NhatMinh20/pyramid-ner-genia
- Codigo fuente en GitHub: https://github.com/huynhnhatminh20/group_sgu26_deep_learning (carpeta `đồ_án_cuối_kỳ_pyramid_ner_genia`)
