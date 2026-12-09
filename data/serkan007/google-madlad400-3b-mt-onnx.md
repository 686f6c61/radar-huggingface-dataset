# Serkan007/Google-madlad400-3b-mt-onnx

## Resumen

Serkan007/Google-madlad400-3b-mt-onnx es una conversión a formato ONNX cuantizado del modelo de traducción automática multilingüe google/madlad400-3b-mt de Google. El modelo original es un transformer encoder-decoder de arquitectura T5 con aproximadamente 3.000 millones de parámetros, entrenado para traducción entre más de 400 idiomas. Esta versión ONNX, derivada a su vez de la conversión de Kutalia, tiene como objetivo facilitar el despliegue en producción mediante ONNX Runtime, reduciendo el peso del repositorio a 6,8 GB gracias a la cuantización.

El modelo resuelve el problema de la traducción automática multilingüe a gran escala con un único checkpoint, eliminando la necesidad de mantener un modelo separado por par de idiomas. La relevancia de esta variante concreta radica en su formato ONNX cuantizado, que permite inferencia optimizada en CPU y GPU sin depender del stack completo de PyTorch, integrándose con la librería optimum de Hugging Face.

La ficha se basa en la información disponible en la model card del repositorio y en los metadatos de Hugging Face. No se han publicado detalles adicionales sobre el proceso de cuantización, los idiomas exactos soportados ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder seq2seq) |
| Parametros totales | aproximadamente 3.000 millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantización ONNX (tipo exacto no especificado en la model card) |
| Idiomas soportados | más de 400 según el modelo base; la model card cita explícitamente tr y en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX cuantizado (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint google/madlad400-3b-mt, que emplea la arquitectura T5 en configuración encoder-decoder seq2seq con unos 3.000 millones de parámetros. MADLAD-400 se entrenó sobre un corpus multilingüe masivo (el paper original describe un dataset de varios billones de tokens extraídos de Common Crawl y filtrados con un clasificador de calidad), aunque la model card de esta conversión no detalla el proceso de entrenamiento ni los datos utilizados.

La innovación de esta variante no está en el entrenamiento sino en el empaquetado: los pesos se han exportado a ONNX y cuantizado, con el decoder en formato merged (con caché de atención habilitada mediante use_cache=True). El control del idioma de destino se realiza mediante un token especial al inicio del texto de entrada, con el formato `<2codigo_idioma>` (por ejemplo `<2tr>` para turco o `<2en>` para inglés). No se especifica en la información disponible qué técnica de cuantización se aplicó (INT8 dinámica, estática u otra).

## Capacidades

- Traducción automática multilingüe entre más de 400 idiomas según el modelo base.
- Especificación explícita del idioma de destino mediante tokens `<2xx>` al inicio de la secuencia.
- Generación seq2seq con caché de atención (decoder merged), lo que acelera la decodificación autoregresiva.
- Inferencia mediante ONNX Runtime a través de optimum, sin requerir PyTorch en el entorno de ejecución.
- Compatible con el ecosistema transformers para tokenización (AutoTokenizer) y generación.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción por lotes en pipelines de datos: el formato ONNX permite desplegar el modelo con ONNX Runtime en servidores sin GPU dedicada, procesando grandes volúmenes de documentos en cientos de idiomas con un único checkpoint.
- Servicio de traducción bajo demanda en aplicaciones web: la cuantización reduce el peso del repositorio a 6,8 GB, lo que facilita el despliegue en contenedores con límites de memoria moderados.
- Localización de contenido editorial: el soporte de más de 400 idiomas permite traducir artículos, documentación o material de marketing a mercados poco cubiertos por otros modelos.
- Traducción integrada en herramientas ofimáticas o extensiones: al funcionar con ONNX Runtime, puede embeberse en aplicaciones de escritorio o entornos con dependencias mínimas.
- Preprocesamiento multilingüe para análisis de sentimiento o clasificación: traducir textos de origen diverso a un idioma pivote antes de aplicar modelos downstream entrenados en una sola lengua.
- Traducción turco-inglés en entornos de soporte al cliente: la model card ejemplifica explícitamente este par de idiomas, adecuado para atención al usuario en mercados turcoparlantes.
- Investigación en traducción automática de bajos recursos: el modelo base cubre lenguas con pocos datos paralelos, y esta versión ONNX facilita experimentos con recursos de cómputo limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 6,8 GB en disco, por lo que se requiere al menos esa cantidad de memoria (RAM o VRAM) para cargar los pesos cuantizados.
- GPU recomendadas: no especificadas en la model card. Por el tamaño del modelo (3B cuantizado), una GPU con 8-12 GB de VRAM (RTX 3060, RTX 4070, RTX 4090) debería ser suficiente para inferencia, aunque este dato no está confirmado en la información disponible.
- Cabida en GPU de consumo: probablemente sí en GPU consumer con 8 GB o más de VRAM, aunque no se aporta confirmación oficial.
- Opciones de despliegue: ONNX Runtime mediante optimum (ORTModelForSeq2SeqLM), con soporte de caché de atención. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son compatibles de forma nativa con este formato seq2seq ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Serkan007/Google-madlad400-3b-mt-onnx | ~3B | no disponible | >400 (modelo base) | Apache 2.0 | ONNX cuantizado |
| google/madlad400-3b-mt | ~3B | no disponible | >400 | Apache 2.0 | safetensors (PyTorch) |
| Kutalia/madlad400-3b-mt-onnx | ~3B | no disponible | >400 | Apache 2.0 | ONNX (sin cuantizar, según la model card) |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento frente a alternativas de otros autores (por ejemplo, NLLB-200 de Meta o M2M-100). No disponible información comparativa de benchmarks.

## Limitaciones y advertencias

- La model card no detalla la técnica exacta de cuantización ni el impacto en la calidad de traducción respecto al modelo original; es recomendable evaluar la pérdida de BLEU/COMET antes de usarlo en producción.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación para esta conversión concreta.
- El modelo base puede presentar sesgos derivados de los datos de Common Crawl utilizados en su entrenamiento.
- La lista exacta de los más de 400 idiomas soportados no está disponible en la información proporcionada; solo se citan tr y en de forma explícita.
- La longitud máxima de contexto no está documentada en esta ficha; el modelo base T5 tiene límites que conviene verificar en la documentación original.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base google/madlad400-3b-mt, que pueden incluir términos adicionales de uso responsable.
- El repositorio tiene solo 35 descargas y ningún like, por lo que no cuenta con validación comunitaria amplia; tratar como conversión no auditada.
- El formato ONNX seq2seq limita las opciones de servido a ONNX Runtime y optimum; no es compatible con motores de inferencia LLM convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Serkan007/Google-madlad400-3b-mt-onnx
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Conversión ONNX de origen: https://huggingface.co/Kutalia/madlad400-3b-mt-onnx
- Librería optimum: https://huggingface.co/docs/optimum
- ONNX Runtime: https://onnxruntime.ai
