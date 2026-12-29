# terrorswift/REDQWEEN-35B-A3B-Cyber-Agentic-GGUF

## Resumen

REDQWEEN 35B-A3B Cyber Agentic GGUF es un ajuste fino (fine-tune) del modelo base Qwen4-35B-A3B, publicado por el usuario terrorswift, orientado a tareas de ciberseguridad, análisis de evidencias y uso de herramientas (tool calling). Se distribuye exclusivamente en formato GGUF cuantizado, con el adaptador fusionado y el cabezal MTP (Multi-Token Prediction) incluido en cada archivo. El modelo está pensado para investigación, respuesta a incidentes (DFIR), inteligencia de amenazas (CTI), OSINT, seguridad ofensiva autorizada y gobernanza de seguridad de IA.

Arquitectura Mixture-of-Experts (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, con una ventana de contexto nativa declarada de 1 millón de tokens. El modelo incorpora razonamiento, capacidades multimodales de visión (requiere el proyector de visión de Qwen4, separado) y soporte de tool calling. El autor declara entrenamiento sobre 7.400 conversaciones, de las cuales 5.095 incluyen artefactos suministrados y 633 interacciones con herramientas.

Es relevante porque combina una ventana de contexto muy grande con un modelo MoE de activación pequeña —lo que facilita inferencia local— y porque aplica "abliteration" selectiva para reducir rechazos en tareas de seguridad legítimas. Esa misma abliteration puede debilitar salvaguardas, por lo que el autor recomienda mantener permisos y controles de aprobación en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Qwen4-35B-A3B; incluye MTP y vision |
| Parametros totales | ~35B (según el nombre y la model card; recuento sin verificar) |
| Parametros activos | ~3B (según el nombre y la model card) |
| Longitud de contexto | 1M tokens (contexto nativo declarado por el autor) |
| Tipos de cuantizacion | GGUF: BF16 y nueve cuantizaciones (incluye Q6_K, APEX-I-Balanced y otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador fusionado + cabezal MTP incluidos) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que se activan aproximadamente 3B de los ~35B parámetros totales por token. La model card indica que el ajuste es de tipo LoRA y que los pesos del adaptador están fusionados en los GGUF publicados. Se incluye además un cabezal MTP (Multi-Token Prediction) nativo que permite decodificación especulativa para acelerar la generación.

Los datos de entrenamiento consisten en 7.400 conversaciones centradas en ciberseguridad: DFIR, seguridad ofensiva, inteligencia de amenazas, OSINT, seguridad de IA y gobernanza. Un total de 5.095 casos incluyen artefactos suministrados y 633 incluyen interacciones con herramientas; las tareas cubren reconstrucción de líneas temporales a partir de logs, mapeo de informes a técnicas MITRE ATT&CK y verificación de aplicabilidad de vulnerabilidades a sistemas concretos. La model card menciona abliteration selectiva (con referencias a técnicas etiquetadas como "oathburn" y "heretic") para reducir rechazos, así como una matriz de importancia (imatrix) para la cuantización. No se detalla el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de razonamiento (etiquetas think).
- Análisis de evidencias y artefactos en tareas de ciberseguridad: reconstrucción de líneas temporales, triaje de logs, mapeo a ATT&CK.
- Soporte de tool calling y function calling para flujos agénticos.
- Razonamiento multi-paso orientado a agentes (agentic workflows).
- Capacidades de visión multimodal, mediante el proyector de visión de Qwen4 (archivo separado).
- Contexto largo de hasta 1M tokens nativo para análisis de grandes volúmenes de telemetría o documentación.
- Respuestas tendencialmente más concisas que el modelo base: según la model card, un 19,5 % más cortas de media en carácter en cuatro benchmarks de CTI.
- Decodificación acelerada mediante MTP nativo.
- Un único idioma documentado: inglés.

## Casos de uso

- Respuesta a incidentes (DFIR): el modelo puede analizar logs extensos y reconstruir líneas temporales de compromiso, aprovechando la ventana de 1M tokens y su entrenamiento con artefactos reales.
- Triaje de alertas SOC: con tool calling puede consultar APIs de SIEM/EDR y resumir hallazgos en respuestas concisas, lo que reduce la carga de lectura del analista.
- Inteligencia de amenazas (CTI): mapeo automático de informes de ataque a técnicas MITRE ATT&CK y extracción de indicadores, tarea presente en el dataset de entrenamiento.
- OSINT: análisis de documentos y registros públicos con contexto largo para correlacionar entidades, dominios o infraestructuras.
- Evaluación de vulnerabilidades: determinar si un CVE aplica a un sistema concreto a partir de su inventario y configuración, con verificación mediante herramientas.
- Automatización agéntica de pruebas de penetración autorizadas: el modelo puede orquestar herramientas (escáneres, scripts) con permisos controlados en el cliente.
- Gobernanza y seguridad de IA: análisis de políticas, amenazas a modelos y documentación normativa con ventana de contexto amplia.
- Análisis de capturas o informes con imágenes (visión): interpretación de diagramas de red o capturas de pantalla con el proyector de visión.

## Benchmarks y rendimiento

La model card menciona benchmarks propios (in-house) de ciberseguridad y resultados generales, indicando mejoras en IFEval, IFBench y GPQA Diamond respecto al modelo base, así como una reducción del 19,5 % en longitud de respuestas en cuatro benchmarks de CTI. Sin embargo, no se proporcionan cifras concretas en la información disponible.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para cifras exactas; el repositorio ocupa 444,9 GB por contener BF16 y nueve cuantizaciones. Un GGUF de ~35B en Q4 rondaría aproximadamente 18-22 GB, y en Q6_K alrededor de 28-30 GB (estimación orientativa, no verificada).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, una A100 40/80 GB o H100 encajarían en BF16; para cuantizaciones bajas, GPUs consumer de 24 GB podrían ejecutar Q4 con offload parcial.
- ¿Cabe en GPU consumer?: probablemente sí en cuantizaciones de 4-5 bits con una RTX 4090 (24 GB) o similar, aunque no se confirma en la documentación.
- Opciones de despliegue: llama.cpp (soporte mencionado en tags) y vLLM (sección específica en la model card); Ollama no se menciona explícitamente.
- Latencia y throughput: no disponibles. El cabezal MTP nativo puede acelerar la decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| REDQWEEN-35B-A3B-Cyber-Agentic-GGUF | ~35B MoE (~3B activos) | 1M | Apache-2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B (base) | ~35B MoE (~3B activos) | 1M (según REDQWEEN) | Apache-2.0 (heredada) | Hugging Face |
| Alternativas de ciberseguridad de tamano similar | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con su modelo base Qwen4-35B-A3B: REDQWEEN añade ajuste en ciberseguridad, abliteration selectiva y cabezal MTP fusionado en los GGUF, con respuestas más concisas y mejoras declaradas en IFEval, IFBench y GPQA Diamond (sin cifras). No se identifican en la información otros modelos comparables dentro de la misma categoría.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero el modelo está entrenado solo en inglés y orientado a un dominio concreto, lo que puede sesgar respuestas fuera de ese dominio.
- Alucinación: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en análisis de evidencias; la model card no aporta evaluaciones de fiabilidad factual.
- Abliteration: el autor advierte explícitamente de que la abliteration selectiva puede debilitar salvaguardas y recomienda mantener permisos de herramientas y controles de aprobación en el cliente.
- Uso dual: el modelo incluye contenido de seguridad ofensiva; debe usarse solo en contextos autorizados.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Qwen4-35B-A3B.
- Idioma: solo inglés documentado; no hay garantías de calidad en castellano.
- Descargas y validez: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta; el modelo está recién creado (29 de diciembre de 2026) y los resultados de benchmarks son propios del autor, no verificados de forma independiente.
- Recuento de parámetros sin verificar: el tamaño real de pesos y los requisitos de VRAM no deben inferirse del nombre del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/terrorswift/REDQWEEN-35B-A3B-Cyber-Agentic-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/terrorswift

No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
