# seongyeon1/ko-pii-ner-roberta-base-v2

## Resumen

ko-pii-ner-roberta-base-v2 es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto jurídico y administrativo en coreano. Lo desarrolla el usuario seongyeon1 y se construye mediante fine-tuning del modelo base klue/roberta-base, con 110.059.049 parámetros totales. Su propósito es servir como motor de anonimización y desidentificación en flujos de documentos legales (sentencias, autos, comunicaciones oficiales) donde la fuga de datos personales tiene implicaciones legales y de privacidad.

La versión v2 corrige un problema concreto de la v1: los falsos positivos sobre cadenas que no son PII pero comparten patrón numérico o estructural con ella (números de expediente judicial, referencias de leyes, fechas de sentencia, marcadores de rol como "소외 1"). Para ello añade una capa de plantillas sintéticas manuscritas (L5, 2.400 ejemplos) con negativos difíciles, manteniendo intacto el esquema de 20 etiquetas y 41 clases BIO, de modo que es intercambiable con la v1 sin cambiar el tokenizador ni el pipeline.

El modelo es relevante para equipos que necesitan desidentificar corpus jurídicos coreanos antes de su publicación, análisis o reutilización, un caso de uso con demanda creciente por las obligaciones de protección de datos. Es un modelo compacto (base, ~110M parámetros) entrenado en 59 minutos sobre Apple Silicon MPS, lo que lo hace desplegable en hardware modesto, aunque con las limitaciones propias de un fine-tuning de una sola época sobre un modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base, KLUE) para token classification |
| Parametros totales | 110.059.049 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar vía herramientas externas) |
| Idiomas soportados | coreano (ko) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa base (klue/roberta-base) con una cabeza de clasificación de tokens sobre 41 clases BIO que cubren 20 tipos de entidad PII. El entrenamiento parte del checkpoint base y aplica fine-tuning supervisado con pérdida focal (α=1.0, γ=2.0, peso 0.1 para la etiqueta O) durante 1 época, batch 32, learning rate 2e-5 con warmup de 500 pasos, max_length 256 con padding dinámico. El conjunto de entrenamiento combina el split train de ko-pii-ner-100k (78.963 ejemplos) con el split train de ko-pii-ner-legal-l5 (2.400 ejemplos), totalizando 81.363 ejemplos. El entrenamiento se ejecutó en 59 minutos sobre Apple Silicon MPS y terminó con train loss de 0.0544.

La innovación técnica de la v2 es la capa L5: 17 plantillas manuscritas que reproducen la estructura de sentencias y documentos oficiales (encabezados, fallos, citas, fórmulas de modificación legal, designación de tribunal, tablas numéricas, numeración de comunicaciones internas) y que se rellenan con un generador para producir números de expediente, referencias legales, marcadores de posición, fechas de sentencia y columnas numéricas. Estas cadenas se etiquetan como O, mientras que los nombres reales de personas (partes, jueces, abogados, testigos) se etiquetan como PERSON_NAME incluso cuando aparecen tras sustantivos de rol. No se usaron textos originales de sentencias externas en el entrenamiento.

## Capacidades

- Detección y clasificación de 20 tipos de entidad PII en coreano mediante etiquetado BIO de 41 clases.
- Reconocimiento de nombres de persona (PERSON_NAME) en contextos jurídicos, incluidos jueces, abogados, testigos y partes.
- Detección de identificadores numéricos: RRN (número de registro de residente), número de placa (PLATE_NUM), fecha de nacimiento (DOB), número de registro de empresa (BIZ_REG_NUM), número de tarjeta (CARD_NUM), número de pasaporte (PASSPORT_NUM), dirección IP (IP_ADDRESS), identificador de usuario (USER_ID).
- Detección de afiliaciones (AFFILIATION) y expresiones de dirección.
- Discriminación de negativos difíciles: números de expediente judicial, referencias de leyes y decretos, fechas de sentencia y marcadores de rol se clasifican como O.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de extracción, no generativo).
- Capacidades multilingües: solo coreano.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio; su salida es una secuencia de etiquetas por token.

## Casos de uso

- Anonimización de sentencias antes de su publicación: el modelo recorre el texto y sustituye nombres, números de registro de residente, fechas de nacimiento y direcciones por marcadores, reduciendo el riesgo de reidentificación en la difusión de resoluciones judiciales.
- Desidentificación de expedientes administrativos: en comunicaciones oficiales y expedientes internos, permite localizar números de registro de empresa, identificadores de usuario y afiliaciones para aplicar una política de minimización de datos antes de archivar o compartir.
- Preparación de corpus jurídicos para investigación: al eliminar PII de sentencias y autos, permite construir datasets reutilizables para análisis jurisprudencial o entrenamiento de otros modelos sin comprometer datos personales.
- Cumplimiento normativo en despachos y departamentos legales: integrado como paso previo a la revisión humana, marca los fragmentos que requieren enmascaramiento y genera una lista de entidades detectadas auditable.
- Filtrado previo en pipelines de e-discovery: el modelo clasifica documentos y resalta los que contienen PII, de modo que el equipo jurídico prioriza la revisión manual sobre los documentos de mayor riesgo.
- Enmascaramiento en herramientas de gestión documental: mediante la pipeline de token-classification con aggregation_strategy="simple", se integra en un servicio que devuelve las entidades y sus offsets para que la aplicación aplique la sustitución correspondiente.
- Detección de negativos difíciles en documentos legales: al no marcar números de expediente ni referencias legales como PII, reduce el ruido en la revisión y evita enmascarar información necesaria para la trazabilidad del documento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test oficial de KDPII (2.006 ejemplos reales no usados en entrenamiento ni validación):

| `test_kdpii` | n | P | R | F1 | F5 |
|---|---:|---:|---:|---:|---:|
| v1 | 2.006 | 0.9119 | 0.9354 | 0.9235 | 0.9344 |
| **v2** | 2.006 | 0.9143 | 0.9372 | 0.9256 | **0.9363** |

En el test interno (9.888 ejemplos) la v2 obtiene F5 de 0.9937, y sobre 580 documentos sin PII no produce ningún falso positivo (0 en ambos modelos).

Evaluación sobre 100 sentencias reales no usadas en entrenamiento (recuento de predicciones que no se solapan con la PII anotada, sin postprocesado):

| Etiqueta | v1 | v2 |
|---|---:|---:|
| PLATE_NUM | 313 | 13 |
| DOB | 264 | 3 |
| USER_ID | 174 | 6 |
| RRN | 72 | 2 |
| BIZ_REG_NUM | 36 | 2 |
| IP_ADDRESS | 28 | 3 |
| CARD_NUM | 20 | 2 |
| PASSPORT_NUM | 14 | 0 |
| AFFILIATION | 320 | 146 |
| PERSON_NAME | 805 | 512 |

Sobre las mismas sentencias, la v2 recupera 38 de 39 nombres reales anotados (v1: 39/39) y 61 de 65 expresiones de dirección (v1: 65/65).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 110M parámetros ocupan aproximadamente 0,44 GB; con overhead de activaciones y batch pequeño, cabe holgadamente en 2 GB. En fp16 o int8 el consumo baja a ~0,22 GB y ~0,11 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 3060 o T4 funcionan sin problema. También es viable en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en Apple Silicon vía MPS, como en el propio entrenamiento.
- Opciones de despliegue: pipeline de transformers, TGI (Text Generation Inference no aplica; usar Inference Endpoints o servidores de token-classification), vLLM no aplica para token classification, ONNX Runtime, o exportación a GGUF para llama.cpp/Ollama si se convierte el modelo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ko-pii-ner-roberta-base-v2 | 110M | 256 | NER de PII en coreano jurídico | CC-BY-SA-4.0 | Hugging Face |
| ko-pii-ner-roberta-base (v1) | 110M | 256 | NER de PII en coreano | CC-BY-SA-4.0 | Hugging Face |
| klue/roberta-base | 110M | 512 | Modelo base de lenguaje coreano | CC-BY-SA-4.0 | Hugging Face |

La comparación con otros modelos de PII en coreano no está disponible en la información proporcionada. Frente a la v1, la v2 mantiene el mismo esquema de etiquetas y tokenizador, mejora la precisión en negativos difíciles y reduce drásticamente los falsos positivos en sentencias, a costa de una ligera pérdida de sensibilidad en expresiones de dirección y en nombres (38/39 frente a 39/39).

## Limitaciones y advertencias

- Entrenado durante solo 1 época sobre un modelo base; no se ha evaluado con un conjunto anotado por humanos de documentos de oficina reales.
- La evaluación sobre sentencias se basa en una muestra de 100 documentos y el criterio de anotación del conjunto de referencia difiere del esquema del modelo (prioriza nombres de instituciones y no anota nombres de jueces ni abogados); los recuentos de falsos positivos son una tendencia observada, no una medida de precisión.
- La capa L5 procede de 17 plantillas manuscritas; en documentos legales con estilos distintos al de las plantillas el efecto puede ser menor.
- Los nombres ya enmascarados por el tribunal (por ejemplo, 김○수) no se trataron específicamente en el entrenamiento.
- La v2 responde menos que la v1 ante nombres de distritos y aldeas aislados (동/리); si el caso de uso requiere eliminar ese tipo de topónimos, conviene comparar con la v1.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; se recomienda revisión humana en producción.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia CC-BY-SA-4.0 con cláusula ShareAlike heredada de KLUE: las obras derivadas deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial y la integración en productos propietarios.
- Antes de desplegar en producción, reevaluar obligatoriamente con texto real del dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seongyeon1/ko-pii-ner-roberta-base-v2
- Modelo v1: https://huggingface.co/seongyeon1/ko-pii-ner-roberta-base
- Dataset ko-pii-ner-100k: https://huggingface.co/datasets/seongyeon1/ko-pii-ner-100k
- Dataset ko-pii-ner-legal-l5: https://huggingface.co/datasets/seongyeon1/ko-pii-ner-legal-l5
- Modelo base KLUE RoBERTa: https://huggingface.co/klue/roberta-base
- Paper KLUE (arXiv:2105.09680): https://arxiv.org/abs/2105.09680
- Dataset ai4privacy pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- KDPII (DOI): https://doi.org/10.5281/zenodo.10968609
