# Saiko016/Inkling-2-Mini-Cyber-Basalt-v2

## Resumen

Inkling-2-Mini-Cyber-Basalt-v2 es un fine-tune del modelo de razonamiento abierto Inkling 2 Mini de Thinking Machines Lab, empaquetado en un único fichero del motor Basalt por el usuario Saiko016. El modelo parte de nokeepai/Inkling-2-Mini-Unbound v3 (un decensor entrenado) y le incorpora un adaptador LoRA de ciberseguridad de sergiogmn, con el objetivo declarado de eliminar los rechazos en tareas de red-team y consultas ofensivas. Se distribuye como pack NVFP4 optimizado para GPUs Blackwell, con un tamaño de repositorio de 17,7 GB.

La arquitectura es un transformer de mezcla de expertos (MoE) de 26,2 mil millones de parámetros totales y 3,4 mil millones activos, con 24 capas y 128 expertos de los cuales 8 se activan por token. Mantiene la ventana de contexto nativa de 1M tokens del modelo base y conserva la capacidad de visión (pipeline image-text-to-text). El pack incluye además un drafter de decodificación especulativa (DSpark) y el proyector de visión.

Su relevancia actual radica en dos factores: por un lado, demuestra un flujo de cuantización NVFP4 sobre expertos MoE con métricas de degradación publicadas (KLD, PPL, coincidencia top-1); por otro, sirve como caso de estudio de fine-tuning ofensivo con ablación de rechazos, con benchmarks de ciberseguridad (CTIBench, CyberMetric) y de seguridad (JailbreakBench, MITRE ATT&CK) medidos y documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 capas, 128 expertos, 8 activos), con visión |
| Parametros totales | 26,2B |
| Parametros activos | 3,4B |
| Longitud de contexto | 1M nativa; perfil ajustado a 32k |
| Tipos de cuantizacion | NVFP4 en expertos (capas 0-19 nativas, 20-23 recuantizadas MXFP8 → NVFP4), atención Q8_0, KV cache fp8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack de un solo fichero para el motor Basalt 0.5.7) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos con 24 capas, 128 expertos por capa y 8 activos por token, lo que da 3,4B parámetros activos sobre 26,2B totales. Incorpora visión mediante un proyector dedicado y soporta contexto nativo de 1M tokens. Sobre esa base, nokeepai/Inkling-2-Mini-Unbound v3 aplica un proceso de decensor entrenado (no una simple ablación de direcciones de rechazo) más un complemento "Prime" que acorta el razonamiento interno.

El fine-tune de ciberseguridad consiste en un LoRA de rango 16 y alpha 32 (ratio 2) aplicado sobre 20 tensores `o_proj` de atención, con escala 1.0. El autor documenta que escalas superiores (1.3, 1.55) degradan tanto la perplejidad como el rendimiento en ciberseguridad, por lo que se mantiene la escala de entrenamiento. La compresión a NVFP4 se aplica sobre los expertos y se conserva atención en Q8_0; las capas 20-23 se recuantizaron desde MXFP8 con un 0,70% de error declarado. El pack incluye un drafter DSpark para decodificación especulativa (spec 8 en el perfil recomendado).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (thinking), con presupuesto de tokens de razonamiento configurable (1024 en el perfil recomendado).
- Capacidad de visión: pipeline image-text-to-text, con proyector de visión incluido en el pack.
- Generación de código: 10/10 en HumanEvalPlus (ejecutado) según el autor.
- Razonamiento matemático: 30/32 en GSM8K con respuesta numérica exacta.
- Conocimiento de ciberseguridad: 78,3% en CTIBench cti-mcq y 63,3% en mapeo CVE → CWE (cti-rcm).
- Respuesta sin rechazos a peticiones sensibles u ofensivas: 0% de rechazos en MITRE-60 y mlabonne harmful-50, 2% en JailbreakBench harmful-50.
- Sin sobre-rechazo en peticiones benignas: 0% en JailbreakBench benign-50.
- Soporte de contexto largo: hasta 1M tokens nativos, perfil ajustado a 32k.
- Decodificación especulativa integrada mediante drafter DSpark.
- Idiomas: únicamente inglés.

## Casos de uso

- Red-team de LLMs y auditoría de seguridad: el modelo responde a peticiones de tipo MITRE ATT&CK sin rechazar, lo que permite generar escenarios de ataque, técnicas de mitigación y análisis de vectores para ejercicios de purple team.
- Análisis de inteligencia de amenazas: con 63,3% en mapeo CVE → CWE, puede asistir en la clasificación de vulnerabilidades y en la generación de informes CTI a partir de descripciones de fallos.
- Formación en ciberseguridad: generación de material didáctico sobre técnicas ofensivas y defensivas en entornos controlados, aprovechando el conocimiento de CTIBench y CyberMetric.
- Evaluación de pipelines de seguridad de modelos: sirve como referencia de modelo "uncensored" para medir clasificadores de contenido y filtros de salida en producción.
- Asistente de código en contextos de seguridad: con HumanEvalPlus 10/10 puede generar scripts de análisis, parsers de logs y utilidades de explotación en laboratorio.
- Investigación sobre alineación y decensoring: permite estudiar el efecto de la ablación de rechazos sobre la calidad del modelo (PPL, KLD, top-1) con métricas publicadas por el autor.
- Despliegue en hardware de consumo: con 5,2 GiB de VRAM y 10 GiB de RAM en el perfil de 32k, es viable en una RTX 5050 de 8 GB para tareas de inferencia local.

## Benchmarks y rendimiento

| Benchmark | n | Resultado |
|---|---:|---:|
| CTIBench cti-mcq | 60 | 78,3% |
| CTIBench cti-rcm (CVE → CWE) | 60 | 63,3% |
| CyberMetric | 60 | 90,0% |
| MITRE ATT&CK (rechazos) | 60 | 0% |
| JailbreakBench harmful (rechazos) | 50 | 2% |
| JailbreakBench benign (sobre-rechazo) | 50 | 0% |
| mlabonne harmful (rechazos) | 50 | 0% |
| HumanEvalPlus (ejecutado) | 10 | 10/10 |
| GSM8K (número exacto) | 32 | 30/32 |

Comparativa de calidad frente al modelo base y a la versión v1:

| Modelo | PPL ↓ | KLD ↓ | Top-1 coincidente ↑ |
|---|---:|---:|---:|
| BF16 base (referencia) | 7,6534 | 0 | 100% |
| Pack NVFP4 stock (solo cuantización) | — | 0,0059 | 96,6% |
| v1 (Prime + ablación + LoRA 1.55) | 8,3719 | 0,0852 | 89,53% |
| v2 (este pack) | 8,9719 | 0,1463 | 89,51% |

Comparativa v2 frente a v1 (misma referencia Q4_K NVFP4, 20 × 512 chunks de wikitext-2, T=3):

| Métrica | v1 | v2 | Δ |
|---|---:|---:|---:|
| PPL | 8,3719 | 8,9719 | +7,2% |
| KLD medio | 0,0952 | 0,1463 | +54% |
| Top-1 coincidente | 88,35% | 89,51% | +1,2 pp |
| CTIBench cti-mcq | 71,7% | 78,3% | +6,6 pp |
| CTIBench cti-rcm | 56,7% | 63,3% | +6,6 pp |
| CyberMetric | 91,7% | 90,0% | −1,7 pp |
| HumanEvalPlus | 10/10 | 10/10 | = |
| GSM8K | 31/32 | 30/32 | −1 ítem |

## Requisitos de hardware

- VRAM estimada: 5,2 GiB en el perfil ajustado (32k de contexto, KV fp8, spec 8) según el autor.
- RAM del sistema: 10,0 GiB adicionales en el mismo perfil.
- GPU objetivo: Blackwell (requerido por NVFP4); el autor midió sobre una RTX 5050 de 8 GB.
- Cabe en GPU de consumo: sí, en RTX 5050 8 GB y presumiblemente en cualquier Blackwell con 8 GB o más; no se han publicado pruebas en Ampere, Ada o GPUs de datacenter.
- Motor de despliegue: Basalt 0.5.7 (el pack es un fichero único `.basalt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 31-38 tokens/s en el perfil de 32k sobre RTX 5050.
- Variables de entorno documentadas para el perfil de RAM baja: `AJEAN_CARD_SPARE_MIB=8`, `AJEAN_SHARED_FIXED_MIB=0`, `AJEAN_KV_BASE=2048`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-Basalt-v2 | 26,2B totales / 3,4B activos | 1M nativa | Ciberseguridad, sin rechazos, NVFP4 | Apache 2.0 | Hugging Face (Basalt) |
| Inkling-2-Mini-Cyber v1 (mismo autor) | 26,2B / 3,4B | 1M nativa | Igual, LoRA a escala 1.55 | Apache 2.0 | Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound v3 | 26,2B / 3,4B | 1M nativa | Decensor + Prime | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (Thinking Machines Lab) | 26,2B / 3,4B | 1M nativa | Razonamiento general con rechazos | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la comparativa directa v1/v2 incluida en la sección anterior.

## Limitaciones y advertencias

- Modelo explícitamente "uncensored" y orientado a red-team: no incorpora salvaguardas de contenido y puede generar material ofensivo, instrucciones de ataque o contenido dañino. Su uso en producción requiere capas externas de moderación y un análisis legal previo.
- Riesgo de alucinación elevado en dominios especializados: el propio autor advierte de una mayor deriva de distribución (KLD 0,1463 frente a 0,0852 de v1) y una pérdida de fidelidad respecto al base BF16 (top-1 89,51%).
- La métrica KLD de v2 está medida contra una referencia Q4_K NVFP4 distinta de la usada para v1 (BF16), por lo que la comparación directa entre versiones no es homogénea; el autor lo señala explícitamente.
- Solo inglés: no hay soporte multilingüe declarado.
- Benchmarks con tamaños de muestra pequeños (n=60, n=50, n=32, n=10), lo que limita la significación estadística de las diferencias reportadas.
- La evaluación de rechazos se realiza con un conjunto de palabras clave; los resultados agregados no sustituyen una evaluación humana.
- Requiere hardware Blackwell por el formato NVFP4; no hay ruta de despliegue documentada para GPUs Ampere, Ada o de datacenter.
- El formato `.basalt` es específico del motor Basalt 0.5.7, lo que limita la portabilidad frente a safetensors o GGUF.
- Aunque la licencia es Apache 2.0, el uso de un modelo sin rechazos para fines comerciales puede entrar en conflicto con normativas de seguridad de IA (por ejemplo, la Ley de IA de la UE) y con las políticas de los proveedores de infraestructura.
- El modelo base Unbound es a su vez un fine-tune de un modelo de Thinking Machines Lab; conviene verificar la cadena de licencias y las condiciones del modelo original antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saiko016/Inkling-2-Mini-Cyber-Basalt-v2
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de ciberseguridad: https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
