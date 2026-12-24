# seclore-ai-labs/contextual-ner-seclore-3

## Resumen

`contextual-ner-seclore-3` es un checkpoint de reconocimiento de entidades con nombre (NER) contextual desarrollado por Seclore AI Labs, especializado en la deteccion de entidades sensibles para flujos de seguridad de datos (DSPM): PII, PHI, PCI y datos empresariales contextuales. Se trata de un ajuste fino (fine-tuning) del modelo base `urchade/gliner_multi-v2.1`, un modelo de extraccion zero-shot basado en la arquitectura GLiNER que identifica entidades mediante etiquetas en lenguaje natural sin necesidad de reentrenar un clasificador por cada tipo de entidad.

El modelo se distribuye en Hugging Face bajo la libreria `gliner`, con pipeline `token-classification`, y el nombre del checkpoint (`gliner_multi_v21-g-7232-c-avg`) indica la configuracion de entrenamiento heredada del GLiNER multi v2.1. Su relevancia actual radica en que combina deteccion multilingual (ingles, hindi, arabe y soporte multilingue general) con etiquetas definidas por el usuario, lo que permite a equipos de seguridad y cumplimiento detectar entidades sensibles especificas de su dominio sin reentrenamiento.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de descargar los pesos. El tamano del repositorio es de 1,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer con head de matching de etiquetas), fine-tune de `urchade/gliner_multi-v2.1` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue (etiqueta `multilingual`), con cobertura explicita de en, hi y ar |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,2 GB compatible con la libreria `gliner`, pesos PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la familia GLiNER (Generalist and Lightweight Model for Named Entity Recognition): un encoder transformer (derivado de una arquitectura tipo DeBERTa/GLiNER multi v2.1) acoplado a una cabeza que proyecta representaciones de tokens y representaciones de etiquetas (prompts en lenguaje natural) en un espacio comun para realizar matching y clasificar spans de entidades. Esta diseno permite el reconocimiento zero-shot de entidades definidas en tiempo de inferencia, sin necesidad de ejemplos de entrenamiento por etiqueta.

El checkpoint es un ajuste fino de `urchade/gliner_multi-v2.1` realizado por Seclore AI Labs, orientado a entidades sensibles (PII, PHI, PCI) y entidades empresariales contextuales. La nomenclatura del checkpoint (`g-7232-c-avg`) refleja hiperparametros de entrenamiento definidos por GLiNER (pasos/ejes de entrenamiento y estrategia de evaluacion promedio), aunque la informacion publica no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no es habitual en modelos NER de este tipo). No se dispone de informacion detallada sobre innovaciones tecnicas adicionales mas alla del esquema GLiNER.

## Capacidades

- Reconocimiento de entidades con nombre (NER) en modo zero-shot mediante etiquetas definidas en tiempo de inferencia.
- Deteccion de datos sensibles: PII (datos personales), PHI (datos de salud) y PCI (datos de tarjetas de pago), segun los tags del modelo.
- Deteccion de entidades contextuales y empresariales orientadas a flujos DSPM (data security posture management).
- Capacidades multilingues, con cobertura explicita de ingles, hindi y arabe.
- Extraccion de spans de entidad con sus posiciones y etiquetas (pipeline `token-classification`).
- Compatible con la libreria `gliner` para definir ontologias de entidades personalizadas sin reentrenar el modelo.
- No se especifica soporte de tool calling, function calling, agentes o modos de razonamiento (no disponible).

## Casos de uso

- Enmascarado de PII en atencion al cliente: el modelo detecta nombres, direcciones, telefonos y correos en transcripciones y correos de soporte para anonimizarlos antes de almacenarlos o analizarlos, evitando reentrenamientos al definir nuevas etiquetas.
- Proteccion de datos de salud (PHI): en entornos sanitarios se puede usar para localizar identificadores de pacientes y datos clinicos en historiales y notas, dado que el checkpoint esta orientado a PII/PHI.
- Cumplimiento PCI en correos y tickets: deteccion de numeros de tarjeta y datos vinculados en informacion no estructurada para redactar o bloquear el flujo y alertar a seguridad.
- Clasificacion y redaccion de documentos empresariales: en flujos DSPM, el modelo identifica entidades contextuales propias de la organizacion (nombres de proyectos, codigos internos, nombres de clientes) definidos como etiquetas personalizadas.
- Localizacion de datos sensibles en repositorios multilingues: con soporte para en, hi y ar, se usa para analizar documentos en varios idiomas sin mantener modelos NER separados por idioma.
- Enriquecimiento de pipelines de DLP: integracion como etapa de extraccion de entidades en pipelines de Data Loss Prevention para etiquetar y enrutar correos, tickets o documentos antes de su salida.
- Auditoria y soporte para RGPD/DPDP: generacion de inventarios de datos personales en conjuntos documentales mediante etiquetas zero-shot, facilitando la clasificacion previa a la revision legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos y VRAM estimada: no disponible en la informacion del repositorio; con 1,2 GB de peso debe asumirse una clasificacion NER de tamano pequeno-medio (encoder tipo GLiNER), desplegable en GPU de gama media o incluso CPU, aunque las cifras concretas no estan publicadas.
- GPU recomendadas: no disponible de forma especifica; por la familia GLiNER, es viable en GPU consumer (por ejemplo RTX 3090/4090) y en GPU profesionales (A100/H100) para alto throughput.
- Compatibilidad con GPU consumer: probable, pero sin confirmacion oficial en la documentacion disponible.
- Opciones de despliegue: libreria `gliner` (pipeline de token-classification en Hugging Face), servidores de inferencia de Hugging Face y entornos PyTorch; requisito de acceso aprobado (gated) para descargar los pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| seclore-ai-labs/contextual-ner-seclore-3 | GLiNER (NER zero-shot) | no disponible | Multilingue (en, hi, ar) | Apache 2.0 | Gated |
| urchade/gliner_multi-v2.1 | GLiNER (NER zero-shot) | no disponible | Multilingue | no disponible en esta ficha | Publico |
| spaCy NER multilingue | Pipe de NER supervisado | no disponible | Multilingue | MIT | Publico |
| Flair NER | NER contextual con embeddings | no disponible | Multilingue | MIT | Publico |

Los modelos comparables de la misma categoria (NER zero-shot basado en encoders) tienen como principal diferencia el ajuste especifico de `contextual-ner-seclore-3` para entidades sensibles (PII/PHI/PCI/DSPM) y la restriccion de acceso gated. No se dispone de datos de benchmark para comparar el rendimiento numerico entre ellos.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones de uso en Hugging Face para descargar y desplegar el modelo.
- Riesgo de alucinacion y falsos positivos/negativos en NER: los modelos GLiNER pueden emitir spans incorrectos o duplicados dependiendo de las etiquetas definidas y de la calidad de los prompts.
- Rendimiento dependiente de las etiquetas: la calidad de deteccion depende en gran medida de la formulacion de las etiquetas en lenguaje natural; no se han publicado metricas de evaluacion en el repositorio.
- Cobertura linguistica declarada limitada a en, hi y ar (y multilingue general), sin garantias para otros idiomas.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; como modelo basado en corpus web, puede heredar sesgos del corpus de preentrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de acceso gated y los terminos de uso del modelo base `urchade/gliner_multi-v2.1`.
- En produccion, conviene validar umbrales de confianza y considerar un reentrenamiento o calibracion para dominios especificos antes de un despliegue critico.

## Enlaces

- Hugging Face: https://huggingface.co/seclore-ai-labs/contextual-ner-seclore-3
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
- Libreria GLiNER: https://github.com/urchade/GLiNER
- Documentacion y papers de GLiNER: no disponible en la informacion proporcionada
