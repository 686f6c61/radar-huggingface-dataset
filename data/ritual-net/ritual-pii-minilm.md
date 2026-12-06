# Ritual-Net/ritual-pii-minilm

## Resumen

Ritual PII MiniLM es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto. Lo desarrolla Ritual-Net y deriva por fine-tuning del checkpoint `crp4222/privaite-pii-minilm`, que a su vez se basa en la arquitectura `microsoft/Multilingual-MiniLM-L12-H384`. El modelo etiqueta 15 tipos de entidad distintos, entre ellos personas, direcciones, datos de contacto, identificadores gubernamentales y financieros, y secretos como claves de API o contraseñas.

La relevancia práctica del modelo está en su orientación a producción: se distribuye con un grafo ONNX cuantizado dinámicamente a INT8 por canal, pensado para inferencia en CPU, con un tamaño de fichero de 118.020.597 bytes y dimensión de batch 1. Esto lo hace adecuado para pipelines de redacción o anonimización de datos en tiempo real sin necesidad de GPU. El tokenizer fija `model_max_length` en 256, lo que acota el coste por documento.

Con 117.517.855 parámetros totales y licencia BSD-3-Clause, el modelo se posiciona como una alternativa ligera y permisiva para tareas de cumplimiento de privacidad (RGPD, redacción de logs, saneado de datasets). Su rendimiento medido en el subconjunto de test de `nvidia/Nemotron-PII` alcanza un F1 de 0,9023, por encima del modelo padre (0,8789).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (Multilingual-MiniLM-L12-H384: 12 capas, hidden size 384, 12 cabezas de atención) |
| Parametros totales | 117.517.855 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`model_max_length` del tokenizer) |
| Tipos de cuantizacion | INT8 dinámica por canal (ONNX); pesos safetensors en precisión original |
| Idiomas soportados | multilingual, en |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors, ONNX (`onnx/model_int8.onnx`, 118.020.597 bytes, batch 1) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con hidden size 384 y 12 cabezas de atención, correspondiente a la arquitectura `microsoft/Multilingual-MiniLM-L12-H384`. Sobre esta base se aplica una cabeza de clasificación de tokens con 15 tipos de entidad: `PERSON`, `CONTACT`, `ADDRESS`, `GOV_ID`, `FINANCIAL`, `SECRET`, `NETWORK_ID`, `RECORD_ID`, `DATE_OF_BIRTH`, `DATE`, `LOCATION`, `ORGANIZATION`, `AGE`, `DEMOGRAPHIC` y `OTHER`. El fine-tuning actualiza la red completa, incluidos los embeddings de tokens.

El entrenamiento partió del checkpoint `crp4222/privaite-pii-minilm` (revisión `e5f6a01d465c9a2489a74a95ff1151359b759213`) y se seleccionó el run b de un barrido: 2 épocas con learning rate 2e-5, que obtuvo el mejor F1 micro en validación held-out (0,8618). El grafo ONNX se exportó con atención eager y se fusionó con `onnxruntime.transformers.optimizer` (`model_type="bert"`, 12 cabezas, hidden size 384); el fichero publicado es la versión INT8 dinámica por canal de ese grafo fusionado. No se documenta en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que la muestra de evaluación de 2.000 filas proviene del split de test de `nvidia/Nemotron-PII` y no se usó para entrenar ni para elegir el barrido.

## Capacidades

- Detección de PII en prosa, JSON y código fuente, con 15 tipos de entidad etiquetados.
- Extracción de nombres de persona, direcciones, datos de contacto (email, teléfono), fechas, fechas de nacimiento y edad.
- Identificación de identificadores gubernamentales (`GOV_ID`, `US_SSN`) y financieros (`FINANCIAL`, `CREDIT_CARD`).
- Detección de secretos en texto: `API_KEY`, `PASSWORD_IN_TEXT` y `SECRET`.
- Reconocimiento de identificadores de red (`NETWORK_ID`) y de registro (`RECORD_ID`).
- Etiquetado de organizaciones, localizaciones y atributos demográficos.
- Soporte multilingüe declarado (multilingual, en), aunque el rendimiento medido se reporta sobre datos en inglés.
- Inferencia en CPU mediante ONNX Runtime con proveedor `CPUExecutionProvider`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un clasificador de tokens, no un modelo generativo.

## Casos de uso

- Redacción de PII en logs de aplicación: el modelo puede procesar cada línea o bloque de hasta 256 tokens y sustituir spans de tipo `PERSON`, `CONTACT`, `ADDRESS` o `SECRET` antes de persistir los logs, reduciendo el riesgo de filtrar datos personales en sistemas de observabilidad.
- Saneado de datasets antes de entrenamiento: integrado en un pipeline de preprocesado, permite eliminar o enmascarar identificadores (`GOV_ID`, `FINANCIAL`, `RECORD_ID`) de corpus que se van a publicar o reutilizar, con un coste de CPU bajo gracias al grafo INT8.
- Cumplimiento RGPD en Atención al cliente: al analizar transcripciones o tickets, el modelo detecta nombres, direcciones y datos de contacto para anonimizarlos antes de que el texto llegue a sistemas de terceros o a modelos generativos.
- Detección de secretos en repositorios de código: al aplicarse sobre código fuente y ficheros de configuración, identifica `API_KEY`, `PASSWORD_IN_TEXT` y `SECRET`, lo que permite construir un pre-commit hook o un escaneo periódico en CI/CD.
- Enmascarado previo a LLMs: como paso anterior a enviar texto a un modelo generativo externo, el detector localiza y redacta PII, de modo que el prompt enviado al proveedor no contenga datos personales.
- Anonimización de documentos para investigación: en la preparación de corpus clínicos o legales, el modelo marca `DATE_OF_BIRTH`, `AGE`, `DEMOGRAPHIC` y `LOCATION`, facilitando la desidentificación antes de compartir los datos.
- Moderación y auditoría de contenido: permite revisar textos introducidos por usuarios en busca de datos personales de terceros (doxxing) antes de publicarlos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una muestra fija de 2.000 filas del split de test de `nvidia/Nemotron-PII` (`random.Random(20261119)`), con decodificador a nivel de palabra y umbral 0,7:

| Metrica | Modelo padre | Ritual PII MiniLM |
|---|---:|---:|
| Precision | 0,8963 | 0,9330 |
| Recall | 0,8622 | 0,8735 |
| F1 | 0,8789 | 0,9023 |

Barrido de hiperparámetros (F1 micro exact-span en validación held-out y F1 micro HTTP en un chequeo separado de 400 documentos):

| Run | Epocas | Learning rate | F1 micro held-out | F1 micro HTTP |
|---|---:|---:|---:|---:|
| a | 1 | 1e-5 | 0,8564 | 1,0000 |
| b | 2 | 2e-5 | 0,8618 | 1,0000 |
| c | 2 | 1e-5 | 0,8488 | 1,0000 |
| d | 2 | 2e-5 | 0,8508 | 1,0000 |

Recall por tipo de entidad (gold frente a modelo padre y este modelo), con las diferencias más destacadas:

| Tipo | Gold | Padre | Este modelo | Diferencia (puntos) |
|---|---:|---:|---:|---:|
| PERSON | 2911 | 2873/2911 | 2883/2911 | +0,34 |
| ADDRESS | 442 | 436/442 | 439/442 | +0,68 |
| LOCATION | 1536 | 1425/1536 | 1432/1536 | +0,46 |
| ORGANIZATION | 1112 | 1082/1112 | 1085/1112 | +0,27 |
| DATE | 2294 | 2112/2294 | 2124/2294 | +0,52 |
| DATE_OF_BIRTH | 365 | 364/365 | 365/365 | +0,27 |
| AGE | 156 | 124/156 | 141/156 | +10,90 |
| DEMOGRAPHIC | 1879 | 1415/1879 | 1406/1879 | -0,48 |
| GOV_ID | 337 | 127/337 | 127/337 | +0,00 |
| FINANCIAL | 697 | 603/697 | 684/697 | +11,62 |
| API_KEY | 99 | 94/99 | 94/99 | +0,00 |
| PASSWORD_IN_TEXT | 151 | 146/151 | 147/151 | +0,66 |
| SECRET | 222 | 215/222 | 215/222 | +0,00 |
| NETWORK_ID | 1028 | 275/1028 | 275/1028 | +0,00 |
| RECORD_ID | 1062 | 990/1062 | 1052/1062 | +5,84 |
| OTHER | 254 | 0/254 | 0/254 | +0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable al tratarse de un modelo de clasificación de tokens y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el grafo ONNX INT8 está diseñado para CPU y ocupa aproximadamente 118 MB en disco.
- GPU recomendadas: no aplica para el flujo principal; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero no está optimizado para ella.
- Cabe en cualquier equipo consumer: el modelo en INT8 ocupa ~118 MB, por lo que puede ejecutarse en portátiles y contenedores con pocos recursos.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), Transformers con PyTorch (pesos safetensors), y cualquier servidor compatible con modelos `token-classification` de Hugging Face. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El límite de 256 tokens por pasada y el batch fijo de 1 en el grafo ONNX condicionan el rendimiento; para documentos largos será necesario trocear y agregar resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Ritual PII MiniLM | 117,5 M | 256 tokens | Detección de PII, 15 tipos | BSD-3-Clause | Hugging Face (Ritual-Net y praveen-ritual) |
| `crp4222/privaite-pii-minilm` (padre) | no disponible | no disponible | Detección de PII | no disponible | Hugging Face |
| `microsoft/Multilingual-MiniLM-L12-H384` (base) | ~117 M | 512 tokens (típico en MiniLM) | Encoder multilingüe genérico | no disponible en esta ficha | Hugging Face |

La comparación con modelos especializados en PII de otros proveedores (por ejemplo, detectores basados en Presidio o modelos tipo GLiNER) no está disponible en la información proporcionada. El modelo padre es la referencia directa y sobre él se mide una mejora de +2,34 puntos de F1 en la muestra reportada.

## Limitaciones y advertencias

- El modelo es un detector, no un dictamen legal: la model card indica explícitamente que una puntuación no debe tratarse como una determinación jurídica.
- Ventana de contexto de solo 256 tokens: documentos largos deben trocearse, con riesgo de perder spans que crucen los límites de fragmento.
- El rendimiento medido se reporta sobre datos en inglés; el soporte multilingüe está declarado pero no se aportan métricas por idioma.
- Clases con recall bajo y sin mejora respecto al padre: `GOV_ID` (127/337), `NETWORK_ID` (275/1028) y `OTHER` (0/254), lo que limita su uso para esos tipos sin reglas adicionales.
- `DEMOGRAPHIC` empeora ligeramente respecto al padre (-0,48 puntos), lo que puede afectar a tareas de desidentificación de atributos demográficos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección; el umbral 0,7 es una elección del autor y debe calibrarse por aplicación.
- El decodificador a nivel de palabra y el criterio de cobertura (mitad de caracteres) condicionan las métricas reportadas; otros decodificadores pueden dar resultados distintos.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero requiere conservar el aviso de copyright y la cláusula de exención de responsabilidad.
- El repositorio tiene pocas descargas (81) y ningún like en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No se documenta el dataset de entrenamiento ni su composición, lo que dificulta evaluar sesgos por dominio o idioma.

## Enlaces

- Hugging Face (Ritual-Net): https://huggingface.co/Ritual-Net/ritual-pii-minilm
- Modelo padre: https://huggingface.co/crp4222/privaite-pii-minilm
- Arquitectura base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Dataset de evaluación: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Repositorio alternativo del mismo modelo: https://huggingface.co/praveen-ritual/ritual-pii-minilm
- ONNX Runtime: https://onnxruntime.ai/
- Documentación de Transformers para token classification: https://huggingface.co/docs/transformers/tasks/token_classification
