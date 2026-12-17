# ThakiCloud/Thaki-KoPII-Guard-v1-onnx

## Resumen

Thaki-KoPII-Guard-v1-onnx es la exportación a ONNX Runtime del modelo ThakiCloud/Thaki-KoPII-Guard-v1, un clasificador de tokens (token classification) basado en KLUE RoBERTa-base (110 millones de parámetros) especializado en detección de información personal identificable (PII) en coreano. El modelo etiqueta cada token con un esquema BIO de 37 etiquetas que cubre 18 tipos de entidades sensibles: nombres, correos electrónicos, teléfonos surcoreanos, números de registro de residente (RRN), cuentas bancarias, licencias de conducir, pasaportes, números de la NHIS, matrículas de vehículos, direcciones, tarjetas de crédito, direcciones IP, URL, nombres de usuario, organizaciones, números de registro de no residentes (NRP), fechas de nacimiento y atributos personales.

El repositorio contiene únicamente los pesos ONNX en FP32 (opset 17, sin cuantización) y el `config.json`, con el objetivo de que consumidores de ONNX Runtime (como el motor de escaneo TASC de ThakiCloud) ejecuten el grafo exacto sin reexportar desde el repositorio fuente. Se trata de una release de investigación: el modelo fuente no ha sido validado sobre documentos operativos reales y no está certificado para producción como filtro de PII.

La relevancia actual reside en que la detección de PII en coreano es un requisito regulatorio creciente en Corea del Sur (Ley de Protección de Información Personal), y este modelo ofrece una alternativa ligera (110M parámetros, ejecutable en CPU) frente a soluciones basadas en LLM de mayor coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), `RobertaForTokenClassification` |
| Parametros totales | 110 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens declarados en `max_position_embeddings`; ventana recomendada de 384 tokens (receta híbrida: ventanas de 550 caracteres con stride 400 y ≤ 384 tokens) |
| Tipos de cuantizacion | FP32 únicamente; INT8 y cuantización mixta registradas como NO_GO para este modelo |
| Idiomas soportados | Coreano (ko) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (fichero único `model.onnx`, sin datos externos); tokenizer no incluido en este repositorio |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `klue/roberta-base` (arquitectura RoBERTa de 110M parámetros, tokenizer WordPiece con vocabulario de 50.002 tokens heredado de KLUE) sobre una tarea de token classification con 37 etiquetas BIO: `O` más pares `B-`/`I-` para 18 tipos de entidad. La exportación a ONNX se realizó con `torch.onnx.export` desde `RobertaForTokenClassification` en opset 17, en FP32 y sin modificar los pesos. La paridad frente al modelo PyTorch original es de un máximo |Δlogit| de 3,19e-5 y 323/323 coincidencias de etiqueta.

El fine-tune se realizó sobre un corpus sintético de benchmark de PII en coreano, cuya licencia y linaje se documentan en el repositorio fuente; no se redistribuye ningún dato de entrenamiento ni evaluación en este repositorio, y no se utilizó datos de AI-Hub. El grafo ONNX tiene dos entradas (`input_ids` y `attention_mask`, ambas int64 `[batch, seq]`, sin `token_type_ids`) y una salida `logits` float32 `[batch, seq, 37]`. El repositorio fuente añade reglas deterministas para RRN, correo electrónico, teléfono móvil e IPv4 (las reglas prevalecen en caso de solapamiento); los pesos por sí solos reproducen prácticamente la misma calidad en el benchmark fuente (diferencia de F1 inferior a 0,0001 entre modo NER puro y modo híbrido).

## Capacidades

- Detección y clasificación de entidades PII en texto coreano mediante etiquetado BIO token a token.
- 18 tipos de entidad: PERSON, EMAIL_ADDRESS, KR_PHONE_NUMBER, KR_RRN, KR_BANK_ACCOUNT, KR_DRIVER_LICENSE, KR_PASSPORT, KR_NHIS, KR_VEHICLE_PLATE, KR_LOCATION, CREDIT_CARD, IP_ADDRESS, URL, USERNAME, ORGANIZATION, NRP, DATE_OF_BIRTH y PERSONAL_ATTRIBUTE.
- Procesamiento de textos largos mediante ventanas deslizantes (550 caracteres, stride 400, ≤ 384 tokens por ventana).
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al coreano; no se declaran otros idiomas.

## Casos de uso

- Redacción y anonimización de documentos internos: el modelo identifica nombres, RRN, cuentas bancarias y direcciones en textos coreanos antes de almacenarlos o compartirlos, permitiendo sustituir las entidades detectadas por marcadores genéricos.
- Cumplimiento de la Ley de Protección de Información Personal (PIPA) en Corea del Sur: integrado en pipelines de revisión documental para localizar datos personales en contratos, formularios y correos antes de su tratamiento o transferencia.
- Escaneo previo a la ingesta en bases de conocimiento o sistemas RAG: el modelo actúa como filtro para detectar PII en documentos que se van a indexar, evitando que datos sensibles entren en el corpus de recuperación.
- Enmascaramiento en registros de atención al cliente: procesamiento de transcripciones y tickets en coreano para ocultar teléfonos, correos y números de cuenta antes de almacenarlos o enviarlos a herramientas de analítica.
- Preprocesamiento para entrenamiento de modelos: detección y eliminación de PII en datasets coreanos antes de utilizarlos en fine-tuning, reduciendo el riesgo de memorización de datos personales.
- Auditoría de logs y trazas de aplicaciones: análisis de registros que contienen direcciones IP, URLs y nombres de usuario para verificar que no se filtran datos identificativos en sistemas de observabilidad.
- Despliegue en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU y ocupar 0,4 GB de repositorio, es adecuado para escáneres locales en estaciones de trabajo o servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo fuente reporta números de benchmark y que la diferencia de F1 entre el modo NER puro y el modo híbrido es inferior a 0,0001, pero no se incluyen valores absolutos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo FP32 de 110M parámetros ocupa aproximadamente 0,44 GB de pesos más activaciones (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requieren A100 ni H100. El modelo está pensado para ejecución en CPU con `CPUExecutionProvider`.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU sin acelerador.
- Opciones de despliegue: ONNX Runtime (proveedor CPU documentado); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de token classification.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de integración: el tokenizer no está incluido en este repositorio y debe obtenerse del repositorio fuente `ThakiCloud/Thaki-KoPII-Guard-v1` en la revisión `bbcb56c2919efc91c67cd89bfcff389beaa12f08`; pasar `max_length` explícito (≤ 384 tokens por ventana) en lugar de confiar en el valor por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-KoPII-Guard-v1-onnx | 110M | 512 (ventana recomendada 384) | Token classification PII en coreano | CC BY-SA 4.0 | Hugging Face (ONNX) |
| Thaki-KoPII-Guard-v1 (fuente) | 110M | 512 | Token classification PII en coreano, con wrapper híbrido de reglas | CC BY-SA 4.0 | Hugging Face (PyTorch) |
| klue/roberta-base | 110M | 512 | Modelo base encoder en coreano | CC BY-SA 4.0 | Hugging Face |
| Modelos NER coreanos genéricos (p. ej. basados en KLUE RoBERTa) | ~110M | 512 | NER general (persona, organización, lugar) | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La diferencia principal frente a modelos NER genéricos es la cobertura específica de 18 tipos de PII surcoreana (RRN, NHIS, NRP, matrícula de vehículo, etc.) y la disponibilidad de exportación ONNX lista para producción en CPU.

## Limitaciones y advertencias

- Estado de release de investigación: el modelo fuente no ha sido validado sobre documentos operativos reales y no está certificado como filtro de PII para producción.
- Entrenado sobre un corpus sintético: el rendimiento sobre texto real de documentos coreanos puede diferir del benchmark sintético.
- Solo coreano: no se declara soporte para otros idiomas; el uso con texto mixto coreano-inglés no está evaluado.
- Riesgo de alucinación y falsos positivos/negativos inherente a la clasificación de tokens: el modelo puede etiquetar incorrectamente entidades o pasar por alto PII no representada en el corpus sintético.
- La cuantización INT8 y mixta está registrada como NO_GO para este modelo; solo se garantiza la inferencia en FP32.
- El tokenizer no está incluido en este repositorio; es necesario descargarlo del repositorio fuente en la revisión fijada, lo que añade una dependencia externa al despliegue.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución ("Thaki-KoPII-Guard-v1 (ThakiCloud), KLUE-RoBERTa-base (KLUE)") y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- El repositorio no contiene datos de entrenamiento ni evaluación; no se puede reproducir el entrenamiento solo con este repositorio.
- No se documentan sesgos específicos conocidos más allá de los propios de un modelo entrenado con datos sintéticos.

## Enlaces

- Repositorio Hugging Face (ONNX): https://huggingface.co/ThakiCloud/Thaki-KoPII-Guard-v1-onnx
- Repositorio fuente (PyTorch, model card completa y benchmarks): https://huggingface.co/ThakiCloud/Thaki-KoPII-Guard-v1
- Modelo base KLUE RoBERTa: https://huggingface.co/klue/roberta-base
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Documentación de ONNX Runtime: https://onnxruntime.ai/
