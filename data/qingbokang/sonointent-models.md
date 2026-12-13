# QingboKang/SonoIntent-Models

## Resumen

SonoIntent-Models es un repositorio de checkpoints afinados y codigo de inferencia para dos modelos de segmentacion razonada aplicados a ecografia clinica. Lo publica QingboKang como artefacto asociado al benchmark SonoIntent, un conjunto de evaluacion que empareja cada imagen de ecografia con una pregunta clinica, una cadena de razonamiento de referencia que resuelve la pregunta hacia una estructura anatomica concreta y una mascara binaria objetivo. El problema que aborda es la segmentacion guiada por intencion clinica: en lugar de segmentar una clase fija, el modelo debe interpretar una pregunta en lenguaje natural y localizar la estructura correspondiente.

El benchmark completo contiene 130.928 muestras imagen-pregunta procedentes de 83.324 imagenes y 30 fuentes publicas de ecografia, con un split de test congelado de 22.870 tareas. Los dos checkpoints publicados son exactamente los pesos empleados en la ejecucion completa de test del articulo, sin reentrenamiento ni recomputo de resultados. Se trata de derivados de VRS-HQ (14,58 GB en bf16) y Sa2VA-14B (30,74 GB en fp16), ambos con codigo remoto y pesos en safetensors.

La relevancia actual es doble: por un lado ofrece una referencia reproducible para investigacion en segmentacion medica razonada; por otro, expone las limitaciones reales de los modelos multimodales actuales en dominios especializados, con un Dice global en torno al 50 % que refleja la dificultad del benchmark. El repositorio incluye seis casos de ejemplo reales del split de test publico y scripts de evaluacion autonomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos checkpoints independientes: VRS-HQ y Sa2VA-14B (modelos multimodales con modulo de segmentacion; detalles internos no disponibles) |
| Parametros totales | No disponible (Sa2VA-14B sugiere 14B; VRS-HQ no especificado) |
| Parametros activos | No aplica (no se indica que sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (VRS-HQ), fp16 (Sa2VA-14B); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Mixta de upstream: VRS-HQ Apache-2.0 con componentes Chat-UniVi/Llama-2; Sa2VA-14B Apache-2.0; ver NOTICE.md |
| Formato de pesos | safetensors (3 shards en VRS-HQ, 7 shards en Sa2VA-14B) con codigo remoto |
| Tamano del checkpoint | VRS-HQ 14,58 GB (bf16); Sa2VA-14B 30,74 GB (fp16) |
| Tamano del repositorio | 45,3 GB |
| Tarea (pipeline) | image-segmentation (segmentacion razonada) |
| Dependencias | Python 3.10+, PyTorch 2.1+, requisitos por modelo |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de cada modelo mas alla de identificarlos como VRS-HQ y Sa2VA-14B. Ambos son modelos multimodales que combinan un codificador visual con un modelo de lenguaje y un modulo de segmentacion que produce mascaras binarias a partir de una pregunta clinica. VRS-HQ incorpora componentes de Chat-UniVi y Llama-2 segun la tabla de licencias; Sa2VA-14B se distribuye bajo Apache-2.0. El codigo necesario para cargar los checkpoints esta incluido (vendorizado) en cada directorio de modelo.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. Lo que si se especifica es que los pesos publicados son los utilizados en la ejecucion de test del articulo sobre las 22.870 tareas, sin modificacion posterior. El benchmark SonoIntent se construyo a partir de 30 fuentes publicas de ecografia; la release publica de pixeles contiene 16.869 tareas de siete fuentes con licencia CC BY (HC18, PSFHS, BrEaST, CCAUI, CUBS, FASS, Segthy). La innovacion metodologica destacable es el propio planteamiento de segmentacion razonada: el modelo debe generar razonamiento textual que resuelva la pregunta clinica hacia una estructura objetivo antes de producir la mascara.

## Capacidades

- Segmentacion de imagenes de ecografia guiada por una pregunta clinica en lenguaje natural.
- Generacion de texto de razonamiento intermedio que explica como se resuelve la pregunta hacia la estructura objetivo.
- Produccion de mascaras binarias a la resolucion original de la imagen.
- Evaluacion integrada con metricas Dice, IoU, precision, recall, TargetAcc y TA-Dice.
- Ejecucion en CPU y en GPU, con soporte de reparto entre dispositivos (`--vision-device`/`--llm-device`).
- Procesamiento por lotes sobre directorios de casos con salida estructurada en JSON y PNG.
- Verificacion de integridad mediante SHA-256 de las entradas.
- No se documentan capacidades de tool calling, agentes, audio ni soporte multilingue explicito.

## Casos de uso

- Investigacion en segmentacion medica razonada: el modelo sirve como linea base reproducible sobre el benchmark SonoIntent, con pesos exactos y scripts de evaluacion que permiten comparar nuevos metodos contra las cifras publicadas (Dice 50,82 % en VRS-HQ y 48,40 % en Sa2VA-14B).
- Evaluacion de modelos multimodales en dominio clinico: permite medir hasta que punto un modelo generalista interpreta preguntas clinicas y localiza estructuras en ecografia, aislando el fallo de razonamiento del fallo de segmentacion mediante TargetAcc.
- Prototipado de asistentes de anotacion: el razonamiento textual generado puede revisarse por un especialista antes de aceptar la mascara, lo que encaja en flujos de anotacion asistida donde la trazabilidad importa.
- Docencia y demostracion: los seis casos incluidos con paneles comparativos (imagen, ground truth, prediccion, superposicion) permiten ilustrar el comportamiento del modelo sin necesidad de descargar el dataset completo.
- Analisis de robustez por subconjunto: al conservar metadatos de fuente y split en `result.json`, se pueden agrupar resultados por dataset de origen (HC18, PSFHS, etc.) para estudiar donde falla el modelo.
- Reproduccion de resultados: los scripts aceptan `--limit`, seleccion de dispositivo y dtype, lo que facilita replicar la ejecucion del articulo en infraestructura propia y comparar con las cifras de referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test completo de 22.870 tareas:

| Modelo | Tamano del checkpoint | Overall Dice | TargetAcc | TA-Dice |
|---|---:|---:|---:|---:|
| VRS-HQ | 14,58 GB (bf16) | 50,82 % | 40,18 % | 33,50 % |
| Sa2VA-14B | 30,74 GB (fp16) | 48,40 % | 98,59 % | 47,51 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en la model card. Los seis ejemplos liberados son ilustrativos y sus valores de Dice no son comparables con la tabla anterior.

## Requisitos de hardware

- Memoria en CPU: aproximadamente 15 GB para VRS-HQ y 31 GB para Sa2VA-14B.
- GPU: 24 GB de VRAM suficientes para VRS-HQ; 40 GB para Sa2VA-14B, o bien dos GPU de 24 GB repartiendo vision y LLM con `--vision-device`/`--llm-device`.
- La validacion oficial se realizo en CPU (2x Intel Xeon 6530, 64 nucleos / 128 hilos, 503 GB de RAM), con bf16 para VRS-HQ y fp16 para Sa2VA-14B. Las rutas GPU estan implementadas pero no formaron parte de esa validacion.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) es suficiente para VRS-HQ; Sa2VA-14B requiere dos GPU de 24 GB o una unidad de mayor capacidad.
- Opciones de despliegue: los scripts `test.py` incluidos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El parametro `--max-new-tokens` tiene valor por defecto 384, coincidiendo con el articulo.
- VRS-HQ descarga `openai/clip-vit-large-patch14` del Hub en la primera ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dice (SonoIntent) | TargetAcc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VRS-HQ (este repo) | No disponible | No disponible | 50,82 % | 40,18 % | Apache-2.0 con componentes Llama-2 | Pesos abiertos en HF |
| Sa2VA-14B (este repo) | 14B (segun nombre) | No disponible | 48,40 % | 98,59 % | Apache-2.0 | Pesos abiertos en HF |
| Otros modelos de segmentacion razonada | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card no incluye comparaciones con modelos de la misma categoria fuera de los dos checkpoints publicados. No se dispone de datos para ampliar la comparativa.

## Limitaciones y advertencias

- Rendimiento moderado: el Dice global ronda el 50 %, lo que indica que la segmentacion razonada en ecografia sigue siendo un problema abierto; no es adecuado para uso clinico directo.
- TargetAcc de VRS-HQ muy baja (40,18 %) frente a Sa2VA-14B (98,59 %): el primero identifica mal la estructura objetivo aunque su Dice global sea superior, lo que refleja un comportamiento asimetrico entre modelos.
- Licencia mixta: los pesos heredan las licencias de sus upstream; VRS-HQ incluye componentes Llama 2 Community License, cuyas restricciones de uso comercial deben revisarse en NOTICE.md antes de cualquier despliegue productivo.
- Riesgo de alucinacion en el razonamiento generado: el texto intermedio puede justificar una estructura incorrecta; debe validarse contra la mascara y, en su caso, contra revision experta.
- Cobertura de idiomas no documentada; las preguntas clinicas del benchmark estan en el idioma de origen no especificado en la informacion disponible.
- Los seis ejemplos liberados no constituyen un subconjunto representativo del benchmark y sus metricas no son comparables con las cifras del test completo.
- La validacion oficial se hizo en CPU; el rendimiento en GPU no esta verificado por los autores.
- El repositorio ocupa 45,3 GB, lo que exige planificar el almacenamiento antes de la descarga.
- No se documentan sesgos demograficos ni de adquisicion de imagen mas alla de la composicion de las 30 fuentes de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QingboKang/SonoIntent-Models
- Dataset SonoIntent: https://huggingface.co/datasets/QingboKang/SonoIntent
- Aviso de licencias: https://huggingface.co/QingboKang/SonoIntent-Models/blob/main/NOTICE.md
- Codificador visual CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
