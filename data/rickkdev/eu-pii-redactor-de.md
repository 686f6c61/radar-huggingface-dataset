# rickkdev/eu-pii-redactor-de

## Resumen

EU PII Redactor — German + English es un clasificador de tokens (token classification) basado en una arquitectura XLM-RoBERTa de seis capas, desarrollado por el usuario rickkdev y publicado bajo licencia MIT. Su objetivo es detectar y localizar fragmentos de información personal (PII) en textos en aleman e ingles, etiquetando cada span con una de ocho categorias: PERSON, EMAIL, PHONE, IBAN, ADDRESS, DATE, ID y PAYMENT. El modelo parte del checkpoint MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli, un MiniLMv2 multilingue destilado de XLM-RoBERTa-large.

El modelo se ha ajustado (fine-tuning) sobre datos sinteticos de dos fuentes publicas (DataikuNLP/kiji-pii-training-data y gretelai/synthetic_pii_finance_multilingual) y se distribuye tanto en formato safetensors como en ONNX, incluyendo una version cuantizada en INT8 de aproximadamente 109 MB pensada para inferencia en navegador mediante ONNX Runtime Web. Su relevancia actual reside en que ofrece una solucion ligera y desplegable localmente para tareas de redaccion de datos personales en entornos europeos, con evaluacion publicada sobre un conjunto de test de 5.230 documentos y un Micro F1 global de 0,837.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa de 6 capas (MiniLMv2 destilado), token classification (BIO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens por ventana, con solapamiento de 48 tokens en la evaluacion |
| Tipos de cuantizacion | FP32 (PyTorch) e INT8 (ONNX, solo pesos lineales y embeddings) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en un encoder transformer XLM-RoBERTa de seis capas, inicializado desde MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli (un MiniLMv2 multilingue destilado de XLM-RoBERTa-large). La cabeza de clasificacion predice etiquetas BIO para las ocho categorias de PII definidas. Durante el ajuste fino se congelaron los embeddings del encoder y se entrenaron las capas del encoder y la cabeza de clasificacion con precision fp16 sobre una NVIDIA Tesla T4, con un batch size de 48 y 5 epocas. La funcion de perdida de clasificacion de tokens pondera las clases de entidades mas raras hasta cuatro veces mas que las comunes.

Los datos de entrenamiento proceden de dos fuentes sinteticas: DataikuNLP/kiji-pii-training-data (Apache-2.0, ejemplos en aleman e ingles con anotaciones alineadas con el texto original) y gretelai/synthetic_pii_finance_multilingual (Apache-2.0, documentos financieros en aleman e ingles con offsets de caracteres, con un maximo de 2.500 documentos de entrenamiento por idioma). Las taxonomias originales se mapearon a las ocho categorias del modelo y las etiquetas fuera de alcance no se entrenaron como entidades. El particionado final comprende 20.429 documentos de entrenamiento, 2.314 de validacion y 5.230 de test, con eliminacion de duplicados normalizados y sin usar el conjunto de test para seleccion de modelo.

## Capacidades

- Deteccion de entidades de informacion personal en aleman e ingles: PERSON, EMAIL, PHONE, IBAN, ADDRESS, DATE, ID y PAYMENT.
- Clasificacion de tokens a nivel de span con etiquetas BIO y decodificacion con ventana de 192 tokens y solapamiento de 48 tokens.
- Redaccion de texto: sustitucion de spans detectados por marcadores como `[PERSON]` o `[EMAIL]`.
- Inferencia en navegador mediante ONNX Runtime Web con el modelo cuantizado INT8 (aproximadamente 109 MB), sin subir el texto del usuario.
- Inferencia en Python mediante el pipeline `token-classification` de Transformers.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision ni audio.
- Capacidad multilingue limitada a aleman e ingles.

## Casos de uso

- Redaccion previa a comparticion de documentos: el modelo permite sustituir automaticamente nombres, correos, telefonos e IBAN por marcadores antes de enviar un texto a un tercero o publicarlo, reduciendo la exposicion de datos personales en flujos internos.
- Cumplimiento normativo en entornos europeos: integrado en pipelines de preprocesado de textos en aleman e ingles, sirve como primera capa de anonimizacion antes de almacenar o procesar documentos en sistemas sujetos a requisitos de proteccion de datos.
- Procesamiento de documentos financieros: gracias a las categorias IBAN y PAYMENT y al entrenamiento sobre gretelai/synthetic_pii_finance_multilingual, es adecuado para redactar extractos, facturas o comunicaciones bancarias en aleman e ingles.
- Atencion al cliente automatizada: puede aplicarse sobre transcripciones o mensajes de chat para redactar datos personales antes de registrarlos en logs o pasarlos a un modelo generativo posterior.
- Anonimizacion en el navegador: la version ONNX INT8 permite ejecutar la deteccion de PII en el cliente mediante ONNX Runtime Web, sin enviar el texto a un servidor, lo que resulta util en formularios o editores web con requisitos de privacidad estrictos.
- Preprocesado para entrenamiento de modelos: sirve para limpiar corpus en aleman e ingles antes de usarlos en entrenamiento o evaluacion, evitando que datos personales queden incorporados en datasets derivados.
- Revision de logs y trazas: puede aplicarse a registros de aplicaciones para redactar correos, telefonos e identificadores antes de su almacenamiento o analisis.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test retenido (5.230 documentos, 25.163 spans), con coincidencia exacta de limites de caracter y tipo de entidad:

| Entidad | Precision | Recall | F1 | Spans de test |
|---|---:|---:|---:|---:|
| PERSON | 0,854 | 0,909 | 0,880 | 9.186 |
| EMAIL | 0,717 | 0,885 | 0,792 | 731 |
| PHONE | 0,827 | 0,943 | 0,881 | 887 |
| IBAN | 0,705 | 0,875 | 0,781 | 295 |
| ADDRESS | 0,807 | 0,886 | 0,845 | 9.931 |
| DATE | 0,559 | 0,850 | 0,674 | 1.503 |
| ID | 0,780 | 0,939 | 0,853 | 1.997 |
| PAYMENT | 0,487 | 0,665 | 0,562 | 633 |
| Micro | 0,788 | 0,893 | 0,837 | 25.163 |

Micro F1 por idioma: 0,905 en aleman y 0,805 en ingles. En los primeros 300 documentos de test mezclados, el F1 micro por span exacto fue 0,839 con ONNX INT8 frente a 0,838 con PyTorch.

Latencia de una sola entrada (mediana de 94,5 tokens, 100 entradas retenidas, tras 10 peticiones de calentamiento; incluye tokenizacion, inferencia y decodificacion de spans, excluye carga del modelo):

| Backend | p50 (ms) | p95 (ms) |
|---|---:|---:|
| PyTorch FP32 / Tesla T4 | 5,07 | 5,67 |
| PyTorch FP32 / CPU (Xeon Platinum 8259CL, 4 hilos) | 15,35 | 21,80 |
| ONNX Runtime INT8 / CPU | 46,34 | 53,20 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo es de seis capas y el checkpoint ONNX cuantizado ocupa aproximadamente 109 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta entrenamiento y evaluacion sobre NVIDIA Tesla T4; por tamano, el modelo es ejecutable en RTX 3060, RTX 4090 y GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien funciona en CPU con latencias de 15 a 53 ms por entrada segun backend.
- Opciones de despliegue: pipeline `token-classification` de Transformers, ONNX Runtime (incluido ONNX Runtime Web para navegador), y exportacion a otros runtimes compatibles con ONNX. No se menciona soporte especifico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: p50 de 5,07 ms en T4 con PyTorch FP32, 15,35 ms en CPU con PyTorch FP32 y 46,34 ms en CPU con ONNX Runtime INT8 para entradas de mediana 94,5 tokens.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo se presenta como una solucion ligera de seis capas para deteccion de PII en aleman e ingles; no se proporcionan datos de rendimiento de otros modelos de la misma categoria para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo puede omitir PII, redactar en exceso o elegir limites de span inexactos, especialmente fuera de los dominios de los datasets de entrenamiento, en formatos de identificadores poco frecuentes, en otros idiomas o en texto con ruido de OCR.
- No cubre todas las categorias de datos personales o sensibles; su taxonomia se limita a las ocho etiquetas definidas.
- Las metricas publicadas se han medido sobre datos sinteticos, no sobre anonimizacion en entornos reales; el rendimiento en produccion puede diferir.
- El modelo no garantiza anonimizacion ni cumplimiento del GDPR; se recomienda revision humana antes de compartir o publicar texto redactado.
- La categoria PAYMENT presenta el rendimiento mas bajo (F1 0,562) y DATE tambien muestra precision limitada (0,559), por lo que estas categorias requieren especial atencion.
- El rendimiento en ingles (Micro F1 0,805) es inferior al de aleman (0,905).
- La ventana de contexto es de 192 tokens por ventana, lo que obliga a procesar documentos largos por fragmentos con solapamiento.
- Solo soporta aleman e ingles; no se ha entrenado para otros idiomas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en dominios no cubiertos por los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rickkdev/eu-pii-redactor-de
- Demo interactiva en navegador: https://huggingface.co/spaces/rickkdev/eu-pii-redactor-de
- Modelo base: https://huggingface.co/MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli
- Dataset DataikuNLP/kiji-pii-training-data: https://huggingface.co/datasets/DataikuNLP/kiji-pii-training-data
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
