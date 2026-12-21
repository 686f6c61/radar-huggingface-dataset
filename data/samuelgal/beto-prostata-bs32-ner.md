# SamuelGal/beto-prostata-bs32-ner

## Resumen

`SamuelGal/beto-prostata-bs32-ner` es un modelo de etiquetado de tokens (token classification) publicado en Hugging Face por el usuario SamuelGal. Por el identificador y las etiquetas del Hub, se trata de un ajuste fino de BETO (el modelo BERT en castellano de la Universidad de Chile) orientado a reconocimiento de entidades nombradas (NER) en el dominio de próstata, presumiblemente para extraer entidades clínicas de textos biomédicos en español. El sufijo `bs32` sugiere un entrenamiento con tamaño de lote 32.

El modelo tiene 109.276.437 parámetros de pesos, lo que coincide con la arquitectura BERT-base (12 capas, 768 dimensiones ocultas, vocabulario de ~31.000 tokens) y ocupa 0,4 GB en el repositorio. Es un modelo pequeño, desplegable en CPU y en GPU de consumo, pensado para tareas de extracción de información, no para generación de texto.

La relevancia práctica es limitada por la ausencia casi total de documentación: la model card es la plantilla automática de Hugging Face sin rellenar, no se declara licencia, idioma ni conjunto de etiquetas, y el repositorio registra 0 descargas y 0 likes. Debe tratarse como un artefacto experimental sin garantías de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia BETO, encoder transformer), etiquetado de tokens |
| Parametros totales | 109.276.437 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BETO base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion a 8/4 bits posible con herramientas externas, no documentada por el autor) |
| Idiomas soportados | No disponible (por el nombre del modelo se infiere espanol, no declarado) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un encoder transformer tipo BERT-base con cabeza de clasificacion por token (`token-classification`), coherente con los 109,3 millones de parametros y la etiqueta `bert` del Hub. El modelo se presenta como un ajuste fino de BETO (Bidirectional Encoder Representations from Transformers for Spanish), preentrenado sobre un corpus en castellano y aqui especializado en entidades del dominio de prostata.

No hay informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, el esquema de etiquetas (por ejemplo BIO o BIOES), las clases de entidad, los hiperparametros, el regimen de precision ni si se aplico alguna tecnica de regularizacion o aumento de datos. El unico indicio del proceso es el sufijo `bs32` del nombre, que apunta a un tamano de lote de 32. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Etiquetado de tokens para reconocimiento de entidades nombradas (NER) en textos, presumiblemente en castellano y en el dominio clinico de prostata.
- Extraccion de entidades a nivel de token con predicciones por posicion; no genera texto libre.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingues no disponibles: no se declara el conjunto de idiomas.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Extraccion de entidades clinicas en informes de urologia: el modelo puede etiquetar menciones de hallazgos, procedimientos y localizaciones anatomicas en textos de prostata, integrándose en un pipeline de `transformers` con `pipeline("token-classification")`.
- Anonimizacion y pseudonimizacion de historiales: si el esquema de etiquetas incluye entidades de tipo persona o lugar, las predicciones permiten localizar y enmascarar datos identificativos antes de almacenar o compartir documentos.
- Indexacion semantica de literatura biomedica: extraer entidades de articulos y resumenes para poblar un indice de busqueda por entidad en una base documental sobre prostata.
- Estructuracion de registros medicos para investigacion: convertir texto libre de notas clinicas en campos etiquetados que alimenten un dataset tabular para estudios retrospectivos.
- Preetiquetado asistido en anotacion humana: usar las predicciones como borrador inicial en una herramienta de anotacion (por ejemplo Label Studio o Prodigy) para reducir el tiempo de etiquetado manual.
- Filtrado y enrutado documental: clasificar o priorizar documentos que contienen entidades relevantes de prostata dentro de un flujo de gestion documental hospitalaria.
- Evaluacion comparativa de NER clinico en espanol: servir como linea base de un modelo BETO ajustado para comparar con otros sistemas de extraccion de entidades en el mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (F1, precision, recall) ni datos de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,3 M de parametros), mas activaciones y overhead; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En fp16/bf16: alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) o incluso GPU integrada; tambien funciona en CPU para volumenes moderados.
- Cabe en GPU de consumo: si, sin restricciones practicas.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, servidores de inferencia compatibles con modelos encoder (TGI, FastAPI + ONNX Runtime), exportacion a ONNX para CPU. No se documenta soporte de llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamuelGal/beto-prostata-bs32-ner | 109,3 M | No disponible (BETO base: 512) | NER dominio prostata | No disponible | Hugging Face, 0 descargas |
| BETO base (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 | Modelo base en espanol | No disponible en la informacion | Hugging Face, ampliamente usado |
| BETO biomedical (bsc-bio-ehr-es) | ~110 M | 512 | NER biomedico en espanol | No disponible en la informacion | Hugging Face, referencia en NER clinico |
| RoBERTa-BNE (Plan TL) | ~125 M | 512 | Modelo base en espanol | No disponible en la informacion | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos de rendimiento del modelo evaluado que permitan establecer diferencias cuantitativas con las alternativas.

## Limitaciones y advertencias

- La model card es la plantilla automatica sin rellenar: no hay informacion sobre datos de entrenamiento, esquema de etiquetas, metricas ni uso previsto.
- No se declara licencia, por lo que el uso comercial no esta autorizado de forma explicita y debe consultarse con el autor.
- No se declara el idioma ni el dominio exacto; la especializacion en prostata es una inferencia a partir del nombre del repositorio.
- Riesgo de alucinacion y de falsos positivos/negativos en entidades clinicas: sin metricas publicadas no es posible acotar la tasa de error.
- Sesgos desconocidos: al no documentarse la composicion del corpus de entrenamiento, no se pueden evaluar sesgos de genero, edad u origen en las entidades extraidas.
- El modelo no es generativo; no debe usarse para tareas de generacion, razonamiento o conversacion.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en el mismo minuto, lo que sugiere un artefacto experimental sin validacion externa.
- Para produccion se recomienda validar el modelo contra un conjunto de test propio del dominio antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/SamuelGal/beto-prostata-bs32-ner
- Paper de BETO (referencia de la familia): https://arxiv.org/abs/1910.09700 (etiqueta `arxiv:1910.09700` presente en el repositorio)
- BETO base en Hugging Face: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Calculadora de impacto de carbono citada en la model card: https://ml2co2.github.io/impact
