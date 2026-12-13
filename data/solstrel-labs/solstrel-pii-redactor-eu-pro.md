# Solstrel-Labs/solstrel-pii-redactor-eu-pro

## Resumen

Solstrel-pii-redactor-eu-pro es un modelo de clasificación de tokens (token-classification) especializado en la detección y pseudonimización de datos personales (PII) y secretos en textos de seis lenguas europeas: inglés, alemán, francés, español, italiano y neerlandés. Lo desarrolla Solstrel-Labs y se distribuye bajo licencia Apache-2.0 sin restricciones de acceso (ungated). Está construido sobre el modelo base jhu-clsp/mmBERT-base, una arquitectura ModernBERT multilingüe, y cuenta con 85.983.035 parámetros totales (aproximadamente 85,4 millones, 82 MB en formato INT8 ONNX).

El modelo resuelve un problema concreto de cumplimiento normativo: la necesidad de detectar datos personales y secretos (nombres, IBAN, correos electrónicos, credenciales, etc.) en flujos de texto multilingües sin enviar información sensible a APIs externas. Está pensado para ejecutarse localmente en CPU, con soporte tanto para la pipeline estándar de transformers como para ONNX Runtime sin PyTorch, lo que facilita su integración en entornos empresariales con requisitos de privacidad estrictos (RGPD, HIPAA, PCI-DSS).

Su relevancia actual radica en la combinación de tamaño reducido, latencia baja en CPU (aproximadamente 19 ms para secuencias de 64 tokens), cobertura de 29 entidades PII y un conjunto de benchmarks declarados que incluyen evaluación zero-shot sobre ai4privacy/pii-masking-300k y una tasa de falsos positivos del 0 % sobre código Python real del split de test de MBPP. Forma parte de una familia de tres tamaños (pro, small, nano) que permite ajustar el equilibrio entre recall y coste computacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional), base jhu-clsp/mmBERT-base |
| Parámetros totales | 85.983.035 (aproximadamente 85,4 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ONNX, 82 MB); pesos safetensors en precisión original |
| Idiomas soportados | en, de, fr, es, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional basado en ModernBERT, concretamente en la variante multilingüe jhu-clsp/mmBERT-base, adaptado a la tarea de token-classification para etiquetado de entidades PII. La cabeza de clasificación produce etiquetas BIO sobre un mapa canónico de 29 entidades. El modelo se distribuye también en formato ONNX cuantizado a INT8 (82 MB), lo que permite inferencia en CPU sin PyTorch mediante el paquete `solstrel-pii`.

Los datos de entrenamiento declarados en la model card incluyen los conjuntos nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y nekomimi-llc/egemma-pii-secrets-synthetic. Para la evaluación de falsos positivos en código se utiliza google-research-datasets/mbpp (split de test, 250 funciones Python). La model card indica que ninguna fila de ningún split de ai4privacy se usó en entrenamiento, de modo que la evaluación sobre ai4privacy/pii-masking-300k es estrictamente zero-shot. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a token-classification).

Como innovación destacable, el modelo incorpora en su ecosistema (`solstrel-pii`) pseudonimización reversible con mapa de restauración y validadores deterministas de checksum (IBAN mod-97 SEPA, Luhn, prefijos de secretos) que complementan la detección neuronal. También ofrece una salida temprana optimizada para secuencias limpias (aproximadamente 8 ms en L=4).

## Capacidades

- Detección de entidades PII sobre un mapa canónico de 29 tipos (nombres, correos, IBAN, teléfonos, direcciones, identificadores, etc.).
- Detección de secretos y credenciales (prefijos de claves, tokens) combinada con validadores deterministas.
- Pseudonimización reversible: genera texto enmascarado con etiquetas tipo `<PERSON_1>`, `<EMAIL_1>` y un mapa de restauración asociado.
- Clasificación de tokens multilingüe en seis lenguas europeas (en, de, fr, es, it, nl).
- Inferencia en CPU sin PyTorch mediante ONNX Runtime (paquete `solstrel-pii`).
- Integración directa con la pipeline `token-classification` de transformers con `aggregation_strategy="simple"`.
- Capacidad de servir como capa de detección en arquitecturas de defensa en profundidad junto a validadores de checksum y controles de acceso.
- No se declaran capacidades de generación de texto, razonamiento, código generativo, visión, audio ni tool calling; es exclusivamente un modelo de etiquetado.

## Casos de uso

- Redacción de PII en pipelines de ingesta de datos: el modelo etiqueta entidades personales en textos multilingües antes de almacenarlos o enviarlos a sistemas analíticos, con la ventaja de ejecutarse en CPU local sin llamadas a APIs externas.
- Cumplimiento RGPD en atención al cliente: se puede intercalar en el procesamiento de transcripciones o correos para enmascarar nombres, IBAN y correos antes de que el texto llegue a herramientas de análisis o a modelos generativos de terceros.
- Pseudonimización reversible en entornos sanitarios o financieros: gracias al mapa de restauración y a los validadores de checksum (IBAN mod-97, Luhn), permite enmascarar datos y recuperarlos de forma controlada, ajustándose a flujos donde se requiere trazabilidad.
- Gateways de seguridad y prevención de fugas de secretos: con latencia de aproximadamente 19 ms en CPU para L=64, puede colocarse en el camino crítico de peticiones para detectar credenciales o claves antes de que salgan de la red.
- Procesamiento por lotes de documentos multilingües: la cobertura de seis lenguas europeas y el formato ONNX INT8 permiten desplegar el modelo en servidores sin GPU para clasificar grandes volúmenes de documentos.
- Integración en CI/CD y análisis de código: la tasa declarada de falsos positivos del 0 % sobre 250 funciones Python de MBPP lo hace adecuado para escanear repositorios en busca de secretos sin generar ruido excesivo.
- Despliegue en el borde (edge): la variante nano de la familia (10,8 M de parámetros, 3,5 ms) permite escenarios de muy baja latencia, mientras que la variante pro se reserva para máxima recall multilingüe.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | solstrel-pii-redactor-eu-pro | iiiorg/piiranha-v1 |
|---|---|---|
| Zero-shot ai4privacy-300k PII F2 | 77,3 % (recall 78,1 %) | 64,7 % |
| Zero-shot ai4privacy-300k Typed Span F1 | 65,9 % | no disponible |
| FPR en código Python real (MBPP test, 250 funciones) | 0,00 % (0/250) | 3,20 % (8/250) |
| Sondas empresariales multilingües y de secretos | 37/37 (0/6 FP en decoys) | 25/37 (1/6 FP en decoys) |
| Recall PII held-out en 6 lenguas | 97,1 % (95,1 % en capa crítica) | no disponible |
| Recall ciego capa crítica UE en 6 lenguas | 99,4 % | no disponible |
| FPR en documentos con negativos difíciles (579 docs) | 0,17 % | no disponible |

Métricas del model-index sobre ai4privacy/pii-masking-300k (validation, mapa canónico de 29 entidades): recall 78,07 %, F2 77,33 %, F1 de span tipado 65,87 %. Sobre MBPP test: FPR 0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo en INT8 ONNX ocupa 82 MB y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no necesarias; cualquier GPU con suficiente memoria para cargar los pesos en safetensors (menos de 1 GB) puede acelerar la inferencia, pero el diseño está orientado a CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; también en dispositivos de borde.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime mediante el paquete `solstrel-pii`, y endpoints compatibles (tag `endpoints_compatible`). No se declara soporte específico para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a token-classification de este tamaño.
- Latencia y throughput: aproximadamente 19 ms por secuencia de 64 tokens en CPU para la variante pro (aproximadamente 8 ms con salida temprana en secuencias limpias L=4). La variante small declara 10,4 ms y la nano 3,5 ms. No se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño en disco | Notas |
|---|---|---|---|---|---|
| solstrel-pii-redactor-eu-pro | 85,4 M | no disponible | Apache-2.0 | 82 MB (INT8 ONNX) | 6 lenguas europeas, 29 entidades, F2 77,3 % zero-shot |
| iiiorg/piiranha-v1 | no disponible | no disponible | CC-BY-NC-ND | 1.120 MB | F2 64,7 % zero-shot; licencia no comercial |
| solstrel-pii-redactor-eu-small | 35,6 M | no disponible | Apache-2.0 | 34,4 MB (INT8 ONNX) | 10,4 ms en CPU; equilibrio producción |
| solstrel-pii-redactor-eu-nano | 10,8 M | no disponible | Apache-2.0 | 10,5 MB (INT8 ONNX) | 3,5 ms; orientado a edge y CI/CD |

La comparativa directa disponible en la model card es con iiiorg/piiranha-v1, donde el modelo pro declara mejor F2 zero-shot (77,3 % frente a 64,7 %), menor FPR en código (0 % frente a 3,20 %) y mejor resultado en sondas empresariales (37/37 frente a 25/37), además de una licencia permisiva frente a CC-BY-NC-ND.

## Limitaciones y advertencias

- La pseudonimización con mapa de restauración no constituye anonimización legal según las directrices EDPB 01/2025: el texto transformado sigue siendo dato personal y el mapa de restauración debe tratarse con los mismos controles de acceso y retención que los datos originales.
- El modelo es una capa de detección, no una solución completa: debe combinarse con validadores deterministas de checksum (IBAN mod-97, Luhn, prefijos de secretos) y controles de acceso en arquitecturas de defensa en profundidad.
- La model card trunca la sección de limitaciones conocidas ("Language..."), por lo que no se dispone del listado completo de escenarios donde otros modelos superan a este.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; los valores de recall y F1 zero-shot (78,07 % y 65,87 %) indican que queda margen de error en la detección de spans tipados.
- Cobertura lingüística limitada a seis lenguas europeas; no se declara soporte para otras lenguas.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentos largos sin fragmentación.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y falsos negativos en la etiquetación; la tasa declarada de FPR en documentos con negativos difíciles es del 0,17 %.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales declaradas, pero conviene verificar las licencias de los datasets de entrenamiento citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva (Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Variante small: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-small
- Variante nano: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-nano
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Benchmark zero-shot: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Benchmark de código: https://huggingface.co/datasets/google-research-datasets/mbpp
