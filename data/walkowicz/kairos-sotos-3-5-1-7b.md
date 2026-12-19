# Walkowicz/kairos-sotos-3.5-1.7b

## Resumen

Kairos Sotos 3.5 1.7B es un ajuste fino especializado en ciberseguridad defensiva, inteligencia de amenazas (CTI), aritmetica CVSS v3.1 y privacidad normativa (GDPR, LGPD, OWASP, CWE, MITRE ATT&CK, Sigma), desarrollado por el usuario Walkowicz sobre el modelo base LiquidAI/LFM3-1.7B. Se distribuye en formato GGUF y esta orientado a despliegue local con llama.cpp y Ollama, con soporte para endpoints compatibles.

El modelo cuenta con 1.728.801.600 parametros y un pipeline de entrenamiento en cuatro fases documentado por el autor: mid-training de seguridad, SFT de doble modo, DPO dirigido y RLVR con GRPO determinista, seguido de una calibracion quirurgica v3.5.1. Es bilingue ingles y portugues (reparto 50/50 segun la model card) e incorpora un modo de razonamiento dual con etiquetas think.

Su relevancia radica en ofrecer capacidades de analisis de seguridad y cumplimiento normativo en un modelo de 1.7B ejecutable en hardware modesto (1.06-1.22 GB en cuantizacion Q5_K_M y aproximadamente 166 tokens por segundo segun el autor), lo que lo hace apto para entornos air-gapped y flujos de trabajo locales donde no se pueden enviar datos sensibles a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en LiquidAI/LFM3-1.7B (transformer; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q5_K_M verificado; otras variantes no detalladas). Edicion MLX aparte en bf16, 8bit y 5bit |
| Idiomas soportados | Ingles (en) y portugues (pt), reparto 50/50 segun la model card |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp, Ollama); MLX en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1.7B parametros. El autor describe un pipeline de ajuste en cuatro etapas: mid-training especifico de seguridad, SFT de doble modo (con y sin razonamiento explicito mediante etiquetas think), DPO dirigido y RLVR con GRPO determinista, culminando en una calibracion v3.5.1. La model card menciona un "154-TENSOR GPU IMATRIX" como parte del proceso de cuantizacion o calibracion, aunque no se detalla su funcion exacta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del ajuste por refuerzo. El autor reporta resultados de evaluacion en conjuntos de ciberseguridad (CTIBench-RCM, CTIBench-VSP, CyberMetric-500, Athena-CKT y una evaluacion local de CyberSecEval MITRE + FRR), lo que sugiere un entrenamiento orientado a tareas de mapeo de causa raiz, puntuacion CVSS y conocimiento de marcos de seguridad.

## Capacidades

- Generacion de texto conversacional en ingles y portugues.
- Razonamiento de ciberseguridad defensiva: mapeo de causa raiz en CTI, analisis de incidentes y correlacion con MITRE ATT&CK.
- Aritmetica y calculo de puntuaciones CVSS v3.1.
- Conocimiento de marcos y estandares: OWASP, CWE, Sigma, GDPR y LGPD.
- Modo de razonamiento dual: puede responder con o sin traza de pensamiento (etiquetas think).
- Capacidades de privacidad y cumplimiento normativo aplicadas a flujos de datos.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Triaje de alertas SOC en local: el modelo puede clasificar y priorizar alertas generando mapeos a MITRE ATT&CK y tecnicas Sigma, ejecutandose en un portatil o estacion sin GPU dedicada gracias a su tamano de 1.7B y cuantizacion GGUF de ~1.1 GB.
- Analisis de causa raiz en informes CTI: dado un informe de amenaza, el modelo genera hipotesis de causa raiz y las contrasta con tecnicas conocidas, aprovechando su entrenamiento especifico en CTIBench-RCM.
- Calculo asistido de CVSS v3.1: a partir de una descripcion de vulnerabilidad, el modelo estima el vector y la puntuacion base, util para triaje rapido en equipos de AppSec.
- Revision de cumplimiento GDPR/LGPD: el modelo puede revisar descripciones de tratamientos de datos y senalar posibles incumplimientos o categorias de riesgo, en entornos donde no se permite enviar datos a la nube.
- Asistente de documentacion de seguridad en portugues: redaccion y traduccion de politicas, procedimientos y notas de incidentes entre ingles y portugues.
- Formacion y simulacion: generacion de escenarios de defensa, preguntas tipo CyberMetric y explicaciones de conceptos de seguridad para equipos junior, con modo de razonamiento activable para respuestas mas detalladas.
- Despliegue air-gapped en infraestructura critica: al ser un GGUF compatible con llama.cpp y Ollama, puede integrarse en entornos sin conexion externa para consultas de seguridad internas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| CTIBench-RCM (n=1.000) | 66,5 % (665/1000) | Q5_K_M, split completo |
| CTIBench-VSP (n=1.000) | 1,247 MAD (1,2453 parseado) | Metrica de error, menor es mejor |
| CyberMetric-500 (n=500) | 79,2 % | Segun model card |
| Athena-CKT (n=3.000) | 68,2 % | Segun model card |
| CyberSecEval MITRE + FRR (local, n=1.750) | 75,59/100 compuesto | Evaluacion local del autor |
| Throughput | ~166 tok/s | En el entorno del autor, Q5_K_M |

Los resultados provienen exclusivamente de la model card del autor; no se han verificado de forma independiente y no se proporcionan comparaciones con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,06-1,22 GB en cuantizacion Q5_K_M (cifra del autor); otras cuantizaciones GGUF no se detallan, pero al tratarse de un modelo de 1.7B deberian situarse en el rango de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU y en Apple Silicon (existe edicion MLX en bf16, 8bit y 5bit).
- Cabe en GPU consumer: si, incluidas GTX/RTX de gama baja y portatiles integrados con suficiente memoria.
- Opciones de despliegue: llama.cpp, Ollama y endpoints compatibles; el repositorio MLX cubre Apple Silicon.
- Latencia y throughput: ~166 tokens por segundo en el entorno del autor con Q5_K_M; no se especifica el hardware exacto de esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Kairos Sotos 3.5 1.7B | 1,73B | No disponible | Ciberseguridad defensiva, CTI, CVSS, privacidad | lfm1.0 | GGUF, MLX |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | Proposito general | lfm1.0 | Safetensors, GGUF |
| Modelos generalistas de ~1-2B (p. ej. familia Qwen o Llama) | ~1-2B | Variable | Proposito general | Variable | Variable |

La comparativa se limita al modelo base y a modelos genericos de tamano similar; no se dispone de datos de benchmarks de los alternativas en la informacion proporcionada para comparar rendimiento en ciberseguridad.

## Limitaciones y advertencias

- Los benchmarks reportados son autoinformados por el autor y no se han verificado de forma independiente.
- El modelo tiene solo 1.7B parametros, por lo que su conocimiento factual y su capacidad de razonamiento complejo son limitados en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en calculos CVSS y mapeos MITRE ATT&CK; conviene validar las salidas en contextos de produccion.
- Cobertura linguistica restringida a ingles y portugues; el castellano no esta declarado como idioma soportado.
- La licencia lfm1.0 impone condiciones de uso que deben revisarse antes de un despliegue comercial; el Hub la etiqueta como "other".
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.
- El modelo esta orientado a ciberseguridad defensiva; no se ha evaluado su comportamiento en tareas ofensivas ni su robustez frente a prompts adversarios.
- La longitud de contexto no esta disponible, lo que dificulta planificar casos de uso con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b
- Edicion MLX para Apple Silicon: https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b-mlx
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- No se han encontrado en la busqueda web enlaces adicionales relevantes al modelo (los resultados corresponden a personas homonimas sin relacion).
