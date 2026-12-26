# ThakiCloud/Thaki-KoPII-Guard-v1-onnx

## Resumen

Thaki-KoPII-Guard-v1-onnx es la exportación FP32 a ONNX de Thaki-KoPII-Guard-v1, un modelo de clasificación de tokens (NER) de ThakiCloud especializado en la detección de información personal identificable (PII) en coreano. Se obtiene por ajuste fino de klue/roberta-base, un RoBERTa-base de 110M de parámetros con tokenizador WordPiece de 50.002 entradas, sobre un corpus sintético de PII en coreano, y produce etiquetas BIO sobre 18 tipos de entidad (persona, correo electrónico, teléfono, RRN, cuenta bancaria, permiso de conducir, pasaporte, número NHIS, matrícula, ubicación, tarjeta de crédito, IP, URL, usuario, organización, NRP, fecha de nacimiento y atributo personal).

El repositorio existe para que los consumidores de ONNX Runtime (en concreto el motor de escaneo TASC de ThakiCloud) ejecuten el grafo exportado sin volver a exportar desde el repositorio fuente. El archivo model.onnx es un único fichero sin datos externos, exportado con torch.onnx.export, opset 17 y FP32 sin cuantización; la cuantización INT8/mixta quedó registrada como NO_GO. La paridad frente al modelo PyTorch fuente es de max |Δlogit| 3,19e-5 y 323/323 coincidencias de etiqueta.

En el momento de la consulta acumula 44 descargas y 0 likes, y está marcado por el autor como versión de investigación, sin validación sobre documentos operativos reales ni certificación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base, klue/roberta-base) para token classification |
| Parametros totales | 110M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max_position_embeddings = 512 en config; la receta de evaluación usa ventanas de 550 caracteres con stride 400 y ≤ 384 tokens; la truncación del tokenizador es 384 |
| Tipos de cuantizacion | FP32 (exportación sin cuantización; INT8/mixta NO_GO) |
| Idiomas soportados | coreano (ko) |
| Licencia | CC BY-SA 4.0 (pesos y config); klue/roberta-base: CC BY-SA 4.0; tokenizador no incluido aquí |
| Formato de pesos | ONNX (model.onnx, fichero único, opset 17) y config.json |
| Tipo de tarea | token-classification (NER) con 37 etiquetas BIO: O más pares B-/I- para 18 tipos de PII |
| Entradas del grafo | input_ids (int64 [batch, seq]) y attention_mask (int64 [batch, seq]); sin token_type_ids |
| Salida | logits (float32 [batch, seq, 37]) |
| Tamaño del repositorio | 0,4 GB |
| Tokenizador | no incluido; RoBERTa WordPiece, vocab 50.002, heredado de KLUE, alojado en el repositorio fuente ThakiCloud/Thaki-KoPII-Guard-v1 (revisión bbcb56c2919efc91c67cd89bfcff389beaa12f08) |
| Sha256 de model.onnx | f440a189631f19b98e3f3acef5bf09cd35bd4ff4c4a0ae0e3f3d4ccf9e5f829b |
| Sha256 de config.json | 19cadc2246cb20981e9b0c7e83b4a5fe186520efaa3ca79e687da737a3dfa3e8 |
| Sha256 de tokenizer.json (en fuente) | 122986d48d76fad93e9e791aab2c957ed3d2c4ef682397b00001c4bf3ba5c803 |

## Arquitectura y entrenamiento

El modelo es un RobertaForTokenClassification construido sobre klue/roberta-base, sin modificaciones estructurales en la exportación: el grafo ONNX reproduce la red encoder con cabeza de clasificación por token de 37 salidas. Los pesos están sin cuantizar (FP32) y el export se realizó con torch.onnx.export en opset 17. La paridad numérica frente al checkpoint PyTorch fuente es max |Δlogit| 3,19e-5 con 323/323 etiquetas coincidentes.

El ajuste fino se hizo sobre un corpus sintético de PII en coreano cuya licencia y linaje se documentan en el repositorio fuente; este repositorio no redistribuye ningún dato de entrenamiento ni de evaluación y, según la model card, no se utilizó ningún dato de AI-Hub. No se informa del número de tokens de entrenamiento, la composición detallada del dataset ni de si hubo RLHF, DPO u otros métodos de alineación. El repositorio fuente incluye un script (kopii_guard.py) que añade reglas deterministas para RRN, correo electrónico, móvil e IPv4, con prioridad de las reglas en caso de solapamiento; este repositorio contiene solo los pesos, sin esas reglas.

## Capacidades

- Detección y etiquetado de PII en coreano mediante secuencia de etiquetas BIO con 37 clases.
- 18 tipos de entidad: PERSON, EMAIL_ADDRESS, KR_PHONE_NUMBER, KR_RRN, KR_BANK_ACCOUNT, KR_DRIVER_LICENSE, KR_PASSPORT, KR_NHIS, KR_VEHICLE_PLATE, KR_LOCATION, CREDIT_CARD, IP_ADDRESS, URL, USERNAME, ORGANIZATION, NRP, DATE_OF_BIRTH y PERSONAL_ATTRIBUTE.
- Procesamiento por ventanas de longitud; el fragmento de uso recomendado limita cada ventana a 384 tokens.
- Ejecución mediante ONNX Runtime con proveedor de CPU (CPUExecutionProvider), sin dependencia de PyTorch en inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento de múltiples pasos: es un modelo discriminativo de token classification.
- No es un modelo generativo: no produce texto, código, matemáticas ni descripciones.
- No tiene capacidades de visión ni de audio.
- No se han documentado modos especiales (thinking, especulación, decodificación especulativa).

## Casos de uso

- Anonimización previa a almacenamiento de texto coreano: pasar los campos de entrada de formularios, transcripciones o tickets por el modelo y enmascarar las entidades detectadas (persona, teléfono, RRN) antes de guardar en base de datos o en un almacén analítico.
- Redacción de documentos antes de enviarlos a revisiones o a terceros: ejecutar el modelo por ventanas de hasta 384 tokens sobre el texto y sustituir las etiquetas B-/I- detectadas por marcadores de reemplazo.
- Pretratamiento de datos para entrenamiento de modelos: filtrar o etiquetar PII en corpus sintéticos o transcripciones de log en coreano antes de incorporarlos a un pipeline de datos.
- DLP en pipelines de log o de mensajería: ejecutar el grafo ONNX en CPU junto al recolector de logs, evaluando fragmentos cortos y alertando cuando aparezcan entidades de tipos sensibles como KR_BANK_ACCOUNT, CREDIT_CARD o KR_RRN.
- Detección complementaria a reglas y expresiones regulares: combinarlo con reglas deterministas para RRN, correo, móvil e IPv4, donde las reglas ganan en solapamiento, como hace el wrapper del repositorio fuente.
- Evaluación comparativa de sistemas de PII: servir como línea base reproducible al estar publicados los sha256 de los ficheros y el revision pin del modelo y del tokenizador.
- Escaneo local en CPU sin acelerador: el export FP32 ONNX está pensado para el motor TASC de ThakiCloud y para entornos donde no se quiere instalar PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos disponibles son de comparación y de calidad interna, no de benchmarks estándar: paridad de exportación con max |Δlogit| 3,19e-5 y 323/323 etiquetas coincidentes frente al modelo PyTorch fuente; en el split de desarrollo del benchmark fuente, pesos y reglas están a menos de 0,0001 de F1; en otras frases sintéticas, solo los pesos aciertan el tipo de teléfono 27 de 48 veces frente a 39 de 48 con reglas, presentan una precisión del 25 % en cuentas bancarias y aciertan el tipo de número de seguro sanitario 16 de 48 veces.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB en FP32; en inferencia con lotes pequeños cabe en menos de 1 GB de VRAM.
- GPU recomendadas: no se recomienda ninguna GPU concreta en la documentación; por tamaño (110M, FP32) cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, dado el tamaño; la model card y el ejemplo de uso se orientan a CPU con CPUExecutionProvider.
- Opciones de despliegue: ONNX Runtime con CPUExecutionProvider (ejemplo de la model card); no se documentan recetas de despliegue para vLLM, llama.cpp, Ollama ni TGI (el formato es ONNX, no GGUF).
- Latencia y throughput: no disponibles; la model card no publica medidas.

## Comparativa con modelos similares

No se dispone de datos de niveles de rendimiento en benchmarks para comparar directamente con alternativas de la misma tarea. Las alternativas a considerar son:

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Thaki-KoPII-Guard-v1-onnx | 110M | 512 (receta: ventanas de ≤384 tokens) | CC BY-SA 4.0 | Hugging Face, ONNX FP32, 44 descargas |
| Thaki-KoPII-Guard-v1 (fuente PyTorch) | 110M | Igual | CC BY-SA 4.0 | Hugging Face, con tokenizador y reglas |
| klue/roberta-base | 110M | 512 | CC BY-SA 4.0 | Hugging Face, base del ajuste fino |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Estado de lanzamiento: versión de investigación; el modelo fuente no se ha validado sobre documentos operativos reales y no está certificado como filtro de PII para producción.
- El tokenizador no está incluido en este repositorio: hay que obtenerlo de ThakiCloud/Thaki-KoPII-Guard-v1 en la revisión fijada bbcb56c2919efc91c67cd89bfcff389beaa12f08, coincidiendo el sha256.
- Este repositorio contiene solo los pesos: no incluye las reglas deterministas del script kopii_guard.py. Sin reglas, el rendimiento empeora en frases sintéticas (teléfono 27/48 frente a 39/48; precisión de cuentas bancarias del 25 %; tipo de número NHIS 16/48).
- Longitud: la configuración declara 512 posiciones, pero la receta evaluada usa ventanas de 550 caracteres con stride 400 y ≤ 384 tokens; el llamador debe fijar explícitamente max_length ≤ 384 y trocear textos largos. No fiarse de los valores por defecto.
- Idioma: solo coreano; no se documenta soporte multilingüe.
- No redistribución de datos: este repositorio no contiene datos de entrenamiento ni de evaluación.
- Licencia CC BY-SA 4.0: es copyleft por derivadas; en uso comercial o redistribución hay obligación de atribución y de compatibilidad con la licencia de la obra derivada.
- Debe evitarse confundir con el tokenizador de otro linaje: el tokenizador es WordPiece de KLUE, no un tokenizador de linaje Gemma; los términos de Gemma no aplican.
- El archivo de cuantización INT8 o mixta está marcado como NO_GO para este modelo; no se recomienda recomprimir a INT8 sin revalidar.
- Riesgo de alucinación específico: en una tarea discriminativa el riesgo se traduce en falsos positivos y falsos negativos, no en texto inventado; la exactitud depende de las etiquetas y de la cobertura del corpus sintético.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento con datos sintéticos puede no reflejar la distribución de nombres, direcciones y números reales en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-KoPII-Guard-v1-onnx
- Repositorio fuente: https://huggingface.co/ThakiCloud/Thaki-KoPII-Guard-v1
- Modelo base: https://huggingface.co/klue/roberta-base
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Revisión fijada del modelo fuente: bbcb56c2919efc91c67cd89bfcff389beaa12f08 (usada para el tokenizador y para la paridad de exportación)
