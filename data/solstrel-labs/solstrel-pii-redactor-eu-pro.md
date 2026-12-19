# Solstrel-Labs/solstrel-pii-redactor-eu-pro

## Resumen

Solstrel PII Redactor EU Pro es un modelo de clasificación de tokens (token-classification) de 85,4 millones de parámetros desarrollado por Solstrel-Labs, orientado a la detección y pseudonimización de datos personales (PII) y secretos en textos en seis idiomas europeos: inglés, alemán, francés, español, italiano y neerlandés. Está afinado a partir de `jhu-clsp/mmBERT-base`, un encoder multilingüe basado en arquitectura ModernBERT, y se distribuye bajo licencia Apache 2.0 sin restricciones de acceso.

El modelo resuelve un problema concreto de cumplimiento normativo: identificar entidades sensibles (nombres, IBAN, correos, teléfonos, secretos, etc.) en flujos de datos empresariales antes de que lleguen a modelos de lenguaje, sistemas de analítica o proveedores externos. Su propuesta diferencial es ejecutarse íntegramente en CPU con un artefacto ONNX INT8 de 82 MB, sin llamadas a APIs externas, lo que permite despliegues on-premise con latencias del orden de 19 ms para secuencias de 64 tokens.

La relevancia actual radica en la combinación de tres factores: cobertura multilingüe europea, licencia permisiva para uso comercial (frente a alternativas con licencias no comerciales como CC-BY-NC-ND) y un perfil de recursos que lo hace viable en infraestructura convencional. El autor declara métricas de recall del 78,07 % en evaluación zero-shot sobre `ai4privacy/pii-masking-300k` y una tasa de falsos positivos del 0 % sobre código Python real del conjunto MBPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 85.983.035 (aproximadamente 85,4 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos safetensors en precisión completa |
| Idiomas soportados | Inglés (en), alemán (de), francés (fr), español (es), italiano (it), neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |
| Tarea | Token classification (NER / detección de PII y secretos) |
| Tamano del repositorio | 0,8 GB |
| Libreria | transformers |
| Modelo base | jhu-clsp/mmBERT-base |
| Emisiones de CO2 declaradas | 42,0 kg CO2eq (fine-tuning, 1x NVIDIA L4 / A100, nube en EE. UU.) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT afinado para clasificación de tokens con 29 entidades canónicas de PII y secretos. Al partir de `jhu-clsp/mmBERT-base`, hereda representaciones multilingües compartidas para los seis idiomas europeos cubiertos, lo que permite un único cabezal de clasificación sobre un espacio semántico común. No se trata de un modelo generativo: produce etiquetas BIO/span sobre la secuencia de entrada, sin decodificación autoregresiva.

El autor declara haber realizado fine-tuning sobre una mezcla de conjuntos sintéticos y anotados: `nvidia/Nemotron-PII`, `gretelai/gretel-pii-masking-en-v1`, `gretelai/synthetic_pii_finance_multilingual`, `nekomimi-llc/egemma-pii-secrets-synthetic` y `google-research-datasets/mbpp` (este último empleado como fuente de negativos de código). La evaluación zero-shot se realiza sobre `ai4privacy/pii-masking-300k` (split de validación), sin filas de ese conjunto en entrenamiento según la model card. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de clasificación de tokens).

Como innovación técnica destacable, la model card menciona una "clean L4 exit" que reduce la latencia a aproximadamente 8 ms cuando las primeras capas descartan la secuencia como no sensible, así como la integración con validadores deterministas de checksum (IBAN, Luhn, secretos) en la librería `solstrel-pii` para pseudonimización reversible.

## Capacidades

- Detección de entidades nombradas (NER) y PII en seis idiomas europeos con un mapa canónico de 29 entidades.
- Detección de secretos (claves, tokens, credenciales) en texto libre y en código fuente.
- Pseudonimización reversible mediante mapas de restauración (`restore_map`) generados por la librería `solstrel-pii`.
- Validación determinista combinada de IBAN, números de tarjeta (Luhn) y secretos, para reducir falsos positivos.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime, con artefacto INT8 de 82 MB.
- Integración directa con el pipeline `token-classification` de `transformers` con `aggregation_strategy="simple"`.
- No soporta generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales (visión o audio): es exclusivamente un modelo de etiquetado de spans.

## Casos de uso

- Redacción previa a LLM en pipelines RAG: el modelo se sitúa como paso anterior al envío de documentos a un modelo generativo o a una API externa, sustituyendo nombres, IBAN y correos por marcadores antes de la llamada y evitando la fuga de datos personales a terceros.
- Cumplimiento GDPR en atención al cliente: los registros de conversaciones multi-turno se procesan con el modelo para pseudonimizar entidades antes de almacenarlos en sistemas de analítica o de entrenar modelos internos, manteniendo el mapa de restauración bajo controles de acceso equivalentes a los del dato original.
- Enmascarado en entornos sanitarios (HIPAA): informes clínicos en inglés, alemán, francés o español se anonimizan antes de compartirse con investigadores o proveedores de servicios, aprovechando la cobertura multilingüe y la inferencia local sin salida a red.
- Protección de datos financieros (PCI-DSS): detección de números de tarjeta, IBAN y credenciales en tickets de soporte o correos antes de su archivado, con validación Luhn/IBAN determinista que reduce falsos positivos en documentos con muchos dígitos.
- Gateways de alto rendimiento en CI/CD: la variante Nano (10,8 MB, 3,5 ms) o el modo "clean L4 exit" del modelo Pro permiten inspeccionar logs y artefactos en pipelines sin introducir latencia apreciable, con FPR declarado del 0 % sobre código Python real.
- Localización y reentrenamiento por cliente: la model card incluye un notebook de "5-Min Localize & Retrain" para adaptar el modelo a dominios o idiomas adicionales con datos propios, útil en despliegues enterprise con vocabulario específico.
- Procesamiento on-premise en sectores regulados: al ejecutarse en CPU con ONNX Runtime y sin dependencias de red, encaja en entornos con requisitos de soberanía de datos donde no se permite el envío a servicios cloud.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | solstrel-pii-redactor-eu-pro (82 MB, Apache 2.0) | iiiorg/piiranha-v1 (1.120 MB, CC-BY-NC-ND) |
|---|---|---|
| Zero-shot `ai4privacy-300k` PII F2 | 77,3 % (recall 78,1 %) | 64,7 % |
| Zero-shot `ai4privacy-300k` Typed Span F1 | 65,9 % | No disponible |
| FPR en código Python real (`mbpp` test, 250 funciones) | 0,00 % (0/250) | 3,20 % (8/250) |
| Sondas enterprise multilingües y de secretos | 37/37 (0/6 falsos positivos en decoys) | 25/37 (1/6 falsos positivos en decoys) |
| Recall de PII en 6 idiomas (held-out) | 97,1 % (95,1 % en nivel crítico) | No disponible |
| Recall ciego en nivel crítico UE (6 idiomas) | 99,4 % | No disponible |
| FPR en documentos con negativos difíciles (579 docs) | 0,17 % | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (85,4 M de parámetros, aproximadamente 340 MB de pesos) y aproximadamente 82 MB en el artefacto ONNX INT8; la memoria adicional depende de la longitud de secuencia y del tamaño de batch.
- GPU recomendadas: no requiere GPU. En caso de usarla, cualquier GPU con al menos 1 GB de VRAM es suficiente (RTX 4090, A100, H100, L4 o T4 funcionan sin problema, pero el modelo está optimizado para CPU).
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con memoria compartida; el caso de uso principal es CPU.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime sin PyTorch mediante la librería `solstrel-pii`, y exportación a otros runtimes ONNX (por ejemplo, vLLM no aplica porque no es un modelo generativo; llama.cpp y Ollama tampoco son el formato objetivo).
- Latencia declarada: aproximadamente 19 ms en CPU para secuencias de 64 tokens en la variante Pro, con salida temprana de aproximadamente 8 ms cuando las primeras capas descartan la secuencia como no sensible. La variante Small declara 10,4 ms (3,6 ms con salida temprana) y la Nano 3,5 ms. El throughput no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| Solstrel PII Redactor EU Pro | 85,4 M | No disponible | Apache 2.0 | F2 77,3 % zero-shot en `ai4privacy-300k`; FPR 0 % en código Python | Hugging Face, sin gate |
| iiiorg/piiranha-v1 | No disponible (1.120 MB en disco) | No disponible | CC-BY-NC-ND | F2 64,7 % en `ai4privacy-300k`; FPR 3,20 % en código Python | Hugging Face |
| Solstrel PII Redactor EU Small | 35,6 M | No disponible | Apache 2.0 (misma familia) | No disponible en la información proporcionada | Hugging Face, sin gate |
| Solstrel PII Redactor EU Nano | 10,8 M | No disponible | Apache 2.0 (misma familia) | No disponible en la información proporcionada | Hugging Face, sin gate |

La comparativa principal es frente a `iiiorg/piiranha-v1`: el modelo de Solstrel declara mejor F2 zero-shot, menor tasa de falsos positivos en código y una licencia Apache 2.0 que permite uso comercial, frente a la CC-BY-NC-ND de piiranha, que restringe el uso comercial y las obras derivadas.

## Limitaciones y advertencias

- Pseudonimización frente a anonimización: según las guías del EDPB 01/2025, si la salida se acompaña de un `restore_map`, el texto resultante sigue siendo dato personal pseudonimizado bajo el GDPR, no anonimización legal. El mapa de restauración debe tratarse con los mismos controles de acceso y retención que el dato original.
- El modelo es una capa más en una estrategia de defensa en profundidad: el propio autor recomienda combinarlo con validadores deterministas de checksum (SEPA, IBAN, Luhn) y no confiar únicamente en la detección neuronal.
- Riesgo de alucinación de entidades: como todo NER, puede etiquetar como PII fragmentos que no lo son en dominios muy específicos; el FPR declarado del 0,17 % en documentos con negativos difíciles no es cero.
- Cobertura lingüística limitada a seis idiomas europeos; no se declara soporte para otras lenguas (por ejemplo, portugués, polaco o griego), lo que puede degradar el rendimiento en textos multilingües fuera de ese conjunto.
- Longitud de contexto no especificada en la información disponible; para documentos largos será necesario trocear la entrada, con el riesgo asociado de perder entidades partidas entre fragmentos.
- Métricas no verificadas: los resultados de benchmarks están declarados por el autor (`verified: false` en el model-index) y no se han validado de forma independiente.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo entrenado mayoritariamente con datos sintéticos, puede presentar menor cobertura en variedades dialectales o en nombres poco representados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (Hugging Face Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Variante Small: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-small
- Variante Nano: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-nano
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Conjunto de evaluación: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Conjunto de negativos de código: https://huggingface.co/datasets/google-research-datasets/mbpp
