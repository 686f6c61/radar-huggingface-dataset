# Solstrel-Labs/solstrel-secrets-triage-nano

## Resumen

Solstrel-Labs/solstrel-secrets-triage-nano es un clasificador de texto binario especializado en la detección y el triaje de secretos filtrados en código y diffs de pull request. Lo desarrolla Solstrel-Labs y está pensado como capa de filtrado de falsos positivos para escáneres basados en expresiones regulares como gitleaks o trufflehog, distinguiendo credenciales reales de artefactos que suelen disparar alertas (DSN de Sentry, configuración web de Firebase, sitekeys de Cloudflare Turnstile, hashes SRI de lockfiles, SHAs de git, ULIDs, logs enmascarados y fixtures de test).

El modelo se basa en un encoder ModernBERT de 4 capas destilado de jhu-clsp/mmBERT, con vocabulario recortado a 8.192 tokens y longitud máxima de secuencia de 512. Con 10.965.506 parámetros y un paquete ONNX QUInt8 de aproximadamente 11,05 MB, está optimizado para ejecutarse en CPU con una latencia p50 declarada de unos 3,8 ms, sin dependencias de PyTorch.

Su relevancia práctica radica en el despliegue: está diseñado para integrarse en hooks de pre-commit y runners de CI estándar (incluida una acción de GitHub Actions) para analizar diffs de pull request en tiempo real, con licencia Apache-2.0 y un paquete de cumplimiento empresarial incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT de 4 capas (destilado de jhu-clsp/mmBERT), clasificación de secuencias |
| Parametros totales | 10.965.506 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length) |
| Tipos de cuantizacion | ONNX QUInt8 (cuantización de enteros sin signo de 8 bits) |
| Idiomas soportados | Inglés (en) y multilingüe (multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8), safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 4 capas obtenido por destilación de jhu-clsp/mmBERT, con el vocabulario recortado a 8.192 tokens y una ventana máxima de 512 tokens. Se expone como `AutoModelForSequenceClassification` estándar de Hugging Face y se distribuye además en formato ONNX con cuantización QUInt8, lo que permite inferencia en CPU sin PyTorch.

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición exacta del dataset y si se empleó RLHF o DPO). La model card indica que todos los datasets de entrenamiento fueron auditados individualmente para garantizar procedencia limpia para uso comercial (CC0-1.0, Apache-2.0, MIT, CC-BY-4.0, ODC-BY) y ausencia de fuga en la evaluación. El repositorio incluye un paquete de cumplimiento con `LICENSE_CHAIN.json`, `bom.cdx.json`, `ARB_PACKET.md`, `TRAINING_DATA_SUMMARY.md`, `calibration.json` y `SHA256SUMS`. Las emisiones estimadas de entrenamiento son de 9 kg de CO2e, según el cálculo del autor a partir del tiempo de GPU en la red eléctrica de EE. UU.

## Capacidades

- Clasificación binaria de texto orientada al triaje de secretos filtrados (etiqueta del tipo REAL_SECRET con probabilidad asociada).
- Filtrado de falsos positivos de escáneres regex como gitleaks y trufflehog.
- Análisis de diffs de pull request directamente en runners de CI con CPU estándar.
- Detección de credenciales reales frente a negativos duros: DSN de Sentry, configuración web de Firebase, sitekeys de Cloudflare Turnstile, hashes SRI de lockfiles, SHAs de git, ULIDs, logs enmascarados y fixtures de test.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime, con latencia p50 declarada de aproximadamente 3,8 ms.
- Integración como acción de GitHub Actions (modo `diff` o modo `gitleaks` para filtrar un `gitleaks-report.json` existente) y salida en formato SARIF.
- Uso mediante CLI (`solstrel-secrets scan`, `solstrel-secrets triage`) y API de Python (`SecretsTriage`).
- Soporte multilingüe declarado en los metadatos, aunque el entrenamiento y los benchmarks se centran en inglés.
- No dispone de capacidades de generación de texto, razonamiento, código generativo, visión, tool calling ni agentes: es un clasificador puro.

## Casos de uso

- Hook de pre-commit en repositorios de desarrollo: el modelo clasifica cada línea o fragmento añadido antes de confirmar el commit, descartando falsos positivos de configuración pública y bloqueando solo credenciales reales, gracias a su latencia de milisegundos en CPU.
- Filtrado de falsos positivos sobre informes de gitleaks: en modo `gitleaks`, el modelo recibe el `gitleaks-report.json` y reduce el ruido antes de abrir un ticket o bloquear el pipeline, con salida SARIF lista para integrarse en plataformas de análisis estático.
- Escaneo de diffs de pull request en GitHub Actions: la acción de cinco líneas permite analizar `origin/main...HEAD` en runners estándar sin GPU, usando el tier `nano` y un umbral configurable (por ejemplo, 0,75).
- Puerta de seguridad en pipelines de CI/CD de equipos DevSecOps: al ejecutarse en CPU y pesar unos 11 MB cuantizado, puede desplegarse en cualquier runner sin aprovisionar aceleradores ni instalar PyTorch.
- Triaje de llamadas a herramientas de agentes (MCP): el benchmark Tamarillo Phi-4 OOD evalúa la detección de secretos en 467 tool calls, escenario relevante para agentes que manejan credenciales en sus invocaciones.
- Monitorización de logs y telemetría en busca de credenciales expuestas: el modelo está entrenado para distinguir logs enmascarados de secretos reales, lo que permite filtrar volúmenes de texto sin generar alertas espurias.
- Auditoría de cumplimiento en entornos empresariales: el paquete incluido (cadena de licencias, BOM en CycloneDX, resumen de datos de entrenamiento y sumas SHA256) facilita la revisión de procedencia antes de adoptar el modelo en producción.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark (held-out / OOD) | ROC AUC | F1 | Recall | Tasa de falsos positivos |
|---|---:|---:|---:|---:|
| Multi-Axis CI/CD Stress Test (N=46, ONNX @0,75) | 1,0 | 0,973 | 100,0 % | 3,57 % |
| Unseen Adversarial Diffs & Hard-Negatives (MegaHO187, ONNX @0,75) | 1,0 | 1,0 | 100,0 % | 0,0 % |
| Blind Adversarial Suite (Blind61) | 0,9976 | 0,9647 | 100,0 % | 15,0 % |
| Tamarillo Phi-4 OOD MCP Tool Calls (N=467) | 0,9991 | 0,997 | 99,4 % | 0,0 % |
| Source Code Held-Out (nisaefendioglu, N=240) | 0,9768 | 0,9141 | 97,5 % | 15,83 % |

Los resultados corresponden a inferencia neuronal pura, sin postprocesado con expresiones regulares, según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el paquete ONNX QUInt8 ocupa aproximadamente 11,05 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU. Puede ejecutarse en GPU mediante ONNX Runtime, aunque no es el escenario previsto.
- Cabe en cualquier CPU de runner de CI estándar (GitHub Actions, GitLab Runner, etc.), sin requisitos de acelerador.
- Opciones de despliegue: ONNX Runtime (sin PyTorch), CLI `solstrel-secrets`, librería Python `solstrel_secrets`, acción de GitHub Actions `Solstrel-Labs/solstrel-secrets@v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de este tipo.
- Latencia y throughput: latencia p50 declarada de aproximadamente 3,8 ms en CPU. El throughput no está disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, la alternativa habitual en este problema son los escáneres basados en reglas (gitleaks, trufflehog), que operan con expresiones regulares y entropía sin modelo neuronal; este clasificador se presenta precisamente como capa de filtrado sobre ellos. No hay datos de parámetros, contexto ni rendimiento de esas herramientas en la información proporcionada como para construir una tabla comparativa con cifras.

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos en el propio entorno antes de confiar en las métricas.
- Las tasas de falsos positivos en algunos conjuntos adversarios son altas (15,0 % en Blind61 y 15,83 % en Source Code Held-Out), lo que implica revisión humana o umbrales ajustados en esos escenarios.
- El modelo es un clasificador binario: no identifica el tipo de secreto ni su ubicación exacta dentro del texto, solo la probabilidad de que el fragmento contenga un secreto real.
- La ventana de contexto está limitada a 512 tokens, por lo que los diffs o archivos largos deben trocearse antes de la clasificación.
- El entrenamiento y los benchmarks se centran en inglés; el soporte multilingüe está declarado en los metadatos, pero no hay evidencia publicada de su rendimiento en otros idiomas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea (falsos negativos y positivos) en patrones no vistos durante el entrenamiento.
- La licencia Apache-2.0 permite uso comercial; el autor declara que los datasets de entrenamiento fueron auditados para procedencia limpia, pero esa auditoría no es verificable de forma independiente a partir de la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-secrets-triage-nano
- Dataset citado en benchmarks: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Modelo base de la destilación (referenciado en la model card): jhu-clsp/mmBERT
- Acción de GitHub Actions referenciada: Solstrel-Labs/solstrel-secrets@v1
- Paquete de Python referenciado: `solstrel-secrets` (pip)
