# Solstrel-Labs/solstrel-pii-redactor-eu-nano

## Resumen

`solstrel-pii-redactor-eu-nano` es un modelo de clasificación de tokens (token-classification) especializado en la detección y pseudonimización de información personal identificable (PII) y secretos en texto. Lo desarrolla Solstrel-Labs y se distribuye bajo licencia Apache-2.0, sin restricciones de acceso (ungated). Con solo 10,8 millones de parámetros (10,5 MB en ONNX INT8), está diseñado para inferencia en CPU, entornos edge y navegador mediante WASM, además de pipelines de CI/CD y pasarelas de alta concurrencia.

El modelo deriva de `jhu-clsp/mmBERT-small`, un encoder multilingüe de tipo ModernBERT, y se ha entrenado para cubrir seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés) con un conjunto canónico de 29 entidades PII, incluyendo datos financieros, identificadores nacionales, credenciales y secretos. Su propuesta de valor es clara: ofrecer detección de PII de baja latencia (3,5 ms por secuencia en CPU) sin dependencias de PyTorch ni llamadas a APIs externas.

Es relevante ahora porque las organizaciones sujetas a GDPR, HIPAA y PCI-DSS necesitan filtrar datos personales en logs, código y flujos de texto antes de que salgan del perímetro, y un modelo de 10 MB ejecutable en cualquier CPU elimina la barrera de coste e infraestructura que imponen los LLM de gran tamaño para esta tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-small`) |
| Parámetros totales | 10.843.099 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (ONNX), 8-bit |
| Idiomas soportados | en, de, fr, es, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 4 capas y un vocabulario de 8k tokens, según se desprende de las notas del autor sobre el compromiso de capacidad ("4-Layer Capacity Trade-Off"). Se usa como cabecera de clasificación de tokens (NER) para etiquetar spans de 29 entidades PII. La inferencia se sirve mediante ONNX Runtime en CPU, sin necesidad de PyTorch, y se empaqueta en la librería `solstrel-pii` para pseudonimización con mapa de restauración.

El entrenamiento combina varios datasets: `nvidia/Nemotron-PII`, `gretelai/gretel-pii-masking-en-v1`, `gretelai/synthetic_pii_finance_multilingual` y `nekomimi-llc/egemma-pii-secrets-synthetic`. El autor declara que ninguna fila de `ai4privacy/pii-masking-300k` se usó en entrenamiento, de modo que la evaluación sobre ese conjunto es estrictamente zero-shot. También se usó `google-research-datasets/mbpp` como conjunto de negativos de código (funciones Python reales) para reducir falsos positivos en código fuente. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un modelo NER). La innovación destacable es la optimización para latencia sub-4 ms en CPU y una tasa de falsos positivos nula sobre código Python real.

## Capacidades

- Detección de 29 entidades PII y secretos: cuentas bancarias, tarjetas de crédito, CVV, documentos nacionales, pasaportes, licencias de conducir, identificadores médicos, direcciones IP, MAC, coordenadas, fechas de nacimiento, emails, organizaciones, ubicaciones, entre otras.
- Pseudonimización con mapa de restauración (`restore_map`), que permite revertir la transformación.
- Clasificación de tokens multilingüe en seis idiomas europeos.
- Inferencia en CPU pura mediante ONNX Runtime, sin PyTorch ni GPU.
- Ejecución en navegador vía WASM y en entornos edge.
- Detección de secretos sintéticos (credenciales, claves) en texto y código.
- No soporta tool calling, agentes ni generación de texto: es un modelo discriminativo de etiquetado.

## Casos de uso

- **Pseudonimización de logs de aplicación**: el modelo se inserta en el pipeline de logging para enmascarar emails, IPs y tokens antes de escribir a disco o enviar a un agregador, con 3,5 ms por entrada en CPU y sin coste de GPU.
- **Filtrado previo a LLM (guardrail de entrada)**: antes de enviar texto de usuario a un modelo generativo externo, se ejecuta el redactor para eliminar PII y cumplir con GDPR; su baja latencia permite hacerlo en línea sin degradar la experiencia.
- **Cumplimiento PCI-DSS en pasarelas de pago**: detección de números de tarjeta y CVV en texto libre de tickets o correos de soporte, con etiquetas específicas `CREDIT_CARD` y `CREDIT_CARD_CVV`.
- **Anonimización de datasets de entrenamiento**: procesamiento por lotes de corpus multilingües para eliminar PII antes de publicar o compartir datos, aprovechando el soporte de seis idiomas.
- **Escaneo en CI/CD**: integración como paso de pipeline que analiza diffs y logs de build en busca de secretos y PII; el 0 % de falsos positivos sobre funciones Python reales evita bloquear builds legítimos.
- **Redacción en el navegador**: despliegue vía ONNX/WASM en una extensión o formulario web para enmascarar datos personales en el cliente antes de que se envíen al servidor, sin que el texto salga del dispositivo.
- **Cumplimiento HIPAA en notas clínicas**: detección de `MEDICAL_ID`, fechas de nacimiento y nombres en texto sanitario para desidentificación previa a análisis.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | solstrel-pii-redactor-eu-nano | iiiorg/piiranha-v1 |
|---|---|---|
| F2 zero-shot en `ai4privacy/pii-masking-300k` (validation) | 65,8 % | 64,7 % |
| F1 de spans tipados zero-shot | 61,36 % | no disponible |
| Tasa de falsos positivos en código Python (`mbpp` test, 250 funciones) | 0,00 % (0/250) | 3,20 % (8/250) |
| Sondas multilingües y de secretos empresariales | 35/37 (0/6 FP en decoys) | 25/37 (1/6 FP en decoys) |
| Recall/F1 en tier crítico, 6 idiomas (held-out) | 99,0 % / 97,9 % | no disponible |
| Recall en tier crítico, 6 idiomas (ciego) | 93,5 % | no disponible |
| FPR en documentos con negativos difíciles (579 docs) | 0,00 % (4,1 ms CPU) | no disponible |

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo pesa 10,5 MB en INT8 ONNX y se ejecuta en memoria RAM.
- **GPU recomendadas**: no aplica; el diseño es CPU-first. Cualquier CPU moderna es suficiente.
- **Consumer GPU**: no necesaria; tampoco se aprovecharía.
- **Despliegue**: ONNX Runtime en CPU, navegador vía WASM, librería `solstrel-pii`, y contenedores ligeros. No soporta `transformers.pipeline` nativo (el autor remite a las variantes `small` y `pro` para eso).
- **Latencia**: ~3,5 ms por secuencia de longitud 64 en CPU estándar; ~4,1 ms en documentos de negativos difíciles. Throughput alto por la ausencia de GPU y el tamaño mínimo.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño disco | Idiomas | Licencia | Latencia CPU | F2 zero-shot |
|---|---|---|---|---|---|---|
| solstrel-pii-redactor-eu-nano | 10,8 M | 10,5 MB | 6 | Apache-2.0 | ~3,5 ms | 65,8 % |
| solstrel-pii-redactor-eu-small | 35,6 M | 34,4 MB | 6 | Apache-2.0 | 10,4 ms | no disponible |
| solstrel-pii-redactor-eu-pro | 85,4 M | 82,0 MB | 6 | Apache-2.0 | ~19 ms | no disponible |
| iiiorg/piiranha-v1 | no disponible | 1.120 MB | no disponible | CC-BY-NC-ND | no disponible | 64,7 % |

La ventaja del nano frente a `piiranha-v1` es doble: licencia permisiva para uso comercial (frente a CC-BY-NC-ND) y una huella 100 veces menor con F2 ligeramente superior. Frente a sus hermanos `small` y `pro`, el nano pierde recall en prosa ruidosa fuera de distribución, pero gana en latencia y despliegue.

## Limitaciones y advertencias

- **Pseudonimización no es anonimización**: según las directrices EDPB 01/2025, si la salida se acompaña de un `restore_map`, el texto sigue siendo dato personal bajo GDPR y no constituye anonimización legal.
- **Capacidad reducida**: con 4 capas y vocabulario de 8k, el modelo rinde peor que `small` y `pro` en prosa ruidosa fuera de distribución y en el tipado de entidades ambiguas.
- **Ámbito lingüístico limitado**: solo se ha entrenado y evaluado en en, de, fr, es, it y nl; no hay garantías fuera de esos idiomas.
- **Riesgo de falsos negativos**: un F2 zero-shot del 65,8 % implica que una parte sustancial de PII en datos no vistos puede pasar sin detectar; para entornos de alto riesgo conviene combinarlo con reglas o con el modelo `pro`.
- **Riesgo de alucinación de entidades**: como todo NER, puede etiquetar spans como PII cuando no lo son, aunque el autor reporta 0 % de FPR en código Python y en documentos con negativos difíciles.
- **Licencia**: Apache-2.0 permite uso comercial sin restricciones de atribución más allá de las habituales; aun así, la responsabilidad del cumplimiento normativo recae en el desplegador.
- **No apto para generación**: no produce texto ni razonamiento; es exclusivamente un etiquetador de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-nano
- GitHub: https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y fine-tuning: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Variante small: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-small
- Variante pro: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
