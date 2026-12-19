# Solstrel-Labs/solstrel-pii-redactor-eu-nano

## Resumen

Solstrel PII Redactor EU Nano es un modelo de clasificación de tokens (token-classification) de 10,8 millones de parámetros desarrollado por Solstrel Labs, diseñado para detectar y redactar información personal identificable (PII) y secretos en texto multilingüe. Está afinado a partir de `jhu-clsp/mmBERT-small`, un encoder transformer de 4 capas con vocabulario de 8.000 tokens, y se distribuye en formato ONNX INT8 de 10,5 MB con licencia Apache 2.0.

El modelo resuelve un problema concreto de cumplimiento normativo: la redacción de datos personales en flujos de trabajo empresariales (GDPR, HIPAA, PCI-DSS) sin depender de APIs externas ni de GPUs. Su relevancia radica en la combinación de tamaño reducido (10,5 MB), latencia de 3,5-4,1 ms en CPU estándar y soporte para seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés), lo que permite desplegarlo en navegadores vía WASM, pipelines de CI/CD, gateways de alta concurrencia y entornos edge.

La familia incluye tres variantes: Nano (10,8M parámetros), Small (35,6M) y Pro (85,4M), todas con la misma licencia permisiva y orientadas a distintos compromisos entre latencia y recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-small`, 4 capas) |
| Parametros totales | 10.843.099 (10,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos originales en safetensors |
| Idiomas soportados | en, de, fr, es, it, nl (6 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8), safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 4 capas y vocabulario de 8.000 tokens, derivado de `jhu-clsp/mmBERT-small` mediante fine-tuning para clasificación de tokens (NER). La tarea es etiquetado de spans sobre 29 entidades canónicas relacionadas con PII y secretos, incluyendo `ACCOUNT_ID`, `AGE`, `BANK_ACCOUNT`, `COORDINATE`, `CREDIT_CARD`, `CREDIT_CARD_CVV`, `DATE`, `DATE_OF_BIRTH`, `DEVICE` y otras hasta completar las 29 categorías.

El entrenamiento se realizó sobre una mezcla de datasets: `nvidia/Nemotron-PII`, `gretelai/gretel-pii-masking-en-v1`, `gretelai/synthetic_pii_finance_multilingual`, `nekomimi-llc/egemma-pii-secrets-synthetic` y `google-research-datasets/mbpp` (este último usado como fuente de negativos de código Python para reducir falsos positivos). No se emplearon filas del benchmark de evaluación `ai4privacy/pii-masking-300k`, que se reservó como conjunto estrictamente zero-shot. El fine-tuning consumió 14,0 kg de CO2eq estimados, ejecutado en una GPU NVIDIA L4 o A100 en la nube (EE. UU.). No se especifica el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplica habitualmente a modelos de clasificación de tokens).

## Capacidades

- Detección de PII en texto multilingüe sobre 29 entidades canónicas (nombres, direcciones, tarjetas de crédito, cuentas bancarias, fechas de nacimiento, coordenadas, dispositivos, etc.).
- Detección de secretos y credenciales en texto y código fuente.
- Pseudonimización con mapa de restauración (`restore_map`) para revertir la redacción.
- Clasificación de tokens (token-classification) con salida a nivel de span.
- Ejecución en CPU sin PyTorch mediante ONNX Runtime (librería `solstrel-pii`).
- Inferencia en navegador vía WASM y en entornos edge.
- Soporte para seis idiomas europeos: inglés, alemán, francés, español, italiano y neerlandés.
- Diseñado para minimizar falsos positivos en código Python (0,00% FPR en 250 funciones del split test de MBPP).
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo de clasificación, no generativo).

## Casos de uso

- Redacción de PII en logs de aplicaciones: el modelo procesa cada línea de log en 3,5-4,1 ms en CPU, permitiendo pseudonimizar nombres, correos y tarjetas antes de enviar los logs a un sistema centralizado de observabilidad, cumpliendo con GDPR sin coste de GPU.
- Gateways de cumplimiento en tiempo real: integrado en un proxy HTTP o gateway de API, redacta PII en payloads de entrada y salida con latencia sub-5 ms, adecuado para entornos de alta concurrencia donde no es viable llamar a un LLM.
- Saneamiento de datasets para entrenamiento: antes de usar corpus internos para entrenar modelos, se ejecuta el redactor sobre los documentos para eliminar PII y secretos, reduciendo el riesgo legal del dataset resultante.
- Detección de secretos en pipelines de CI/CD: el modelo analiza diffs y ficheros de configuración en busca de credenciales, claves y tokens antes de permitir un merge o despliegue, con 0% de falsos positivos en código Python según la evaluación del autor.
- Redacción en navegador (WASM): aplicaciones web que procesan formularios o chats de usuario pueden ejecutar el modelo localmente en el cliente, evitando enviar PII a servidores y facilitando el cumplimiento del GDPR por diseño.
- Pseudonimización de documentos financieros y sanitarios: el mapa de restauración permite mantener la trazabilidad (pseudonimización, no anonimización legal) en expedientes que requieren referencia cruzada, cumpliendo HIPAA y PCI-DSS en el tratamiento de tarjetas y datos clínicos.
- Filtrado previo en pipelines de atención al cliente: antes de pasar transcripciones o correos a un LLM generativo, se redactan los datos personales para reducir la exposición del proveedor del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | solstrel-pii-redactor-eu-nano (10,5 MB, Apache-2.0) | iiiorg/piiranha-v1 (1.120 MB, CC-BY-NC-ND) |
|---|---|---|
| Zero-Shot `ai4privacy-300k` PII F2 | 65,8% | 64,7% |
| Zero-Shot Typed Span F1 (`ai4privacy-300k`) | 61,36% | No disponible |
| FPR en código Python real (`mbpp` test, 250 funciones) | 0,00% (0/250) | 3,20% (8/250) |
| Sondas empresariales multilingües y de secretos | 35/37 (0/6 FP en señuelos) | 25/37 (1/6 FP en señuelos) |
| Recall / F1 en nivel crítico, 6 idiomas (held-out) | 99,0% / 97,9% | No disponible |
| Recall ciego nivel crítico UE, 6 idiomas | 93,5% | No disponible |
| FPR en documentos con negativos difíciles (579 docs) | 0,00% (4,1 ms CPU) | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecución en CPU vía ONNX Runtime); el modelo ocupa 10,5 MB en disco en INT8.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU x86 o ARM moderna. Si se usa GPU, cualquier tarjeta con soporte ONNX Runtime es suficiente (no se especifican modelos concretos).
- Cabe en cualquier GPU consumer y también en dispositivos sin GPU (móviles, Raspberry Pi, navegadores).
- Opciones de despliegue: ONNX Runtime (librería `solstrel-pii`), navegador vía WASM, integración en pipelines CI/CD, gateways y funciones serverless. No se documenta soporte nativo para `transformers.pipeline` en la variante Nano (el autor remite a las variantes Small y Pro para ese caso).
- Latencia y throughput estimados: ~3,5-4,1 ms por inferencia en CPU estándar con longitud L=64; 4,1 ms en documentos con negativos difíciles (579 docs).

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto | Licencia | Rendimiento PII F2 | Disponibilidad |
|---|---|---|---|---|---|---|
| solstrel-pii-redactor-eu-nano | 10,8M | 10,5 MB (INT8 ONNX) | No disponible | Apache 2.0 | 65,8% (zero-shot) | Hugging Face, ungated |
| solstrel-pii-redactor-eu-small | 35,6M | 34,4 MB (INT8 ONNX) | No disponible | Apache 2.0 | No disponible en la información | Hugging Face |
| solstrel-pii-redactor-eu-pro | 85,4M | 82,0 MB (INT8 ONNX) | No disponible | Apache 2.0 | No disponible en la información | Hugging Face |
| iiiorg/piiranha-v1 | No disponible | 1.120 MB | No disponible | CC-BY-NC-ND | 64,7% (zero-shot) | Hugging Face |

La ventaja diferencial de Nano frente a `piiranha-v1` es el tamaño (100 veces menor), la licencia permisiva para uso comercial (Apache 2.0 frente a CC-BY-NC-ND) y el 0% de falsos positivos en código Python. Las variantes Small y Pro cubren escenarios donde se prioriza el recall sobre la latencia.

## Limitaciones y advertencias

- Pseudonimización frente a anonimización: cuando la salida se acompaña de un `restore_map`, el texto transformado sigue siendo dato personal pseudonimizado según el GDPR (directrices EDPB 01/2025), no anonimización legal.
- Compromiso de capacidad por 4 capas: con 10,5 MB y vocabulario de 8.000 tokens, Nano rinde por debajo de Small y Pro en prosa ruidosa fuera de distribución y en tipado ambiguo de entidades. Para documentos complejos conviene usar Small o Pro.
- Alcance lingüístico limitado: entrenado y evaluado explícitamente en seis idiomas (en, de, fr, es, it, nl); el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación de entidades: como todo modelo de clasificación de tokens, puede etiquetar falsamente fragmentos de texto como PII en dominios no vistos; el autor reporta 0% FPR en los conjuntos evaluados, pero no hay garantía fuera de ellos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no incluye garantías ni cláusulas de responsabilidad por errores de redacción.
- No es un modelo generativo: no puede explicar sus decisiones ni razonar sobre el contexto; la salida se limita a etiquetas de span.
- El modelo no está verificado de forma independiente: los resultados de benchmarks son declarados por el autor (`verified: false` en el model-index).
- No se documenta la longitud máxima de contexto soportada, lo que dificulta planificar el procesamiento de documentos muy largos (requeriría troceado manual).

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-nano
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y reentrenamiento (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Variante Small: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-small
- Variante Pro: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
