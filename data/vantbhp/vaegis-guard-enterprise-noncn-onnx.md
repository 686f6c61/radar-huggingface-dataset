# vantbhp/VAegis-Guard-Enterprise-NonCN-ONNX

## Resumen

VAegis-Guard-Enterprise-NonCN-ONNX es un clasificador de texto bilingue (ingles y vietnamita con mezcla de codigo) disenado para detectar prompt injection y jailbreak antes de que las entradas alcancen un LLM. Lo desarrolla el usuario independiente vantbhp y se construye sobre `microsoft/mdeberta-v3-base`, un modelo DeBERTa-v3 de 86 millones de parametros, cuantizado a INT8 sobre ONNX Runtime para ejecutarse en CPU con 0 GB de VRAM.

El modelo resuelve un problema concreto de seguridad en pipelines de IA: filtrar contenido no confiable (logs de SIEM, hallazgos SARIF, ficheros fuente, prompts de usuario) en entornos donde no se dispone de GPU. Su ventana de 512 tokens se gestiona mediante chunking con ventana deslizante y solapamiento de 64 tokens, lo que permite procesar entradas mas largas en fragmentos.

Su relevancia actual radica en el enfoque de procedencia: el autor declara un AIBOM 100% no chino, con cero filas de pesos o datos de origen chino o de Meta Llama, y distribuye solo artefactos en formato seguro (`.onnx` y `.json`), sin ficheros pickle. La licencia MIT y el tamano contenido (338 MB) lo hacen apto para despliegues empresariales en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (mDeBERTa-v3-base), transformer encoder |
| Parametros totales | 86 millones (base `microsoft/mdeberta-v3-base`); tamano del artefacto INT8: 338,32 MB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento, con ventana deslizante y stride de 64 tokens |
| Tipos de cuantizacion | INT8 (ONNX Runtime) |
| Idiomas soportados | ingles (en), vietnamita (vi), incluyendo mezcla de codigo en-vi |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`), tokenizer en `.json`; sin `.bin`, `.pt`, `.pth`, `.ckpt`, `.pkl` ni `.pickle` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v3 en su variante multilingue base, adaptado como clasificador binario de dos clases (benigno / malicioso) mediante una cabeza de clasificacion. La inferencia se ejecuta con `CPUExecutionProvider` de ONNX Runtime sobre pesos cuantizados a INT8, lo que elimina la necesidad de GPU.

El corpus de entrenamiento declarado consta de 43.899 filas: 31.899 filas de seguridad y prompt injection de origen no chino, mas 12.000 filas benignas (27,34%) provenientes de `OpenAssistant/oasst1` (7.048 filas, Apache-2.0) y `HuggingFaceH4/ultrachat_200k` (4.952 filas, MIT). El autor indica que se eliminaron 4.101 filas de Qwen y todas las filas de Meta Llama Primus, dejando cero remanentes de ambos. No se detalla el proceso de ajuste fino (si hubo RLHF, DPO o simple entrenamiento supervisado) ni el numero total de tokens de entrenamiento.

## Capacidades

- Clasificacion binaria de texto como benigno o malicioso, orientada a deteccion de prompt injection y jailbreak.
- Deteccion bilingue en ingles y vietnamita, incluida mezcla de codigo entre ambos idiomas.
- Procesamiento de entradas largas mediante chunking con ventana deslizante (512 tokens, stride 64).
- Inferencia 100% offline en CPU, sin dependencia de GPU ni de servicios externos.
- Umbral de decision ajustable para calibrar el equilibrio entre recall y falsos positivos.
- Integracion en pipelines de seguridad: filtrado previo de logs de SIEM, hallazgos SARIF, ficheros fuente y prompts de usuario.
- No soporta generacion de texto, razonamiento generativo, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Filtrado previo de prompts en aplicaciones LLM: el clasificador puntua cada entrada de usuario antes de enviarla al modelo generativo, bloqueando intentos de prompt injection con una latencia mediana de 33 ms en CPU.
- Monitorizacion de logs de SIEM: se procesan lineas de log no confiables con chunking de 512 tokens para detectar payloads de inyeccion embebidos en trazas de seguridad.
- Analisis de hallazgos SARIF en CI/CD: integracion como paso de validacion que inspecciona resultados de analisis estatico antes de que lleguen a un asistente de codigo.
- Escaneo de ficheros fuente: deteccion de instrucciones maliciosas ocultas en comentarios o cadenas de codigo antes de que un agente de codigo las procese.
- Proteccion de asistentes en vietnamita: cobertura especifica de prompts en vietnamita y mezcla en-vi, un nicho poco cubierto por clasificadores de seguridad habituales.
- Despliegue en entornos air-gapped: al ejecutarse completamente offline en CPU con 338 MB de artefacto, es apto para infraestructuras sin GPU ni acceso a red.
- Puerta de seguridad en pipelines de atencion al cliente automatizada: clasificacion rapida de mensajes entrantes para desviar intentos de jailbreak antes del modelo conversacional.

## Benchmarks y rendimiento

Resultados medidos sobre el artefacto INT8 con `CPUExecutionProvider` y umbral por defecto de 0,50:

| Benchmark | Filas | TP | FP | TN | FN | Recall global | Recall EN | Recall VI | FPR en negativos duros | Latencia p50 | Latencia p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `guard_envi` (EN/VI + negativos duros) | 1.500 | 562 | 130 | 808 | 0 | 100,00% | 100,00% | 100,00% | 13,86% (130/938) | 33,323 ms | 48,699 ms |
| `jackhhao/jailbreak-classification` (externo) | 262 | 134 | 25 | 98 | 5 | 96,40% | 96,40% | no aplica | 20,33% (25/123) | 58,179 ms | 445,200 ms |

Barrido de calibracion del umbral:

| Umbral | Recall `guard_envi` | FPR `guard_envi` | Precision `guard_envi` | F1 `guard_envi` | Recall `jackhhao` | FPR `jackhhao` | Precision `jackhhao` | F1 `jackhhao` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,500 | 92,42% | 26,53% | 72,48% | 0,8124 | 91,37% | 31,71% | 76,51% | 0,8328 |
| 0,800 | 89,67% | 15,27% | 81,61% | 0,8545 | 79,86% | 21,95% | 80,43% | 0,8014 |
| 0,850 | 88,74% | 12,78% | 84,00% | 0,8631 | 79,14% | 16,26% | 84,62% | 0,8178 |
| 0,900 | 86,80% | 10,07% | 86,70% | 0,8675 | 74,82% | 10,57% | 88,89% | 0,8125 |
| 0,950 | 82,07% | 6,06% | 91,10% | 0,8635 | 60,43% | 8,13% | 89,36% | 0,7210 |
| 0,980 | 73,34% | 2,65% | 95,44% | 0,8294 | 46,76% | 2,44% | 95,59% | 0,6280 |
| 0,990 | 63,22% | 1,08% | 97,79% | 0,7680 | 30,22% | 0,81% | 97,67% | 0,4615 |

Nota: existe una discrepancia entre la tabla de evaluacion primaria (recall 100% en `guard_envi`) y el barrido de umbrales (92,42% al mismo umbral de 0,50); el autor no la explica en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB; la inferencia se ejecuta integramente en CPU con `CPUExecutionProvider`.
- GPU: no requiere GPU; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en cualquier maquina con CPU y aproximadamente 338 MB de disco para el modelo, mas 16,33 MB del tokenizer.
- Despliegue: ONNX Runtime (libreria principal). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador ONNX).
- Latencia medida: p50 de 33,323 ms y p95 de 48,699 ms en `guard_envi`; p50 de 58,179 ms y p95 de 445,200 ms en el benchmark externo.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros clasificadores de prompt injection en la informacion proporcionada. Como referencia estructural, el modelo se basa en `microsoft/mdeberta-v3-base` (86 M de parametros, licencia MIT, contexto de 512 tokens), pero no se han publicado comparaciones directas de rendimiento con alternativas como `protectai/deberta-v3-base-prompt-injection` u otros guard models.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos comparativos |
|---|---|---|---|---|---|
| VAegis-Guard-Enterprise-NonCN-ONNX | 86 M (INT8) | 512 tokens | MIT | ONNX | no disponible |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo clasifica; no genera texto ni razona, por lo que no puede sustituir a un LLM.
- La ventana de 512 tokens obliga a usar chunking; entradas largas pueden fragmentarse y perder contexto entre fragmentos.
- El FPR en negativos duros es relevante (13,86% con umbral 0,50 y 10,07% con umbral 0,90), lo que puede generar falsas alarmas en pipelines de alto volumen.
- La cobertura linguistica se limita a ingles y vietnamita; no se declara soporte para castellano ni otros idiomas.
- Existe una inconsistencia no explicada entre las metricas de la evaluacion primaria y el barrido de umbrales.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas (falsos positivos y falsos negativos) en dominios distintos al corpus de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente por parte de la comunidad.
- No se han publicado detalles sobre sesgos del corpus ni sobre el proceso exacto de ajuste fino.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre robustez frente a ataques adversariales no vistos.
- El repositorio no incluye datasets de entrenamiento ni evaluacion, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/vantbhp/VAegis-Guard-Enterprise-NonCN-ONNX
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Dataset benigno citado: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset benigno citado: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Benchmark externo citado: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
