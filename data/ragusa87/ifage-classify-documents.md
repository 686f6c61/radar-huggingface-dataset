# ragusa87/ifage-classify-documents

## Resumen

ifage-classify-documents es un modelo de etiquetado de tokens (token classification) basado en LiLT sobre XLM-RoBERTa base, desarrollado por ragusa87 como proyecto de curso en IFAGE. Su tarea es extraer metadatos de documentos PDF de tipo libro: titulo, autor y fecha de publicacion, etiquetando palabras con sus cajas delimitadoras normalizadas (0-1000) en las primeras 5 y ultimas 3 paginas del PDF.

El modelo resuelve un problema concreto de indexacion documental: localizar automaticamente los campos de cabecera y pie de pagina que contienen los metadatos bibliograficos, usando tanto el texto como la disposicion espacial de la pagina. Con 283.567.815 parametros, ventana de 512 tokens y soporte para frances, aleman, italiano e ingles, esta pensado para pipelines de catalogacion automatizada de colecciones de PDFs.

Es relevante porque combina un encoder multilingue (XLM-RoBERTa) con un modulo de layout (LiLT) en un checkpoint pequeno (1,2 GB en el repositorio) y con licencia MIT, lo que facilita su integracion en flujos de procesamiento documental sin depender de modelos multimodales de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LiLT sobre XLM-RoBERTa base (transformer con atencion de layout) |
| Parametros totales | 283.567.815 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances, aleman, italiano, ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nielsr/lilt-xlm-roberta-base`, una arquitectura LiLT (Language-independent Layout Transformer) que combina el encoder de texto XLM-RoBERTa base con un encoder de layout que procesa las cajas delimitadoras de cada palabra. Cada sub-token hereda la caja de su palabra, y la entrada por ventana de 512 tokens incluye `input_ids`, `bbox` y `attention_mask`. La cabeza de clasificacion emite etiquetas BIO sobre siete clases: `O`, `B-TITLE`, `I-TITLE`, `B-AUTHOR`, `I-AUTHOR`, `B-DATE`, `I-DATE`.

El entrenamiento se realizo sobre datos de SONAR (sonar.ch), exportacion `s3`, version de entrada `p5-3-t512-s128-96219f`, con 11.655 documentos de entrenamiento, 1.413 de validacion y 1.415 de test, divididos por grupos para evitar que documentos casi identicos aparecieran en ambos lados. Las etiquetas provienen del catalogo MARC y se localizan automaticamente en la pagina: solo se etiqueta la primera coincidencia fuera del 10% superior e inferior de la pagina. Se entrenaron 3 epocas con learning rate 5e-05, batch 8, warmup 0.1, weight decay 0.01, semilla 42 y un 20% de ventanas sin ninguna etiqueta conservadas (commit `07e9c62`). Solo se entreno el primer sub-token de cada palabra, por lo que la prediccion debe leerse en esa posicion.

## Capacidades

- Etiquetado de tokens con layout para extraer titulo, autor y fecha de publicacion en PDFs de tipo libro.
- Procesamiento de las primeras 5 y ultimas 3 paginas de cada documento, en ventanas de 512 tokens.
- Clasificacion BIO multiclase sobre palabras con cajas normalizadas (0-1000).
- Soporte multilingue en frances, aleman, italiano e ingles gracias al encoder XLM-RoBERTa base.
- Integracion directa con la libreria `transformers` mediante `AutoModelForTokenClassification` y `AutoTokenizer`.
- No incluye tool calling, function calling, modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Catalogacion automatizada de fondos bibliograficos: el modelo identifica titulo, autor y ano en las paginas de portada y colofon de PDFs, reduciendo el trabajo manual de introduccion de metadatos en catalogos MARC.
- Indexacion de repositorios academicos: en un pipeline de ingestion de tesis y libros, se usa para poblar campos de busqueda (titulo, autor, fecha) antes de almacenar los documentos en un indice full-text.
- Enriquecimiento de registros en bibliotecas digitales: combinado con OCR, permite completar registros incompletos a partir del propio PDF, con la ventaja de que el modelo usa la disposicion de la pagina para desambiguar.
- Control de calidad de metadatos existentes: se compara la salida del modelo con el catalogo para detectar discrepancias en titulo, autor o ano y priorizar revisiones manuales.
- Procesamiento de colecciones multilingues: al soportar frances, aleman, italiano e ingles, cubre fondos editoriales europeos sin necesidad de modelos separados por idioma.
- Extraccion de fechas para analisis temporal de corpus: aunque el modelo etiqueta el texto de la fecha, las fechas se convierten a anos mediante reglas externas, lo que permite construir series temporales de publicaciones.
- Preprocesado para sistemas de recomendacion documental: los metadatos extraidos alimentan filtros y facetas de busqueda en plataformas de libros y articulos.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision de documento, con precision entre parentesis, por campo):

| Datos | Split | Documentos | Title | Author | Year |
|---|---|---|---|---|---|
| doab `d2` | all | 581 | 0.365 (0.624) | 0.527 (0.576) | 0.847 (0.976) |
| doab `d3` | test | 118 | 0.390 (0.605) | 0.682 (0.484) | 0.822 (0.960) |
| sonar `s3` | test | 1415 | 0.871 (0.919) | 0.858 (0.900) | 0.725 (0.892) |
| sonar `s3` | val | 1413 | 0.871 (0.917) | 0.855 (0.901) | 0.698 (0.860) |

El rendimiento en el dominio de entrenamiento (SONAR) es alto para titulo y autor (0,85-0,87 de precision de documento) y moderado para ano (0,70-0,73). En el conjunto externo DOAB el rendimiento cae de forma notable, especialmente en titulo (0,365-0,390), lo que indica una generalizacion limitada fuera del dominio de SONAR.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1-1,3 GB para los 283,6 millones de parametros; en FP16/BF16 alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` (libreria nativa), servidores de inferencia compatibles con `transformers`; no se documentan recetas para vLLM, llama.cpp ni Ollama (el formato safetensors y la tarea de token classification no encajan con esos runtimes de generacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ragusa87/ifage-classify-documents | 283,6 M | 512 tokens por ventana | Token classification con layout (titulo, autor, fecha) | MIT | Hugging Face |
| nielsr/lilt-xlm-roberta-base | no disponible | no disponible | Modelo base LiLT + XLM-RoBERTa sin cabeza de tarea | MIT | Hugging Face |
| LayoutLMv3 base | no disponible | no disponible | Modelo multimodal de layout para tareas documentales | no disponible | Hugging Face |

El modelo es un fine-tuning especifico de `nielsr/lilt-xlm-roberta-base`; frente al base, anade una cabeza de clasificacion BIO entrenada para metadatos bibliograficos. Frente a LayoutLMv3, el checkpoint es mas ligero y no requiere imagenes de pagina, solo texto y cajas, a cambio de una especializacion mucho mas estrecha.

## Limitaciones y advertencias

- El rendimiento cae drasticamente fuera del dominio de SONAR: en DOAB la precision de documento para titulo baja a 0,365-0,390.
- Las fechas se convierten a anos mediante reglas externas, no por el modelo; la salida es el texto etiquetado.
- La confianza de cada campo es la media softmax de sus etiquetas B e I y no esta calibrada.
- Solo se entreno el primer sub-token de cada palabra; leer predicciones en otros sub-tokens da resultados no validos.
- El modelo solo procesa las primeras 5 y ultimas 3 paginas del PDF; metadatos en otras paginas no se detectan.
- Solo se etiqueta la primera coincidencia de cada campo fuera del 10% superior e inferior de la pagina, lo que puede omitir campos duplicados o mal situados.
- La licencia MIT cubre los pesos, no los documentos de entrenamiento: los PDFs listados en `documents.csv` mantienen sus propios terminos en SONAR.
- Riesgo de alucinacion en el sentido de falsos positivos de etiquetado: el modelo puede marcar texto como titulo, autor o fecha cuando no lo es, especialmente en documentos con maquetacion atipica.
- No hay datos publicados sobre sesgos por idioma o dominio; el entrenamiento se concentra en un unico corpus (SONAR).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragusa87/ifage-classify-documents
- Modelo base: https://huggingface.co/nielsr/lilt-xlm-roberta-base
- Codigo del proyecto: https://github.com/ragusa87/ifage-bcul-lilt-playground
- Fuente de datos SONAR: https://sonar.ch
