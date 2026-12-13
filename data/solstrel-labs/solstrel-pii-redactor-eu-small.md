# Solstrel-Labs/solstrel-pii-redactor-eu-small

## Resumen

Solstrel-pii-redactor-eu-small es un modelo de clasificación de tokens (token-classification) especializado en la detección y pseudonimización de datos personales (PII) y secretos en texto. Lo desarrolla Solstrel-Labs y se construye sobre el encoder multilingüe jhu-clsp/mmBERT-small, con 35.766.203 parámetros totales y un peso de 34,4 MB en formato ONNX INT8. Su propósito es servir como capa de cumplimiento normativo (RGPD, HIPAA, PCI-DSS) en pipelines de datos empresariales sin depender de APIs externas.

El modelo cubre seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés) y detecta 29 entidades canónicas, incluyendo datos personales y secretos. Su principal reclamo técnico es la eficiencia: aproximadamente 10,4 ms de latencia en CPU para secuencias de 64 tokens, con una ruta de salida temprana (Split-Graph L4 Early-Exit) que reduce la latencia a unos 3,6 ms en documentos empresariales limpios.

Es relevante ahora porque ofrece una alternativa ligera, con licencia Apache-2.0 y ejecutable en CPU, frente a modelos de redacción de PII mucho más pesados y con licencias restrictivas, lo que facilita su integración en entornos de producción con requisitos de soberanía de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 35.766.203 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX); safetensors en precisión original |
| Idiomas soportados | en, de, fr, es, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, destilado o ajustado a partir de jhu-clsp/mmBERT-small, orientado a etiquetado de tokens (token-classification) para reconocimiento de entidades nombradas (NER) y detección de secretos. La arquitectura es la de un encoder bidireccional estándar, sin componentes generativos, lo que explica su reducido tamaño y su idoneidad para inferencia en CPU.

El entrenamiento combina varios conjuntos de datos: nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y nekomimi-llc/egemma-pii-secrets-synthetic, además de google-research-datasets/mbpp como fuente de negativos de código. La model card no detalla el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de clasificación). La innovación destacable es la ruta de salida temprana Split-Graph L4 Early-Exit, que permite abortar el cómputo en documentos limpios y reducir la latencia en producción.

## Capacidades

- Detección de entidades PII en seis idiomas europeos (personas, direcciones, correos, teléfonos, cuentas bancarias, etc.).
- Detección de secretos (claves, tokens, credenciales) en texto y código.
- Pseudonimización con mapa de restauración (restore_map) para revertir la transformación.
- Clasificación de tokens con 29 entidades canónicas.
- Inferencia en CPU sin PyTorch mediante el paquete solstrel-pii y ONNX Runtime.
- Integración directa con el pipeline de transformers (token-classification).
- Capacidad de operar como filtro de cumplimiento en pipelines de datos.
- No dispone de tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Redacción de PII en atención al cliente: el modelo puede procesar conversaciones multi-turno y enmascarar nombres, correos y cuentas bancarias antes de almacenar o enviar los registros a sistemas externos, gracias a su detección de 29 entidades y su bajo coste en CPU.
- Cumplimiento RGPD en pipelines ETL: se integra como etapa de token-classification para pseudonimizar datos personales en flujos de datos antes de persistirlos, con la ventaja de que el mapa de restauración permite revertir la transformación cuando sea legalmente necesario.
- Detección de secretos en repositorios de código: el modelo logra un 0,00 % de falsos positivos en 250 funciones Python reales (MBPP), lo que lo hace adecuado para escanear código en CI/CD sin bloquear builds por falsas alarmas.
- Enmascaramiento en documentos financieros multilingües: cubre alemán, francés, español, italiano y neerlandés, lo que permite procesar facturas y extractos bancarios en varios países de la UE con una sola pasada.
- Gateway de datos para APIs de terceros: al ejecutarse en CPU con ~10 ms de latencia, puede desplegarse como proxy que redacta PII antes de enviar peticiones a servicios externos, sin llamadas a APIs adicionales.
- Anonimización de datasets para entrenamiento: se usa para eliminar datos personales de corpus antes de compartirlos o publicarlos, reduciendo el riesgo legal en la publicación de datasets.
- Filtro de cumplimiento en plataformas de soporte: integrado en el backend, puede marcar tickets que contengan datos sensibles para revisión manual, con una tasa de falsos positivos del 0,17 % en 579 documentos empresariales difíciles.

## Benchmarks y rendimiento

| Benchmark | solstrel-pii-redactor-eu-small | iiiorg/piiranha-v1 |
|---|---|---|
| Zero-Shot ai4privacy-300k PII F1 / F2 | 76,1 % / 71,9 % | — / 64,7 % |
| Zero-Shot ai4privacy-300k Typed Span F1 | 67,7 % | — |
| FPR en código Python real (mbpp test, 250 fn) | 0,00 % (0/250) | 3,20 % (8/250) |
| Sondas empresariales multilingües y secretos | 36/37 (0/6 FP señuelo) | 25/37 (1/6 FP señuelo) |
| F1 / Recall PII en 6 idiomas (held-out) | 97,1 % / 96,1 % | — |
| Recall crítico UE en 6 idiomas (ciego) | 98,0 % | — |
| FPR en documentos empresariales con negativos difíciles (579 docs) | 0,17 % (100 % salida temprana L4) | — |

Los resultados son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo INT8 ONNX ocupa 34,4 MB en disco y puede ejecutarse en CPU.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede ejecutarlo, pero el diseño está optimizado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (edge, CI/CD).
- Opciones de despliegue: transformers pipeline, ONNX Runtime (paquete solstrel-pii), vLLM no aplica (no es generativo), llama.cpp no aplica, Ollama no aplica, TGI no aplica.
- Latencia y throughput estimados: ~10,4 ms en CPU para L=64; ~3,6 ms con salida temprana L4 en documentos limpios; ~3,5 ms en la variante Nano.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| solstrel-pii-redactor-eu-small | 35,6 M | No disponible | Apache-2.0 | Hugging Face, abierto | 34,4 MB INT8, CPU, 6 idiomas |
| iiiorg/piiranha-v1 | No disponible | No disponible | CC-BY-NC-ND | Hugging Face | 1.120 MB, licencia no comercial |
| solstrel-pii-redactor-eu-pro | 85,4 M | No disponible | Apache-2.0 | Hugging Face | 82,0 MB INT8, mayor recall multilingüe |
| solstrel-pii-redactor-eu-nano | 10,8 M | No disponible | Apache-2.0 | Hugging Face | 10,5 MB INT8, 3,5 ms, edge |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datasets sintéticos y de PII, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: bajo por ser un modelo de clasificación, pero puede producir falsos positivos o falsos negativos en entidades ambiguas.
- Limitaciones de contexto o idioma: solo validado en en, de, fr, es, it, nl; no validado en polaco, nórdico, checo, Europa del Este ni CJK.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la pseudonimización no equivale a anonimización legal bajo el RGPD (EDPB Guidelines 01/2025); el texto con restore_map sigue siendo dato personal.
- Caveats para producción: el recall zero-shot es inferior al de la variante Pro; conviene validar con datos propios antes de desplegar; los benchmarks son declarados por el autor y no verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-small
- GitHub: https://github.com/Solstrel-Labs/solstrel-pii-redactor-eu
- Demo interactiva: https://huggingface.co/spaces/Solstrel-Labs/solstrel-pii-redactor-eu-demo
- Notebook de benchmark: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Solstrel-Labs/solstrel-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante Pro: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-pro
- Variante Nano: https://huggingface.co/Solstrel-Labs/solstrel-pii-redactor-eu-nano
