# Solstrel-Labs/solstrel-secrets-triage-small

## Resumen

Solstrel-Labs/solstrel-secrets-triage-small es un clasificador de texto basado en un encoder ModernBERT de 12 capas, desarrollado por Solstrel Labs y publicado bajo licencia Apache-2.0. Su proposito es filtrar falsos positivos generados por escaneres de secretos basados en expresiones regulares (como gitleaks o trufflehog) y analizar diffs de pull requests directamente en runners de CI con CPU estandar, distinguiendo credenciales realmente filtradas de elementos benignos como DSNs de Sentry, configuraciones web de Firebase, sitekeys de Cloudflare Turnstile, hashes SRI de lockfiles, SHAs de git, ULIDs, logs enmascarados y fixtures de test.

El modelo cuenta con 35.744.258 parametros y un tamano de repositorio de 0,2 GB. Se distribuye en formato ONNX cuantizado QUInt8 (34,98 MB) y safetensors, con una latencia mediana en CPU de aproximadamente 10,5 ms, sin requerir PyTorch en tiempo de inferencia. Su relevancia actual radica en que aborda un problema operativo concreto de DevSecOps y AppSec: la alta tasa de falsos positivos de los escaneres regex en pipelines de integracion continua, donde cada alerta no verificada consume tiempo de revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder de 12 capas (destilado de jhu-clsp/mmBERT, vocabulario recortado a 32.768 tokens) |
| Parametros totales | 35.744.258 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Maximo 512 tokens (max_length=512) |
| Tipos de cuantizacion | ONNX QUInt8 (34,98 MB); pesos safetensors en precision completa |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (QUInt8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 12 capas, obtenido por destilacion a partir de jhu-clsp/mmBERT, con el vocabulario recortado a 32.768 tokens y una longitud maxima de secuencia de 512 tokens. Se expone mediante la interfaz estandar `AutoModelForSequenceClassification` de Hugging Face y se distribuye tambien como grafo ONNX cuantizado en QUInt8 para inferencia en CPU sin dependencia de PyTorch.

La model card indica que todos los conjuntos de datos de entrenamiento fueron auditados individualmente para garantizar procedencia compatible con uso comercial (CC0-1.0, Apache-2.0, MIT, CC-BY-4.0 y ODC-BY) y ausencia de fuga en evaluacion. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card declara una estimacion de emisiones de 18 kg de CO2 equivalente, calculada a partir del tiempo de GPU de ajuste fino con el promedio de la red electrica de EE. UU. El repositorio incluye un paquete de cumplimiento empresarial con `LICENSE_CHAIN.json`, `bom.cdx.json`, `ARB_PACKET.md`, `TRAINING_DATA_SUMMARY.md`, `calibration.json` y `SHA256SUMS`.

## Capacidades

- Clasificacion binaria de fragmentos de texto y diffs para determinar si contienen un secreto real filtrado.
- Filtrado de falsos positivos de escaneres regex (gitleaks, trufflehog) mediante clasificacion neuronal pura, sin postprocesado regex segun la model card.
- Analisis de diffs de pull requests para deteccion de credenciales en cambios de codigo.
- Distincion de secretos reales frente a negativos dificiles: DSNs de Sentry, configuraciones web de Firebase, sitekeys de Cloudflare Turnstile, hashes SRI de lockfiles, SHAs de git, ULIDs, logs enmascarados y fixtures de test.
- Clasificacion de llamadas a herramientas (tool calls) en entornos MCP, segun el benchmark OOD sobre Tamarillo/agent-pii-secrets-2026.
- Ejecucion en CPU sin PyTorch, con latencia mediana de aproximadamente 10,5 ms por inferencia en formato ONNX QUInt8.
- Integracion con GitHub Actions mediante una accion reutilizable (`Solstrel-Labs/solstrel-secrets@v1`) y salida en formato SARIF.
- No dispone de capacidades generativas, de razonamiento multi-paso, vision, audio ni tool calling como emisor; es exclusivamente un clasificador.

## Casos de uso

- Filtrado de alertas de gitleaks en CI: el modelo recibe cada hallazgo del informe JSON de gitleaks y devuelve una probabilidad de secreto real, permitiendo descartar falsos positivos antes de bloquear el pipeline o abrir un ticket. Es adecuado porque su latencia de ~10,5 ms en CPU permite procesar cientos de hallazgos por ejecucion sin GPU.
- Escaneo de diffs en pull requests: la accion de GitHub Actions en modo `diff` analiza los cambios de la rama frente a `origin/main` y falla el check si se supera el umbral configurado (por defecto 0,75), evitando que credenciales lleguen a la rama principal.
- Triaje y enriquecimiento de informes SARIF: el comando `triage --gitleaks gitleaks-report.json --sarif triaged.sarif` convierte las alertas del escaner en un SARIF priorizado, integrable en plataformas de gestion de vulnerabilidades.
- Monitorizacion de llamadas a herramientas en agentes LLM: el modelo clasifica argumentos de tool calls (por ejemplo, en servidores MCP) para detectar si un agente esta a punto de exponer una credencial, con un F1 de 0,9787 en el conjunto OOD Tamarillo Phi-4.
- Revision de codigo asistida en equipos de AppSec: priorizacion de hallazgos en repositorios grandes donde los escaneres regex generan ruido por hashes, ULIDs y fixtures, reduciendo el volumen de revision manual.
- Cumplimiento y auditoria de secretos en historicos de repositorio: clasificacion masiva de candidatos extraidos de commits antiguos para decidir que credenciales requieren rotacion.
- Integracion en pipelines de despliegue con runners sin GPU: al ejecutarse en CPU con ONNX QUInt8 y sin PyTorch, encaja en runners estandar de GitHub Actions o GitLab CI con recursos limitados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark (held-out / OOD) | ROC AUC | F1 | Recall | Tasa de falsos positivos |
|---|---:|---:|---:|---:|
| Multi-Axis CI/CD Stress Test (N=46, ONNX @0,75) | 1,0 | 1,0 | 100,0 % | 0,0 % |
| Unseen Adversarial Diffs (MegaHO187, ONNX @0,75) | 1,0 | 0,9955 | 99,1 % | 0,0 % |
| Blind Adversarial Suite (Blind61) | 1,0 | 0,988 | 100,0 % | 5,0 % |
| Tamarillo Phi-4 OOD MCP Tool Calls (N=467) | 0,9983 | 0,9787 | 96,99 % | 0,66 % |
| Source Code Held-Out (nisaefendioglu, N=240) | 0,9884 | 0,9669 | 97,5 % | 4,17 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el grafo ONNX QUInt8 ocupa 34,98 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica para el formato ONNX QUInt8; cualquier CPU moderna es suficiente. Los pesos safetensors en precision completa pueden cargarse en GPU consumer si se desea, pero no es el escenario previsto.
- Cabe en GPU consumer: si, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (formato QUInt8), Hugging Face `AutoModelForSequenceClassification` con safetensors, CLI `solstrel-secrets` (instalable con `pip install solstrel-secrets`) y la accion de GitHub Actions `Solstrel-Labs/solstrel-secrets@v1`.
- Latencia y throughput estimados: latencia mediana p50 de aproximadamente 10,5 ms por inferencia en CPU con ONNX QUInt8, segun la model card. El throughput no se especifica.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia de categoria, el modelo compite funcionalmente con escaneres deterministas basados en regex (gitleaks, trufflehog) y con clasificadores de secretos genericos, pero no se dispone de datos de rendimiento de esos sistemas en los mismos conjuntos de evaluacion.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| solstrel-secrets-triage-small | 35,7 M | 512 tokens | Clasificador neuronal (ModernBERT) | Apache-2.0 |
| gitleaks | No aplica (reglas regex) | No aplica | Escaner determinista | MIT |
| trufflehog | No aplica (reglas + verificacion) | No aplica | Escaner determinista con verificacion | AGPL-3.0 |

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Los conjuntos de evaluacion son pequenos en algunos casos (N=46 en el stress test, N=61 en Blind61), lo que limita la significancia estadistica de las metricas cercanas al 100 %.
- La ventana de contexto esta limitada a 512 tokens, por lo que diffs o archivos largos deben fragmentarse antes de la clasificacion.
- Es un clasificador binario: no identifica el tipo de secreto ni su gravedad, solo la probabilidad de que sea un secreto real.
- No se detallan sesgos conocidos ni la composicion exacta del dataset de entrenamiento en la informacion disponible.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en dominios muy alejados de los datos de entrenamiento; la tasa de falsos positivos sube al 5,0 % en Blind61 y al 4,17 % en codigo fuente held-out.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe revisar el paquete de cumplimiento incluido (`LICENSE_CHAIN.json`, `TRAINING_DATA_SUMMARY.md`) para confirmar la procedencia de los datos en su jurisdiccion.
- El umbral recomendado de 0,75 esta calibrado para los conjuntos evaluados; en produccion conviene recalibrar con datos propios.
- El modelo esta orientado a ingles y multilingue, pero no se especifica el nivel de rendimiento por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-secrets-triage-small
- Repositorio de la accion de GitHub Actions: https://github.com/Solstrel-Labs/solstrel-secrets
- Modelo base de destilacion: https://huggingface.co/jhu-clsp/mmBERT
- Conjunto de evaluacion OOD: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
