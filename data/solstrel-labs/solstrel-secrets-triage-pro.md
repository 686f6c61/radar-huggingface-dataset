# Solstrel-Labs/solstrel-secrets-triage-pro

## Resumen

Solstrel Secrets Triage Pro es un clasificador de texto basado en ModernBERT desarrollado por Solstrel-Labs, diseñado para filtrar falsos positivos en escáneres de secretos basados en expresiones regulares como gitleaks o trufflehog. El modelo distingue credenciales realmente filtradas de artefactos que suelen disparar alertas: DSNs de Sentry, configuraciones web de Firebase, sitekeys de Cloudflare Turnstile, hashes SRI de lockfiles, SHAs de git, ULIDs, logs enmascarados y fixtures de pruebas.

La arquitectura es un encoder ModernBERT de 12 capas, destilado de jhu-clsp/mmBERT, con vocabulario recortado a 32.768 tokens y longitud máxima de 512. Los pesos suman 85.939.202 parámetros y el repositorio ocupa 0,4 GB. Se distribuye en ONNX cuantizado QUInt8 (84,18 MB) con una latencia p50 de aproximadamente 19,6 ms en CPU, sin necesidad de PyTorch.

Su relevancia actual radica en que permite ejecutar el triaje de secretos directamente en runners de CI estándar (GitHub Actions) antes de que un escáner genere ruido en los informes, con licencia Apache-2.0 y un paquete de cumplimiento empresarial incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder de 12 capas (destilado de jhu-clsp/mmBERT) |
| Parametros totales | 85.939.202 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length) |
| Tipos de cuantizacion | ONNX QUInt8 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (QUInt8) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo ModernBERT con 12 capas, derivado de jhu-clsp/mmBERT mediante destilación y con el vocabulario recortado a 32.768 tokens. La entrada se trunca a 512 tokens y la salida se obtiene con la cabeza estándar de Hugging Face `AutoModelForSequenceClassification`, lo que permite cargarlo con las utilidades habituales de la librería. Existe además una versión ONNX cuantizada en QUInt8 (84,18 MB) pensada para inferencia en CPU sin dependencia de PyTorch.

La model card indica que el modelo se obtuvo por fine-tuning y declara una estimación de emisiones de 34 kg de CO2 equivalente, calculada a partir del tiempo de GPU de entrenamiento con la media de la red eléctrica de EE. UU. Todos los conjuntos de datos de entrenamiento fueron auditados individualmente para asegurar procedencia limpia para uso comercial (CC0-1.0, Apache-2.0, MIT, CC-BY-4.0, ODC-BY) y ausencia de fuga en la evaluación. No se especifica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO, que en un clasificador de este tipo no son habituales.

## Capacidades

- Clasificación binaria de texto orientada al triaje de fugas de secretos (etiqueta REAL_SECRET y probabilidad asociada).
- Distinción entre credenciales reales y falsos positivos habituales: DSNs de Sentry, configuración web de Firebase, sitekeys de Cloudflare Turnstile, hashes SRI de lockfiles, SHAs de git, ULIDs, logs enmascarados y fixtures de pruebas.
- Funciona sobre diffs de pull request y sobre informes JSON generados por gitleaks, con salida en formato SARIF.
- Ejecución en CPU sin PyTorch, con latencia p50 de aproximadamente 19,6 ms.
- Integración declarada con GitHub Actions mediante una acción de cinco líneas y con una CLI (`solstrel-secrets scan` y `solstrel-secrets triage`).
- Soporte multilingüe declarado en los metadatos (en, multilingual), aunque la model card no detalla el alcance por idioma.
- No dispone de tool calling, modo de razonamiento, visión ni audio: es un clasificador de secuencias, no un modelo generativo.

## Casos de uso

- Filtrado de falsos positivos en pipelines de CI/CD: el modelo se ejecuta sobre el diff de un pull request antes de que gitleaks o trufflehog generen alertas, reduciendo el ruido que llega a los revisores de seguridad.
- Triaje de informes existentes de gitleaks: con `solstrel-secrets triage --gitleaks gitleaks-report.json --sarif triaged.sarif` se reclasifican los hallazgos y se emite un SARIF limpio para integrarlo en el flujo de revisión.
- Puerta de bloqueo en GitHub Actions: configurado con `fail-on-secret: "true"` y umbral 0,75, el modelo puede detener un merge cuando detecta una credencial real en el diff, sin necesidad de infraestructura GPU.
- Escaneo de monorepos empresariales: la combinación de ventana de 512 tokens y ejecución en CPU permite procesar diffs grandes en runners estándar, donde un modelo generativo sería inviable por coste y latencia.
- Auditoría de repositorios históricos: la CLI permite recorrer commits o diffs acumulados para localizar credenciales filtradas antes de una rotación masiva de claves.
- Integración en herramientas de AppSec propias: la API de Python (`SecretsTriage(tier="pro")`) expone `label` y `probability`, lo que facilita incorporar el triaje a un servicio interno de análisis de código.
- Detección de secretos en llamadas a herramientas de agentes: los benchmarks incluyen un conjunto de tool calls (Tamarillo Phi-4 OOD), por lo que el modelo también es aplicable a la revisión de argumentos de herramientas en pipelines de agentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | ROC AUC | F1 | Recall | Tasa de falsos positivos |
|---|---:|---:|---:|---:|
| Multi-Axis CI/CD Stress Test (N=46, ONNX QUInt8 @0,75) | 1,0 | 0,973 | 100,0 % | 3,57 % |
| Unseen Adversarial Diffs (MegaHO187, ONNX QUInt8 @0,75) | 1,0 | 1,0 | 100,0 % | 0,0 % |
| Blind Adversarial Suite (Blind61) | 1,0 | 0,988 | 100,0 % | 5,0 % |
| Tamarillo Phi-4 OOD MCP Tool Calls (N=467) | 0,9991 | 0,963 | 93,98 % | 0,66 % |
| Source Code Held-Out (nisaefendioglu, N=240) | 0,9958 | 0,971 | 97,5 % | 3,33 % |

El model-index del Hub recoge tres de estos conjuntos (Multi-Axis CI/CD Stress Test, Unseen Adversarial Diffs y Tamarillo Phi-4 OOD Test); el resto proviene de la tabla de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la ruta principal; el modelo está pensado para CPU. En la variante ONNX QUInt8 el artefacto pesa 84,18 MB, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; el diseño prioriza ejecución en CPU. Cualquier GPU con soporte de ONNX Runtime podría usarse, pero no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: sí, con margen amplio, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (QUInt8), Hugging Face `AutoModelForSequenceClassification` con los pesos safetensors, la CLI `solstrel-secrets` y la acción de GitHub Actions `Solstrel-Labs/solstrel-secrets@v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput: latencia p50 de aproximadamente 19,6 ms en CPU según la model card. No se publica throughput agregado.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de triaje de secretos. Las alternativas habituales en este espacio son escáneres basados en reglas (gitleaks, trufflehog), no modelos neuronales comparables en parámetros y contexto, por lo que no se ofrece una tabla comparativa con datos que no consten.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; conviene reproducirlos sobre el propio corpus antes de confiar en las métricas.
- El conjunto Multi-Axis CI/CD Stress Test tiene solo 46 casos, y Blind61 y MegaHO187 son también conjuntos pequeños, lo que limita la significación estadística de las métricas cercanas a 1,0.
- La ventana de contexto es de 512 tokens: diffs o ficheros más largos deben trocearse, y el modelo no ve el contexto global del repositorio.
- Es un clasificador binario: no identifica el tipo de secreto ni su gravedad, solo si la cadena parece una credencial real.
- El soporte multilingüe está declarado en los metadatos, pero la model card no detalla cobertura por idioma ni métricas fuera del inglés.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en credenciales con formatos poco frecuentes o en falsos positivos con estructura similar a una clave real.
- La licencia Apache-2.0 permite uso comercial; el repositorio incluye un paquete de cumplimiento (LICENSE_CHAIN.json, bom.cdx.json, ARB_PACKET.md, TRAINING_DATA_SUMMARY.md, calibration.json, SHA256SUMS) que conviene revisar en entornos regulados.
- El umbral recomendado es 0,75; ajustarlo cambia el equilibrio entre recall y tasa de falsos positivos, y los datos publicados corresponden a ese umbral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-secrets-triage-pro
- Acción de GitHub Actions: https://github.com/Solstrel-Labs/solstrel-secrets
- Modelo base citado (jhu-clsp/mmBERT): no se proporciona enlace en la información disponible
- Conjunto de evaluación citado (Tamarillo/agent-pii-secrets-2026): no se proporciona enlace en la información disponible
