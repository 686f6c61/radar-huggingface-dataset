# Tamarillo/pii-secrets-guard-tiny-en

## Resumen

Tamarillo/pii-secrets-guard-tiny-en es un modelo de clasificacion de tokens (token classification) desarrollado por Tamarillo, especializado en la deteccion y redaccion de 21 clases de informacion personal identificable (PII), informacion de salud protegida (PHI) y secretos de desarrollo (claves API, tokens de autenticacion, URIs de bases de datos, claves privadas). Se basa en el encoder ModernBERT jhu-clsp/ettin-encoder-32m y cuenta con 32.047.531 parametros, lo que lo situa en la categoria de modelos ultra-ligeros.

Su relevancia actual radica en su enfoque para guardrails de agentes de IA: procesa hasta 7.999 tokens con una latencia de 9,1 ms en CPU (64 tokens, FP32) o en navegador mediante WASM, con un checkpoint ONNX FP16 de 61,3 MB. Se distribuye bajo licencia Apache-2.0, sin requerir trust_remote_code, y ofrece integraciones con Microsoft Presidio, Transformers.js y un SDK propio (tamarillo-guardrails) orientado a pipelines de seguridad para agentes y MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.047.531 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 7.999 tokens |
| Tipos de cuantizacion | FP32 (PyTorch), FP16 (ONNX, 61,3 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT (encoder transformer) derivada de jhu-clsp/ettin-encoder-32m, con 32 millones de parametros. La tarea es token classification con etiquetado de spans tipados (typed span) para 21 clases de PII, PHI y secretos de desarrollo. La model card indica que la exportacion ONNX con atencion eager coincide con el comportamiento de PyTorch (attn_implementation="eager").

Los datos de entrenamiento provienen de cinco conjuntos declarados: Tamarillo/agent-pii-secrets-2026 (trazas de agentes), nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y Wismut/nym-pii-multilingual-data. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a un encoder de token classification). La model card menciona ejemplos de hard negatives (placeholders como "your-api-key-here" y hashes de commit Git) que sugieren un entrenamiento orientado a reducir falsos positivos.

## Capacidades

- Deteccion y redaccion de 21 clases de PII, PHI y secretos de desarrollo (claves API, tokens de autenticacion, URIs de bases de datos, claves privadas).
- Token classification con spans tipados, con estrategia de agregacion "simple" en el pipeline de transformers.
- Procesamiento de hasta 7.999 tokens por pasada.
- Ejecucion 100% local en CPU (9,1 ms para 64 tokens en FP32) y en navegador mediante WASM con Transformers.js.
- Integracion con Microsoft Presidio como recognizer drop-in.
- SDK tamarillo-guardrails con pipeline MCPGuardrailPipeline para screening de texto en logs de agentes y llamadas a herramientas.
- Capacidad de distinguir hard negatives (placeholders, hashes Git) de secretos reales.
- Soporte de tool calling / function calling: no disponible (es un modelo de clasificacion, no generativo).
- Soporte de agentes y multi-step reasoning: no disponible como capacidad generativa; se usa como guardrail en pipelines de agentes.
- Capacidades multilingues: limitado a ingles; los benchmarks OOD en turco muestran degradacion significativa.

## Casos de uso

- Redaccion de logs de agentes de IA: el modelo se integra en el pipeline MCPGuardrailPipeline para sustituir PII y secretos por etiquetas ([PERSON], [EMAIL_ADDRESS], [API_KEY]) antes de almacenar o enviar logs a sistemas externos, con latencia de milisegundos en CPU.
- Guardrail de entrada/salida en tool calls de agentes: al interceptar las llamadas a herramientas MCP, el modelo detecta claves API y URIs de bases de datos en los argumentos y evita su exfiltracion, gracias a su ventana de 7.999 tokens.
- Cumplimiento DLP en pipelines de datos: como recognizer de Microsoft Presidio, permite anonimizar ficheros de texto antes de ingestar en almacenes analiticos, aprovechando la licencia Apache-2.0 para uso comercial.
- Sanitizacion en el navegador: mediante Transformers.js y el checkpoint ONNX FP16 de 61,3 MB, se puede redactar PII en formularios o chats del lado cliente sin enviar datos a un servidor.
- Deteccion de secretos en repositorios y CI/CD: el modelo identifica claves privadas, tokens y URIs de conexion en diffs o ficheros de configuracion, con capacidad de distinguir placeholders y hashes Git para reducir falsos positivos.
- Auditoria de trazas de agentes (agent-trace auditing): el benchmark OOD sobre trazas de Phi-4-mini (F1 tipado de 0,8955) indica que el modelo es adecuado para revisar conversaciones generadas por LLMs y detectar fugas de datos sensibles.
- Enmascaramiento previo a entrenamiento: para equipos que preparan datasets de texto en ingles, el modelo permite anonimizar PII antes de fine-tuning de modelos generativos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Strictly OOD 2026 Agent-Trace PII & Secrets (Phi-4-mini) | Tamarillo/agent-pii-secrets-2026 (phi4_ood_test, OOD) | Typed Span F1 | 0,8955 |
| Strictly OOD Narrative Bias PII (YalenLabs) | YalenLabs/yalen-pii-ner-bias-audit (OOD) | Typed Span F1 | 0,6036 |
| Strictly OOD Turkish Privacy PII (BTX24) | BTX24/turkish-privacy-pii-ner (OOD) | Typed Span F1 | 0,5314 |

No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K (no aplicables a un modelo de token classification). Los datos de latencia declarados por el autor son 9,1 ms en CPU para 64 tokens en FP32 y 61,3 MB para el checkpoint ONNX FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (61,3 MB de checkpoint ONNX); en FP32, aproximadamente 128 MB de pesos mas activaciones.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU (CPU, navegador WASM).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (sin PyTorch), Transformers.js (navegador WASM), Microsoft Presidio (recognizer drop-in), SDK tamarillo-guardrails.
- Latencia y throughput estimados: 9,1 ms para 64 tokens en CPU FP32; 9,11 ms en ONNX Runtime FP32 segun la model card. Throughput no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (detectores de PII/secretos basados en encoders ligeros). Se indica "no disponible" para la comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-tiny-en | 32,0 M | 7.999 tokens | Apache-2.0 | Hugging Face, ONNX, WASM |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado principalmente en ingles; el rendimiento OOD en turco cae a F1 tipado de 0,5314, lo que sugiere baja generalizacion a otros idiomas.
- El rendimiento OOD en sesgo narrativo (YalenLabs) es de 0,6036, notablemente inferior al 0,8955 en trazas de agentes, lo que indica sensibilidad al dominio y al estilo del texto.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede haber falsos positivos o falsos negativos en la clasificacion de spans; la model card menciona hard negatives para mitigar falsos positivos en placeholders y hashes Git.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; no se declaran restricciones adicionales.
- Caveat para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- El modelo es exclusivamente de clasificacion de tokens; no genera texto ni soporta tool calling por si mismo, por lo que debe combinarse con otros componentes en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-tiny-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- SDK PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de trazas de agentes: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel sintetico financiero multilingue: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Nym PII multilingue: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
- Dataset OOD YalenLabs: https://huggingface.co/datasets/YalenLabs/yalen-pii-ner-bias-audit
- Dataset OOD turco BTX24: https://huggingface.co/datasets/BTX24/turkish-privacy-pii-ner
